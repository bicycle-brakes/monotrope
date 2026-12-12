"""The local lane driver: it starts the runner's named next step (bead coding-harness-z40g).

`python3 scripts/lanes.py advance` works the machine-local lanes file
(`${XDG_STATE_HOME:-~/.local/state}/coding-harness/lanes.json`) lane by lane, in file order: it
reads the schema-validated next-step instruction (`next.json` beside the runner's loop record,
change `ladder-next-step`) and starts the lane worktree's own `scripts/stage2.py` through the detached job launcher. The driver never decides the next step; the runner stays the one decider (ADR
0021's lane-driver amendment, effective with the merge of this change).

Its stops, decided in the change's `decisions.md`: a failed or signalled step, a hand step, an
invalid instruction and an invalid worktree park the lane with its reason until `clear` lifts the
mark; a runner refusal (exit 2) stops the lane for this call without a mark; a parked, contended
or removed lane, a missing instruction and a used instruction are nothing to do. Exit 0 when every
selected lane advanced or had nothing to do, 1 when any lane stopped, 2 when the call was refused.

Before starting a step, the driver checks detached job records for an active job of the lane.

The driver writes nothing but the lanes file, its locks and the detached jobs it starts: no
document lifecycle field is its own write (Q-5). The subcommands `add`, `remove`, `clear` and
`hold` are the sole writers of operator changes, under the same locks as `advance` (Q-22); the
file is never edited by hand.
"""

from __future__ import annotations

import argparse
import contextlib
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from pathlib import Path

import venv_guard  # noqa: F401 — before this module's PyYAML import
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

import jobs  # noqa: E402
import next_step  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent

SCHEMA_PATH = Path(__file__).resolve().parent / "lanes_schema.json"
CONFIG_NAME = "lane-driver.yaml"
FILE_NAME = "lanes.json"
LOCK_NAME = "lanes.lock"
LANE_LOCK_PREFIX = "lanes-"

DEFAULT_PER_LANE_LIMIT = 2
PER_LANE_LOW, PER_LANE_HIGH = 1, 5
DEFAULT_ALL_STEPS_LIMIT = 6
ALL_STEPS_LOW, ALL_STEPS_HIGH = 1, 20

ADVANCED = "advanced"
NOTHING_TO_DO = "nothing to do"
STOPPED = "stopped"


class Refused(Exception):
    """The call cannot act; nothing has started (exit 2, spec criterion 17)."""


@dataclass(frozen=True)
class Config:
    """The validated central setting of `lane-driver.yaml` (plan step 3)."""

    allowed: frozenset[str]
    counted: frozenset[str]
    per_lane_limit: int
    all_steps_limit: int


@dataclass(frozen=True)
class Instruction:
    """One valid instruction of `next.json`, with the file content it was read from.

    The content is the used-test of criterion 21: when it is unchanged after the step, the
    instruction was used and the lane ends for this call.
    """

    verb: str
    change: str
    row_ids: list[str]
    content: bytes


# --- the machine-local state: one lanes file, one write lock, one lock per lane ----------


def state_dir() -> Path:
    """The machine-local state directory, read at call time like the runner's record base."""
    state = os.environ.get("XDG_STATE_HOME")
    return (Path(state) if state else Path.home() / ".local" / "state") / "coding-harness"


def lanes_path() -> Path:
    """The one lanes file of this machine (spec criterion 1; decisions Q-20)."""
    return state_dir() / FILE_NAME


def file_lock_path() -> Path:
    """The write lock of the lanes file; every writer of every subcommand takes it (Q-14, Q-22)."""
    return state_dir() / LOCK_NAME


def lane_lock_path(change: str) -> Path:
    """The lock of one lane, held for the whole of its turn (spec criterion 24; Q-14)."""
    return state_dir() / f"{LANE_LOCK_PREFIX}{change}.lock"


def record_dir(change: str, worktree: Path) -> Path:
    """The runner's loop record for `change` in `worktree` — the key `stage2.record_dir` builds.

    The formula is pinned to the runner's own by `tests/test_lanes.py` against `stage2.record_dir`;
    the driver neither imports the runner (Q-2: a separate module) nor guesses the key (Q-11: the
    record's key carries the digest of the resolved worktree root).
    """
    digest = hashlib.sha256(str(worktree.resolve()).encode("utf-8")).hexdigest()[:8]
    return state_dir() / "stage2" / f"{change}@{digest}"


def check_name(change: str) -> None:
    """The runner's own change-name rule (`stage2.folder_of`): one plain folder name.

    Every entry's name passes through here, so a hand-planted name cannot steer a lock path or a
    record path out of the state directory (DL-A-9 of the deep review).
    """
    if not change or "/" in change or change in {".", ".."}:
        raise Refused("Name the change: a single folder name under plans/changes/.")


@contextlib.contextmanager
def holding_file_lock() -> Iterator[None]:
    """Serialize every read-modify-write of the lanes file; the lock dies with its descriptor."""
    path = file_lock_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(path, os.O_CREAT | os.O_RDWR)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        yield
    finally:
        os.close(descriptor)


@contextlib.contextmanager
def holding_lane(change: str, *, block: bool = False) -> Iterator[bool]:
    """Take the lane's lock; yield whether it was won (spec criteria 24 and 29; Q-17).

    `advance` tries without blocking and skips a contended lane. The operator subcommands block:
    they wait until a running lane turn ends, so a hold or a removal can never land between two
    steps of one turn that would not reread it (finding F-1). A descriptor dies with its process,
    so a crashed call leaves no lock behind to break the next.
    """
    path = lane_lock_path(change)
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(path, os.O_CREAT | os.O_RDWR)
    try:
        if block:
            fcntl.flock(descriptor, fcntl.LOCK_EX)
            won = True
        else:
            try:
                fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
                won = True
            except OSError:
                won = False  # another advance call works the lane
        yield won
    finally:
        os.close(descriptor)


def update_lane(change: str, change_to: Callable[[list[dict]], list[dict]]) -> list[dict]:
    """An operator write of one lane: under the lane's lock first, then the file lock (spec criterion 29).

    The order is `advance`'s own (lane lock, then file lock for each write), so the two never deadlock.
    """
    with holding_lane(change, block=True):
        return update_entries(change_to)


def load_schema() -> dict:
    """The declared lanes schema, read fresh from its file."""
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def problems_of(entries: object) -> list[str]:
    """Why `entries` is no valid lanes file, each naming its place.

    The declaration is validated with the next-step validator's generic half: one schema engine for
    both declarations (Q-20; plan step 1).
    """
    return next_step.problems_against(entries, load_schema())


def read_entries() -> list[dict]:
    """The lanes file's entries in file order; a missing file is an empty list (Q-24).

    An existing file that cannot be read or parsed, that does not satisfy its declaration, that
    names one change twice, or whose entry name is no change name is refused before any step
    starts (spec criteria 1 and 3).
    """
    path = lanes_path()
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    except OSError as error:
        raise Refused(f"{path} cannot be read ({error}).") from error
    except UnicodeDecodeError as error:
        raise Refused(f"{path} is not valid UTF-8 ({error}).") from error
    try:
        entries = json.loads(text)
    except ValueError as error:
        raise Refused(f"{path} is not valid JSON ({error}).") from error
    problems = problems_of(entries)
    if problems:
        raise Refused(f"{path} does not satisfy its declaration: {'; '.join(problems)}")
    for entry in entries:
        check_name(entry["change"])
    changes = [entry["change"] for entry in entries]
    duplicates = sorted({change for change in changes if changes.count(change) > 1})
    if duplicates:
        raise Refused(f"{path} names {', '.join(duplicates)} more than once.")
    return entries


def store_entries(entries: list[dict]) -> None:
    """Replace the lanes file whole; the caller holds the file lock (spec criterion 25).

    The replacement is atomic (`Path.replace`): a concurrent reader sees the old or the new file,
    never a partial one, and a failed write leaves the file as it was.
    """
    path = lanes_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(prefix=f".{FILE_NAME}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write(json.dumps(entries, indent=2) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        Path(temporary).replace(path)
    except BaseException:
        with contextlib.suppress(OSError):
            Path(temporary).unlink()
        raise


def update_entries(change_to: Callable[[list[dict]], list[dict]]) -> list[dict]:
    """Read, change and replace the lanes file in one locked step, preserving concurrent updates.

    The lock is taken before the read and released after the replace, so two writers cannot lose
    one another's mark (spec criteria 25 and 29): every writer re-reads the file under the lock and
    builds on what the other wrote, never on a stale snapshot. The change function may raise
    `Refused`; the context manager releases the lock and the file stays as it was.
    """
    with holding_file_lock():
        updated = change_to(read_entries())
        store_entries(updated)
        return updated


def find_entry(change: str) -> dict | None:
    """The lane's current entry, read fresh; None when it is gone (spec criterion 35)."""
    for entry in read_entries():
        if entry["change"] == change:
            return entry
    return None


def park(change: str, reason: str) -> None:
    """Set the lane's park mark under the file lock; a concurrent writer's own mark survives.

    An entry removed while this call ran holds no mark any more: there is no lane left to mark.
    """

    def set_mark(entries: list[dict]) -> list[dict]:
        for entry in entries:
            if entry["change"] == change:
                entry["park_reason"] = reason
                break
        return entries

    update_entries(set_mark)


# --- the central setting ---------------------------------------------------------------


def _known_verbs() -> frozenset[str]:
    """The runner's own verb registry: the one list of what a step can be (house rule 9)."""
    import stage2  # imported lazily: the operator subcommands never pay for it

    return frozenset(stage2.VERBS)


def _verb_list(setting: dict, key: str) -> list[str]:
    value = setting.get(key)
    if not isinstance(value, list) or not all(isinstance(item, str) and item for item in value):
        raise Refused(f"{CONFIG_NAME}: `{key}` must be a list of runner verbs.")
    return value


def _limit(setting: dict, key: str, default: int, low: int, high: int) -> int:
    value = setting.get(key, default)
    if isinstance(value, bool) or not isinstance(value, int) or not low <= value <= high:
        raise Refused(f"{CONFIG_NAME}: `{key}` must be an integer from {low} through {high}.")
    return value


def load_config(root: Path) -> Config:
    """Read and validate the central setting before any step starts (plan step 3).

    Absent or malformed verb lists, unknown runner verbs, a counted list outside the allow list
    and an out-of-range limit refuse the call (spec criteria 12, 27, 33). The verify-bearing
    limit defaults to two when its key is absent (Q-10, criterion 11); the all-step limit to six
    (Q-22, criterion 32).
    """
    path = root / CONFIG_NAME
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        raise Refused(f"{path} cannot be read ({error}); no step starts.") from error
    try:
        setting = yaml.safe_load(text)
    except yaml.YAMLError as error:
        raise Refused(f"{path} is not valid YAML ({error}); no step starts.") from error
    if not isinstance(setting, dict):
        raise Refused(f"{path} must hold a mapping of settings; no step starts.")
    known = _known_verbs()
    allowed = _verb_list(setting, "allowed")
    counted = _verb_list(setting, "counted")
    unknown = sorted((set(allowed) | set(counted)) - known)
    if unknown:
        raise Refused(f"{path} names no verb of this runner: {', '.join(unknown)}.")
    outside = sorted(set(counted) - set(allowed))
    if outside:
        raise Refused(f"{path} counts verbs the allow list does not allow: {', '.join(outside)}.")
    return Config(
        allowed=frozenset(allowed),
        counted=frozenset(counted),
        per_lane_limit=_limit(setting, "per_lane_limit", DEFAULT_PER_LANE_LIMIT, PER_LANE_LOW, PER_LANE_HIGH),
        all_steps_limit=_limit(setting, "all_steps_limit", DEFAULT_ALL_STEPS_LIMIT, ALL_STEPS_LOW, ALL_STEPS_HIGH),
    )


# --- the lane's inputs: its worktree and its instruction --------------------------------


def common_dir_of(path: Path) -> str | None:
    """The repository's shared git directory, or None when `path` is no checkout of one."""
    git = shutil.which("git")
    if git is None:
        return None
    try:
        completed = subprocess.run(
            [git, "-C", os.fspath(path), "rev-parse", "--path-format=absolute", "--git-common-dir"],
            capture_output=True,
            text=True,
            check=True,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    answer = completed.stdout.strip()
    return answer or None


def worktree_problem(worktree: Path, own_common: str) -> str | None:
    """Why the entry's worktree cannot host a step, or None (Q-15: strict, lane-local).

    The path must exist, hold the runner and belong to this repository: linked worktrees share the
    repository's common git directory, a removed path and a foreign checkout do not.
    """
    if not worktree.is_absolute():
        return f"the worktree path is not absolute ({worktree})"
    if not worktree.is_dir():
        return f"the worktree path does not exist ({worktree})"
    runner = worktree / "scripts" / "stage2.py"
    if not runner.is_file():
        return f"the worktree holds no runner ({runner})"
    common = common_dir_of(worktree)
    if common is None:
        return f"the worktree is no checkout of a repository ({worktree})"
    if common != own_common:
        return f"the worktree belongs to another repository ({worktree})"
    return None


def read_instruction(change: str, worktree: Path) -> tuple[Instruction | None, list[str]]:
    """The lane's instruction and why it is no valid step, or `(None, [])` when there is none.

    A missing `next.json` is the empty outcome (Q-13, criterion 20). An unreadable, schema-invalid
    or foreign-named instruction is problems (spec criterion 6); the instruction is read only from
    `next.json` beside the loop record, never from `loop.md` (Q-20).
    """
    path = record_dir(change, worktree) / next_step.FILE_NAME
    try:
        content = path.read_bytes()
    except FileNotFoundError:
        return None, []
    except OSError as error:
        return None, [f"the instruction cannot be read ({error})."]
    try:
        record = json.loads(content)
    except ValueError as error:
        return None, [f"the instruction is not valid JSON ({error})."]
    problems = next_step.problems_of(record)
    if problems:
        return None, [f"the instruction satisfies no version-1 next-step contract: {'; '.join(problems)}"]
    if record["change"] != change:
        return None, [f"the instruction names change {record['change']}, not this lane's {change}."]
    instruction = Instruction(
        verb=str(record["verb"]),
        change=str(record["change"]),
        row_ids=[str(row) for row in record["row_ids"]],
        content=content,
    )
    return instruction, []


def instruction_problem(instruction: Instruction, config: Config) -> str | None:
    """Why the driver must not start this instruction, or None (spec criteria 6, 13; Q-12)."""
    if instruction.verb == "hand":
        rows = ", ".join(instruction.row_ids) or "no rows named"
        return f"the instruction asks for a hand action on held rows ({rows}); a person decides."
    if instruction.verb not in config.allowed:
        return f"the instruction names {instruction.verb}, which the allow list does not allow."
    return None


def step_failure_reason(code: int) -> str:
    """The failed-step reason of a child that neither succeeded nor refused (spec criterion 36)."""
    if code < 0:
        return f"the step was killed by signal {-code}."
    if code >= 128:
        return f"the step ended with exit code {code} (128 plus a signal number)."
    return f"the step failed with exit code {code}."


LAUNCH_REFUSED = 256  # Distinct from a recorded runner exit or a signal.


def start_step(worktree: Path, instruction: Instruction, report_id: str | None = None) -> int:
    """Launch the lane's runner as a detached job and wait for its recorded outcome."""
    command = [sys.executable, os.fspath(worktree / "scripts" / "stage2.py"), instruction.verb, instruction.change]
    if report_id is not None:
        command.extend(["--availability-reported", report_id])
    try:
        launched = subprocess.run(
            [sys.executable, os.fspath(worktree / "scripts" / "jobs.py"), "start", "--", *command],
            cwd=os.fspath(worktree),
            capture_output=True,
            text=True,
            check=False,
        )
        if launched.returncode != 0:
            print(f"job launch failed: {launched.stdout}{launched.stderr}", file=sys.stderr)
            return LAUNCH_REFUSED if launched.returncode == 2 else 1
        lines = launched.stdout.splitlines()
        ids = [line.removeprefix("started ") for line in lines if line.startswith("started ")]
        if len(ids) != 1 or not jobs.ID_RE.fullmatch(ids[0]):
            print("job launcher returned no valid job id", file=sys.stderr)
            return 1
        path = jobs.state_dir() / f"{ids[0]}.json"
        while True:
            record = jobs.read_record(path)
            state = jobs.effective_state(record)
            if state == "finished":
                outcome = record["exit"]
                if isinstance(outcome, str) and outcome.startswith("signal "):
                    return -int(outcome.removeprefix("signal "))
                return int(outcome)
            if state not in ("starting", "running"):
                print(f"job {ids[0]} is {state}", file=sys.stderr)
                return 1
            time.sleep(0.1)
    except (OSError, jobs.JobError, ValueError, TypeError) as error:
        print(f"job launch or record failed: {error}", file=sys.stderr)
        return 1


# --- the lane's turn -------------------------------------------------------------------


def park_and_stop(change: str, reason: str) -> str:
    """Record the park mark and report the stop (spec criteria 14 and 16)."""
    park(change, reason)
    print(f"lane {change}: stopped - {reason}", file=sys.stderr)
    return STOPPED


def next_instruction(change: str, worktree: Path, started: Instruction) -> tuple[Instruction | None, list[str]]:
    """The instruction a successful step left, or `(None, [])` when the lane has nothing more.

    A missing file is the step's consumed instruction (Q-13); byte-identical content is the used
    instruction, which must not start again (spec criterion 21). Whoever sees the case says so on
    standard error.
    """
    instruction, problems = read_instruction(change, worktree)
    if problems or (instruction is not None and instruction.content != started.content):
        return instruction, problems
    if instruction is None:
        print(f"lane {change}: the step consumed its instruction - nothing more to do.", file=sys.stderr)
    else:
        print(
            f"lane {change}: the instruction is unchanged after the step - used up, nothing more this call.",
            file=sys.stderr,
        )
    return None, []


def drive(change: str, worktree: Path, config: Config, report_id: str | None = None) -> str:
    """Start the lane's steps one after another, until a stop, a limit or a used instruction ends it.

    A successful step counts toward both limits; when either is reached the lane ends as advanced
    before the instruction that step left is read (spec criterion 10; Q-23). Below the limits a
    missing instruction ends the lane as advanced (the step consumed it), an unchanged one as used
    (criterion 21), and a fresh one is judged like the first.
    """
    steps = 0
    counted = 0
    for job_id, record in jobs.read_all():
        if record is None:
            print(f"lane {change}: job {job_id} is unreadable; stopped without starting a step.", file=sys.stderr)
            return STOPPED
        command = record["command"]
        if (
            jobs.effective_state(record) in ("starting", "running")
            and Path(record["cwd"]).resolve() == worktree.resolve()
            and len(command) >= 4
            and Path(command[1]).name == "stage2.py"
            and command[3] == change
        ):
            print(f"lane {change}: job {job_id} is already running - skipped.", file=sys.stderr)
            return NOTHING_TO_DO
    instruction, problems = read_instruction(change, worktree)
    if problems:
        return park_and_stop(change, problems[0])
    if instruction is None:
        print(f"lane {change}: no next-step instruction - nothing to do.", file=sys.stderr)
        return NOTHING_TO_DO
    if report_id is not None:
        if instruction.verb != "prepare-loop" or "review-loop" not in config.allowed:
            return park_and_stop(
                change, "the acknowledged preparation instruction changed or review-loop is disallowed."
            )
        instruction = Instruction("review-loop", change, [], instruction.content)
    while True:
        refusal = instruction_problem(instruction, config)
        if refusal is not None:
            return park_and_stop(change, refusal)
        code = (
            start_step(worktree, instruction, report_id) if report_id is not None else start_step(worktree, instruction)
        )
        if report_id is not None and code != LAUNCH_REFUSED:

            def consume_ack(entries: list[dict]) -> list[dict]:
                for entry in entries:
                    if entry["change"] == change:
                        entry.pop("acknowledged_report_id", None)
                return entries

            update_entries(consume_ack)
            report_id = None
        if code == 3 and instruction.verb == "review-loop":
            return ADVANCED
        if code in (2, LAUNCH_REFUSED):
            print(
                f"lane {change}: stopped - the runner refused {instruction.verb} {change} (exit 2);"
                " stopped for this call, no park mark.",
                file=sys.stderr,
            )
            return STOPPED
        if code != 0:
            return park_and_stop(change, step_failure_reason(code))
        if instruction.verb == "prepare-loop":
            path = record_dir(change, worktree) / "availability.json"
            try:
                token = json.loads(path.read_text(encoding="utf-8"))["report_id"]
                if (
                    not isinstance(token, str)
                    or not token
                    or any(c not in "0123456789abcdef" for c in token)
                    or len(token) != 64
                ):
                    raise ValueError("invalid report id")
            except (OSError, ValueError, KeyError, TypeError) as error:
                return park_and_stop(change, f"the availability report cannot be read ({error}).")

            def hold_report(entries: list[dict], token: str = token, path: Path = path) -> list[dict]:
                for entry in entries:
                    if entry["change"] == change:
                        entry["report_id"] = token
                        entry["park_reason"] = f"Report availability {token} from {path}, then acknowledge it."
                return entries

            update_entries(hold_report)
            print(f"lane {change}: held - report availability {token} from {path}.", file=sys.stderr)
            return NOTHING_TO_DO
        steps += 1
        if instruction.verb in config.counted:
            counted += 1
        if counted >= config.per_lane_limit or steps >= config.all_steps_limit:
            return ADVANCED
        instruction, problems = next_instruction(change, worktree, instruction)
        if problems:
            return park_and_stop(change, problems[0])
        if instruction is None:
            return ADVANCED


def advance_lane(change: str, config: Config, own_common: str) -> str:
    """One lane's turn: reread it under its lock, then start the steps its instruction names.

    The entry and its park mark are read again under the lane's lock when the turn comes, not only
    at call start (Q-25, criterion 35); a lane another call holds, one that was removed and one
    that is parked are skipped as nothing to do, each with its reason on standard error (Q-17,
    criteria 22 and 24).
    """
    with holding_lane(change) as won:
        if not won:
            print(
                f"lane {change}: another advance call holds the lane's lock - skipped as nothing to do.",
                file=sys.stderr,
            )
            return NOTHING_TO_DO
        current = find_entry(change)
        if current is None:
            print(
                f"lane {change}: the entry was removed while this call ran - skipped as nothing to do.",
                file=sys.stderr,
            )
            return NOTHING_TO_DO
        if current.get("park_reason"):
            print(
                f"lane {change}: parked ({current['park_reason']}) - skipped as nothing to do.",
                file=sys.stderr,
            )
            return NOTHING_TO_DO
        problem = worktree_problem(Path(current["worktree"]), own_common)
        if problem is not None:
            return park_and_stop(change, problem)
        return drive(change, Path(current["worktree"]), config, current.get("acknowledged_report_id"))


def advance_command(target: str) -> int:
    """Start the selected lanes' steps (spec criteria 1-3, 15, 17)."""
    if target:
        check_name(target)
    config = load_config(REPO_ROOT)
    own_common = common_dir_of(REPO_ROOT)
    if own_common is None:
        raise Refused("this checkout's repository cannot be identified (git found no common directory).")
    entries = read_entries()
    if target:
        selected = [entry for entry in entries if entry["change"] == target]
        if not selected:
            raise Refused(f"{target} is not listed in {lanes_path()}.")
    else:
        selected = entries
    stopped = False
    for entry in selected:
        if advance_lane(entry["change"], config, own_common) == STOPPED:
            stopped = True
    return 1 if stopped else 0


# --- the operator subcommands: the sole writers of lane membership (Q-22) ---------------


def add_command(change: str, worktree: Path) -> int:
    """List a lane: its change and its worktree (spec criterion 29).

    The check here is one of form: a plain change name and an absolute path. Whether the checkout
    can host a step is `advance`'s own, lane-local check (criterion 26) — an entry may be listed
    as its worktree is still being prepared, and one whose worktree went away parks its lane
    instead of silently running elsewhere.
    """
    check_name(change)
    if not worktree.is_absolute():
        raise Refused(f"the worktree path must be absolute, not {worktree}.")

    def insert(entries: list[dict]) -> list[dict]:
        if any(entry["change"] == change for entry in entries):
            raise Refused(f"{change} is already listed in {lanes_path()}.")
        return [*entries, {"change": change, "worktree": os.fspath(worktree)}]

    update_lane(change, insert)
    print(f"lane {change}: added ({worktree}).")
    return 0


def remove_command(change: str) -> int:
    """Drop a lane's entry; the night routine removes it before the worktree goes (criterion 30)."""
    check_name(change)

    def drop(entries: list[dict]) -> list[dict]:
        if not any(entry["change"] == change for entry in entries):
            raise Refused(f"{change} is not listed in {lanes_path()}.")
        return [entry for entry in entries if entry["change"] != change]

    update_lane(change, drop)
    print(f"lane {change}: removed.")
    return 0


def clear_command(change: str) -> int:
    """Remove the lane's park or hold mark; advance works it again (spec criterion 14)."""
    check_name(change)

    def unmark(entries: list[dict]) -> list[dict]:
        found = False
        cleared: list[dict] = []
        for entry in entries:
            if entry["change"] == change:
                found = True
                cleared.append(
                    {
                        key: value
                        for key, value in entry.items()
                        if key not in {"park_reason", "report_id", "acknowledged_report_id"}
                    }
                )
            else:
                cleared.append(entry)
        if not found:
            raise Refused(f"{change} is not listed in {lanes_path()}.")
        return cleared

    update_lane(change, unmark)
    print(f"lane {change}: clear.")
    return 0


def hold_command(change: str, reason: str) -> int:
    """Hold the lane back with a reason; advance skips it until `clear` (Q-22, criterion 22)."""
    check_name(change)
    if not reason.strip():
        raise Refused("hold needs the reason: what keeps this lane back.")

    def mark(entries: list[dict]) -> list[dict]:
        found = False
        for entry in entries:
            if entry["change"] == change:
                found = True
                entry["park_reason"] = reason.strip()
        if not found:
            raise Refused(f"{change} is not listed in {lanes_path()}.")
        return entries

    update_lane(change, mark)
    print(f"lane {change}: held ({reason.strip()}).")
    return 0


def acknowledge_command(change: str, report_id: str) -> int:
    """Acknowledge exactly the held availability report under both lane locks."""
    check_name(change)

    def acknowledge(entries: list[dict]) -> list[dict]:
        for entry in entries:
            if entry["change"] == change and entry.get("park_reason") and entry.get("report_id") == report_id:
                entry.pop("park_reason")
                entry.pop("report_id")
                entry["acknowledged_report_id"] = report_id
                return entries
        raise Refused("the report id does not match the held lane.")

    update_lane(change, acknowledge)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0],
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    subparsers = parser.add_subparsers(dest="subcommand", required=True, metavar="subcommand")
    advance = subparsers.add_parser("advance", help="start each selected lane's named next step")
    advance.add_argument("change", nargs="?", default="", help="advance only this listed lane")
    add = subparsers.add_parser("add", help="list a lane: its change and its worktree")
    add.add_argument("change", help="a single folder name under plans/changes/")
    add.add_argument("worktree", type=Path, help="the absolute path of the lane's checkout")
    remove = subparsers.add_parser("remove", help="drop a lane's entry; do this before its worktree goes")
    remove.add_argument("change")
    clear = subparsers.add_parser("clear", help="remove a lane's park or hold mark")
    clear.add_argument("change")
    hold = subparsers.add_parser("hold", help="hold a lane back with a reason; advance skips it until clear")
    hold.add_argument("change")
    hold.add_argument("reason", help="what keeps this lane back, as one quoted argument")
    acknowledge = subparsers.add_parser("acknowledge", help="acknowledge a held availability report")
    acknowledge.add_argument("change")
    acknowledge.add_argument("report_id")
    args = parser.parse_args(argv)
    try:
        if args.subcommand == "advance":
            return advance_command(args.change)
        if args.subcommand == "add":
            return add_command(args.change, args.worktree)
        if args.subcommand == "remove":
            return remove_command(args.change)
        if args.subcommand == "clear":
            return clear_command(args.change)
        if args.subcommand == "acknowledge":
            return acknowledge_command(args.change, args.report_id)
        return hold_command(args.change, args.reason)
    except Refused as error:
        print(f"refused: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
