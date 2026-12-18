"""The checkout hook sets up a new worktree (bead coding-harness-wg4z).

Every test builds a throwaway repository whose `make`, `tools/pi/install.sh`,
`tools/pi/pi`, `.venv/bin/python3` and `bd` are stubs that record where and how
they ran, so nothing is downloaded. The hook sits in a shared directory named
by an absolute `core.hooksPath`, the layout a real main checkout uses: a new
worktree invokes that one copy, and the hook must still work in the worktree.

The hook under test is the versioned `.beads/hooks/post-checkout`, copied
unchanged into the shared hooks directory.
"""

from __future__ import annotations

import contextlib
import os
import re
import select
import shutil
import signal
import stat
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
VERSIONED_HOOK = REPO / ".beads" / "hooks" / "post-checkout"
ZERO = "0" * 40
PIN = "1.2.3"
# The writer wait's emergency limit (spec Terms): half the 60 s an overdue stub sleeps.
WRITER_WAIT_LIMIT = 30.0


MAKE_STUB = r"""#!/bin/sh
echo $$ >"$STUB_RECORD_DIR/make-pid"
if [ "$1" = "-C" ]; then cd "$2" || exit 1; shift 2; fi
if [ -n "${STUB_MAKE_STALL_FIRST:-}" ]; then sleep "$STUB_MAKE_STALL_FIRST"; fi
printf '%s|%s\n' "$(pwd -P)" "$*" >>"$STUB_RECORD_DIR/make"
echo "STUB-MAKE-STDOUT"
echo "STUB-MAKE-STDERR" >&2
if [ -n "${STUB_MAKE_STUBBORN:-}" ]; then
  (trap '' TERM; sleep "$STUB_MAKE_STUBBORN") &
  echo $! >"$STUB_RECORD_DIR/make-stubborn"
fi
if [ -n "${STUB_MAKE_CHILD:-}" ]; then
  sleep "$STUB_MAKE_CHILD" &
  echo $! >"$STUB_RECORD_DIR/make-child"
fi
if [ -n "${STUB_MAKE_SLEEP:-}" ]; then
  sleep "$STUB_MAKE_SLEEP"
  echo woke >>"$STUB_RECORD_DIR/make-woke"
fi
if [ "${STUB_MAKE_NO_VENV:-}" != 1 ]; then
  mkdir -p .venv/bin
  cp "$STUB_PYTHON_TEMPLATE" .venv/bin/python3
  chmod +x .venv/bin/python3
fi
if [ "${STUB_MAKE_FAIL:-}" = 1 ]; then exit 1; fi
exit 0
"""

PYTHON_STUB = r"""#!/bin/sh
printf '%s|%s\n' "$(pwd -P)" "$*" >>"$STUB_RECORD_DIR/python"
echo "STUB-PYTHON-OUTPUT"
if [ "${STUB_YAML_FAIL:-}" = 1 ]; then
  echo "ModuleNotFoundError: No module named yaml" >&2
  exit 1
fi
exit 0
"""

INSTALL_STUB = r"""#!/bin/sh
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)
printf '%s|%s\n' "$(pwd -P)" "$here" >>"$STUB_RECORD_DIR/install"
echo "STUB-INSTALL-OUTPUT"
if [ "${STUB_INSTALL_FAIL:-}" = 1 ]; then exit 1; fi
exit 0
"""

PI_STUB = r"""#!/bin/sh
printf '%s|%s\n' "$(pwd -P)" "$*" >>"$STUB_RECORD_DIR/pi"
if [ "${STUB_PI_FAIL:-}" = 1 ]; then echo "pi broke" >&2; exit 1; fi
printf '%s\n' "${STUB_PI_VERSION:-1.2.3}"
"""

BD_STUB = r"""#!/bin/sh
printf '%s\n' "$*" >>"$STUB_RECORD_DIR/bd"
if [ -n "${STUB_BD_SLEEP:-}" ]; then
  sleep "$STUB_BD_SLEEP"
  echo slept >>"$STUB_RECORD_DIR/bd-slept"
fi
exit "${STUB_BD_EXIT:-0}"
"""

PACKAGE_JSON = f'{{\n  "dependencies": {{\n    "@earendil-works/pi-coding-agent": "{PIN}"\n  }}\n}}\n'

SETUP_RECORDS = ("make", "install", "python", "pi")


def hook_text() -> str:
    """Read the versioned hook without altering it."""
    return VERSIONED_HOOK.read_text(encoding="utf-8")


def test_lane_setup_precedes_managed_block() -> None:
    text = hook_text()
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        text = text.replace("BEGIN LANE SETUP", "REMOVED LANE SETUP")
    setup = text.find("# --- BEGIN LANE SETUP")
    setup_end = text.find("# --- END LANE SETUP")
    beads = text.find("# --- BEGIN BEADS INTEGRATION")
    assert 0 <= setup < setup_end < beads, "lane setup must be entirely above the managed block"


def test_managed_beads_block_matches_origin_main() -> None:
    original = subprocess.run(
        ["git", "show", "origin/main:.beads/hooks/post-checkout"],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    text = hook_text()
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        text = text.replace("This section is managed by beads.", "Changed managed block.")

    def managed_block(hook: str) -> str:
        begin = "# --- BEGIN BEADS INTEGRATION"
        end = "# --- END BEADS INTEGRATION"
        assert hook.count(begin) == 1 and hook.count(end) == 1, "managed block markers must be unique"
        start = hook.index(begin)
        finish = hook.index(end)
        assert start < finish, "managed block markers must be ordered"
        return hook[start:finish]

    assert managed_block(text) == managed_block(original), "Beads-managed block differs from origin/main"


def _write_exec(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


@dataclass
class Lane:
    main: Path
    hook: Path
    records: Path
    env: dict[str, str]
    root: Path

    def git(self, *args: str, cwd: Path | None = None, pass_fds: tuple[int, ...] = (), **extra: str):
        return subprocess.run(
            ["git", *args],
            cwd=cwd or self.main,
            env={**self.env, **extra},
            capture_output=True,
            text=True,
            pass_fds=pass_fds,
        )

    def add_worktree(self, name: str = "lane", pass_fds: tuple[int, ...] = (), **extra: str):
        path = self.root / name
        proc = self.git("worktree", "add", "-q", "-b", name, str(path), pass_fds=pass_fds, **extra)
        return proc, path

    def quiet_worktree(self, name: str = "lane") -> Path:
        path = self.root / name
        proc = subprocess.run(
            ["git", "-c", "core.hooksPath=/dev/null", "worktree", "add", "-q", "-b", name, str(path)],
            cwd=self.main,
            env=self.env,
            capture_output=True,
            text=True,
        )
        assert proc.returncode == 0, proc.stderr
        return path

    def head(self, cwd: Path) -> str:
        return self.git("rev-parse", "HEAD", cwd=cwd).stdout.strip()

    def run_hook(self, cwd: Path, *args: str, **extra: str):
        return subprocess.run(
            [str(self.hook), *args],
            cwd=cwd,
            env={**self.env, **extra},
            capture_output=True,
            text=True,
        )

    def new_worktree_hook(self, cwd: Path, **extra: str):
        return self.run_hook(cwd, ZERO, self.head(cwd), "1", **extra)

    def record(self, name: str) -> list[str]:
        path = self.records / name
        if not path.exists():
            return []
        return path.read_text(encoding="utf-8").splitlines()

    def log(self, worktree: Path) -> Path:
        gitdir = self.git("rev-parse", "--absolute-git-dir", cwd=worktree)
        return Path(gitdir.stdout.strip()) / "lane-setup.log"


@pytest.fixture
def lane(tmp_path: Path) -> Lane:
    root = tmp_path.resolve()
    main = root / "main"
    records = root / "records"
    stubbin = root / "stubbin"
    hooks = root / "shared-hooks"
    records.mkdir()
    _write_exec(stubbin / "make", MAKE_STUB)
    template = stubbin / "python3-template"
    _write_exec(template, PYTHON_STUB)
    hook = hooks / "post-checkout"
    _write_exec(hook, hook_text())

    _write_exec(main / "tools" / "pi" / "install.sh", INSTALL_STUB)
    _write_exec(main / "tools" / "pi" / "pi", PI_STUB)
    (main / "tools" / "pi" / "package.json").write_text(PACKAGE_JSON, "utf-8")
    _write_exec(main / "tools" / "beads" / "bin" / "bd", BD_STUB)
    (main / "README.md").write_text("lane\n", encoding="utf-8")

    env = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("GIT_", "STUB_", "HARNESS_NO_LANE", "HARNESS_LANE"))
    }
    env.update(
        GIT_CONFIG_GLOBAL=os.devnull,
        GIT_CONFIG_NOSYSTEM="1",
        GIT_AUTHOR_NAME="Lane Test",
        GIT_AUTHOR_EMAIL="lane@example.invalid",
        GIT_COMMITTER_NAME="Lane Test",
        GIT_COMMITTER_EMAIL="lane@example.invalid",
        PATH=f"{stubbin}{os.pathsep}{os.environ.get('PATH', '')}",
        STUB_RECORD_DIR=str(records),
        STUB_PYTHON_TEMPLATE=str(template),
    )
    for args in (
        ["init", "-q", "-b", "main"],
        ["add", "-A"],
        ["commit", "-q", "-m", "init"],
        ["config", "core.hooksPath", str(hooks)],
        ["update-ref", "refs/remotes/origin/main", "HEAD"],
    ):
        proc = subprocess.run(["git", *args], cwd=main, env=env, capture_output=True, text=True)
        assert proc.returncode == 0, proc.stderr
    return Lane(main=main, hook=hook, records=records, env=env, root=root)


def _failures(stderr: str) -> list[str]:
    return [line for line in stderr.splitlines() if line.startswith("LANE SETUP FAILED:")]


def _starts(stderr: str) -> list[str]:
    return [line for line in stderr.splitlines() if line.startswith("lane setup: start")]


def _results(stderr: str) -> list[str]:
    return [
        line
        for line in stderr.splitlines()
        if line == "lane setup: ok" or (line.startswith("lane setup: failed (") and line.endswith(" checks)"))
    ]


def _assert_no_setup(lane: Lane, stderr: str) -> None:
    for name in SETUP_RECORDS:
        assert lane.record(name) == [], f"{name} ran: {lane.record(name)}"
    assert _starts(stderr) == []
    assert _results(stderr) == []
    assert _failures(stderr) == []


# Criterion 1
def test_new_worktree_runs_venv_in_worktree(lane: Lane) -> None:
    proc, worktree = lane.add_worktree()
    assert proc.returncode == 0, proc.stderr
    assert lane.record("make") == [f"{worktree}|venv"]
    assert (worktree / ".venv" / "bin" / "python3").exists()
    assert not (lane.main / ".venv").exists()


# Criterion 2
def test_new_worktree_runs_pi_install_in_worktree(lane: Lane) -> None:
    proc, worktree = lane.add_worktree()
    assert proc.returncode == 0, proc.stderr
    assert lane.record("install") == [f"{worktree}|{worktree / 'tools' / 'pi'}"]


# Criterion 3
@pytest.mark.parametrize("fault", ["STUB_YAML_FAIL", "STUB_MAKE_NO_VENV"])
def test_yaml_check_reports_failure(lane: Lane, fault: str) -> None:
    worktree = lane.quiet_worktree()
    clean = lane.new_worktree_hook(worktree)
    assert _failures(clean.stderr) == [], clean.stderr
    assert f"{worktree}|-c import yaml" in lane.record("python")

    if fault == "STUB_MAKE_NO_VENV":
        shutil.rmtree(worktree / ".venv")
    broken = lane.new_worktree_hook(worktree, **{fault: "1"})
    failures = _failures(broken.stderr)
    assert len(failures) == 1, broken.stderr
    assert "yaml" in failures[0]


# Criterion 4
@pytest.mark.parametrize("fault", ["mismatch", "fails", "missing", "prefixed"])
def test_pi_version_check_reports_failure(lane: Lane, fault: str) -> None:
    worktree = lane.quiet_worktree()
    clean = lane.new_worktree_hook(worktree)
    assert _failures(clean.stderr) == [], clean.stderr
    assert f"{worktree}|--version" in lane.record("pi")

    extra: dict[str, str] = {}
    if fault == "mismatch":
        extra["STUB_PI_VERSION"] = "1.2.4"
    elif fault == "prefixed":
        extra["STUB_PI_VERSION"] = f"v{PIN}"
    elif fault == "fails":
        extra["STUB_PI_FAIL"] = "1"
    else:
        (worktree / "tools" / "pi" / "pi").unlink()
    broken = lane.new_worktree_hook(worktree, **extra)
    failures = _failures(broken.stderr)
    assert len(failures) == 1, broken.stderr
    assert "pi version check" in failures[0]


# Criterion 5
@pytest.mark.parametrize(
    ("fault", "step"),
    [
        ("STUB_MAKE_FAIL", "make venv"),
        ("STUB_INSTALL_FAIL", "bash tools/pi/install.sh"),
        ("STUB_YAML_FAIL", "yaml import check"),
        ("STUB_PI_FAIL", "pi version check"),
    ],
)
def test_each_setup_failure_names_step(lane: Lane, fault: str, step: str) -> None:
    worktree = lane.quiet_worktree()
    proc = lane.new_worktree_hook(worktree, **{fault: "1"})
    failures = _failures(proc.stderr)
    assert len(failures) == 1, proc.stderr
    assert step in failures[0]
    assert str(lane.log(worktree)) in failures[0]


# Criterion 6
def test_setup_failure_does_not_fail_checkout(lane: Lane) -> None:
    every_fault = {
        "STUB_MAKE_FAIL": "1",
        "STUB_INSTALL_FAIL": "1",
        "STUB_YAML_FAIL": "1",
        "STUB_PI_FAIL": "1",
    }
    proc, worktree = lane.add_worktree(**every_fault)
    assert proc.returncode == 0, proc.stderr
    assert len(_failures(proc.stderr)) == 4, proc.stderr

    direct = lane.new_worktree_hook(worktree, **every_fault)
    assert direct.returncode == 0, direct.stderr
    assert len(_failures(direct.stderr)) == 4, direct.stderr


# Criterion 7
def test_opt_out_skips_setup(lane: Lane) -> None:
    proc, worktree = lane.add_worktree(HARNESS_NO_LANE_SETUP="1")
    assert proc.returncode == 0, proc.stderr
    _assert_no_setup(lane, proc.stderr)
    assert not lane.log(worktree).exists()
    assert len(lane.record("bd")) == 1


# Criterion 8
def test_other_checkouts_skip_setup(lane: Lane) -> None:
    branch = lane.git("checkout", "-q", "-b", "other")
    assert branch.returncode == 0, branch.stderr
    _assert_no_setup(lane, branch.stderr)

    (lane.main / "README.md").write_text("changed\n", encoding="utf-8")
    files = lane.git("checkout", "--", "README.md")
    assert files.returncode == 0, files.stderr
    _assert_no_setup(lane, files.stderr)

    head = lane.head(lane.main)
    direct = lane.run_hook(lane.main, ZERO, head, "0")
    _assert_no_setup(lane, direct.stderr)
    assert len(lane.record("bd")) == 3


# Criterion 9
@pytest.mark.parametrize(
    ("bd_exit", "setup_fault"),
    [("0", ""), ("5", ""), ("5", "STUB_YAML_FAIL"), ("0", "STUB_PI_FAIL")],
)
def test_beads_integration_is_preserved(lane: Lane, bd_exit: str, setup_fault: str) -> None:
    worktree = lane.quiet_worktree()
    head = lane.head(worktree)
    extra = {"STUB_BD_EXIT": bd_exit}
    if setup_fault:
        extra[setup_fault] = "1"
    proc = lane.run_hook(worktree, ZERO, head, "1", **extra)
    assert lane.record("bd") == [f"hooks run post-checkout {ZERO} {head} 1"]
    assert proc.returncode == int(bd_exit), proc.stderr
    assert len(_starts(proc.stderr)) == 1

    other = lane.run_hook(worktree, head, head, "0", **extra)
    assert lane.record("bd")[-1] == f"hooks run post-checkout {head} {head} 0"
    assert other.returncode == int(bd_exit), other.stderr


# Criterion 10
def test_setup_finishes_before_worktree_add_returns(lane: Lane) -> None:
    proc, worktree = lane.add_worktree(STUB_MAKE_SLEEP="1")
    assert proc.returncode == 0, proc.stderr
    assert lane.record("make-woke") == ["woke"]
    assert lane.record("pi") == [f"{worktree}|--version"]
    log = lane.log(worktree).read_text(encoding="utf-8")
    assert "lane setup: ok" in log or "lane setup: failed (" in log


def _lane_owns(lane: Lane, member: list[str]) -> bool:
    """Whether a `ps` line (pid, stat, command) is a live process of this lane's `make` stub.

    The stub's shell names this lane's stub file in its command; a stub `sleep` is taken only when its
    working directory lies inside this lane's directory, where the stub changed before sleeping.
    """
    if len(member) != 3 or member[1].startswith("Z"):
        return False
    if str(lane.root / "stubbin" / "make") in member[2]:
        return True
    if re.fullmatch(r"sleep \d+", member[2]) is None:
        return False
    try:
        cwd = subprocess.run(["lsof", "-a", "-p", member[0], "-d", "cwd", "-Fn"], capture_output=True, text=True)
    except OSError:
        return False  # without `lsof` the sleep cannot be shown to be this lane's, so it is not signalled
    return any(line[1:].startswith(f"{lane.root}{os.sep}") for line in cwd.stdout.splitlines() if line[:1] == "n")


def _end_overdue_make(lane: Lane, writer_left: bool) -> None:
    """End what the overdue `make` stub left running, and only in a run that is already red.

    Kill condition: nothing is signalled unless the test pipe still had a writer, so a green run sends
    no signal at all. Even then the signal goes only to the process group the stub's shell was started
    to lead (the hook's Perl wrapper makes the step a group leader), and only after `ps` shows a live
    member of that group that belongs to this lane (`_lane_owns`), so the group is ended also when a
    hook killed only the shell. A group id that was freed and reused fails that check and is never
    signalled.
    """
    if not writer_left:
        return
    pid_file = lane.records / "make-pid"
    if not pid_file.exists():
        return
    group = pid_file.read_text(encoding="utf-8").strip()
    shown = subprocess.run(["ps", "-A", "-o", "pid=,pgid=,stat=,command="], capture_output=True, text=True)
    rows = [line.split(None, 3) for line in shown.stdout.splitlines()]
    in_group = [[row[0], row[2], row[3]] for row in rows if len(row) == 4 and row[1] == group]
    if any(_lane_owns(lane, member) for member in in_group):
        with contextlib.suppress(ProcessLookupError):
            os.killpg(int(group), signal.SIGKILL)


def _writer_wait(read: int, limit: float) -> bool:
    """Read the test pipe until end of file; whether a writer was still left when `limit` seconds ran out.

    `select` blocks for what is left of the limit, so the wait ends as soon as the last writer is gone
    and sleeps for no fixed time; data in the pipe is drained and counts for nothing. A limit of 0 is
    one look without waiting.
    """
    deadline = time.monotonic() + limit
    while True:
        ready, _, _ = select.select([read], [], [], max(0.0, deadline - time.monotonic()))
        if not ready:
            return True  # the limit ran out while some process still held the write end
        if os.read(read, 65536) == b"":
            return False  # end of file: no process holds the write end any more


def _add_worktree_with_pipe(lane: Lane, inherit: bool = True, wait: float | None = None, **extra: str):
    """Add a worktree while every process under the hook holds the write end of a test pipe.

    Returns the finished `git worktree add`, the worktree path and whether a writer was still left
    when the writer wait (`_writer_wait`, limit `wait`, by default `WRITER_WAIT_LIMIT`) ended, that is,
    whether some process still held its inherited write end. A step that closed that descriptor while
    running would not show; the positive control (`test_test_pipe_reports_a_running_child`) shows that
    the end reaches a live child. `inherit=False` withholds the write end from `git`, which only that
    control's planted fault uses.
    """
    read, write = os.pipe()
    try:
        try:
            proc, worktree = lane.add_worktree(pass_fds=(write,) if inherit else (), **extra)
        finally:
            os.close(write)
        writer_left = _writer_wait(read, WRITER_WAIT_LIMIT if wait is None else wait)
    finally:
        os.close(read)
    return proc, worktree, writer_left


def _assert_overdue_make_stopped(
    lane: Lane, proc: subprocess.CompletedProcess[str], worktree: Path, writer_left: bool
) -> None:
    """The overdue `make venv` was stopped and reported; no check needs a record the stub writes."""
    assert proc.returncode == 0, proc.stderr
    # Read after the writer wait (spec [DETAIL] S-12): a step that reached its end at any time is caught.
    assert lane.record("make-woke") == [], f"the overdue step reached its end: {proc.stderr}"
    assert not writer_left, (
        f"a process of the overdue step still held the test pipe when the writer wait's emergency limit "
        f"of {WRITER_WAIT_LIMIT:.0f}s ran out: {proc.stderr}"
    )
    assert lane.record("make") in ([], [f"{worktree}|venv"]), proc.stderr
    assert "not started" not in proc.stderr, proc.stderr
    failures = _failures(proc.stderr)
    assert len(failures) == 1, proc.stderr
    assert "make venv timed out" in failures[0], proc.stderr
    assert re.search(r"\b2s\b", failures[0]), proc.stderr
    assert str(lane.log(worktree)) in failures[0], proc.stderr
    for name in ("install", "python", "pi"):
        assert lane.record(name) == [], f"{name} ran after the limit: {proc.stderr}"
    assert len(_results(proc.stderr)) == 1, proc.stderr


# Criterion 11 (worktree-setup-hook-race, criteria 3 and 4)
def test_setup_timeout_stops_and_reports_step_and_limit(lane: Lane) -> None:
    proc, worktree, writer_left = _add_worktree_with_pipe(lane, HARNESS_LANE_SETUP_TIMEOUT="2", STUB_MAKE_SLEEP="60")
    try:
        _assert_overdue_make_stopped(lane, proc, worktree, writer_left)
    finally:
        _end_overdue_make(lane, writer_left)


def test_setup_timeout_holds_on_a_slow_machine(lane: Lane) -> None:
    """setup-timeout-test-clock: the same verdict when `make` starts late and the rest of the hook is slow."""
    # The planted fault: the bd stub never gets its sleep, as a stub that ignores its sleep variable would.
    bd_sleep = "STUB_BD_SLEEP_IGNORED" if os.environ.get("STAGE2_PLANT_FAULT") == "1" else "STUB_BD_SLEEP"
    started = time.monotonic()
    proc, worktree, writer_left = _add_worktree_with_pipe(
        lane,
        HARNESS_LANE_SETUP_TIMEOUT="2",
        STUB_MAKE_SLEEP="60",
        STUB_MAKE_STALL_FIRST="60",
        **{bd_sleep: "4"},
    )
    elapsed = time.monotonic() - started
    try:
        _assert_overdue_make_stopped(lane, proc, worktree, writer_left)
        # The simulation took effect: the stub wrote nothing, the bd stub finished its sleep,
        # and the fixed sleeps made the call slow.
        assert lane.record("make") == [], f"the make stub did not stall: {proc.stderr}"
        assert lane.record("bd-slept") == ["slept"], f"the slow bd stub did not finish its sleep: {proc.stderr}"
        assert elapsed >= 6, f"git worktree add took only {elapsed:.1f}s: {proc.stderr}"
    finally:
        _end_overdue_make(lane, writer_left)


def test_test_pipe_reports_a_running_child(lane: Lane) -> None:
    """Positive control: a child left running on purpose under the hook leaves a writer on the test pipe.

    The child is not signalled: in a green run it is the expected leftover, and it ends after its sleep.
    """
    inherit = os.environ.get("STAGE2_PLANT_FAULT") != "1"  # the planted fault: git never gets the write end
    proc, _worktree, writer_left = _add_worktree_with_pipe(lane, inherit=inherit, wait=0, STUB_MAKE_CHILD="60")
    assert proc.returncode == 0, proc.stderr
    assert writer_left, f"the test pipe did not reach the running child: {proc.stderr}"


# Criterion 12
def test_setup_precedes_failing_beads(lane: Lane) -> None:
    _proc, worktree = lane.add_worktree(STUB_BD_EXIT="1")
    assert lane.record("bd"), "the Beads integration did not run"
    assert lane.record("make") == [f"{worktree}|venv"]
    assert lane.record("pi") == [f"{worktree}|--version"]


# Criterion 13
def test_setup_output_uses_worktree_git_log(lane: Lane) -> None:
    proc, worktree = lane.add_worktree()
    assert proc.returncode == 0, proc.stderr
    log = lane.log(worktree)
    assert log.parent != lane.main / ".git"
    text = log.read_text(encoding="utf-8")
    markers = (
        "STUB-MAKE-STDOUT",
        "STUB-MAKE-STDERR",
        "STUB-INSTALL-OUTPUT",
        "STUB-PYTHON-OUTPUT",
        PIN,
    )
    for marker in markers:
        assert marker in text, marker
        assert marker not in proc.stdout, marker
        assert marker not in proc.stderr, marker
    assert not (lane.main / ".git" / "lane-setup.log").exists()
    assert not (worktree / "lane-setup.log").exists()


# Criterion 14
@pytest.mark.parametrize("fault", ["", "STUB_INSTALL_FAIL"])
def test_setup_emits_start_and_result(lane: Lane, fault: str) -> None:
    extra = {fault: "1"} if fault else {}
    proc, _worktree = lane.add_worktree(**extra)
    assert proc.returncode == 0, proc.stderr
    assert len(_starts(proc.stderr)) == 1, proc.stderr
    assert len(_results(proc.stderr)) == 1, proc.stderr
    lines = proc.stderr.splitlines()
    assert lines.index(_starts(proc.stderr)[0]) < lines.index(_results(proc.stderr)[0])


# Criterion 15
@pytest.mark.parametrize("value", [None, "", "0", "true", "11", " 1"])
def test_only_one_opts_out(lane: Lane, value: str | None) -> None:
    extra = {} if value is None else {"HARNESS_NO_LANE_SETUP": value}
    proc, worktree = lane.add_worktree(**extra)
    assert proc.returncode == 0, proc.stderr
    assert lane.record("make") == [f"{worktree}|venv"]
    assert lane.record("pi") == [f"{worktree}|--version"]
    assert len(_starts(proc.stderr)) == 1, proc.stderr


# ---------------------------------------------------------------------------
# Review-loop round 2 (hand finish by the orchestrator, 2026-11-25)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("value", ["0", "-5", "abc"])
def test_invalid_limit_falls_back_with_one_warning(lane: Lane, value: str) -> None:
    """L2-1 (decisions S-8): an invalid limit falls back to 600 and says so once."""
    proc, _ = lane.add_worktree(HARNESS_LANE_SETUP_TIMEOUT=value)
    warnings = [line for line in proc.stderr.splitlines() if line.startswith("lane setup: warning:")]
    assert len(warnings) == 1, proc.stderr
    assert f"HARNESS_LANE_SETUP_TIMEOUT={value}" in warnings[0] and "using 600" in warnings[0], proc.stderr


def test_summary_uses_the_decided_forms(lane: Lane) -> None:
    """L2-10 (decisions S-7): 'lane setup: ok' / 'lane setup: failed (N checks)', then the log path."""
    ok, _ = lane.add_worktree("good")
    lines = ok.stderr.splitlines()
    assert "lane setup: ok" in lines, ok.stderr
    assert lines[lines.index("lane setup: ok") + 1].startswith("lane setup: log: "), ok.stderr
    bad, _ = lane.add_worktree("bad", STUB_INSTALL_FAIL="1", STUB_YAML_FAIL="1")
    assert "lane setup: failed (2 checks)" in bad.stderr.splitlines(), bad.stderr


def test_every_failure_line_names_the_retry_command(lane: Lane) -> None:
    """L2-15: a failed setup names the deliberate rerun, and the rerun works."""
    proc, path = lane.add_worktree(STUB_INSTALL_FAIL="1")
    failures = _failures(proc.stderr)
    assert failures and all("retry: bash .beads/hooks/post-checkout --lane-setup" in f for f in failures), proc.stderr
    rerun = lane.run_hook(path, "--lane-setup")
    assert rerun.returncode == 0, rerun.stderr
    assert "lane setup: ok" in rerun.stderr.splitlines(), rerun.stderr
    assert len(lane.record("install")) == 2


def test_untrusted_state_is_skipped_and_can_be_set_up_deliberately(lane: Lane) -> None:
    """L2-5 (maintainer, security): a state off origin/main that changes the setup inputs is not run."""
    assert lane.git("checkout", "-q", "-b", "foreign").returncode == 0
    (lane.main / "Makefile").write_text("venv:\n\t@echo foreign\n", encoding="utf-8")
    assert lane.git("add", "Makefile").returncode == 0
    assert lane.git("commit", "-q", "-m", "foreign makefile").returncode == 0
    assert lane.git("checkout", "-q", "main").returncode == 0
    path = lane.root / "foreign-lane"
    proc = lane.git("worktree", "add", "-q", str(path), "foreign")
    assert proc.returncode == 0, proc.stderr
    assert any(line.startswith("lane setup: skipped:") for line in proc.stderr.splitlines()), proc.stderr
    assert lane.record("make") == [], "an untrusted Makefile ran"
    rerun = lane.run_hook(path, "--lane-setup")
    assert lane.record("make"), rerun.stderr


def test_a_trusted_branch_with_unchanged_inputs_is_set_up(lane: Lane) -> None:
    """L2-5: a new branch whose setup inputs equal origin/main's is trusted."""
    proc, _ = lane.add_worktree("own")
    assert not any(line.startswith("lane setup: skipped:") for line in proc.stderr.splitlines()), proc.stderr
    assert lane.record("make"), proc.stderr


def test_without_perl_the_unenforced_limit_is_named(lane: Lane, tmp_path: Path) -> None:
    """L2-11: without perl the hook says the per-step limit is not enforced."""
    nopl = tmp_path / "noperl-bin"
    nopl.mkdir()
    for folder in os.environ.get("PATH", "").split(os.pathsep):
        if not folder or not Path(folder).is_dir():
            continue
        for entry in Path(folder).iterdir():
            target = nopl / entry.name
            if entry.name.startswith("perl") or target.exists():
                continue
            try:
                target.symlink_to(entry)
            except OSError:
                continue
    path_env = os.pathsep.join([lane.env["PATH"].split(os.pathsep)[0], str(nopl)])
    proc, _ = lane.add_worktree(PATH=path_env)
    assert any("perl not found" in line and "shell watchdog" in line for line in proc.stderr.splitlines()), proc.stderr


# Controlled clock (worktree-setup-hook-race). The hook is invoked directly, so Git's exec-path
# prepend cannot shadow these shims. `date +%s` answers from a clock file; `git` passes every call to
# the real Git and, after a successful `merge-base` (the end of the trust check), moves the clock by
# STUB_TRUST_ADVANCE; `perl` records the alarm it was given and runs the step without one.
CLOCK_GIT_STUB = r"""#!/bin/sh
"$STUB_REAL_GIT" "$@"
rc=$?
if [ "$1" = merge-base ] && [ "$rc" -eq 0 ] && [ -n "${STUB_TRUST_ADVANCE:-}" ]; then
  now=$(cat "$STUB_CLOCK")
  echo $((now + STUB_TRUST_ADVANCE)) >"$STUB_CLOCK"
fi
exit "$rc"
"""

CLOCK_DATE_STUB = r"""#!/bin/sh
if [ "$1" != "+%s" ]; then exec "$STUB_REAL_DATE" "$@"; fi
if [ -n "${STUB_DATE_AFTER_MAKE:-}" ] && [ -s "$STUB_RECORD_DIR/make" ]; then
  echo "$STUB_DATE_AFTER_MAKE"
  exit 0
fi
now=$(cat "$STUB_CLOCK")
echo "$now"
if [ -n "${STUB_DATE_STEP:-}" ]; then echo $((now + STUB_DATE_STEP)) >"$STUB_CLOCK"; fi
exit 0
"""

# Called as `perl -e SCRIPT SECONDS COMMAND...`, the shape of both perl calls in the hook.
CLOCK_PERL_STUB = r"""#!/bin/sh
alarm=$3
shift 3
printf '%s|%s\n' "$alarm" "$*" >>"$STUB_RECORD_DIR/perl"
exec "$@"
"""

CLOCK_START = 1_000_000


def _clock_env(lane: Lane, **extra: str) -> dict[str, str]:
    """Environment for a direct hook call under the controlled clock, shims first on PATH."""
    real_git = shutil.which("git")
    real_date = shutil.which("date")
    assert real_git and real_date, "git and date must be installed"
    clockbin = lane.root / "clockbin"
    _write_exec(clockbin / "git", CLOCK_GIT_STUB)
    _write_exec(clockbin / "date", CLOCK_DATE_STUB)
    _write_exec(clockbin / "perl", CLOCK_PERL_STUB)
    clock = lane.root / "clock"
    clock.write_text(f"{CLOCK_START}\n", encoding="utf-8")
    return {
        "PATH": f"{clockbin}{os.pathsep}{lane.env['PATH']}",
        "STUB_REAL_GIT": real_git,
        "STUB_REAL_DATE": real_date,
        "STUB_CLOCK": str(clock),
        **extra,
    }


def _alarms(lane: Lane, command: str) -> list[str]:
    """The alarm seconds the perl shim was given for one setup command, in call order."""
    alarms = []
    for line in lane.record("perl"):
        seconds, _, called = line.partition("|")
        if called == command:
            alarms.append(seconds)
    return alarms


@pytest.mark.parametrize(
    ("limit", "clock"),
    [
        ("2", {"STUB_TRUST_ADVANCE": "5"}),
        ("10", {"STUB_TRUST_ADVANCE": "9"}),
        ("1", {"STUB_DATE_STEP": "1"}),
    ],
    ids=["trust-check-past-budget", "trust-check-limit-minus-one", "clock-ticks-on-every-read"],
)
def test_trust_check_does_not_consume_setup_budget(lane: Lane, limit: str, clock: dict[str, str]) -> None:
    """Criterion 1: the trust check leaves the setup budget whole, and step 1 starts with the full limit.

    A clock moved forward inside the trust check (past the budget, or by limit - 1) must shorten
    neither make venv nor, with make venv spending no time, bash tools/pi/install.sh. A clock that
    ticks one second on every read must not stop make venv either: step 1 takes the full limit
    without a second clock read after the deadline is set.
    """
    worktree = lane.quiet_worktree()
    proc = lane.new_worktree_hook(worktree, **_clock_env(lane, HARNESS_LANE_SETUP_TIMEOUT=limit, **clock))
    assert "make venv not started" not in proc.stderr, proc.stderr
    assert lane.record("make") == [f"{worktree}|venv"], proc.stderr
    assert _alarms(lane, "make venv") == [limit], lane.record("perl")
    if "STUB_TRUST_ADVANCE" in clock:
        assert _failures(proc.stderr) == [], proc.stderr
        assert lane.record("install"), proc.stderr
        assert _alarms(lane, "bash tools/pi/install.sh") == [limit], lane.record("perl")


def test_a_step_never_started_names_the_step_that_used_the_budget(lane: Lane) -> None:
    """L2-20 (criteria 2 and 4): a completed make venv that spent the budget stops the next step."""
    worktree = lane.quiet_worktree()
    spent = str(CLOCK_START + 2)
    proc = lane.new_worktree_hook(
        worktree, **_clock_env(lane, HARNESS_LANE_SETUP_TIMEOUT="2", STUB_DATE_AFTER_MAKE=spent)
    )
    assert lane.record("make") == [f"{worktree}|venv"], proc.stderr
    assert "timed out" not in proc.stderr, proc.stderr
    failures = _failures(proc.stderr)
    assert len(failures) == 1, proc.stderr
    assert "bash tools/pi/install.sh not started" in failures[0], failures[0]
    assert "used up by make venv" in failures[0], failures[0]
    for name in ("install", "python", "pi"):
        assert lane.record(name) == [], f"{name} ran after the budget was spent"


def test_without_perl_a_hanging_step_still_stops(lane: Lane, tmp_path: Path) -> None:
    """Phase-6 P6-2: without perl the limit still ends an overdue step and reports it."""
    nopl = tmp_path / "noperl-bin2"
    nopl.mkdir()
    for folder in os.environ.get("PATH", "").split(os.pathsep):
        if not folder or not Path(folder).is_dir():
            continue
        for entry in Path(folder).iterdir():
            target = nopl / entry.name
            if entry.name.startswith("perl") or target.exists():
                continue
            try:
                target.symlink_to(entry)
            except OSError:
                continue
    path_env = os.pathsep.join([lane.env["PATH"].split(os.pathsep)[0], str(nopl)])
    started = time.monotonic()
    proc, _ = lane.add_worktree(PATH=path_env, HARNESS_LANE_SETUP_TIMEOUT="2", STUB_MAKE_SLEEP="30")
    assert time.monotonic() - started < 20, "the hanging step was not stopped"
    assert any("make venv timed out" in line for line in _failures(proc.stderr)), proc.stderr


def test_an_unwritable_log_is_reported(lane: Lane) -> None:
    """Phase-6 P6-3: an unwritable log is named on stderr and in the summary."""
    path = lane.quiet_worktree("ro")
    gitdir = Path(lane.git("rev-parse", "--absolute-git-dir", cwd=path).stdout.strip())
    log = gitdir / "lane-setup.log"
    log.mkdir()  # a directory where the log file would go cannot be truncated
    proc = lane.new_worktree_hook(path)
    assert any("cannot be written" in line for line in proc.stderr.splitlines()), proc.stderr
    assert "lane setup: log: unavailable" in proc.stderr.splitlines(), proc.stderr


def test_without_perl_the_watchdog_ends_the_steps_children(lane: Lane, tmp_path: Path) -> None:
    """Phase-6 P6-5: without perl an overdue step's child process is ended with it."""
    nopl = tmp_path / "noperl-bin3"
    nopl.mkdir()
    for folder in os.environ.get("PATH", "").split(os.pathsep):
        if not folder or not Path(folder).is_dir():
            continue
        for entry in Path(folder).iterdir():
            target = nopl / entry.name
            if entry.name.startswith("perl") or target.exists():
                continue
            try:
                target.symlink_to(entry)
            except OSError:
                continue
    path_env = os.pathsep.join([lane.env["PATH"].split(os.pathsep)[0], str(nopl)])
    proc, _ = lane.add_worktree(
        PATH=path_env, HARNESS_LANE_SETUP_TIMEOUT="2", STUB_MAKE_SLEEP="30", STUB_MAKE_CHILD="40"
    )
    assert any("make venv timed out" in line for line in _failures(proc.stderr)), proc.stderr
    child = int((lane.records / "make-child").read_text().strip())
    time.sleep(1)
    alive = subprocess.run(["kill", "-0", str(child)], capture_output=True).returncode == 0
    if alive:
        subprocess.run(["kill", "-KILL", str(child)], capture_output=True)
    assert not alive, "the step's child outlived the watchdog"


def test_a_branch_adding_a_gnumakefile_is_not_trusted(lane: Lane) -> None:
    """Phase-6 P6-1: a state off origin/main is skipped even when Makefile is unchanged."""
    assert lane.git("checkout", "-q", "-b", "gnu").returncode == 0
    (lane.main / "GNUmakefile").write_text("venv:\n\t@echo gnu\n", encoding="utf-8")
    assert lane.git("add", "GNUmakefile").returncode == 0
    assert lane.git("commit", "-q", "-m", "gnu makefile").returncode == 0
    assert lane.git("checkout", "-q", "main").returncode == 0
    path = lane.root / "gnu-lane"
    proc = lane.git("worktree", "add", "-q", str(path), "gnu")
    assert any(line.startswith("lane setup: skipped:") for line in proc.stderr.splitlines()), proc.stderr
    assert lane.record("make") == [], "a GNUmakefile branch ran setup"


def test_a_failure_with_an_unwritable_log_names_it_unavailable(lane: Lane) -> None:
    """Phase-6 P6-2: the failure line says the log is unavailable, not /dev/null."""
    path = lane.quiet_worktree("ro2")
    gitdir = Path(lane.git("rev-parse", "--absolute-git-dir", cwd=path).stdout.strip())
    (gitdir / "lane-setup.log").mkdir()
    proc = lane.new_worktree_hook(path, STUB_INSTALL_FAIL="1")
    failures = _failures(proc.stderr)
    assert failures and all("log: unavailable" in f and "/dev/null" not in f for f in failures), proc.stderr


def test_without_perl_a_child_ignoring_term_is_killed(lane: Lane, tmp_path: Path) -> None:
    """Phase-6 P6-1 (re-check 01a21461): a child that ignores TERM is killed once the limit is reached."""
    nopl = tmp_path / "noperl-bin4"
    nopl.mkdir()
    for folder in os.environ.get("PATH", "").split(os.pathsep):
        if not folder or not Path(folder).is_dir():
            continue
        for entry in Path(folder).iterdir():
            target = nopl / entry.name
            if entry.name.startswith("perl") or target.exists():
                continue
            try:
                target.symlink_to(entry)
            except OSError:
                continue
    path_env = os.pathsep.join([lane.env["PATH"].split(os.pathsep)[0], str(nopl)])
    proc, _ = lane.add_worktree(
        PATH=path_env, HARNESS_LANE_SETUP_TIMEOUT="2", STUB_MAKE_SLEEP="30", STUB_MAKE_STUBBORN="40"
    )
    assert any("make venv timed out" in line for line in _failures(proc.stderr)), proc.stderr
    pid_text = (lane.records / "make-stubborn").read_text().strip()
    time.sleep(1)
    alive = subprocess.run(["kill", "-0", pid_text], capture_output=True).returncode == 0
    if alive:
        subprocess.run(["kill", "-KILL", pid_text], capture_output=True)
    assert not alive, "a child that ignores TERM outlived the limit"


def test_missing_origin_main_skips_setup(lane: Lane) -> None:
    """Phase-6 P6-1 (rejected answer 01a21477): when origin/main is absent, setup is skipped."""
    assert lane.git("update-ref", "-d", "refs/remotes/origin/main").returncode == 0
    proc, _ = lane.add_worktree("no-origin")
    assert any(line.startswith("lane setup: skipped:") for line in proc.stderr.splitlines()), proc.stderr
    assert lane.record("make") == [], "a checkout without origin/main ran setup"


def test_ancestor_of_origin_main_runs_setup(lane: Lane) -> None:
    """Phase-6 P6-2 (rejected answer 01a21477): an older ancestor of origin/main is trusted and runs setup."""
    older = lane.head(lane.main)
    (lane.main / "README.md").write_text("newer\n", encoding="utf-8")
    assert lane.git("add", "README.md").returncode == 0
    assert lane.git("commit", "-q", "-m", "advance origin/main").returncode == 0
    assert lane.git("update-ref", "refs/remotes/origin/main", "HEAD").returncode == 0
    path = lane.root / "ancestor-lane"
    proc = lane.git("worktree", "add", "-q", "-b", "ancestor", str(path), older)
    assert proc.returncode == 0, proc.stderr
    assert "lane setup: ok" in proc.stderr.splitlines(), proc.stderr
    assert lane.record("make") == [f"{path}|venv"]
