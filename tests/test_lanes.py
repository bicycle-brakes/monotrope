"""Tests of the local lane driver (`scripts/lanes.py`, change advance-verb, bead coding-harness-z40g).

Every test names the spec criterion it keeps. The stand-in runner replaces the lane worktree's own
`scripts/stage2.py`: it records every invocation as one JSON line (its argv and its working
directory) in `LANES_FAKE_LOG` and takes its behavior from `LANES_FAKE_PLAN`, a mapping from the
change it was started for to that change's per-invocation steps (`wait_for`, `remove_next`,
`write_next`, `signal`, `exit`). No test starts a real runner step: admission, locks, commits and
push stay the runner's own business, untouched here (plan step 4).
"""

from __future__ import annotations

import datetime as dt
import fcntl
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import lanes  # noqa: E402
import next_step  # noqa: E402
import stage2  # noqa: E402

REAL_ROOT = Path(__file__).resolve().parent.parent
GIT = shutil.which("git")
NOW = dt.datetime(2026, 12, 2, 12, 0, 0, tzinfo=dt.UTC)

GIT_ENV = {
    "GIT_AUTHOR_NAME": "test",
    "GIT_AUTHOR_EMAIL": "test@example.com",
    "GIT_COMMITTER_NAME": "test",
    "GIT_COMMITTER_EMAIL": "test@example.com",
}

FAKE_RUNNER_SOURCE = r'''
"""Stand-in runner: records each invocation and follows the change's plan entries."""
import hashlib
import json
import os
import pathlib
import signal
import sys
import time

def record_dir(change):
    digest = hashlib.sha256(str(pathlib.Path.cwd().resolve()).encode("utf-8")).hexdigest()[:8]
    return pathlib.Path(os.environ["XDG_STATE_HOME"]) / "coding-harness" / "stage2" / f"{change}@{digest}"

log = os.environ["LANES_FAKE_LOG"]
with open(log, "a", encoding="utf-8") as stream:
    stream.write(json.dumps({"argv": sys.argv, "cwd": os.fspath(pathlib.Path.cwd())}) + "\n")
index = sum(
    1
    for line in open(log, encoding="utf-8")
    if json.loads(line)["argv"][2] == sys.argv[2]
) - 1
steps = json.load(open(os.environ["LANES_FAKE_PLAN"], encoding="utf-8")).get(sys.argv[2], [])
step = steps[min(index, len(steps) - 1)] if steps else {}
for key, value in step.items():
    if key == "wait_for":
        while not os.path.exists(value):
            time.sleep(0.02)
    elif key == "remove_next":
        os.unlink(record_dir(sys.argv[2]) / "next.json")
    elif key == "write_next":
        target = record_dir(value["change"])
        target.mkdir(parents=True, exist_ok=True)
        with open(target / "next.json", "w", encoding="utf-8") as stream:
            stream.write(json.dumps(value, indent=2, sort_keys=True) + "\n")
    elif key == "signal":
        os.kill(os.getpid(), getattr(signal, value))
    elif key == "exit":
        sys.exit(value)
sys.exit(0)
'''


FAKE_JOB_SOURCE = r"""
import os
import pathlib
import subprocess
import sys
import time
sys.path.insert(0, os.environ["LANES_REAL_SCRIPTS"])
import jobs
command = sys.argv[3:]
job_id = jobs.new_job_id()
record = jobs.new_record(job_id, command, os.getcwd(), "fake.log")
result = subprocess.run(command, check=False)
record["state"] = "finished"
record["exit"] = f"signal {-result.returncode}" if result.returncode < 0 else str(result.returncode)
record["ended_at"] = record["started_at"]
record["ended_epoch"] = time.time()
jobs.write_record(jobs.state_dir() / f"{job_id}.json", record)
print(f"started {job_id}")
"""


def _git(*args: str, cwd: Path) -> None:
    subprocess.run(
        [GIT, "-c", "commit.gpgsign=false", *args],
        cwd=os.fspath(cwd),
        check=True,
        capture_output=True,
        env={**os.environ, **GIT_ENV},
    )


def _foreign_checkout(root: Path, name: str) -> Path:
    """A checkout of another repository, with a stand-in runner in place."""
    path = root / name
    path.mkdir()
    _git("init", "-q", cwd=path)
    (path / "README.md").write_text("another repository\n", encoding="utf-8")
    _git("add", "README.md", cwd=path)
    _git("commit", "-q", "-m", "readme", cwd=path)
    (path / "scripts").mkdir()
    (path / "scripts" / "stage2.py").write_text(FAKE_RUNNER_SOURCE, encoding="utf-8")
    return path


def _plain_checkout(root: Path, name: str) -> Path:
    """A directory with a runner but no repository behind it."""
    path = root / name
    (path / "scripts").mkdir(parents=True)
    (path / "scripts" / "stage2.py").write_text(FAKE_RUNNER_SOURCE, encoding="utf-8")
    return path


def wait_until(condition: Callable[[], bool], message: str, timeout: float = 10.0) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if condition():
            return
        time.sleep(0.02)
    raise AssertionError(f"{message} did not hold within {timeout} s")


def snapshot(root: Path) -> dict[str, bytes]:
    """Every file under `root` except git's own, for the untouched-tree comparison."""
    return {
        os.fspath(path): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file() and ".git" not in path.parts
    }


def plant_instruction(change: str, worktree: Path, verb: str, *, offset: int = 0) -> Path:
    """Publish one schema-valid `next.json` beside the record the driver reads for this worktree."""
    rows = ["row-9"] if verb == "hand" else []
    record = next_step.build(change, verb, "test", NOW + dt.timedelta(seconds=offset), rows)
    return next_step.publish(lanes.record_dir(change, worktree), record)


def write_raw_instruction(change: str, worktree: Path, payload: bytes) -> None:
    """Write `next.json` bytes directly, bypassing the publisher's validation."""
    directory = lanes.record_dir(change, worktree)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / next_step.FILE_NAME).write_bytes(payload)


def write_config(machine: Machine, text: str) -> None:
    """Replace the driver's central setting with raw text, valid or not."""
    (machine.repo / lanes.CONFIG_NAME).write_text(text, encoding="utf-8")


DEFAULT_LISTS = (
    "allowed: [repair, review, review-loop, prepare-loop, implement]\ncounted: [implement, repair, review]\n"
)


@dataclass
class Machine:
    """One isolated machine under test: its own state directory, checkout and invocation log."""

    root: Path
    repo: Path
    state: Path
    log: Path
    plan_path: Path

    def worktree(self, change: str) -> Path:
        path = self.root / f"wt-{change}"
        _git("worktree", "add", "-q", "-b", f"lane-{change}", os.fspath(path), cwd=self.repo)
        scripts = path / "scripts"
        scripts.mkdir(exist_ok=True)
        (scripts / "stage2.py").write_text(FAKE_RUNNER_SOURCE, encoding="utf-8")
        (scripts / "jobs.py").write_text(FAKE_JOB_SOURCE, encoding="utf-8")
        return path

    def add_lane(self, change: str, worktree: Path) -> None:
        assert lanes.main(["add", change, os.fspath(worktree)]) == 0

    def plan(self, steps: dict[str, list[dict]]) -> None:
        self.plan_path.write_text(json.dumps(steps), encoding="utf-8")

    def lanes_file(self) -> list[dict]:
        return json.loads(lanes.lanes_path().read_text(encoding="utf-8"))

    def entry_of(self, change: str) -> dict:
        for entry in self.lanes_file():
            if entry["change"] == change:
                return entry
        raise AssertionError(f"{change} is not listed in the lanes file")

    def park_reason(self, change: str) -> str | None:
        return self.entry_of(change).get("park_reason")

    def log_lines(self) -> list[dict]:
        if not self.log.exists():
            return []
        return [json.loads(line) for line in self.log.read_text(encoding="utf-8").splitlines()]

    def log_changes(self) -> list[str]:
        return [line["argv"][2] for line in self.log_lines()]

    def wait_for_invocations(self, count: int, timeout: float = 10.0) -> None:
        wait_until(lambda: len(self.log_lines()) >= count, f"{count} invocation(s)", timeout)


@pytest.fixture
def machine(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Machine:
    if GIT is None:
        pytest.skip("the lane-driver tests need git")
    state = tmp_path / "state"
    log = tmp_path / "invocations.log"
    plan_path = tmp_path / "plan.json"
    plan_path.write_text("{}", encoding="utf-8")
    monkeypatch.setenv("XDG_STATE_HOME", os.fspath(state))
    monkeypatch.setenv("LANES_REAL_SCRIPTS", os.fspath(REAL_ROOT / "scripts"))
    monkeypatch.setenv("LANES_FAKE_LOG", os.fspath(log))
    monkeypatch.setenv("LANES_FAKE_PLAN", os.fspath(plan_path))
    repo = tmp_path / "driver-checkout"
    repo.mkdir()
    _git("init", "-q", cwd=repo)
    (repo / "README.md").write_text("the driver's checkout\n", encoding="utf-8")
    _git("add", "README.md", cwd=repo)
    _git("commit", "-q", "-m", "readme", cwd=repo)
    shutil.copyfile(REAL_ROOT / lanes.CONFIG_NAME, repo / lanes.CONFIG_NAME)
    monkeypatch.setattr(lanes, "REPO_ROOT", repo)
    return Machine(root=tmp_path, repo=repo, state=state, log=log, plan_path=plan_path)


# --- unit level: the shared schema engine and the runner's record key -------------------


def test_record_dir_matches_runner() -> None:
    """The driver's record key is the runner's own, so it reads beside the real loop record."""
    assert lanes.record_dir("alpha", REAL_ROOT) == stage2.record_dir("alpha", REAL_ROOT)
    other = REAL_ROOT / "plans"
    assert lanes.record_dir("alpha", other) == stage2.record_dir("alpha", other)


def test_schema_engine_shared() -> None:
    """Both declarations flow through the one validator (Q-20): same engine, same refusals."""
    schema = {"type": "object", "required": ["a"], "properties": {"a": {"type": "string"}}}
    assert next_step.problems_against({"a": "x"}, schema) == []
    assert next_step.problems_against({}, schema) == ["$: `a` is missing"]
    assert next_step.problems_against({"a": 1}, schema) == ["$.a: expected string"]
    with pytest.raises(next_step.InvalidNextStep):
        next_step.problems_against({}, {"type": "object", "uniqueItems": True})
    assert lanes.problems_of([]) == []
    assert lanes.problems_of([{"change": "alpha", "worktree": "/tmp/wt"}]) == []
    assert lanes.problems_of([{"change": "", "worktree": "/tmp/wt"}])
    assert lanes.problems_of({"no": "array"})


def test_config_defaults(machine: Machine) -> None:
    """Criterion 11 and 32 defaults: an absent limit key keeps two and six."""
    write_config(machine, DEFAULT_LISTS)
    config = lanes.load_config(machine.repo)
    assert config.per_lane_limit == lanes.DEFAULT_PER_LANE_LIMIT == 2
    assert config.all_steps_limit == lanes.DEFAULT_ALL_STEPS_LIMIT == 6


def test_missing_config_refused(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """No central setting, no step: the call is refused before anything is read or started."""
    (machine.repo / lanes.CONFIG_NAME).unlink()
    assert lanes.main(["advance"]) == 2
    assert "refused" in capsys.readouterr().err


# --- criterion 1: the lanes file is read in file order -----------------------------------


def test_listed_lanes(machine: Machine) -> None:
    """Criterion 1: every entry is read, in the file's order, not a sorted one."""
    beta, alpha = machine.worktree("beta"), machine.worktree("alpha")
    machine.add_lane("beta", beta)
    machine.add_lane("alpha", alpha)
    plant_instruction("beta", beta, "review")
    plant_instruction("alpha", alpha, "review")
    machine.plan({"alpha": [{"exit": 0}], "beta": [{"exit": 0}]})
    assert lanes.main(["advance"]) == 0
    assert machine.log_changes() == ["beta", "alpha"]


# --- criterion 2: a change argument selects only its lane --------------------------------


def test_target_exclusive(machine: Machine) -> None:
    """Criterion 2: `advance alpha` never considers beta's lane."""
    alpha, beta = machine.worktree("alpha"), machine.worktree("beta")
    machine.add_lane("alpha", alpha)
    machine.add_lane("beta", beta)
    plant_instruction("alpha", alpha, "review")
    plant_instruction("beta", beta, "review")
    machine.plan({"alpha": [{"exit": 0}]})
    assert lanes.main(["advance", "alpha"]) == 0
    assert machine.log_changes() == ["alpha"]
    assert (lanes.record_dir("beta", beta) / next_step.FILE_NAME).exists()


# --- criterion 3: a broken lanes file refuses the call -----------------------------------


@pytest.mark.parametrize(
    ("case", "text"),
    [
        ("bad_json", "["),
        ("not_an_array", "{}"),
        ("missing_worktree", json.dumps([{"change": "alpha"}])),
        (
            "duplicate_changes",
            json.dumps([{"change": "alpha", "worktree": "/tmp/x"}, {"change": "alpha", "worktree": "/tmp/y"}]),
        ),
        ("unknown_field", json.dumps([{"change": "alpha", "worktree": "/tmp/x", "extra": 1}])),
        ("entry_not_object", json.dumps(["alpha"])),
        ("empty_park_reason", json.dumps([{"change": "alpha", "worktree": "/tmp/x", "park_reason": ""}])),
        ("escaping_name", json.dumps([{"change": "../evil", "worktree": "/tmp/x"}])),
    ],
)
def test_invalid_file_refused(machine: Machine, capsys: pytest.CaptureFixture[str], case: str, text: str) -> None:
    """Criterion 3: any malformed entry refuses the call before a step starts."""
    lanes.lanes_path().parent.mkdir(parents=True, exist_ok=True)
    lanes.lanes_path().write_text(text, encoding="utf-8")
    assert lanes.main(["advance"]) == 2, case
    assert capsys.readouterr().err.startswith("refused:")
    assert machine.log_lines() == []


# --- criterion 4: each lane stays in its own worktree ------------------------------------


def test_worktree_isolation(machine: Machine) -> None:
    """Criterion 4: record and runner both come from the lane's own checkout, never another's."""
    alpha, beta = machine.worktree("alpha"), machine.worktree("beta")
    machine.add_lane("alpha", alpha)
    machine.add_lane("beta", beta)
    plant_instruction("alpha", alpha, "review")
    plant_instruction("beta", beta, "repair")
    machine.plan({"alpha": [{"exit": 0}], "beta": [{"exit": 0}]})
    assert lanes.main(["advance"]) == 0
    by_change = {line["argv"][2]: line for line in machine.log_lines()}
    assert set(by_change) == {"alpha", "beta"}
    for change, worktree in (("alpha", alpha), ("beta", beta)):
        line = by_change[change]
        assert line["argv"][0] == os.fspath(worktree / "scripts" / "stage2.py")
        assert Path(line["cwd"]) == worktree.resolve()
        assert machine.park_reason(change) is None


# --- criterion 5: the instruction file, never loop.md ------------------------------------


def test_latest_instruction(machine: Machine) -> None:
    """Criterion 5: a valid `next.json` wins; `loop.md` is prose, not an instruction."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    record = lanes.record_dir("alpha", alpha)
    record.mkdir(parents=True, exist_ok=True)
    loop_md = record / "loop.md"
    loop_md.write_bytes(b"next: repair alpha\n")
    plant_instruction("alpha", alpha, "review")
    machine.plan({"alpha": [{"exit": 0}]})
    assert lanes.main(["advance"]) == 0
    assert machine.log_lines()[0]["argv"][1] == "review"
    assert loop_md.read_bytes() == b"next: repair alpha\n"


# --- criterion 6: an invalid instruction stops the lane ----------------------------------


@pytest.mark.parametrize(
    ("case", "fragment"),
    [
        ("invalid_json", "not valid JSON"),
        ("schema_invalid", "satisfies no version-1"),
        ("foreign_change", "names change other"),
        ("disallowed_verb", "allow list"),
    ],
)
def test_invalid_instruction(machine: Machine, capsys: pytest.CaptureFixture[str], case: str, fragment: str) -> None:
    """Criterion 6: the driver never guesses; it parks the lane with the reason."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    if case == "invalid_json":
        write_raw_instruction("alpha", alpha, b"{ not json at all")
    elif case == "schema_invalid":
        record = next_step.build("alpha", "review", "test", NOW)
        del record["producer"]
        write_raw_instruction("alpha", alpha, json.dumps(record).encode("utf-8"))
    elif case == "foreign_change":
        record = next_step.build("other", "review", "test", NOW)
        write_raw_instruction("alpha", alpha, json.dumps(record).encode("utf-8"))
    else:  # disallowed_verb: the allow list keeps only review
        plant_instruction("alpha", alpha, "repair")
        write_config(machine, "allowed: [review]\ncounted: [review]\n")
    machine.plan({"alpha": [{"exit": 0}]})
    assert lanes.main(["advance"]) == 1
    assert fragment in capsys.readouterr().err
    assert machine.park_reason("alpha")
    assert machine.log_lines() == []


# --- criterion 7: the step is a separate child of the lane's own runner ------------------


def test_child_process(machine: Machine) -> None:
    """Criterion 7: the exact verb and change run as a child process in the worktree."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "review")
    machine.plan({"alpha": [{"exit": 0}]})
    assert lanes.main(["advance"]) == 0
    lines = machine.log_lines()
    assert len(lines) == 1
    assert lines[0]["argv"] == [os.fspath(alpha / "scripts" / "stage2.py"), "review", "alpha"]
    assert Path(lines[0]["cwd"]) == alpha.resolve()


# --- criterion 8: the allow list ---------------------------------------------------------


@pytest.mark.parametrize("verb", ["review", "repair", "review-loop", "prepare-loop", "implement"])
def test_allow_list(machine: Machine, verb: str) -> None:
    """Criterion 8: each allowed verb starts."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, verb)
    machine.plan({"alpha": [{"exit": 0}]})
    if verb == "prepare-loop":
        (lanes.record_dir("alpha", alpha) / "availability.json").write_text(
            json.dumps({"report_id": "a" * 64}), encoding="utf-8"
        )
    assert lanes.main(["advance"]) == 0
    assert machine.log_lines()[0]["argv"][1] == verb
    assert (machine.park_reason("alpha") is not None) == (verb == "prepare-loop")


# --- criterion 9: only counted verbs count against the per-lane limit --------------------


def test_counted_list(machine: Machine) -> None:
    """Criterion 9: an uncounted chain is bounded by the all-step limit, not the per-lane one."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    records = [next_step.build("alpha", "review-loop", "test", NOW + dt.timedelta(seconds=i)) for i in range(7)]
    plant_instruction("alpha", alpha, "review-loop")
    machine.plan({"alpha": [{"write_next": records[i + 1], "exit": 0} for i in range(6)]})
    assert lanes.main(["advance"]) == 0
    assert len(machine.log_lines()) == 6
    assert machine.park_reason("alpha") is None


# --- criterion 10: the limit ends the lane before the leftover instruction ---------------


def test_per_lane_limit(machine: Machine) -> None:
    """Criterion 10 (Q-23): two counted steps end the lane as advanced, without a park mark;
    the leftover instruction is read only by the next call."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    second = next_step.build("alpha", "review", "test", NOW + dt.timedelta(seconds=1))
    third = next_step.build("alpha", "repair", "test", NOW + dt.timedelta(seconds=2))
    plant_instruction("alpha", alpha, "repair")
    machine.plan({"alpha": [{"write_next": second, "exit": 0}, {"write_next": third, "exit": 0}]})
    assert lanes.main(["advance"]) == 0
    assert len(machine.log_lines()) == 2
    assert machine.park_reason("alpha") is None
    assert lanes.main(["advance"]) == 0
    assert len(machine.log_lines()) == 3


def test_default_limit(machine: Machine) -> None:
    """Criterion 11: without a configured per-lane limit, two verify-bearing steps run."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    second = next_step.build("alpha", "review", "test", NOW + dt.timedelta(seconds=1))
    third = next_step.build("alpha", "repair", "test", NOW + dt.timedelta(seconds=2))
    plant_instruction("alpha", alpha, "repair")
    write_config(machine, DEFAULT_LISTS)
    machine.plan({"alpha": [{"write_next": second, "exit": 0}, {"write_next": third, "exit": 0}]})
    assert lanes.main(["advance"]) == 0
    assert len(machine.log_lines()) == 2


@pytest.mark.parametrize(
    ("case", "line"),
    [
        ("zero", "per_lane_limit: 0"),
        ("six", "per_lane_limit: 6"),
        ("string", 'per_lane_limit: "2"'),
        ("boolean", "per_lane_limit: true"),
        ("float", "per_lane_limit: 2.5"),
        ("explicit_null", "per_lane_limit: null"),
    ],
)
def test_invalid_limit(machine: Machine, capsys: pytest.CaptureFixture[str], case: str, line: str) -> None:
    """Criterion 12: a limit outside 1 through 5 refuses the call before a step starts."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "review")
    write_config(machine, DEFAULT_LISTS + line + "\n")
    assert lanes.main(["advance"]) == 2, case
    assert capsys.readouterr().err.startswith("refused:")
    assert machine.log_lines() == []


# --- criteria 13 and 14: stops, park marks and their persistence -------------------------


def test_hand_and_failure(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 13: a hand step, a repair that walks into a hand instruction and a failed step
    each stop their lane; a subsequent step starts in none of them."""
    alpha, beta, gamma = machine.worktree("alpha"), machine.worktree("beta"), machine.worktree("gamma")
    machine.add_lane("alpha", alpha)
    machine.add_lane("beta", beta)
    machine.add_lane("gamma", gamma)
    plant_instruction("alpha", alpha, "hand")
    plant_instruction("beta", beta, "repair")
    plant_instruction("gamma", gamma, "repair")
    hand = next_step.build("beta", "hand", "test", NOW + dt.timedelta(seconds=5), ["row-3"])
    machine.plan({"beta": [{"write_next": hand, "exit": 0}], "gamma": [{"exit": 1}]})
    assert lanes.main(["advance"]) == 1
    err = capsys.readouterr().err
    assert "lane alpha" in err and "hand action" in err
    assert "lane beta" in err and "hand action" in err
    assert "lane gamma" in err and "failed with exit code 1" in err
    assert machine.log_changes() == ["beta", "gamma"]
    assert machine.park_reason("alpha")
    assert machine.park_reason("beta")
    assert machine.park_reason("gamma")


def test_park_persists(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 14: a parked lane is not run again until `clear` lifts the mark."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "repair")
    machine.plan({"alpha": [{"exit": 1}]})
    assert lanes.main(["advance"]) == 1
    assert "failed with exit code 1" in capsys.readouterr().err
    assert len(machine.log_lines()) == 1  # the failed step itself
    machine.plan({"alpha": [{"exit": 1}, {"exit": 0}]})
    assert lanes.main(["advance"]) == 0
    assert "parked" in capsys.readouterr().err
    assert len(machine.log_lines()) == 1  # no new step while parked
    assert machine.park_reason("alpha")
    assert lanes.main(["clear", "alpha"]) == 0
    assert lanes.main(["advance"]) == 0
    assert len(machine.log_lines()) == 2  # cleared: the lane runs again


def test_sequential_lanes(machine: Machine) -> None:
    """Criterion 15: a stopped lane does not abort the file's remaining lanes, and no two
    lanes overlap - beta's turn comes after alpha's has ended."""
    alpha, beta = machine.worktree("alpha"), machine.worktree("beta")
    machine.add_lane("alpha", alpha)
    machine.add_lane("beta", beta)
    plant_instruction("alpha", alpha, "repair")
    plant_instruction("beta", beta, "review")
    machine.plan({"alpha": [{"exit": 1}], "beta": [{"exit": 0}]})
    assert lanes.main(["advance"]) == 1
    assert machine.log_changes() == ["alpha", "beta"]


def test_stop_reporting(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 16: every stop names its lane and its reason on standard error."""
    names = {}
    for name in ("alpha", "beta", "gamma", "epsilon"):
        names[name] = machine.worktree(name)
        machine.add_lane(name, names[name])
    machine.add_lane("delta", machine.root / "gone")  # a worktree that never existed
    plant_instruction("alpha", names["alpha"], "repair")
    plant_instruction("beta", names["beta"], "hand")
    write_raw_instruction("gamma", names["gamma"], b"nope")
    plant_instruction("epsilon", names["epsilon"], "repair")
    machine.plan({"alpha": [{"exit": 1}], "epsilon": [{"exit": 2}]})
    assert lanes.main(["advance"]) == 1
    err = capsys.readouterr().err
    assert "lane alpha: stopped" in err and "failed with exit code 1" in err
    assert "lane beta: stopped" in err and "hand action" in err
    assert "lane gamma: stopped" in err and "not valid JSON" in err
    assert "lane delta: stopped" in err and "does not exist" in err
    assert "lane epsilon: stopped" in err and "refused" in err
    assert machine.park_reason("epsilon") is None


@pytest.mark.parametrize(
    ("scenario", "expected"),
    [
        ("all_advance", 0),
        ("nothing_to_do", 0),
        ("parked_skip", 0),
        ("failed_step", 1),
        ("runner_refusal", 1),
        ("invalid_worktree", 1),
        ("malformed_file", 2),
        ("unlisted_target", 2),
    ],
)
def test_exit_codes(machine: Machine, capsys: pytest.CaptureFixture[str], scenario: str, expected: int) -> None:
    """Criterion 17: advance or nothing to do exits 0, any stop exits 1, a refusal exits 2."""
    if scenario in {"all_advance", "failed_step", "runner_refusal"}:
        alpha = machine.worktree("alpha")
        machine.add_lane("alpha", alpha)
        plant_instruction("alpha", alpha, "review")
        exit_code = {"all_advance": 0, "failed_step": 1, "runner_refusal": 2}[scenario]
        machine.plan({"alpha": [{"exit": exit_code}]})
        code = lanes.main(["advance"])
    elif scenario == "nothing_to_do":
        machine.add_lane("alpha", machine.worktree("alpha"))
        code = lanes.main(["advance"])
    elif scenario == "parked_skip":
        alpha = machine.worktree("alpha")
        machine.add_lane("alpha", alpha)
        assert lanes.main(["hold", "alpha", "held by the test"]) == 0
        code = lanes.main(["advance"])
    elif scenario == "invalid_worktree":
        machine.add_lane("delta", machine.root / "gone")
        code = lanes.main(["advance"])
    elif scenario == "malformed_file":
        lanes.lanes_path().parent.mkdir(parents=True, exist_ok=True)
        lanes.lanes_path().write_text("{", encoding="utf-8")
        code = lanes.main(["advance"])
    else:  # unlisted_target
        machine.add_lane("alpha", machine.worktree("alpha"))
        code = lanes.main(["advance", "ghost"])
    assert code == expected
    if expected == 2:
        assert capsys.readouterr().err.startswith("refused:")


def test_lifecycle_untouched(machine: Machine) -> None:
    """Criterion 18: the driver writes no document lifecycle field - the checkout's files,
    frontmatter included, are byte-identical after a call that started a step and parked a lane."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "review")
    machine.add_lane("delta", machine.root / "gone")
    document = machine.repo / "plans" / "changes" / "alpha" / "plan.md"
    document.parent.mkdir(parents=True, exist_ok=True)
    document.write_text("---\nupdated: 2026-12-01\n---\n\n# Plan\n", encoding="utf-8")
    machine.plan({"alpha": [{"exit": 0}]})
    before = {**snapshot(machine.repo), **snapshot(alpha)}
    assert lanes.main(["advance"]) == 1
    after = {**snapshot(machine.repo), **snapshot(alpha)}
    assert after == before


# --- criterion 20: a missing instruction is nothing to do --------------------------------


@pytest.mark.parametrize("case", ["no_record_dir", "empty_record_dir"])
def test_missing_record_or_instruction(machine: Machine, capsys: pytest.CaptureFixture[str], case: str) -> None:
    """Criterion 20: no `next.json`, nothing to do - and no park mark for the absence."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    if case == "empty_record_dir":
        lanes.record_dir("alpha", alpha).mkdir(parents=True, exist_ok=True)
    assert lanes.main(["advance"]) == 0
    assert "no next-step instruction" in capsys.readouterr().err
    assert machine.log_lines() == []
    assert machine.park_reason("alpha") is None


# --- criterion 21: a used instruction never starts twice ---------------------------------


def test_used_instruction(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 21: content unchanged after success - the instruction was used, the lane ends."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "review")
    machine.plan({"alpha": [{"exit": 0}]})
    assert lanes.main(["advance"]) == 0
    assert "used up" in capsys.readouterr().err
    assert len(machine.log_lines()) == 1
    assert machine.park_reason("alpha") is None


def test_consumed_instruction_ends_lane(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Q-13: the step removed its own instruction; nothing more to do, no park mark."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "review")
    machine.plan({"alpha": [{"remove_next": True, "exit": 0}]})
    assert lanes.main(["advance"]) == 0
    assert "consumed its instruction" in capsys.readouterr().err
    assert len(machine.log_lines()) == 1
    assert machine.park_reason("alpha") is None


# --- criterion 22: a parked or held lane is skipped as nothing to do ---------------------


def test_parked_lane_skipped(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 22: the held lane neither runs nor counts as a stop, and its reason repeats."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "review")
    machine.plan({"alpha": [{"exit": 0}]})
    assert lanes.main(["hold", "alpha", "waiting for the maintainer"]) == 0
    assert lanes.main(["advance"]) == 0
    assert "parked (waiting for the maintainer)" in capsys.readouterr().err
    assert machine.log_lines() == []
    assert lanes.main(["advance", "alpha"]) == 0
    assert "parked (waiting for the maintainer)" in capsys.readouterr().err
    assert machine.log_lines() == []


# --- criterion 23: a runner refusal stops without parking --------------------------------


def test_runner_refusal(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 23: exit 2 stops the lane for this call, without a mark - and the next call
    retries it."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "repair")
    machine.plan({"alpha": [{"exit": 2}]})
    assert lanes.main(["advance"]) == 1
    err = capsys.readouterr().err
    assert "refused" in err and "no park mark" in err
    assert machine.park_reason("alpha") is None
    assert len(machine.log_lines()) == 1  # refused once, not retried within the call
    machine.plan({"alpha": [{"exit": 2}, {"exit": 0}]})
    assert lanes.main(["advance"]) == 0
    assert len(machine.log_lines()) == 2  # the next call retries it


# --- criterion 24: the per-lane lock is tried without blocking ---------------------------


def test_lane_lock(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 24: a contended lane is skipped with its reason, untargeted, while another
    lane still advances."""
    alpha, beta = machine.worktree("alpha"), machine.worktree("beta")
    machine.add_lane("alpha", alpha)
    machine.add_lane("beta", beta)
    plant_instruction("beta", beta, "review")
    machine.plan({"beta": [{"exit": 0}]})
    lock = lanes.lane_lock_path("alpha")
    lock.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(lock, os.O_CREAT | os.O_RDWR)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        outcome: dict[str, int] = {}
        worker = threading.Thread(target=lambda: outcome.update(code=lanes.main(["advance"])))
        worker.start()
        worker.join(timeout=10.0)
        assert not worker.is_alive()
        assert outcome["code"] == 0
        assert "holds the lane's lock" in capsys.readouterr().err
        assert machine.log_changes() == ["beta"]
    finally:
        os.close(descriptor)


# --- criterion 25: the lanes file is written under its lock, atomically ------------------


def test_lanes_file_lock(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 25: a park mark is written only under the file lock, so a concurrent writer's
    entry survives and the file is never seen half-written."""
    alpha, beta = machine.worktree("alpha"), machine.worktree("beta")
    machine.add_lane("alpha", alpha)
    machine.add_lane("beta", beta)
    plant_instruction("alpha", alpha, "repair")
    sentinel = machine.root / "sentinel"
    machine.plan({"alpha": [{"wait_for": os.fspath(sentinel), "exit": 1}]})
    outcome: dict[str, int] = {}
    worker = threading.Thread(target=lambda: outcome.update(code=lanes.main(["advance"])))
    worker.start()
    machine.wait_for_invocations(1)
    with lanes.holding_file_lock():
        sentinel.write_text("go", encoding="utf-8")
        deadline = time.monotonic() + 2.0
        while time.monotonic() < deadline and worker.is_alive():
            assert isinstance(machine.lanes_file(), list)  # the file stays whole and readable throughout
            assert machine.park_reason("alpha") is None
            time.sleep(0.05)
    worker.join(timeout=10.0)
    assert not worker.is_alive()
    assert outcome["code"] == 1
    assert "failed with exit code 1" in capsys.readouterr().err
    assert machine.park_reason("alpha")
    assert machine.entry_of("beta") == {"change": "beta", "worktree": os.fspath(beta)}


# --- criterion 26: an invalid worktree parks only its own lane ---------------------------


@pytest.mark.parametrize(
    ("case", "fragment"),
    [
        ("gone_path", "does not exist"),
        ("plain_dir", "no checkout of a repository"),
        ("foreign_repo", "belongs to another repository"),
    ],
)
def test_invalid_worktree_lane_local(
    machine: Machine, capsys: pytest.CaptureFixture[str], case: str, fragment: str
) -> None:
    """Criterion 26: the bad lane parks and contributes exit 1; the healthy lane still advances."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "review")
    machine.plan({"alpha": [{"exit": 0}]})
    if case == "gone_path":
        machine.add_lane("delta", machine.root / "gone")
    elif case == "plain_dir":
        machine.add_lane("delta", _plain_checkout(machine.root, "plain"))
    else:
        machine.add_lane("delta", _foreign_checkout(machine.root, "foreign"))
    assert lanes.main(["advance"]) == 1
    assert fragment in capsys.readouterr().err
    assert machine.park_reason("delta")
    assert machine.log_changes() == ["alpha"]


# --- criterion 27: the verb lists are validated before any step --------------------------


@pytest.mark.parametrize(
    ("case", "text"),
    [
        ("allowed_absent", "counted: [review]\n"),
        ("allowed_not_list", "allowed: review\ncounted: [review]\n"),
        ("unknown_verb", "allowed: [review, hand]\ncounted: [review]\n"),
        ("counted_outside", "allowed: [review]\ncounted: [repair]\n"),
        ("counted_absent", "allowed: [review]\n"),
        ("counted_not_list", "allowed: [review]\ncounted: review\n"),
    ],
)
def test_invalid_verb_lists(machine: Machine, capsys: pytest.CaptureFixture[str], case: str, text: str) -> None:
    """Criterion 27: absent, malformed, unknown-verb or inconsistent lists refuse the call."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "review")
    machine.plan({"alpha": [{"exit": 0}]})
    write_config(machine, text)
    assert lanes.main(["advance"]) == 2, case
    assert capsys.readouterr().err.startswith("refused:")
    assert machine.log_lines() == []


# --- criterion 29: the operator subcommands write under the same locks -------------------


def test_state_subcommands_lock(machine: Machine) -> None:
    """Criterion 29: concurrent holds and concurrent adds all survive, in one valid file."""
    alpha, beta = machine.worktree("alpha"), machine.worktree("beta")
    machine.add_lane("alpha", alpha)
    machine.add_lane("beta", beta)
    outcomes: dict[str, int] = {}
    holds = [
        threading.Thread(target=lambda: outcomes.update(alpha=lanes.main(["hold", "alpha", "first reason"]))),
        threading.Thread(target=lambda: outcomes.update(beta=lanes.main(["hold", "beta", "second reason"]))),
    ]
    for worker in holds:
        worker.start()
    for worker in holds:
        worker.join(timeout=10.0)
    assert not any(worker.is_alive() for worker in holds)
    assert outcomes == {"alpha": 0, "beta": 0}
    assert machine.park_reason("alpha") == "first reason"
    assert machine.park_reason("beta") == "second reason"
    gamma, delta = machine.worktree("gamma"), machine.worktree("delta")
    adds = [
        threading.Thread(target=lambda: outcomes.update(gamma=lanes.main(["add", "gamma", os.fspath(gamma)]))),
        threading.Thread(target=lambda: outcomes.update(delta=lanes.main(["add", "delta", os.fspath(delta)]))),
    ]
    for worker in adds:
        worker.start()
    for worker in adds:
        worker.join(timeout=10.0)
    assert not any(worker.is_alive() for worker in adds)
    assert outcomes["gamma"] == 0 and outcomes["delta"] == 0
    assert machine.log_changes() == []  # no runner was ever started by an operator subcommand
    assert sorted(entry["change"] for entry in machine.lanes_file()) == ["alpha", "beta", "delta", "gamma"]


@pytest.mark.parametrize("mode", ["add", "remove", "clear", "hold"])
def test_operator_waits_for_lane_lock(machine: Machine, mode: str) -> None:
    """Criterion 29 (finding F-1): an operator write takes the lane lock `advance` holds for its
    turn, so it lands only after the running turn ends, never between two of its steps."""
    alpha = machine.worktree("alpha")
    if mode != "add":
        machine.add_lane("alpha", alpha)
    if mode == "clear":
        assert lanes.main(["hold", "alpha", "to be cleared"]) == 0
    argv = {
        "add": ["add", "alpha", os.fspath(alpha)],
        "remove": ["remove", "alpha"],
        "clear": ["clear", "alpha"],
        "hold": ["hold", "alpha", "held during a step"],
    }[mode]
    before = lanes.lanes_path().read_bytes() if lanes.lanes_path().exists() else None
    lock = lanes.lane_lock_path("alpha")
    lock.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(lock, os.O_CREAT | os.O_RDWR)
    outcome: dict[str, int] = {}
    worker = threading.Thread(target=lambda: outcome.update(code=lanes.main(argv)))
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        worker.start()
        time.sleep(0.5)
        assert worker.is_alive(), f"{mode} wrote the lanes file while the lane's lock was held"
        after = lanes.lanes_path().read_bytes() if lanes.lanes_path().exists() else None
        assert after == before, f"{mode} changed the lanes file while the lane's lock was held"
    finally:
        os.close(descriptor)
        worker.join(timeout=10.0)
    assert not worker.is_alive()
    assert outcome["code"] == 0
    changes = [entry["change"] for entry in machine.lanes_file()]
    if mode == "add":
        assert changes == ["alpha"]
    elif mode == "remove":
        assert changes == []
    elif mode == "clear":
        assert machine.park_reason("alpha") is None
    else:
        assert machine.park_reason("alpha") == "held during a step"


def test_invalid_utf8_file_refused(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criteria 3 and 17 (finding F-2): a lanes file that is not UTF-8 is refused with exit 2."""
    lanes.lanes_path().parent.mkdir(parents=True, exist_ok=True)
    lanes.lanes_path().write_bytes(b'[{"change": "alpha", "worktree": "/tmp/\xff\xfe"}]')
    try:
        code = lanes.main(["advance"])
    except UnicodeDecodeError as error:
        pytest.fail(f"a non-UTF-8 lanes file must be refused with exit 2, not raise: {error}")
    assert code == 2
    assert capsys.readouterr().err.startswith("refused:")
    assert machine.log_lines() == []


# --- criteria 31 to 33: the all-step limit -----------------------------------------------


def test_all_steps_limit(machine: Machine) -> None:
    """Criterion 31: a changing sequence of uncounted steps is capped by the all-step limit."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    records = [next_step.build("alpha", "review-loop", "test", NOW + dt.timedelta(seconds=i)) for i in range(4)]
    plant_instruction("alpha", alpha, "review-loop")
    write_config(machine, DEFAULT_LISTS + "all_steps_limit: 2\n")
    machine.plan({"alpha": [{"write_next": records[i + 1], "exit": 0} for i in range(3)]})
    assert lanes.main(["advance"]) == 0
    assert len(machine.log_lines()) == 2
    assert machine.park_reason("alpha") is None


def test_initial_all_steps_limit() -> None:
    """Criterion 32 (with 8 and 9): the setting carries the initial values, all real runner verbs."""
    config = lanes.load_config(REAL_ROOT)
    assert config.allowed == frozenset({"repair", "review", "review-loop", "prepare-loop", "implement"})
    assert config.counted == frozenset({"implement", "repair", "review"})
    assert config.per_lane_limit == 2
    assert config.all_steps_limit == 6


@pytest.mark.parametrize(
    ("case", "line"),
    [
        ("zero", "all_steps_limit: 0"),
        ("twenty_one", "all_steps_limit: 21"),
        ("string", 'all_steps_limit: "6"'),
        ("boolean", "all_steps_limit: true"),
        ("float", "all_steps_limit: 6.5"),
    ],
)
def test_invalid_all_steps_limit(machine: Machine, capsys: pytest.CaptureFixture[str], case: str, line: str) -> None:
    """Criterion 33: an all-step limit outside 1 through 20 refuses the call before a step."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "review-loop")
    write_config(machine, DEFAULT_LISTS + line + "\n")
    assert lanes.main(["advance"]) == 2, case
    assert capsys.readouterr().err.startswith("refused:")
    assert machine.log_lines() == []


# --- criterion 34: a fresh machine has nothing to do -------------------------------------


def test_missing_lanes_file(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 34: no lanes file, no lanes; an untargeted call exits 0 and creates nothing."""
    assert lanes.main(["advance"]) == 0
    assert not machine.state.exists()  # the call created nothing, not even the state directory
    assert lanes.main(["advance", "ghost"]) == 2
    assert "refused" in capsys.readouterr().err


# --- criterion 35: the lane is reread under its lock at its turn -------------------------


@pytest.mark.parametrize("mode", ["hold", "remove"])
def test_reread_lane_under_lock(machine: Machine, capsys: pytest.CaptureFixture[str], mode: str) -> None:
    """Criterion 35: beta's entry is read again when beta's turn comes, so a lane held or
    removed while alpha's step was running never runs from a stale snapshot."""
    alpha, beta = machine.worktree("alpha"), machine.worktree("beta")
    machine.add_lane("alpha", alpha)
    machine.add_lane("beta", beta)
    plant_instruction("alpha", alpha, "review")
    plant_instruction("beta", beta, "review")
    sentinel = machine.root / "sentinel"
    machine.plan({"alpha": [{"wait_for": os.fspath(sentinel), "exit": 0}]})
    outcome: dict[str, int] = {}
    worker = threading.Thread(target=lambda: outcome.update(code=lanes.main(["advance"])))
    worker.start()
    machine.wait_for_invocations(1)
    if mode == "hold":
        assert lanes.main(["hold", "beta", "held mid-call"]) == 0
    else:
        assert lanes.main(["remove", "beta"]) == 0
    sentinel.write_text("go", encoding="utf-8")
    worker.join(timeout=10.0)
    assert not worker.is_alive()
    assert outcome["code"] == 0
    err = capsys.readouterr().err
    if mode == "hold":
        assert "parked (held mid-call)" in err
    else:
        assert "removed while this call ran" in err
    assert machine.log_changes() == ["alpha"]


# --- criterion 36: a signalled child is a failed step ------------------------------------


@pytest.mark.parametrize(
    ("case", "step", "fragment"),
    [
        ("killed_by_signal", {"signal": "SIGKILL"}, "killed by signal 9"),
        ("exit_128_plus_signal", {"exit": 130}, "128 plus a signal number"),
    ],
)
def test_signalled_child_parks(
    machine: Machine, capsys: pytest.CaptureFixture[str], case: str, step: dict, fragment: str
) -> None:
    """Criterion 36: a signalled step parks its lane with its reason and contributes exit 1."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    plant_instruction("alpha", alpha, "repair")
    machine.plan({"alpha": [step]})
    assert lanes.main(["advance"]) == 1
    assert fragment in capsys.readouterr().err, case
    assert fragment in (machine.park_reason("alpha") or "")


# --- the operator subcommands ------------------------------------------------------------


def test_operator_roundtrip(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 29 and 30: add, hold, clear, advance and remove behave as the sole writers."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    assert machine.entry_of("alpha") == {"change": "alpha", "worktree": os.fspath(alpha)}
    plant_instruction("alpha", alpha, "review")
    machine.plan({"alpha": [{"exit": 0}]})
    assert lanes.main(["hold", "alpha", "maintainer question open"]) == 0
    assert lanes.main(["advance"]) == 0
    assert machine.log_lines() == []
    assert "parked (maintainer question open)" in capsys.readouterr().err
    assert lanes.main(["clear", "alpha"]) == 0
    assert machine.entry_of("alpha") == {"change": "alpha", "worktree": os.fspath(alpha)}
    assert lanes.main(["advance"]) == 0
    assert len(machine.log_lines()) == 1
    assert lanes.main(["remove", "alpha"]) == 0
    assert machine.lanes_file() == []
    assert lanes.main(["remove", "alpha"]) == 2


def test_add_and_state_refusals(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
    """The subcommands refuse bad names, relative paths, duplicates and empty reasons."""
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    before = machine.lanes_file()
    assert lanes.main(["add", "alpha", os.fspath(alpha)]) == 2
    assert lanes.main(["add", "beta", "relative/path"]) == 2
    assert lanes.main(["add", "../evil", os.fspath(alpha)]) == 2
    assert lanes.main(["add", "a/b", os.fspath(alpha)]) == 2
    assert lanes.main(["remove", "ghost"]) == 2
    assert lanes.main(["clear", "ghost"]) == 2
    assert lanes.main(["hold", "ghost", "reason"]) == 2
    assert lanes.main(["hold", "alpha", "   "]) == 2
    assert machine.lanes_file() == before
    assert capsys.readouterr().err.count("refused:") == 8


def test_step_uses_detached_job_and_record(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Criterion 7: wait for the launched job and use its recorded exit, not the launcher's."""
    import jobs

    calls = []
    job_id = "20261204T120000Z-abcdef"
    states = iter(["running", "finished"])

    def launch(argv, **kwargs):
        calls.append((argv, kwargs))
        return subprocess.CompletedProcess(argv, 0, stdout=f"started {job_id}\n", stderr="")

    def read(_path):
        return {"state": next(states), "exit": "2"}

    monkeypatch.setattr(lanes.subprocess, "run", launch)
    monkeypatch.setattr(jobs, "read_record", read)
    monkeypatch.setattr(jobs, "effective_state", lambda record: record["state"])
    monkeypatch.setattr("time.sleep", lambda _: None)
    instruction = lanes.Instruction(change="alpha", verb="review", row_ids=[], content=b"")
    assert lanes.start_step(tmp_path, instruction) == 2
    assert calls[0][0] == [
        sys.executable,
        os.fspath(tmp_path / "scripts/jobs.py"),
        "start",
        "--",
        sys.executable,
        os.fspath(tmp_path / "scripts/stage2.py"),
        "review",
        "alpha",
    ]


def test_clean_review_loop_exit_three(machine: Machine) -> None:
    worktree = machine.worktree("alpha")
    machine.add_lane("alpha", worktree)
    plant_instruction("alpha", worktree, "review-loop")
    machine.plan({"alpha": [{"exit": 3}]})
    assert lanes.main(["advance"]) == 0
    assert machine.park_reason("alpha") is None
    assert machine.log_changes() == ["alpha"]


def test_running_lane_job_prevents_duplicate(machine: Machine, monkeypatch: pytest.MonkeyPatch) -> None:
    worktree = machine.worktree("alpha")
    machine.add_lane("alpha", worktree)
    plant_instruction("alpha", worktree, "review")
    record = lanes.jobs.new_record(
        lanes.jobs.new_job_id(),
        [sys.executable, os.fspath(worktree / "scripts/stage2.py"), "review", "alpha"],
        os.fspath(worktree),
        "test.log",
    )
    monkeypatch.setattr(lanes.jobs, "read_all", lambda: [(record["id"], record)])
    assert lanes.main(["advance"]) == 0
    assert machine.log_lines() == []
    assert machine.park_reason("alpha") is None


def test_launcher_missing_tmux_refuses_without_park(machine: Machine) -> None:
    worktree = machine.worktree("alpha")
    machine.add_lane("alpha", worktree)
    plant_instruction("alpha", worktree, "review")
    (worktree / "scripts/jobs.py").write_text('import sys\nprint("tmux missing", file=sys.stderr)\nsys.exit(2)\n')
    assert lanes.main(["advance"]) == 1
    assert machine.park_reason("alpha") is None
    assert machine.log_lines() == []


def test_f3_release_loop_is_refused(machine: Machine) -> None:
    assert "release-loop" not in lanes.load_config(REAL_ROOT).allowed
    alpha = machine.worktree("alpha")
    machine.add_lane("alpha", alpha)
    record = next_step.build("alpha", "review", "test", NOW)
    record["verb"] = "release-loop"
    write_raw_instruction("alpha", alpha, json.dumps(record).encode())
    assert lanes.main(["advance"]) == 1
    assert machine.log_lines() == []
    assert machine.park_reason("alpha")


def test_prepare_loop_success_holds_the_lane_with_the_report_id(machine: Machine) -> None:
    worktree = machine.worktree("alpha")
    machine.add_lane("alpha", worktree)
    plant_instruction("alpha", worktree, "prepare-loop")
    receipt = lanes.record_dir("alpha", worktree) / "availability.json"
    receipt.write_text(json.dumps({"report_id": "a" * 64}), encoding="utf-8")
    assert lanes.main(["advance", "alpha"]) == 0
    reason = machine.park_reason("alpha")
    assert reason and "a" * 64 in reason and str(receipt) in reason
    assert lanes.main(["advance", "alpha"]) == 0
    assert len(machine.log_lines()) == 1


def test_acknowledged_report_starts_review_loop(machine: Machine) -> None:
    worktree = machine.worktree("alpha")
    machine.add_lane("alpha", worktree)
    plant_instruction("alpha", worktree, "prepare-loop")
    receipt = lanes.record_dir("alpha", worktree) / "availability.json"
    receipt.write_text(json.dumps({"report_id": "b" * 64}), encoding="utf-8")
    assert lanes.main(["advance", "alpha"]) == 0
    before = machine.lanes_file()
    try:
        result = lanes.main(["acknowledge", "alpha", "wrong"])
    except SystemExit:
        pytest.fail("acknowledgement command must refuse a wrong id without exiting")
    assert result == 2
    assert machine.lanes_file() == before
    assert lanes.main(["acknowledge", "alpha", "b" * 64]) == 0
    assert lanes.main(["advance", "alpha"]) == 0
    assert machine.log_lines()[1]["argv"][1:] == ["review-loop", "alpha", "--availability-reported", "b" * 64]


def test_launcher_refusal_keeps_the_acknowledged_report(machine: Machine) -> None:
    worktree = machine.worktree("alpha")
    machine.add_lane("alpha", worktree)
    plant_instruction("alpha", worktree, "prepare-loop")
    report_id = "c" * 64
    receipt = lanes.record_dir("alpha", worktree) / "availability.json"
    receipt.write_text(json.dumps({"report_id": report_id}), encoding="utf-8")
    assert lanes.main(["advance", "alpha"]) == 0
    assert lanes.main(["acknowledge", "alpha", report_id]) == 0
    launcher = worktree / "scripts/jobs.py"
    original = launcher.read_text()
    launcher.write_text("import sys\nsys.exit(2)\n")
    assert lanes.main(["advance", "alpha"]) == 1
    assert machine.park_reason("alpha") is None
    launcher.write_text(original)
    assert lanes.main(["advance", "alpha"]) == 0
    assert machine.log_lines()[1]["argv"][1:] == ["review-loop", "alpha", "--availability-reported", report_id]
