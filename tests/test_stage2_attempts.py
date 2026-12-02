"""The writing-attempt lifecycle (`scripts/stage2_attempts.py`) and its criterion ledger.

Every case here runs the lifecycle in-process against a temporary repository
and a fake runner module: a stand-in that records the calls it receives,
replays canned outcomes and commits a checkpoint the way the real runner does.
No test starts a real model or reads the maintainer's real environment. Each
test carries its fault from the plan's `## Criterion ledger`, in the wording
of the ledger line it refuses.
"""

from __future__ import annotations

import dataclasses
import json
import os
import stat
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import stage2  # noqa: E402
import stage2_attempts  # noqa: E402

CHANGE = "demo"
RECORDS = [Path("findings.md"), Path("plan.md")]
RECORD_KEYS = sorted(stage2_attempts.RECORD_SCHEMA["required"])
LANE_TIME_LINE = "2026-11-24 17:00-17:05, 5 min — draft · route codex · model gpt · accepted · measured by the runner\n"


@pytest.fixture(autouse=True)
def _state_home(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep every attempt state under the test's own temporary directory."""
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "state"))


# -- helpers ---------------------------------------------------------------------


def git_out(lane: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=str(lane), capture_output=True, text=True, check=False)
    assert done.returncode == 0, f"git {' '.join(args)} failed: {done.stderr}"
    return done.stdout.strip()


def git_bytes(lane: Path, *args: str) -> bytes:
    done = subprocess.run(["git", *args], cwd=str(lane), capture_output=True, check=False)
    assert done.returncode == 0, f"git {' '.join(args)} failed: {done.stderr.decode('utf-8', 'replace')}"
    return done.stdout


def ref_exists(lane: Path, ref: str) -> bool:
    done = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", ref],
        cwd=str(lane),
        capture_output=True,
        check=False,
    )
    return done.returncode == 0


def ref_tree(lane: Path, ref: str) -> list[str]:
    return git_out(lane, "ls-tree", "-r", "--name-only", ref).splitlines()


def commit_file(lane: Path, name: str, body: str, message: str = "out of band") -> None:
    (lane / name).write_text(body, encoding="utf-8")
    git_out(lane, "add", "-A", "--", name)
    git_out(lane, "commit", "--quiet", "-m", message)


def append_line(path: Path, line: str) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(line)


def make_repo(root: Path, *, with_env: bool = True) -> Path:
    lane = root / "lane"
    lane.mkdir(parents=True)
    git_out(lane, "init", "-b", "main")
    git_out(lane, "config", "user.name", "Stage2 Tests")
    git_out(lane, "config", "user.email", "stage2@example.com")
    (lane / ".gitignore").write_text(".venv\ntools/pi/node_modules\nign/\n", encoding="utf-8")
    (lane / "findings.md").write_text("# Findings\n\n| id | status |\n| --- | --- |\n", encoding="utf-8")
    (lane / "plan.md").write_text(f"# Plan\n\nbody\n\n## Time used\n{LANE_TIME_LINE}", encoding="utf-8")
    (lane / "src.txt").write_text("one\n", encoding="utf-8")
    git_out(lane, "add", "-A")
    git_out(lane, "commit", "--quiet", "-m", "base")
    if with_env:
        plant_env(lane)
    return lane


def plant_env(lane: Path) -> None:
    metadata = lane / ".venv" / "pkg-1.0.dist-info" / "METADATA"
    metadata.parent.mkdir(parents=True)
    metadata.write_text("Name: pkg\nVersion: 1.0\n", encoding="utf-8")
    manifest = lane / "tools" / "pi" / "node_modules" / "@earendil-works" / "pi-coding-agent" / "package.json"
    manifest.parent.mkdir(parents=True)
    manifest.write_text(json.dumps({"name": "@earendil-works/pi-coding-agent", "version": "9.9.9"}), encoding="utf-8")


def pinned_pi_version(lane: Path) -> str:
    manifest = lane / "tools" / "pi" / "node_modules" / "@earendil-works" / "pi-coding-agent" / "package.json"
    return json.loads(manifest.read_text(encoding="utf-8"))["version"]


def plant_recovery(lane: Path, *, broken: bool = False) -> str:
    """Install rebuild scripts `make venv` and the Pi installer restore from; commit them."""
    version = "2.0" if broken else "1.0"
    rebuild = lane / "rebuild.sh"
    rebuild.write_text(
        "#!/bin/sh\n"
        "rm -rf .venv\n"
        f"mkdir -p .venv/pkg-{version}.dist-info\n"
        f"printf 'Name: pkg\\nVersion: {version}\\n' > .venv/pkg-{version}.dist-info/METADATA\n",
        encoding="utf-8",
    )
    (lane / "Makefile").write_text("venv:\n\tsh rebuild.sh\n", encoding="utf-8")
    payload = json.dumps({"name": "@earendil-works/pi-coding-agent", "version": "9.9.9"})
    installer = lane / "tools" / "pi" / "install.sh"
    installer.parent.mkdir(parents=True, exist_ok=True)
    installer.write_text(
        "#!/bin/sh\n"
        "mkdir -p tools/pi/node_modules/@earendil-works/pi-coding-agent\n"
        f"printf '%s\\n' '{payload}' > tools/pi/node_modules/@earendil-works/pi-coding-agent/package.json\n",
        encoding="utf-8",
    )
    git_out(lane, "add", "-A", "--", "rebuild.sh", "Makefile", "tools/pi/install.sh")
    git_out(lane, "commit", "--quiet", "-m", "recovery scripts")
    return pinned_pi_version(lane)


@dataclasses.dataclass
class Ctx:
    root: Path
    change: str = CHANGE
    folder: Path = Path()

    @property
    def findings(self) -> Path:
        return self.folder / "findings.md"

    @property
    def plan(self) -> Path:
        return self.folder / "plan.md"


def routes(*names: str) -> list[tuple]:
    return [(f"endpoint-{name}", None, name, None) for name in names]


class Boom(RuntimeError):
    def __init__(self, message: str, returncode: int | None = None) -> None:
        super().__init__(message)
        self.returncode = returncode


def _call_outcome(outcome, ctx: Ctx, baseline: str, number: int) -> Exception | None:
    """Invoke a callable outcome and return the exception it raised, if any."""
    try:
        outcome(ctx, baseline, number)
    except Exception as error:
        return error
    return None


class FakeRunner:
    """A stand-in runner module: records calls, replays outcomes, honours the lifecycle hooks.

    `outcomes` is consumed one entry per attempt: a callable is invoked with
    (ctx, baseline, attempt) first, an Exception instance is raised, anything
    else commits the runner's checkpoint. A failure retries only when the
    lifecycle handed the loop `attempt_hooks`, exactly where the real runner
    calls them.
    """

    Refused = type("Refused", (Exception,), {})
    CallFailed = type("CallFailed", (Exception,), {})

    def __init__(self, outcomes: list | None = None) -> None:
        self.outcomes = list(outcomes or [])
        self.calls: list[dict] = []

    def run_attempts(
        self,
        ctx,
        verb,
        attempt_routes,
        _build_prompt,
        baseline,
        _key,
        _ignored_before,
        **kwargs,
    ) -> None:
        hooks = kwargs.get("attempt_hooks")
        for number, route in enumerate(attempt_routes, 1):
            if number > 1 and hooks is not None:
                baseline = hooks.before_retry(number)
            self.calls.append(
                {
                    "ctx": ctx,
                    "verb": verb,
                    "route": route[2],
                    "routes": [item[2] for item in attempt_routes],
                    "attempt": number,
                    "baseline": baseline,
                    "kwargs": kwargs,
                }
            )
            outcome = self.outcomes.pop(0) if self.outcomes else "ok"
            failed = _call_outcome(outcome, ctx, baseline, number) if callable(outcome) else outcome
            failed = failed if isinstance(failed, Exception) else None
            if failed is not None:
                if number < len(attempt_routes) and hooks is not None:
                    hooks.after_failure(number, route[2])
                    continue
                raise failed
            self.commit_checkpoint(ctx, number)
            return

    def commit_checkpoint(self, root, number: int) -> None:
        target = Path(getattr(root, "root", root))
        done = target / "done.txt"
        prior = done.read_text(encoding="utf-8") if done.exists() else ""
        done.write_text(f"{prior}done attempt {number}\n", encoding="utf-8")
        git_out(target, "add", "-A")
        git_out(target, "commit", "--quiet", "-m", f"feat({CHANGE}): checkpoint {number}")


def run_lifecycle(
    lane: Path,
    fake: FakeRunner,
    route_names: tuple[str, ...],
    *,
    isolate: bool = True,
    fallthrough: bool = False,
    pinned_pi: str | None = None,
    attempt_callbacks=None,
    baseline: str | None = None,
) -> None:
    stage2_attempts.run_attempts(
        fake,
        Ctx(root=lane),
        "implement",
        routes(*route_names),
        lambda _diagnostics, _endpoint, _inputs: "prompt",
        baseline if baseline is not None else git_out(lane, "rev-parse", "HEAD"),
        "attempt-key",
        None,
        commit_message=f"feat({CHANGE}): checkpoint",
        closing="closing note",
        isolate=isolate,
        in_lane_fallthrough=fallthrough,
        pinned_pi=pinned_pi,
        attempt_callbacks=attempt_callbacks,
    )


def put_attempt(
    lane: Path,
    *,
    attempt: int = 1,
    pid: int = 0,
    start: str = "gone",
    pgid: int = 0,
    isolate: bool = True,
    state: str = "prepared",
    worktree: Path | None = None,
    checksum: str | None = None,
    invocation: str | None = None,
    ref: str | None = None,
    ref_base: str | None = None,
) -> Path:
    """Write a schema-valid attempt record (and optionally lock and index entry) for `lane`."""
    repo_root = (
        stage2_attempts.attempts_root() / stage2_attempts.repository_id(lane) / stage2_attempts.lane_digest(lane)
    )
    invocation = invocation or f"inv-{os.urandom(3).hex()}"
    base_dir = repo_root / invocation
    base_dir.mkdir(parents=True, exist_ok=True)
    venv, pi = stage2_attempts.resolve_environments(lane)
    head = git_out(lane, "rev-parse", "HEAD")
    record = {
        "invocation": invocation,
        "change": CHANGE,
        "verb": "implement",
        "route": "a",
        "attempt": attempt,
        "pinned": head,
        "worktree": str(worktree) if worktree is not None else str(base_dir),
        "repository_root": str(lane),
        "lane": str(lane),
        "venv": str(venv) if venv is not None else "",
        "pi": str(pi) if pi is not None else "",
        "runner_pgid": pgid or 1,
        "runner_start": "gone",
        "model_pgid": pgid or 1,
        "model_start": "gone",
        "checksum": checksum if checksum is not None else stage2_attempts.environment_checksum(venv, pi) or "",
        "isolate": isolate,
        "state": state,
    }
    stage2_attempts.write_record(base_dir, record)
    if pid:
        stage2_attempts.write_lock(base_dir, pid=pid, start=start, pgid=pgid or pid)
    if ref is not None:
        stage2_attempts.record_index_entry(base_dir, f"attempt-{attempt}", ref, ref_base or head)
    return base_dir


def registered_attempt(lane: Path, label: str) -> tuple[Path, Path]:
    """An attempt record whose worktree is a real registered worktree inside its invocation dir."""
    head = git_out(lane, "rev-parse", "HEAD")
    base_dir = put_attempt(lane, attempt=1, invocation=f"inv-{label}")
    worktree = base_dir / f"wt-{label}"
    stage2_attempts.create_worktree(lane, worktree, head)
    record = stage2_attempts.read_record(base_dir)
    assert record is not None
    stage2_attempts.write_record(base_dir, {**record, "worktree": str(worktree)})
    return base_dir, worktree


def the_invocation(lane: Path) -> Path:
    roots = stage2_attempts.attempts_root() / stage2_attempts.repository_id(lane) / stage2_attempts.lane_digest(lane)
    found = sorted(path for path in roots.iterdir() if path.is_dir())
    assert len(found) == 1, found
    return found[0]


def real_start(pid: int) -> str:
    start = stage2_attempts.process_start_time(pid)
    assert start is not None
    return start


# -- the criterion ledger --------------------------------------------------------


def test_criterion_1(tmp_path: Path) -> None:
    """Criterion 1: a writing verb starts a model outside the shared lifecycle."""
    source = (REPO_ROOT / "scripts" / "stage2.py").read_text(encoding="utf-8")
    routed = source.count("stage2_attempts.run_attempts(\n        sys.modules[__name__],")
    assert routed == 2, "implement and repair must both route through the shared lifecycle"
    assert "attempt_hooks.before_retry(attempt)" in source
    assert "attempt_hooks.after_failure(attempt, route)" in source
    lane = make_repo(tmp_path)
    fake = FakeRunner()
    run_lifecycle(lane, fake, ("a",), isolate=False)
    assert [call["verb"] for call in fake.calls] == ["implement"]
    assert fake.calls[0]["routes"] == ["a"]
    assert fake.calls[0]["kwargs"]["commit_message"] == f"feat({CHANGE}): checkpoint"


def test_criterion_2(tmp_path: Path) -> None:
    """Criterion 2: fallback uses an intermediate HEAD, imports foreign work, or loses the saved tree."""
    lane = make_repo(tmp_path / "fallthrough")

    def failing(ctx: Ctx, _base: str, _number: int) -> None:
        (Path(ctx.root) / "m1.txt").write_text("saved work\n", encoding="utf-8")
        raise Boom("attempt one failed")

    def asserting(ctx: Ctx, _base: str, _number: int) -> None:
        assert (Path(ctx.root) / "m1.txt").read_text(encoding="utf-8") == "saved work\n"
        assert "m1.txt" in git_out(Path(ctx.root), "status", "--porcelain")

    fake = FakeRunner([failing, asserting])
    run_lifecycle(lane, fake, ("a", "b"))

    # a new invocation starts clean: no uncommitted carry-over of the earlier invocation
    def clean_assert(ctx: Ctx, _base: str, _number: int) -> None:
        assert git_out(Path(ctx.root), "status", "--porcelain") == ""

    fake_two = FakeRunner([clean_assert])
    run_lifecycle(lane, fake_two, ("a",))
    # after a checksum rejection only the state taken over before the rejected attempt is applied
    lane_reject = make_repo(tmp_path / "rejected")
    pin = plant_recovery(lane_reject)
    checksum = stage2_attempts.environment_checksum(lane_reject / ".venv", lane_reject / "tools" / "pi")

    def first(ctx: Ctx, _base: str, _number: int) -> None:
        (Path(ctx.root) / "m1.txt").write_text("earlier saved work\n", encoding="utf-8")
        raise Boom("attempt one failed")

    def rejected(ctx: Ctx, _base: str, _number: int) -> None:
        venv = lane_reject / ".venv"
        stage2_attempts.grant_owner_write(venv)
        extra = venv / "pkg-2.0.dist-info"
        extra.mkdir()
        (extra / "METADATA").write_text("Name: pkg\nVersion: 2.0\n", encoding="utf-8")
        (Path(ctx.root) / "r1.txt").write_text("the rejected attempt's own change\n", encoding="utf-8")
        raise Boom("attempt two failed")

    def recovered(ctx: Ctx, _base: str, _number: int) -> None:
        status = git_out(Path(ctx.root), "status", "--porcelain")
        assert "m1.txt" in status
        assert "r1.txt" not in status
        assert stage2_attempts.environment_checksum(lane_reject / ".venv", lane_reject / "tools" / "pi") == checksum
        assert not (lane_reject / ".venv" / "pkg-2.0.dist-info").exists()

    fake_reject = FakeRunner([first, rejected, recovered])
    run_lifecycle(lane_reject, fake_reject, ("a", "b", "c"), pinned_pi=pin)
    findings = (lane_reject / "findings.md").read_text(encoding="utf-8")
    assert "environment checksum rejection" in findings


def test_criterion_3(tmp_path: Path) -> None:
    """Criterion 3: a lane change is missed, reverted, or does not stop the run."""
    lane = make_repo(tmp_path)

    def writes_into_lane(_ctx: Ctx, _base: str, _number: int) -> None:
        (lane / "foreign.txt").write_text("not mine\n", encoding="utf-8")

    fake = FakeRunner([writes_into_lane])
    with pytest.raises(stage2_attempts.AttemptStop, match="foreign.txt"):
        run_lifecycle(lane, fake, ("a", "b"))
    assert len(fake.calls) == 1, "the run stops instead of taking the next route"
    assert (lane / "foreign.txt").read_text(encoding="utf-8") == "not mine\n"
    invocation = the_invocation(lane).name
    assert not ref_exists(lane, stage2_attempts.saved_ref(CHANGE, lane, invocation, 1))


def test_criterion_4(tmp_path: Path) -> None:
    """Criterion 4: a worktree appears outside the attempts state directory, or is not detached."""
    lane = make_repo(tmp_path)
    baseline = git_out(lane, "rev-parse", "HEAD")
    seen: list[Path] = []

    def observe(ctx: Ctx, base: str, _number: int) -> None:
        seen.append(Path(ctx.root))
        assert git_out(Path(ctx.root), "rev-parse", "HEAD") == base

    fake = FakeRunner([observe])
    run_lifecycle(lane, fake, ("a",), baseline=baseline)
    worktree = seen[0]
    expected_parent = (
        stage2_attempts.attempts_root() / stage2_attempts.repository_id(lane) / stage2_attempts.lane_digest(lane)
    )
    assert worktree.parent.parent == expected_parent
    assert worktree.name == "wt-1"
    assert stage2_attempts.is_attempt_path(worktree)


def test_criterion_5(tmp_path: Path) -> None:
    """Criterion 5: an attempt appears as a lane or contributes a loop-record key."""
    lane = make_repo(tmp_path)
    head = git_out(lane, "rev-parse", "HEAD")
    attempt_tree = stage2_attempts.attempts_root() / "some-repo" / stage2_attempts.lane_digest(lane) / "inv-x" / "wt-1"
    stage2_attempts.create_worktree(lane, attempt_tree, head)
    # a plain lane worktree is discovered; the attempt worktree is not
    sibling = tmp_path / "lane-two"
    stage2_attempts.create_worktree(lane, sibling, head)
    digests = stage2.worktree_digests(lane)
    sibling_digest = stage2.record_key("", sibling).rsplit("@", 1)[1]
    attempt_digest = stage2.record_key("", attempt_tree).rsplit("@", 1)[1]
    assert sibling_digest in digests
    assert attempt_digest not in digests
    keys = stage2.record_keys_of_worktrees(CHANGE, lane)
    assert f"{CHANGE}@{sibling_digest}" in keys
    assert all(not key.endswith(f"@{attempt_digest}") for key in keys)
    assert stage2_attempts.is_attempt_path(attempt_tree)


def test_criterion_6(tmp_path: Path) -> None:
    """Criterion 6: a lock lacks the process identity, or the invocation record is missing."""
    lane = make_repo(tmp_path)
    captured: dict = {}

    def observe(_ctx: Ctx, _base: str, _number: int) -> None:
        directory = the_invocation(lane)
        captured["record"] = stage2_attempts.read_record(directory)
        captured["lock"] = stage2_attempts.read_lock(directory)
        captured["index"] = stage2_attempts.read_index(directory)

    fake = FakeRunner([observe])
    run_lifecycle(lane, fake, ("a",))
    record, lock, index = captured["record"], captured["lock"], captured["index"]
    assert record is not None and lock is not None and index is not None
    assert sorted(record) == RECORD_KEYS
    assert record["state"] == "protected"
    assert record["attempt"] == 1
    assert record["change"] == CHANGE
    assert lock["pid"] == os.getpid()
    assert lock["pgid"] == os.getpgid(0)
    assert isinstance(lock["start"], str) and lock["start"]
    assert index["change"] == CHANGE


def test_criterion_7(tmp_path: Path) -> None:
    """Criterion 7: a dead tree is lost, a reused pid counts as the owner, or an unlocked tree is removed."""
    lane = make_repo(tmp_path)
    head = git_out(lane, "rev-parse", "HEAD")
    # a dead isolated attempt: its tree is saved under its own invocation refs, then pruned
    proc = subprocess.Popen(["sleep", "30"])
    start = real_start(proc.pid)
    proc.kill()
    proc.wait()
    dead_dir = put_attempt(lane, attempt=1, pid=proc.pid, start=start, pgid=proc.pid)
    dead_wt = dead_dir / "wt-1"
    stage2_attempts.create_worktree(lane, dead_wt, head)
    stage2_attempts.write_record(dead_dir, {**(stage2_attempts.read_record(dead_dir) or {}), "worktree": str(dead_wt)})
    (dead_wt / "stray.txt").write_text("left behind\n", encoding="utf-8")
    # a reused pid: the start time no longer matches, so the owner counts as dead
    reused_dir = put_attempt(lane, attempt=2, pid=os.getpid(), start="the original start time", pgid=os.getpid())
    reused_wt = reused_dir / "wt-2"
    stage2_attempts.create_worktree(lane, reused_wt, head)
    stage2_attempts.write_record(
        reused_dir, {**(stage2_attempts.read_record(reused_dir) or {}), "worktree": str(reused_wt)}
    )
    # an unlocked attempt is reported, never removed
    unlocked_dir = put_attempt(lane, attempt=3)
    unlocked_wt = unlocked_dir / "wt-3"
    stage2_attempts.create_worktree(lane, unlocked_wt, head)
    stage2_attempts.write_record(
        unlocked_dir, {**(stage2_attempts.read_record(unlocked_dir) or {}), "worktree": str(unlocked_wt)}
    )
    # a live attempt - this process - is left alone
    live_dir = put_attempt(lane, attempt=4, pid=os.getpid(), start=real_start(os.getpid()), pgid=os.getpgid(0))
    live_wt = live_dir / "wt-4"
    stage2_attempts.create_worktree(lane, live_wt, head)
    stage2_attempts.write_record(live_dir, {**(stage2_attempts.read_record(live_dir) or {}), "worktree": str(live_wt)})
    # a quarantined attempt is reported, never removed
    quarantine_dir = put_attempt(lane, attempt=5)
    quarantine_wt = quarantine_dir / "wt-5"
    stage2_attempts.create_worktree(lane, quarantine_wt, head)
    record = {**(stage2_attempts.read_record(quarantine_dir) or {}), "worktree": str(quarantine_wt)}
    stage2_attempts.write_record(quarantine_dir, record)
    stage2_attempts.quarantine(quarantine_dir, record, "tampered hook")

    reports = stage2_attempts.prune(lane, lane, CHANGE, RECORDS)
    joined = "\n".join(reports)
    assert not dead_wt.exists()
    assert not reused_wt.exists()
    saved = stage2_attempts.saved_ref(CHANGE, lane, dead_dir.name, 1)
    assert ref_exists(lane, saved)
    assert "stray.txt" in ref_tree(lane, saved)
    assert "was saved" in joined
    assert "no readable lock" in joined
    assert unlocked_wt.exists()
    assert live_wt.exists()
    assert str(live_dir) not in joined
    assert "quarantined" in joined
    assert quarantine_wt.exists()


def test_criterion_8(tmp_path: Path) -> None:
    """Criterion 8: an environment is not linked or protected, or changed versions are missed."""
    lane = make_repo(tmp_path)
    outside = tmp_path / "outside.txt"
    outside.write_text("outside\n", encoding="utf-8")
    (lane / ".venv" / "to-outside").symlink_to(outside)
    metadata = lane / ".venv" / "pkg-1.0.dist-info" / "METADATA"
    manifest = lane / "tools" / "pi" / "node_modules" / "@earendil-works" / "pi-coding-agent" / "package.json"
    observed: dict = {}

    def observe(ctx: Ctx, _base: str, _number: int) -> None:
        worktree = Path(ctx.root)
        assert (worktree / ".venv").is_symlink()
        assert (worktree / "tools" / "pi" / "node_modules").is_symlink()
        with pytest.raises(PermissionError):
            metadata.write_text("tampered\n", encoding="utf-8")
        with pytest.raises(PermissionError):
            manifest.write_text("tampered\n", encoding="utf-8")
        outside.write_text("still writable\n", encoding="utf-8")
        records_root = stage2_attempts.attempts_root() / stage2_attempts.repository_id(lane)
        observed["foreign"] = stage2_attempts.hold_refusal(lane, records_root, os.getpid() + 1000)
        observed["self"] = stage2_attempts.hold_refusal(lane, records_root, os.getpid())

    fake = FakeRunner([observe])
    run_lifecycle(lane, fake, ("a",))
    assert observed["foreign"] is not None and "read-only" in observed["foreign"]
    assert observed["self"] is None
    metadata.write_text("writable again\n", encoding="utf-8")
    manifest.write_text(json.dumps({"name": "@earendil-works/pi-coding-agent", "version": "9.9.9"}), encoding="utf-8")


def test_criterion_9(tmp_path: Path) -> None:
    """Criterion 9: a rebuild is omitted or compared against a new baseline instead of the pre-attempt one."""
    lane = make_repo(tmp_path / "recovers")
    pin = plant_recovery(lane)
    checksum = stage2_attempts.environment_checksum(lane / ".venv", lane / "tools" / "pi")

    def mutate(_ctx: Ctx, _base: str, _number: int) -> None:
        venv = lane / ".venv"
        stage2_attempts.grant_owner_write(venv)
        extra = venv / "pkg-2.0.dist-info"
        extra.mkdir()
        (extra / "METADATA").write_text("Name: pkg\nVersion: 2.0\n", encoding="utf-8")
        raise Boom("the environment was broken")

    def restored(_ctx: Ctx, _base: str, _number: int) -> None:
        assert stage2_attempts.environment_checksum(lane / ".venv", lane / "tools" / "pi") == checksum
        assert not (lane / ".venv" / "pkg-2.0.dist-info").exists()

    fake = FakeRunner([mutate, restored])
    run_lifecycle(lane, fake, ("a", "b"), pinned_pi=pin)
    assert "done.txt" in ref_tree(lane, "HEAD"), "the run continued and landed after the recovery"
    findings = (lane / "findings.md").read_text(encoding="utf-8")
    assert "environment checksum rejection" in findings
    # a restoration that still differs stops the run
    lane_bad = make_repo(tmp_path / "stuck")
    plant_recovery(lane_bad, broken=True)

    def break_env(_ctx: Ctx, _base: str, _number: int) -> None:
        stage2_attempts.grant_owner_write(lane_bad / ".venv")
        extra = lane_bad / ".venv" / "pkg-2.0.dist-info"
        extra.mkdir()
        (extra / "METADATA").write_text("Name: pkg\nVersion: 2.0\n", encoding="utf-8")
        raise Boom("the environment was broken")

    fake_bad = FakeRunner([break_env])
    with pytest.raises(stage2_attempts.AttemptStop, match="ineffective"):
        run_lifecycle(lane_bad, fake_bad, ("a",), pinned_pi="9.9.9")
    assert len(fake_bad.calls) == 1


def test_criterion_10(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Criterion 10: recovery follows an attempt environment link into the shared environment."""
    lane = make_repo(tmp_path)
    venv, pi = stage2_attempts.resolve_environments(lane)
    assert venv is not None and pi is not None
    worktree = tmp_path / "worktree"
    stage2_attempts.create_worktree(lane, worktree, git_out(lane, "rev-parse", "HEAD"))
    stage2_attempts.link_environments(worktree, lane, venv, pi)
    expected = stage2_attempts.environment_checksum(venv, pi)
    real_run = subprocess.run
    commands: list[tuple[list[str], str | None]] = []

    def spy(command, **kwargs):
        commands.append((list(command), kwargs.get("cwd")))
        return real_run(command, **kwargs)

    monkeypatch.setattr(stage2_attempts.subprocess, "run", spy)
    stage2_attempts.recover_environment(lane, venv, pi, expected)
    assert [command for command, _cwd in commands] == [["make", "venv"], ["bash", "tools/pi/install.sh"]]
    assert all(cwd == str(lane) for _command, cwd in commands)
    assert not any(str(worktree) in str(cwd) for _command, cwd in commands)
    assert (worktree / ".venv").is_symlink()
    assert (lane / ".venv").is_dir() and not (lane / ".venv").is_symlink()
    assert stage2_attempts.environment_checksum(venv, pi) == expected


def test_criterion_11(tmp_path: Path) -> None:
    """Criterion 11: an eligible fallback loses its saved state, or the switch reason goes unrecorded."""
    lane = make_repo(tmp_path)
    seen: list[str] = []

    def first(ctx: Ctx, _base: str, _number: int) -> None:
        (Path(ctx.root) / "m1.txt").write_text("first\n", encoding="utf-8")
        raise Boom("boom one")

    def second(ctx: Ctx, _base: str, _number: int) -> None:
        seen.append(git_out(Path(ctx.root), "status", "--porcelain"))
        raise Boom("boom two")

    fake = FakeRunner([first, second])
    with pytest.raises(fake.CallFailed, match="every declared route failed"):
        run_lifecycle(lane, fake, ("a", "b"))
    assert "m1.txt" in seen[0], "the second route started from the saved state"
    invocation = the_invocation(lane).name
    ref_one = stage2_attempts.saved_ref(CHANGE, lane, invocation, 1)
    ref_two = stage2_attempts.saved_ref(CHANGE, lane, invocation, 2)
    assert ref_exists(lane, ref_one) and ref_exists(lane, ref_two)
    assert "m1.txt" in ref_tree(lane, ref_two)
    findings = (lane / "findings.md").read_text(encoding="utf-8")
    assert "### implement attempt 1 (a) — failed" in findings
    assert "- reason: boom one" in findings
    assert f"- the next route starts from the saved state {ref_one}" in findings
    assert "### implement attempt 2 (b) — failed" in findings


def test_criterion_12(tmp_path: Path) -> None:
    """Criterion 12: a model starts after a leak refusal."""
    lane = make_repo(tmp_path)
    fake = FakeRunner([FakeRunner.Refused("the leak check refused the call")])
    with pytest.raises(fake.Refused):
        run_lifecycle(lane, fake, ("a", "b"))
    assert len(fake.calls) == 1, "no second route starts after a leak refusal"
    invocation = the_invocation(lane)
    assert not ref_exists(lane, stage2_attempts.saved_ref(CHANGE, lane, invocation.name, 1))
    assert not (invocation / "wt-1").exists()
    findings = (lane / "findings.md").read_text(encoding="utf-8")
    assert "the leak check refused the call" in findings


def test_criterion_13(tmp_path: Path) -> None:
    """Criterion 13: a saved-state merge conflict, a moved lane or a model commit falls through."""
    # a saved state that does not merge onto the current lane stops the run
    lane = make_repo(tmp_path / "conflict")
    base = git_out(lane, "rev-parse", "HEAD")
    ref = stage2_attempts.saved_ref(CHANGE, lane, "inv-conflict", 1)
    (lane / "src.txt").write_text("saved side\n", encoding="utf-8")
    stage2_attempts.save_state(lane, base, ref, RECORDS)
    commit_file(lane, "src.txt", "lane side\n", "lane moved on")
    with pytest.raises(stage2_attempts.AttemptStop, match="does not merge"):
        stage2_attempts.apply_saved_state(lane, base, ref, RECORDS)
    assert ref_exists(lane, ref), "the saved state stays under the attempt refs"
    # a moved lane refuses to land
    lane_moved = make_repo(tmp_path / "moved")
    pinned = git_out(lane_moved, "rev-parse", "HEAD")
    worktree = tmp_path / "moved" / "attempt" / "wt"
    stage2_attempts.create_worktree(lane_moved, worktree, pinned)
    (worktree / "done.txt").write_text("done\n", encoding="utf-8")
    git_out(worktree, "add", "-A")
    git_out(worktree, "commit", "--quiet", "-m", f"feat({CHANGE}): checkpoint")
    commit_file(lane_moved, "other.txt", "moved\n", "lane moved")
    with pytest.raises(stage2_attempts.AttemptStop, match="moved during the attempt"):
        stage2_attempts.land(lane_moved, pinned, worktree, RECORDS, message=f"feat({CHANGE}): checkpoint")
    # a model commit beside the checkpoint refuses to land
    lane_two = make_repo(tmp_path / "twocommits")
    pinned_two = git_out(lane_two, "rev-parse", "HEAD")
    worktree_two = tmp_path / "twocommits" / "attempt" / "wt"
    stage2_attempts.create_worktree(lane_two, worktree_two, pinned_two)
    (worktree_two / "done.txt").write_text("done\n", encoding="utf-8")
    git_out(worktree_two, "add", "-A")
    git_out(worktree_two, "commit", "--quiet", "-m", f"feat({CHANGE}): checkpoint")
    (worktree_two / "extra.txt").write_text("model work\n", encoding="utf-8")
    git_out(worktree_two, "add", "-A")
    git_out(worktree_two, "commit", "--quiet", "-m", "feat: a model commit")
    with pytest.raises(stage2_attempts.AttemptStop, match="more than the runner's checkpoint"):
        stage2_attempts.land(lane_two, pinned_two, worktree_two, RECORDS, message=f"feat({CHANGE}): checkpoint")


def test_criterion_14(tmp_path: Path) -> None:
    """Criterion 14: saved state loses a change, a mode or a symlink, or includes an environment link."""
    lane = make_repo(tmp_path)
    base = git_out(lane, "rev-parse", "HEAD")
    base_findings = (lane / "findings.md").read_bytes()
    src = lane / "src.txt"
    src.write_text("two\n", encoding="utf-8")
    src.chmod(0o755)
    (lane / "new.txt").write_text("untracked\n", encoding="utf-8")
    (lane / "link-to-src").symlink_to("src.txt")
    append_line(lane / "findings.md", "- attempt record\n")
    (lane / "envdir").mkdir()
    (lane / "envdir" / "x.txt").write_text("kept out\n", encoding="utf-8")
    ref = stage2_attempts.saved_ref(CHANGE, lane, "inv-save", 1)
    stage2_attempts.save_state(lane, base, ref, RECORDS, ["envdir"])
    assert "src.txt" in ref_tree(lane, ref)
    assert "new.txt" in ref_tree(lane, ref)
    assert "link-to-src" in ref_tree(lane, ref)
    assert "envdir/x.txt" not in ref_tree(lane, ref)
    assert git_out(lane, "ls-tree", ref, "--", "src.txt").split()[0] == "100755"
    assert git_out(lane, "ls-tree", ref, "--", "link-to-src").split()[0] == "120000"
    assert git_bytes(lane, "cat-file", "-p", f"{ref}:findings.md") == base_findings
    restored = tmp_path / "restored"
    stage2_attempts.create_worktree(lane, restored, base)
    stage2_attempts.apply_saved_state(restored, base, ref, RECORDS)
    assert (restored / "src.txt").read_text(encoding="utf-8") == "two\n"
    assert os.access(restored / "src.txt", os.X_OK)
    assert (restored / "new.txt").read_text(encoding="utf-8") == "untracked\n"
    assert (restored / "link-to-src").is_symlink()
    assert (restored / "findings.md").read_bytes() == base_findings
    assert not (restored / "envdir" / "x.txt").exists()


def test_criterion_15(tmp_path: Path) -> None:
    """Criterion 15: landing creates several commits, overwrites a moved lane, or accepts a model commit."""
    lane = make_repo(tmp_path)
    baseline = git_out(lane, "rev-parse", "HEAD")
    fake = FakeRunner()
    run_lifecycle(lane, fake, ("a",), baseline=baseline)
    assert git_out(lane, "rev-list", "--count", f"{baseline}..HEAD") == "1"
    assert git_out(lane, "rev-parse", "HEAD~1") == baseline
    assert "done.txt" in ref_tree(lane, "HEAD")
    assert git_out(lane, "status", "--porcelain") == ""
    lane_two = make_repo(tmp_path / "two")
    pinned = git_out(lane_two, "rev-parse", "HEAD")
    worktree = tmp_path / "two" / "attempt" / "wt"
    stage2_attempts.create_worktree(lane_two, worktree, pinned)
    (worktree / "done.txt").write_text("done\n", encoding="utf-8")
    git_out(worktree, "add", "-A")
    git_out(worktree, "commit", "--quiet", "-m", f"feat({CHANGE}): checkpoint")
    (worktree / "more.txt").write_text("one too many\n", encoding="utf-8")
    git_out(worktree, "add", "-A")
    git_out(worktree, "commit", "--quiet", "-m", "feat: a second commit")
    with pytest.raises(stage2_attempts.AttemptStop, match="more than the runner's checkpoint"):
        stage2_attempts.land(lane_two, pinned, worktree, RECORDS, message=f"feat({CHANGE}): checkpoint")


def test_criterion_16(tmp_path: Path) -> None:
    """Criterion 16: verification uses the lane, or a failed attempt's block is missing or mistimed."""
    lane = make_repo(tmp_path)
    roots: list[Path] = []

    def failing(ctx: Ctx, _base: str, _number: int) -> None:
        roots.append(Path(ctx.root))
        raise Boom("first route failed")

    def second(ctx: Ctx, _base: str, _number: int) -> None:
        roots.append(Path(ctx.root))
        findings = (lane / "findings.md").read_text(encoding="utf-8")
        assert "### implement attempt 1 (a) — failed" in findings

    fake = FakeRunner([failing, second])
    run_lifecycle(lane, fake, ("a", "b"))
    assert len(roots) == 2
    assert roots[0] != roots[1]
    for root in roots:
        assert stage2_attempts.is_attempt_path(root)
    assert [call["route"] for call in fake.calls] == ["a", "b"]
    assert [call["routes"] for call in fake.calls] == [["a"], ["b"]]


def test_criterion_17(tmp_path: Path) -> None:
    """Criterion 17: an attempt starts with a non-record porcelain change."""
    lane = make_repo(tmp_path)
    append_line(lane / "findings.md", "- pending record\n")

    def observe(_ctx: Ctx, _base: str, _number: int) -> None:
        assert git_out(lane, "status", "--porcelain") == ""

    fake = FakeRunner([observe])
    run_lifecycle(lane, fake, ("a",))
    assert len(fake.calls) == 1
    (lane / "stray.txt").write_text("stray\n", encoding="utf-8")
    with pytest.raises(stage2_attempts.AttemptStop, match="stray.txt"):
        stage2_attempts.refuse_dirty_lane(lane, RECORDS)
    dirty = make_repo(tmp_path / "dirty")
    (dirty / "stray.txt").write_text("stray\n", encoding="utf-8")
    refused = FakeRunner()
    with pytest.raises(stage2_attempts.AttemptStop, match="stray.txt"):
        run_lifecycle(dirty, refused, ("a",))
    assert refused.calls == []


def test_criterion_18(tmp_path: Path) -> None:
    """Criterion 18: pending runner records are absent from the next pinned base."""
    lane = make_repo(tmp_path)
    append_line(lane / "findings.md", "- pending record\n")
    bases: list[str] = []

    def observe(_ctx: Ctx, base: str, _number: int) -> None:
        bases.append(base)
        assert git_out(lane, "status", "--porcelain") == ""
        assert "- pending record" in git_bytes(lane, "show", f"{base}:findings.md").decode("utf-8")

    fake = FakeRunner([observe])
    run_lifecycle(lane, fake, ("a",))
    assert len(bases) == 1
    hooks_lane = make_repo(tmp_path / "hooks")
    invocation = "inv-hooks"
    base_dir = (
        stage2_attempts.attempts_root()
        / stage2_attempts.repository_id(hooks_lane)
        / stage2_attempts.lane_digest(hooks_lane)
        / invocation
    )
    base_dir.mkdir(parents=True)
    hooks = stage2_attempts.AttemptHooks(hooks_lane, CHANGE, RECORDS, invocation, base_dir)
    before = git_out(hooks_lane, "rev-parse", "HEAD")
    append_line(hooks_lane / "findings.md", "- a record\n")
    (hooks_lane / "src.txt").write_text("failed work\n", encoding="utf-8")
    (hooks_lane / "extra.txt").write_text("new\n", encoding="utf-8")
    after = hooks.after_failure(1, "a")
    assert after != before
    assert git_out(hooks_lane, "status", "--porcelain") == ""
    assert ref_exists(hooks_lane, stage2_attempts.saved_ref(CHANGE, hooks_lane, invocation, 1))
    hooks.before_retry(2)
    assert (hooks_lane / "src.txt").read_text(encoding="utf-8") == "failed work\n"
    assert (hooks_lane / "extra.txt").exists()


def test_criterion_19(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Criterion 19: a verb bypasses the lifecycle, or non-isolated mode keeps isolation-only checks."""
    lane = make_repo(tmp_path)
    protect_calls: list[Path] = []
    compare_calls: list = []

    def no_protect(path: Path) -> int:
        protect_calls.append(path)
        return 0

    def no_compare(_before: tuple, _target: Path, _records: list[Path]) -> list[str]:
        compare_calls.append(_before)
        return []

    monkeypatch.setattr(stage2_attempts, "make_read_only", no_protect)
    monkeypatch.setattr(stage2_attempts, "lane_changed_paths", no_compare)

    def failing(ctx: Ctx, _base: str, _number: int) -> None:
        (Path(ctx.root) / "src.txt").write_text("two\n", encoding="utf-8")
        (Path(ctx.root) / "new.txt").write_text("untracked\n", encoding="utf-8")
        ignored = Path(ctx.root) / "ign"
        ignored.mkdir(exist_ok=True)
        (ignored / "x.txt").write_text("ignored\n", encoding="utf-8")
        # the runner owns findings.md; its pending line drives the records commit
        append_line(Path(ctx.root) / "findings.md", "- implement record\n")
        raise Boom("failed in the lane")

    def resuming(ctx: Ctx, _base: str, _number: int) -> None:
        assert (Path(ctx.root) / "src.txt").read_text(encoding="utf-8") == "two\n"
        assert (Path(ctx.root) / "new.txt").exists()
        assert (Path(ctx.root) / "ign" / "x.txt").exists()

    fake = FakeRunner([failing, resuming])
    run_lifecycle(lane, fake, ("a", "b"), isolate=False, fallthrough=True)
    invocation = the_invocation(lane).name
    assert ref_exists(lane, stage2_attempts.saved_ref(CHANGE, lane, invocation, 1))
    assert fake.calls[1]["baseline"] != fake.calls[0]["baseline"], "the records commit moved the pinned base"
    assert protect_calls == [], "read-only protection is isolation-only"
    assert compare_calls == [], "the post-attempt lane comparison is isolation-only"
    assert git_out(lane, "status", "--porcelain") == ""
    assert (lane / "ign" / "x.txt").exists()
    assert (lane / "src.txt").read_text(encoding="utf-8") == "two\n"


def test_criterion_21(tmp_path: Path) -> None:
    """Criterion 21: malformed or incomplete JSON state is accepted, or state lands in a worktree."""
    lane = make_repo(tmp_path)
    state_dir = stage2_attempts.attempts_root() / "state-check"
    state_dir.mkdir(parents=True)
    record = {
        "invocation": "inv-json",
        "change": CHANGE,
        "verb": "implement",
        "route": "a",
        "attempt": 1,
        "pinned": "a" * 40,
        "worktree": str(state_dir),
        "repository_root": str(lane),
        "lane": str(lane),
        "venv": "",
        "pi": "",
        "runner_pgid": 1,
        "runner_start": "gone",
        "model_pgid": 1,
        "model_start": "gone",
        "checksum": "",
        "isolate": True,
        "state": "prepared",
    }
    stage2_attempts.write_record(state_dir, record)
    assert stage2_attempts.read_record(state_dir) == record
    (state_dir / "record.json").write_text("{not json", encoding="utf-8")
    assert stage2_attempts.read_record(state_dir) is None
    (state_dir / "record.json").write_text('{"invocation": "x"}', encoding="utf-8")
    assert stage2_attempts.read_record(state_dir) is None
    with pytest.raises(stage2_attempts.AttemptStop):
        stage2_attempts.write_record(state_dir, {"invocation": "x"})
    assert stage2_attempts.validate_state([], stage2_attempts.LOCK_SCHEMA) is False
    assert stage2_attempts.validate_state({"pid": 1, "start": "s"}, stage2_attempts.LOCK_SCHEMA) is False
    assert stage2_attempts.validate_state({"pid": "1", "start": "s", "pgid": 1}, stage2_attempts.LOCK_SCHEMA) is False
    assert stage2_attempts.validate_state({"pid": 1, "start": "s", "pgid": 2}, stage2_attempts.LOCK_SCHEMA) is True
    stage2_attempts.write_index(state_dir, {"change": CHANGE, "attempts": {}})
    assert (state_dir / "index.json").exists()
    assert stage2_attempts.read_index(state_dir) == {"change": CHANGE, "attempts": {}}


def test_criterion_23(tmp_path: Path) -> None:
    """Criterion 23: an isolated model starts without both tools, or the refusal omits the remedy."""
    with pytest.raises(stage2_attempts.AttemptStop, match="make venv.*tools/pi/install.sh"):
        stage2_attempts.require_environment(None, None, None)
    bare = make_repo(tmp_path / "bare", with_env=False)
    venv, pi = stage2_attempts.resolve_environments(bare)
    assert venv is None and pi is None
    refused = FakeRunner()
    with pytest.raises(stage2_attempts.AttemptStop, match="make venv"):
        run_lifecycle(bare, refused, ("a",))
    assert refused.calls == []
    partial = make_repo(tmp_path / "partial", with_env=False)
    (partial / ".venv" / "pkg-1.0.dist-info").mkdir(parents=True)
    (partial / ".venv" / "pkg-1.0.dist-info" / "METADATA").write_text("Name: pkg\nVersion: 1.0\n", encoding="utf-8")
    with pytest.raises(stage2_attempts.AttemptStop, match="tools/pi/install.sh") as only_pi:
        stage2_attempts.require_environment(partial / ".venv", partial / "tools" / "pi", None)
    assert "make venv" not in str(only_pi.value)
    wrong = make_repo(tmp_path / "wrong", with_env=False)
    (wrong / ".venv" / "pkg-1.0.dist-info").mkdir(parents=True)
    (wrong / ".venv" / "pkg-1.0.dist-info" / "METADATA").write_text("Name: pkg\nVersion: 1.0\n", encoding="utf-8")
    manifest = wrong / "tools" / "pi" / "node_modules" / "@earendil-works" / "pi-coding-agent"
    manifest.mkdir(parents=True)
    (manifest / "package.json").write_text(
        json.dumps({"name": "@earendil-works/pi-coding-agent", "version": "1.0.0"}), encoding="utf-8"
    )
    with pytest.raises(stage2_attempts.AttemptStop, match="pinned"):
        stage2_attempts.require_environment(wrong / ".venv", wrong / "tools" / "pi", "9.9.9")
    good = make_repo(tmp_path / "good")
    stage2_attempts.require_environment(good / ".venv", good / "tools" / "pi", "9.9.9")


def test_criterion_24(tmp_path: Path) -> None:
    """Criterion 24: a limit retries the same endpoint, a route is skipped, or a signature misfires."""
    lane = make_repo(tmp_path)
    (lane / "model-endpoints.yaml").write_text(
        "endpunkte:\n"
        "  - name: endpoint-a\n"
        "    limit_signatures:\n"
        "      - exit: 28\n"
        '        message: "usage limit"\n'
        '      - message: "quota exceeded"\n'
        "  - name: endpoint-b\n",
        encoding="utf-8",
    )
    git_out(lane, "add", "-A", "--", "model-endpoints.yaml")
    git_out(lane, "commit", "--quiet", "-m", "endpoint declarations")
    assert stage2_attempts.is_usage_limit(lane, "endpoint-a", 28, "usage limit reached")
    assert not stage2_attempts.is_usage_limit(lane, "endpoint-a", 28, "something else")
    assert not stage2_attempts.is_usage_limit(lane, "endpoint-a", 1, "usage limit reached")
    assert stage2_attempts.is_usage_limit(lane, "endpoint-a", None, "the quota exceeded quietly")
    assert not stage2_attempts.is_usage_limit(lane, "endpoint-b", 28, "usage limit")
    assert not stage2_attempts.is_usage_limit(lane, "endpoint-z", 28, "usage limit")
    three = routes("a", "a", "b")
    assert stage2_attempts.next_route(three, 0, limit=True) == three[2]
    assert stage2_attempts.next_route(three, 0, limit=False) == three[1]
    assert stage2_attempts.next_route(three, 1, limit=True) == three[2]
    assert stage2_attempts.next_route(routes("a"), 0, limit=False) is None
    limited = FakeRunner([Boom("usage limit reached", returncode=28)])
    run_lifecycle(lane, limited, ("a", "a", "b"))
    assert [call["route"] for call in limited.calls] == ["a", "b"], "the same endpoint is never retried after a limit"
    ordinary = FakeRunner([Boom("ordinary trouble", returncode=1)])
    run_lifecycle(lane, ordinary, ("a", "a", "b"))
    assert [call["route"] for call in ordinary.calls] == ["a", "a"]


def test_criterion_25(tmp_path: Path) -> None:
    """Criterion 25: either environment remains read-only after an attempt."""
    lane = make_repo(tmp_path)
    metadata = lane / ".venv" / "pkg-1.0.dist-info" / "METADATA"
    manifest = lane / "tools" / "pi" / "node_modules" / "@earendil-works" / "pi-coding-agent" / "package.json"
    observed: list[bool] = []

    def observe(_ctx: Ctx, _base: str, _number: int) -> None:
        observed.append((metadata.stat().st_mode & stat.S_IWUSR) == 0)
        observed.append((manifest.stat().st_mode & stat.S_IWUSR) == 0)

    fake = FakeRunner([observe])
    run_lifecycle(lane, fake, ("a",))
    assert observed == [True, True]
    metadata.write_text("writable again\n", encoding="utf-8")
    manifest.write_text(json.dumps({"name": "@earendil-works/pi-coding-agent", "version": "9.9.9"}), encoding="utf-8")
    lane_two = make_repo(tmp_path / "failed")
    metadata_two = lane_two / ".venv" / "pkg-1.0.dist-info" / "METADATA"
    manifest_two = lane_two / "tools" / "pi" / "node_modules" / "@earendil-works" / "pi-coding-agent" / "package.json"

    def observe_two(_ctx: Ctx, _base: str, _number: int) -> None:
        observed.append((metadata_two.stat().st_mode & stat.S_IWUSR) == 0)
        raise Boom("failed")

    fake_two = FakeRunner([observe_two])
    with pytest.raises(fake_two.CallFailed):
        run_lifecycle(lane_two, fake_two, ("a",))
    assert observed == [True, True, True]
    metadata_two.write_text("writable\n", encoding="utf-8")
    manifest_two.write_text(
        json.dumps({"name": "@earendil-works/pi-coding-agent", "version": "9.9.9"}), encoding="utf-8"
    )


def test_criterion_26(tmp_path: Path) -> None:
    """Criterion 26: answer or diagnostics disappear with the attempt worktree."""
    lane = make_repo(tmp_path)
    lane_git = lane / ".git"
    destination = stage2_attempts.store_answer(lane_git, CHANGE, "inv-answer", 1, "the answer body\n")
    assert destination.exists()
    assert destination.read_text(encoding="utf-8") == "the answer body\n"
    with pytest.raises(FileExistsError):
        stage2_attempts.store_answer(lane_git, CHANGE, "inv-answer", 1, "again\n")
    empty = stage2_attempts.store_answer(lane_git, CHANGE, "inv-answer", 2, "   ")
    assert empty.read_text(encoding="utf-8") == "(no answer was returned)\n"
    fake = FakeRunner()
    run_lifecycle(lane, fake, ("a",))
    assert len(fake.calls) == 1
    assert Path(fake.calls[0]["kwargs"]["evidence_git_dir"]).resolve() == lane_git.resolve()
    invocation = the_invocation(lane)
    assert not (invocation / "wt-1").exists(), "the worktree is removed after the run"
    evidence = stage2_attempts.store_answer(lane_git, CHANGE, invocation.name, 9, "kept\n")
    assert evidence.exists() and evidence.read_text(encoding="utf-8") == "kept\n"
    scratch = tmp_path / "scratch"
    scratch.mkdir()
    custom = tmp_path / "custom-git"
    custom.mkdir()
    stage2.save_answer_evidence(scratch, CHANGE, "tok", 1, "", None, git_dir=custom)
    assert (custom / "stage2" / "attempts" / CHANGE / "attempt-1-tok.md").exists()
    assert not (scratch / ".git").exists()


def test_criterion_27(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 27: the last output line fails to name an uncommitted record."""
    lane = make_repo(tmp_path)
    monkeypatch.setattr(stage2_attempts, "commit_records", lambda _target, _records, **_kwargs: None)
    append_line(lane / "findings.md", "- unwritten record\n")
    append_line(lane / "plan.md", "2026-12-02 10:00-10:05, 5 s — implement · measured by the runner\n")
    fake = FakeRunner([Boom("failed")])
    with pytest.raises(Boom) as raised:
        run_lifecycle(lane, fake, ("a",), isolate=False, fallthrough=True)
    assert "uncommitted runner records remain" in str(raised.value)
    lines = capsys.readouterr().out.strip().splitlines()
    assert lines, "the run prints the naming line"
    final = lines[-1]
    assert "uncommitted runner records remain" in final
    assert "findings.md" in final
    assert "plan.md" in final


def test_criterion_28(tmp_path: Path) -> None:
    """Criterion 28: a changed shared Git hook, config or attempt ref is missed, or landing proceeds."""
    lane = make_repo(tmp_path / "hook")
    (lane / ".git" / "hooks" / "pre-commit").write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")

    def mutate_hook(_ctx: Ctx, _base: str, _number: int) -> None:
        (lane / ".git" / "hooks" / "pre-commit").write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        raise Boom("hook changed")

    fake = FakeRunner([mutate_hook])
    with pytest.raises(stage2_attempts.AttemptStop, match="hook"):
        run_lifecycle(lane, fake, ("a",))
    invocation = the_invocation(lane).name
    assert not ref_exists(lane, stage2_attempts.saved_ref(CHANGE, lane, invocation, 1))
    lane_refs = make_repo(tmp_path / "refs")
    foreign = stage2_attempts.saved_ref(CHANGE, lane_refs, "other-invocation", 1)
    git_out(lane_refs, "update-ref", foreign, git_out(lane_refs, "rev-parse", "HEAD"))

    def drop_foreign(_ctx: Ctx, _base: str, _number: int) -> None:
        git_out(lane_refs, "update-ref", "-d", foreign)
        raise Boom("a foreign attempt ref was dropped")

    fake_refs = FakeRunner([drop_foreign])
    with pytest.raises(stage2_attempts.AttemptStop, match="attempt ref"):
        run_lifecycle(lane_refs, fake_refs, ("a",))
    lane_own = make_repo(tmp_path / "own")

    def add_own_ref(_ctx: Ctx, _base: str, _number: int) -> None:
        directory = the_invocation(lane_own)
        own = stage2_attempts.saved_ref(CHANGE, lane_own, directory.name, 9)
        git_out(lane_own, "update-ref", own, git_out(lane_own, "rev-parse", "HEAD"))
        raise Boom("an ordinary failure")

    fake_own = FakeRunner([add_own_ref])
    with pytest.raises(fake_own.CallFailed):
        run_lifecycle(lane_own, fake_own, ("a",))
    assert ref_exists(lane_own, stage2_attempts.saved_ref(CHANGE, lane_own, the_invocation(lane_own).name, 1))


def test_criterion_29(tmp_path: Path) -> None:
    """Criterion 29: altered state records go undetected, or a changed lock is removed."""
    lane = make_repo(tmp_path)
    base_dir = put_attempt(lane, attempt=1, pid=os.getpid(), start=real_start(os.getpid()), pgid=os.getpgid(0))
    record = stage2_attempts.read_record(base_dir)
    lock = stage2_attempts.read_lock(base_dir)
    assert record is not None and lock is not None
    index = {"change": CHANGE, "attempts": {}}
    stage2_attempts.write_index(base_dir, index)
    assert stage2_attempts.state_differences(base_dir, record, lock, index) == []
    record_tampered = stage2_attempts.state_differences(base_dir, {**record, "state": "accepted"}, lock, index)
    assert "record" in " ".join(record_tampered)
    lock_tampered = stage2_attempts.state_differences(base_dir, record, {**lock, "pid": lock["pid"] + 7}, index)
    assert "lock" in " ".join(lock_tampered)
    (base_dir / "lock.json").write_text("{broken", encoding="utf-8")
    unlocked = stage2_attempts.state_differences(base_dir, record, lock, index)
    assert "unlocked" in " ".join(unlocked)
    assert (base_dir / "lock.json").exists()
    lane_two = make_repo(tmp_path / "accepted")

    def break_lock(_ctx: Ctx, _base: str, _number: int) -> None:
        (the_invocation(lane_two) / "lock.json").write_text("{broken", encoding="utf-8")

    fake_two = FakeRunner([break_lock])
    with pytest.raises(stage2_attempts.AttemptStop, match="lock"):
        run_lifecycle(lane_two, fake_two, ("a",))
    directory = the_invocation(lane_two)
    assert (directory / "lock.json").exists()
    assert (directory / "quarantine.txt").exists()
    record_two = stage2_attempts.read_record(directory)
    assert record_two is not None and record_two["state"] == "quarantined"


def test_criterion_30(tmp_path: Path) -> None:
    """Criterion 30: accepted records do not land in the checkpoint, or stay uncommitted after a green run."""
    lane = make_repo(tmp_path)
    lane_plan = (lane / "plan.md").read_text(encoding="utf-8")

    def write_records(ctx: Ctx, _base: str, _number: int) -> None:
        worktree = Path(ctx.root)
        append_line(worktree / "findings.md", "- runner audit note\n")
        append_line(
            worktree / "plan.md", "2026-12-02 10:00-10:05, 5 s — implement · route a · measured by the runner\n"
        )

    fake = FakeRunner([write_records])
    run_lifecycle(lane, fake, ("a",))
    head_findings = git_bytes(lane, "show", "HEAD:findings.md").decode("utf-8")
    assert "- runner audit note" in head_findings
    head_plan = git_bytes(lane, "show", "HEAD:plan.md").decode("utf-8")
    assert "measured by the runner" in head_plan
    assert lane_plan.strip() in head_plan
    assert git_out(lane, "status", "--porcelain") == ""


def test_criterion_32(tmp_path: Path) -> None:
    """Criterion 32: landing loses model plan edits or runner records, or replaces lane time records."""
    lane_plan = tmp_path / "lane-plan.md"
    lane_plan.write_text(f"# Plan\n\nbody\n\n## Time used\n{LANE_TIME_LINE}", encoding="utf-8")
    attempt_plan = tmp_path / "attempt-plan.md"
    attempt_plan.write_text(
        "# Plan\n\nedited by the model\n\n## Time used\n"
        "2026-12-02 10:00-10:05, 5 s — implement · measured by the runner\n",
        encoding="utf-8",
    )
    merged = stage2_attempts.plan_with_time_from(attempt_plan, lane_plan)
    assert "edited by the model" in merged
    assert "2026-11-24 17:00-17:05" in merged
    assert "2026-12-02 10:00-10:05" in merged
    assert merged.index("2026-11-24") < merged.index("2026-12-02")
    assert stage2_attempts.findings_delta(b"ab\n", b"ab\ncd\n") == b"cd\n"
    assert stage2_attempts.findings_delta(b"ab\n", b"ab\n") == b""
    assert stage2_attempts.findings_delta(b"ab\n", b"xx\nab\n") is None
    merged_findings = stage2_attempts.merge_findings(
        "| 1 | open |\nshared line\n",
        "| 1 | fixed |\nshared line\nappended line\n",
    )
    assert "| 1 | fixed |" in merged_findings
    assert "| 1 | open |" not in merged_findings
    assert "shared line" in merged_findings
    assert "appended line" in merged_findings


def test_criterion_33(tmp_path: Path) -> None:
    """Criterion 33: fall-through saves runner records, or writes them before restoration."""
    lane = make_repo(tmp_path)
    pinned_holder: list[str] = []

    def failing(ctx: Ctx, base: str, _number: int) -> None:
        worktree = Path(ctx.root)
        pinned_holder.append(base)
        append_line(worktree / "findings.md", "- attempt wrote findings\n")
        append_line(worktree / "plan.md", "2026-12-02 10:00-10:01, 1 s — implement · measured by the runner\n")
        (worktree / "marker.txt").write_text("carried\n", encoding="utf-8")
        raise Boom("first failed")

    def second(ctx: Ctx, _base: str, _number: int) -> None:
        assert "marker.txt" in git_out(Path(ctx.root), "status", "--porcelain")
        assert git_out(lane, "status", "--porcelain") == ""

    fake = FakeRunner([failing, second])
    run_lifecycle(lane, fake, ("a", "b"))
    pinned_one = pinned_holder[0]
    ref_one = stage2_attempts.saved_ref(CHANGE, lane, the_invocation(lane).name, 1)
    assert git_bytes(lane, "cat-file", "-p", f"{ref_one}:findings.md") == git_bytes(
        lane, "cat-file", "-p", f"{pinned_one}:findings.md"
    )
    assert git_bytes(lane, "cat-file", "-p", f"{ref_one}:plan.md") == git_bytes(
        lane, "cat-file", "-p", f"{pinned_one}:plan.md"
    )
    assert "marker.txt" in ref_tree(lane, ref_one)
    findings = (lane / "findings.md").read_text(encoding="utf-8")
    assert "### implement attempt 1 (a) — failed" in findings


def test_criterion_34(tmp_path: Path) -> None:
    """Criterion 34: tampering permits a Git command, a save or a removal instead of quarantine."""
    lane = make_repo(tmp_path)
    (lane / ".git" / "hooks" / "pre-commit").write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")

    def mutate(ctx: Ctx, _base: str, _number: int) -> None:
        (Path(ctx.root) / "evidence.txt").write_text("keep me\n", encoding="utf-8")
        (lane / ".git" / "hooks" / "pre-commit").write_text("#!/bin/sh\nexit 2\n", encoding="utf-8")
        raise Boom("tampered")

    fake = FakeRunner([mutate])
    with pytest.raises(stage2_attempts.AttemptStop, match="hook"):
        run_lifecycle(lane, fake, ("a",))
    invocation = the_invocation(lane)
    assert (invocation / "quarantine.txt").exists()
    assert (invocation / "wt-1" / "evidence.txt").exists()
    assert not ref_exists(lane, stage2_attempts.saved_ref(CHANGE, lane, invocation.name, 1))
    record = stage2_attempts.read_record(invocation)
    assert record is not None and record["state"] == "quarantined"
    reports = stage2_attempts.prune(lane, lane, CHANGE, RECORDS)
    assert any("quarantined" in line for line in reports)
    assert (invocation / "wt-1").exists()


def test_criterion_35(tmp_path: Path) -> None:
    """Criterion 35: prune acts on an invalid path, environment or ref key instead of quarantining it."""
    lane = make_repo(tmp_path / "paths")
    head = git_out(lane, "rev-parse", "HEAD")
    outside = tmp_path / "paths" / "elsewhere"
    stage2_attempts.create_worktree(lane, outside, head)
    dir_a = put_attempt(lane, attempt=1, worktree=outside)
    dir_b, _worktree_b = registered_attempt(lane, "env")
    record_b = stage2_attempts.read_record(dir_b)
    assert record_b is not None
    stage2_attempts.write_record(dir_b, {**record_b, "venv": str(lane / "no-such-venv")})
    dir_c, _worktree_c = registered_attempt(lane, "ref")
    foreign_ref = stage2_attempts.saved_ref(CHANGE, lane, "other-invocation", 3)
    stage2_attempts.record_index_entry(dir_c, "attempt-1", foreign_ref, head)
    reports = stage2_attempts.prune(lane, lane, CHANGE, RECORDS)
    joined = "\n".join(reports)
    for directory in (dir_a, dir_b, dir_c):
        record = stage2_attempts.read_record(directory)
        assert record is not None and record["state"] == "quarantined", directory
        assert (directory / "quarantine.txt").exists()
    assert "quarantined" in joined
    assert outside.exists()


def test_criterion_36(tmp_path: Path) -> None:
    """Criterion 36: crash recovery resets a lane, or omits its snapshot."""
    lane = make_repo(tmp_path)
    base_dir = put_attempt(lane, attempt=1, pid=12345, start="long gone", pgid=12345, isolate=False)
    (lane / "src.txt").write_text("crashed work\n", encoding="utf-8")
    (lane / "foreign.txt").write_text("untracked\n", encoding="utf-8")
    reports = stage2_attempts.prune(lane, lane, CHANGE, RECORDS)
    joined = "\n".join(reports)
    ref = stage2_attempts.saved_ref(CHANGE, lane, base_dir.name, 1)
    assert ref_exists(lane, ref)
    assert "crashed work" in git_bytes(lane, "cat-file", "-p", f"{ref}:src.txt").decode("utf-8")
    assert "foreign.txt" in ref_tree(lane, ref)
    assert (lane / "src.txt").read_text(encoding="utf-8") == "crashed work\n"
    assert (lane / "foreign.txt").exists()
    assert "snapshotted" in joined
    with pytest.raises(stage2_attempts.AttemptStop, match="foreign.txt"):
        stage2_attempts.refuse_dirty_lane(lane, RECORDS)


def test_criterion_37() -> None:
    """Criterion 37: recovery starts while the identified model process group survives."""
    proc = subprocess.Popen(["sleep", "30"], start_new_session=True)
    start = real_start(proc.pid)
    assert stage2_attempts.kill_process_group(proc.pid, "a different start") is False
    assert proc.poll() is None
    assert stage2_attempts.kill_process_group(proc.pid, start) is True
    assert proc.wait(timeout=10) is not None
    own = os.getpgid(0)
    assert stage2_attempts.kill_process_group(own, stage2_attempts.process_start_time(own) or "") is False
