"""The shared writing-attempt lifecycle (bead coding-harness-s9r, ADR 0026 draft).

Every writing verb of the stage-2 runner starts its model through `run_attempts`
in this module: draft, implement and repair hand over their runner module and
attempt Context, and the module owns what surrounds the model call. An isolated
attempt (repair in the first pull request, draft and implement in the second)
runs in its own detached worktree beneath
`${XDG_STATE_HOME:-~/.local/state}/coding-harness/attempts/<repository-id>/<lane-digest>/<invocation-id>/`,
linked to the lane's real Python environment and pinned Pi, which are made
read-only for the attempt and checksummed around it. A failed attempt is saved
under `refs/stage2/attempts/<change>/<lane-digest>/<invocation-id>/` and the
next declared route starts from that saved state applied as uncommitted changes
by a three-way merge; a leak refusal never falls back, and a runner-internal
failure (a moved lane, a merge conflict, an ineffective recovery, tampering)
stops the whole run. Machine state - attempt records, process locks and the
saved-state index - is schema-validated JSON beside the worktrees, never inside
a lane or an attempt worktree.

Without isolation the same lifecycle keeps the invocation records, locks, lane
checks, environment checksums and the saved-state fall-through, and only skips
the separate worktree with its post-attempt lane comparison and read-only
protection (spec, criterion 19). The model policy, leak checks and endpoint
declarations stay in the runner module; this module starts no model itself.
"""

from __future__ import annotations

import contextlib
import dataclasses
import difflib
import hashlib
import json
import os
import random
import re
import signal
import stat
import subprocess
import tempfile
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

import yaml

ATTEMPTS_SUBDIR = ("coding-harness", "attempts")
REFS_ROOT = "refs/stage2/attempts"
PI_PACKAGE = "@earendil-works/pi-coding-agent"
RECORD_FILE = "record.json"
LOCK_FILE = "lock.json"
INDEX_FILE = "index.json"
RECORD_MESSAGE = "chore(stage2): commit runner records"
# The runner's own identity for state commits and saved attempts: a machine
# without a configured git user (a CI runner) saves as well.
IDENTITY = {
    "GIT_AUTHOR_NAME": "stage2 runner",
    "GIT_AUTHOR_EMAIL": "stage2@localhost",
    "GIT_COMMITTER_NAME": "stage2 runner",
    "GIT_COMMITTER_EMAIL": "stage2@localhost",
}


# -- failures -----------------------------------------------------------------


class AttemptStop(Exception):
    """A runner-internal failure: the whole run stops without a fallback (spec, criterion 13)."""


# -- identity and paths -------------------------------------------------------


def state_home(override: Path | str | None = None) -> Path:
    """The attempts state root: `$XDG_STATE_HOME` or `~/.local/state` (Q-11)."""
    if override is not None:
        return Path(override)
    env = os.environ.get("XDG_STATE_HOME")
    return Path(env) if env else Path.home() / ".local" / "state"


def attempts_root(override: Path | str | None = None) -> Path:
    """`<state>/coding-harness/attempts/`, the one root every attempt worktree lives under (Q-39)."""
    return state_home(override).joinpath(*ATTEMPTS_SUBDIR)


def common_git_dir(root: Path) -> Path:
    """The repository's real common Git directory - the repository's identity anchor (Q-47)."""
    out = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    return Path(out.strip())


def digest_of(path: Path) -> str:
    """The 16-character identity digest of a real path."""
    return hashlib.sha256(str(Path(path).resolve()).encode("utf-8")).hexdigest()[:16]


def repository_id(root: Path) -> str:
    """The repository id, derived from the real path of the common Git directory (Q-47)."""
    return digest_of(common_git_dir(root))


def lane_digest(lane: Path) -> str:
    """The lane digest, derived from the real path of the lane's top level (Q-47)."""
    return digest_of(lane)


def invocation_id() -> str:
    """One id per runner invocation: a UTC stamp and six random hex characters."""
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%S")
    return f"{stamp}-{os.urandom(2).hex()}{random.randrange(0, 65536):04x}"


def attempt_base_dir(root: Path, lane: Path, invocation: str, *, state_override: Path | None = None) -> Path:
    """`attempts/<repository-id>/<lane-digest>/<invocation-id>/` for this lane (criteria 4 and 39)."""
    return attempts_root(state_override) / repository_id(root) / lane_digest(lane) / invocation


def saved_ref(change: str, lane: Path, invocation: str, attempt: int) -> str:
    """The attempt ref key: change, lane digest and invocation id (criteria 14, 28, 37, 39)."""
    return f"{REFS_ROOT}/{change}/{lane_digest(lane)}/{invocation}/attempt-{attempt}"


def ref_attempt_number(ref: str) -> int:
    """The attempt number a ref key carries; 0 when the key names none."""
    tail = ref.rsplit("attempt-", 1)[-1]
    return int(tail) if tail.isdigit() else 0


def ref_matches_invocation(ref: str, change: str, lane: Path, invocation: str) -> bool:
    """Whether a ref key belongs to this change, lane and invocation (criterion 35)."""
    return ref == saved_ref(change, lane, invocation, ref_attempt_number(ref))


# -- git ----------------------------------------------------------------------


def _git(root: Path, *args: str, env: dict | None = None, stdin: bytes | None = None) -> str:
    """One git call in `root`; a failure is a runner-internal failure and stops the run."""
    process_env = {**os.environ, **IDENTITY, **(env or {})}
    done = subprocess.run(
        ["git", *args],
        cwd=str(root),
        env=process_env,
        input=stdin,
        capture_output=True,
        check=False,
    )
    if done.returncode != 0:
        raise AttemptStop(f"git {' '.join(args)} failed in {root}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout.decode("utf-8", "replace")


def _git_ok(root: Path, *args: str, env: dict | None = None, stdin: bytes | None = None) -> bool:
    """One git call whose failure is an answer, not a stop."""
    process_env = {**os.environ, **IDENTITY, **(env or {})}
    done = subprocess.run(
        ["git", *args],
        cwd=str(root),
        env=process_env,
        input=stdin,
        capture_output=True,
        check=False,
    )
    return done.returncode == 0


# -- validated JSON state (criteria 21, 30, Q-30) ------------------------------

RECORD_SCHEMA = {
    "required": [
        "invocation",
        "change",
        "verb",
        "route",
        "attempt",
        "pinned",
        "worktree",
        "repository_root",
        "lane",
        "venv",
        "pi",
        "runner_pgid",
        "runner_start",
        "model_pgid",
        "model_start",
        "checksum",
        "isolate",
        "state",
    ],
    "types": {
        "invocation": str,
        "change": str,
        "verb": str,
        "route": str,
        "attempt": int,
        "pinned": str,
        "worktree": str,
        "repository_root": str,
        "lane": str,
        "venv": str,
        "pi": str,
        "checksum": str,
        "state": str,
        "isolate": bool,
    },
}
LOCK_SCHEMA = {"required": ["pid", "start", "pgid"], "types": {"pid": int, "start": str, "pgid": int}}
INDEX_SCHEMA = {"required": ["change", "attempts"], "types": {"change": str, "attempts": dict}}


def validate_state(data: object, schema: dict) -> bool:
    """Whether `data` carries every required field with the schema's type (criterion 21)."""
    if not isinstance(data, dict):
        return False
    for name in schema["required"]:
        if name not in data:
            return False
        expected = schema["types"].get(name)
        if expected is not None and not isinstance(data[name], expected):
            return False
    return True


def dump_state(path: Path, data: dict, schema: dict) -> None:
    """Write one validated JSON state file, atomically; refuse unvalidated data (criterion 21)."""
    if not validate_state(data, schema):
        raise AttemptStop(f"refusing to write invalid state to {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(data, sort_keys=True, indent=1) + "\n", encoding="utf-8")
    temporary.replace(path)


def load_state(path: Path, schema: dict) -> dict | None:
    """Read one JSON state file; malformed or incomplete state reads as None (criterion 21)."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return None
    return data if validate_state(data, schema) else None


def write_record(directory: Path, record: dict) -> None:
    """Write the attempt record of one attempt (criterion 6)."""
    dump_state(directory / RECORD_FILE, record, RECORD_SCHEMA)


def read_record(directory: Path) -> dict | None:
    """The attempt record, or None when it is missing or malformed (criterion 21)."""
    return load_state(directory / RECORD_FILE, RECORD_SCHEMA)


def write_lock(directory: Path, *, pid: int, start: str, pgid: int) -> dict:
    """Write the process lock: id, start time and process group (criteria 6 and 7)."""
    lock = {"pid": pid, "start": start, "pgid": pgid}
    dump_state(directory / LOCK_FILE, lock, LOCK_SCHEMA)
    return lock


def read_lock(directory: Path) -> dict | None:
    """The lock of an attempt directory; malformed or missing counts as unlocked (Q-40)."""
    return load_state(directory / LOCK_FILE, LOCK_SCHEMA)


def write_index(directory: Path, index: dict) -> None:
    """Write the saved-state index mapping attempts to their refs and bases (criterion 21)."""
    dump_state(directory / INDEX_FILE, index, INDEX_SCHEMA)


def read_index(directory: Path) -> dict | None:
    """The saved-state index, or None when it is missing or malformed."""
    return load_state(directory / INDEX_FILE, INDEX_SCHEMA)


def record_index_entry(directory: Path, label: str, ref: str, base: str) -> None:
    """Add one attempt's saved ref and base to the index, keeping the rest."""
    index = read_index(directory) or {"change": "", "attempts": {}}
    index["attempts"][label] = {"ref": ref, "base": base}
    write_index(directory, index)


def index_entry(directory: Path, label: str) -> dict | None:
    """One attempt's `{ref, base}` index entry, or None."""
    index = read_index(directory)
    return None if index is None else index["attempts"].get(label)


def state_differences(base_dir: Path, record: dict, lock: dict, index: dict) -> list[str]:
    """The named differences between the in-memory state and what the disk holds (criterion 29).

    A changed or malformed lock counts as unlocked: it is reported and never
    removed (Q-40).
    """
    diffs: list[str] = []
    if read_record(base_dir) != record:
        diffs.append("the attempt record changed on disk")
    now_lock = read_lock(base_dir)
    if now_lock != lock:
        if now_lock is None:
            diffs.append("the process lock is missing or malformed; it counts as unlocked and stays in place")
        else:
            diffs.append("the process lock changed")
    if read_index(base_dir) != index:
        diffs.append("the saved-state index changed on disk")
    return diffs


# -- process identity (criteria 7, 37, Q-47) -----------------------------------


def process_start_time(pid: int) -> str | None:
    """A live process's start time as the platform states it; None when the process is gone.

    PID reuse is detected by comparing this value with the recorded one: a
    process is dead when its id and start time no longer match a live process.
    """
    proc = Path("/proc")
    if proc.is_dir():
        try:
            field = (proc / str(pid) / "stat").read_text(encoding="utf-8")
        except (OSError, ValueError):
            return None
        closing = field.rfind(")")
        parts = field[closing + 2 :].split()
        return f"{pid}@{parts[19]}" if len(parts) > 19 else None
    done = subprocess.run(["ps", "-o", "lstart=", "-p", str(pid)], capture_output=True, check=False)
    return done.stdout.decode("utf-8", "replace").strip() or None


def owner_alive(pid: int, start: str) -> bool:
    """Whether a recorded (pid, start time) still names the same live process (Q-29)."""
    return pid > 0 and process_start_time(pid) == start


def kill_process_group(pgid: int, start: str) -> bool:
    """End a surviving model process group identified by pgid and start time (criterion 37).

    The group is signalled only when its recorded start time still matches the
    live leader's, so an unrelated process is never ended after identity reuse.
    The runner's own process group is never signalled.
    """
    if pgid <= 0 or pgid == os.getpgid(0):
        return False
    if process_start_time(pgid) != start:
        return False
    try:
        os.killpg(pgid, signal.SIGTERM)
    except OSError:
        return False
    return True


# -- shared environment (criteria 8, 9, 10, 23, 25, Q-38, Q-42) -----------------


def resolve_environments(lane: Path) -> tuple[Path | None, Path | None]:
    """The lane's real `.venv` and pinned Pi directories, or None where either is absent."""
    venv = lane / ".venv"
    pi = lane / "tools" / "pi"
    return (venv if venv.is_dir() else None, pi if pi.is_dir() else None)


def env_excludes(lane: Path) -> list[str]:
    """The lane-relative environment paths excluded from save, restore and merge (Q-3).

    The links are the ignored installed trees: the lane's `.venv` and, for the pinned
    Pi, its `node_modules` - a worktree's checkout already holds the tracked Pi
    manifest files beside it.
    """
    excludes: list[str] = []
    venv, pi = resolve_environments(lane)
    if venv is not None:
        excludes.append(venv.relative_to(lane).as_posix())
    if pi is not None and (pi / "node_modules").is_dir():
        excludes.append((pi / "node_modules").relative_to(lane).as_posix())
    return excludes


def pi_installed_version(pi_dir: Path, package: str = PI_PACKAGE) -> str | None:
    """The installed Pi's own version from its package manifest, or None when absent."""
    manifest = pi_dir / "node_modules" / package / "package.json"
    try:
        said = json.loads(manifest.read_text(encoding="utf-8")).get("version")
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return None
    return said if isinstance(said, str) else None


def distinfo_versions(venv: Path) -> list[str]:
    """Every installed `name==version` pair of a virtualenv, sorted - never timestamps, never bytecode."""
    found: list[str] = []
    for metadata in sorted(venv.rglob("*.dist-info/METADATA")):
        try:
            lines = metadata.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        name = next((line[6:] for line in lines if line.startswith("Name: ")), None)
        version = next((line[9:] for line in lines if line.startswith("Version: ")), None)
        if name and version:
            found.append(f"{name}=={version}")
    return sorted(found)


def environment_checksum(venv: Path | None, pi: Path | None) -> str | None:
    """The reproducible checksum of installed package versions and the Pi version (Q-28).

    The checksum covers only what a rebuild reproduces exactly: the installed
    package list with versions and the Pi version - not timestamps, not
    bytecode, not file order.
    """
    if venv is None and pi is None:
        return None
    parts = ["\n".join(distinfo_versions(venv)) if venv is not None else "-"]
    parts.append((pi_installed_version(pi) or "-") if pi is not None else "-")
    return hashlib.sha256(("\x00".join(parts)).encode("utf-8")).hexdigest()


def require_environment(venv: Path | None, pi: Path | None, pinned: str | None) -> None:
    """Refuse an isolated attempt before the model call when a dependency is missing (criterion 23).

    An installed Pi whose version differs from the pin counts as missing. The
    refusal names the setup remedy for whichever dependency is absent.
    """
    missing = []
    if venv is None:
        missing.append("the lane's Python environment `.venv` is missing; set it up with `make venv`")
    if pi is None:
        missing.append("the pinned Pi `tools/pi` is missing; install it with `bash tools/pi/install.sh`")
    else:
        said = pi_installed_version(pi)
        if said is None or (pinned is not None and said != pinned):
            detail = f"the installed Pi {said} is not the pinned {pinned}" if said else "the pinned Pi `tools/pi` is missing"
            missing.append(f"{detail}; install it with `bash tools/pi/install.sh`")
    if missing:
        raise AttemptStop("; ".join(missing))


def _entries_without_links(top: Path) -> list[Path]:
    """Every entry under `top`, directories last, never following symlinks (Q-47)."""
    files: list[Path] = []
    directories: list[Path] = []
    for current, dir_names, file_names in os.walk(top, followlinks=False):
        base = Path(current)
        files.extend(base / name for name in file_names)
        directories.extend(base / name for name in dir_names)
    return files + directories


def make_read_only(path: Path) -> int:
    """Recursively clear the write bits of a real directory's entries, never following symlinks.

    Protection lands on the real directory's entries, never on the links an
    attempt worktree holds (Q-38). Returns the number of entries changed.
    """
    changed = 0
    for entry in _entries_without_links(path):
        if entry.is_symlink():
            continue
        with contextlib.suppress(OSError):
            mode = entry.lstat().st_mode
            cleared = mode & ~(stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH)
            if cleared != mode:
                entry.chmod(cleared)
                changed += 1
    return changed


def grant_owner_write(path: Path) -> int:
    """Recursively add the owner's write bit back, never following symlinks (criteria 25, 38)."""
    changed = 0
    for entry in _entries_without_links(path):
        if entry.is_symlink():
            continue
        with contextlib.suppress(OSError):
            mode = entry.lstat().st_mode
            restored = mode | stat.S_IWUSR
            if restored != mode:
                entry.chmod(restored)
                changed += 1
    return changed


def hold_refusal(lane: Path, records_root: Path, pid: int) -> str | None:
    """Why another invocation may not start while a live attempt holds this lane read-only (Q-38)."""
    if not records_root.is_dir():
        return None
    lane_key = lane_digest(lane)
    for directory in sorted(records_root.glob(f"{lane_key}/*")):
        record = read_record(directory)
        if record is None or not record.get("isolate") or record.get("state") != "protected":
            continue
        lock = read_lock(directory)
        if lock is None or not owner_alive(lock["pid"], lock["start"]) or lock["pid"] == pid:
            continue
        return (
            f"another invocation (pid {lock['pid']}) holds this lane's environment read-only "
            f"({directory}); no second attempt starts on the lane while it does"
        )
    return None


def recover_environment(lane: Path, venv: Path, pi: Path, expected: str) -> None:
    """Rebuild `.venv` and reinstall Pi after a checksum change, comparing to the pre-attempt value.

    Recovery reaches the real directories through the recorded paths - the lane
    root - never through an attempt's environment link (criterion 10). A
    restoration that still differs from the pre-attempt checksum stops the run
    (criterion 9).
    """
    grant_owner_write(venv)
    grant_owner_write(pi)
    for command in (["make", "venv"], ["bash", "tools/pi/install.sh"]):
        subprocess.run(command, cwd=str(lane), capture_output=True, check=False)
    now = environment_checksum(venv, pi)
    if now != expected:
        raise AttemptStop(
            "the environment restoration is ineffective: the checksum still differs from the "
            f"pre-attempt value ({now} != {expected}); the run stops"
        )


# -- lane checks and records commits (criteria 3, 17, 18, 27, 33) ---------------


def porcelain_paths(lane: Path) -> list[str]:
    """Every path `git status --porcelain` lists, untracked included, renames split."""
    listing = _git(lane, "status", "--porcelain", "--untracked-files=all")
    paths: list[str] = []
    for line in listing.splitlines():
        if not line.strip():
            continue
        body = line[3:]
        if " -> " in body:
            paths.extend(part.strip() for part in body.split(" -> "))
        else:
            paths.append(body.strip())
    return paths


def lane_changes(lane: Path, records: list[Path]) -> list[str]:
    """The porcelain changes outside the runner-owned record files (criteria 3 and 17)."""
    allowed = {path.as_posix() for path in records}
    return [path for path in porcelain_paths(lane) if path not in allowed]


def refuse_dirty_lane(lane: Path, records: list[Path]) -> None:
    """Refuse to start an attempt when the lane holds changes other than the runner's records."""
    changes = lane_changes(lane, records)
    if changes:
        raise AttemptStop(
            "the lane holds changes outside the runner's records; clean it by hand before an attempt: "
            + ", ".join(sorted(changes))
        )


def commit_records(lane: Path, records: list[Path], message: str = RECORD_MESSAGE) -> str | None:
    """Commit pending runner-owned records so the pinned lane is clean (criteria 18 and 33).

    Only the named record files are staged; anything else in the lane stays as
    it is. Returns the records commit, or None when nothing was pending.
    """
    pending = {path.as_posix() for path in records}
    dirty = [path for path in porcelain_paths(lane) if path in pending]
    if not dirty:
        return None
    _git(lane, "add", "--", *dirty)
    if _git_ok(lane, "diff", "--cached", "--quiet"):
        return None
    _git(lane, "commit", "--quiet", "-m", message)
    return _git(lane, "rev-parse", "HEAD").strip()


def lane_snapshot(lane: Path, records: list[Path]) -> tuple[str, frozenset[str]]:
    """The lane's HEAD and its non-record porcelain changes, taken before an attempt (criterion 3)."""
    head = _git(lane, "rev-parse", "HEAD").strip()
    return head, frozenset(lane_changes(lane, records))


def lane_changed_paths(before: tuple[str, frozenset[str]], lane: Path, records: list[Path]) -> list[str]:
    """The lane paths that changed against the pre-attempt snapshot, records exempt (criterion 3)."""
    head, changes_before = before
    head_now = _git(lane, "rev-parse", "HEAD").strip()
    changed = sorted(set(changes_before) ^ set(lane_changes(lane, records)))
    if head_now != head:
        changed.append(f"HEAD moved from {head[:12]} to {head_now[:12]}")
    return changed


# -- saved state (criteria 2, 11, 13, 14, 19, 33, 34, 36) -----------------------


def save_state(
    lane: Path,
    base: str,
    ref: str,
    records: list[Path],
    excludes: list[str] | None = None,
    *,
    message: str = "stage2 attempts: saved attempt state",
) -> str:
    """Snapshot the tree as it stands into `ref`, on a commit whose parent is `base`.

    The snapshot holds tracked changes, new untracked files, mode bits and
    symlinks (criterion 14), and explicitly excludes the runner-owned records
    and the environment paths (criteria 14 and 33): findings.md and plan.md
    keep their base bytes in the saved tree, so the fall-through never saves,
    restores or merges them (Q-44). The temporary index leaves the real index
    and files untouched, as `save_attempt` in the runner does.
    """
    restore_paths = [path.as_posix() for path in records] + list(excludes or [])
    with tempfile.TemporaryDirectory(prefix="stage2-attempt-save-") as scratch:
        env = {"GIT_INDEX_FILE": str(Path(scratch) / "index")}
        _git(lane, "read-tree", base, env=env)
        _git(lane, "add", "-A", "--", ".", env=env)
        if restore_paths:
            _git(lane, "reset", "-q", base, "--", *restore_paths, env=env)
        tree = _git(lane, "write-tree", env=env).strip()
        commit = _git(lane, "commit-tree", tree, "-p", base, "-m", message, env=env).strip()
        _git(lane, "update-ref", ref, commit)
    return commit


def apply_saved_state(lane: Path, base: str, ref: str, records: list[Path]) -> None:
    """Apply a saved state as uncommitted changes by a three-way merge (criteria 2 and 34).

    The diff `base..ref` is applied with `--3way` onto the current tree, so the
    merge partners are the saved blobs and the current content. A conflict is
    an internal failure that stops the run and keeps the saved state under the
    attempt refs (criterion 13).
    """
    skip = [f":(exclude){path.as_posix()}" for path in records]
    patch = _git(lane, "diff", "--binary", base, ref, "--", ".", *skip)
    if not patch.strip():
        return
    if not _git_ok(lane, "apply", "--3way", "--whitespace=nowarn", "-", stdin=patch.encode("utf-8")):
        raise AttemptStop(
            f"the saved state {ref} does not merge onto the current lane HEAD; the whole run stops "
            "and the saved state stays under the attempt refs"
        )


def restore_lane(lane: Path, base: str, records: list[Path], excludes: list[str] | None = None) -> list[str]:
    """Reset a non-isolated lane to its pinned start (criterion 19).

    Tracked files go back at the pinned bytes, new untracked files are removed,
    ignored files are left alone (no `-x`), and the runner-owned records keep
    their current bytes - they are excluded from the restore (criterion 33).
    Returns what still differs, sorted.
    """
    skip = [f":(exclude){path.as_posix()}" for path in records]
    skip += [f":(exclude){path}" for path in (excludes or [])]
    _git(lane, "restore", f"--source={base}", "--staged", "--worktree", "--", ".", *skip)
    _git(lane, "clean", "-fdq", "--", ".", *skip)
    pending = {path.as_posix() for path in records}
    return sorted(path for path in porcelain_paths(lane) if path not in pending)


# -- attempt worktrees (criteria 4, 5, 14, 16) ----------------------------------


def create_worktree(lane: Path, path: Path, base: str) -> None:
    """Create the detached attempt worktree at `base` (criterion 4)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    _git(lane, "worktree", "add", "--quiet", "--detach", "--", str(path), base)


def remove_worktree(lane: Path, path: Path) -> None:
    """Remove a finished attempt worktree; its saved state stays under the attempt refs (Q-12)."""
    _git(lane, "worktree", "remove", "--force", "--", str(path))


def registered_worktrees(lane: Path) -> list[Path]:
    """Every worktree path `git worktree list` names for this repository, resolved."""
    listing = _git(lane, "worktree", "list", "--porcelain")
    return [Path(line[len("worktree ") :]).resolve() for line in listing.splitlines() if line.startswith("worktree ")]


def is_attempt_path(path: Path, state_override: Path | str | None = None) -> bool:
    """Whether a worktree path lives under the attempts root (criterion 5)."""
    try:
        Path(path).resolve().relative_to(attempts_root(state_override).resolve())
    except ValueError:
        return False
    return True


def link_environments(worktree: Path, lane: Path, venv: Path | None, pi: Path | None) -> list[Path]:
    """Link the lane's real installed environments into the attempt worktree; return the links (Q-3).

    The worktree's checkout already carries the tracked Pi manifest files, so only the
    installed trees are linked: `.venv` whole, and for the pinned Pi its `node_modules`.
    """
    links: list[Path] = []
    if venv is not None:
        target = worktree / venv.relative_to(lane)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.symlink_to(venv)
        links.append(target)
    if pi is not None and (pi / "node_modules").is_dir():
        installed = pi / "node_modules"
        target = worktree / installed.relative_to(lane)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.symlink_to(installed)
        links.append(target)
    return links


# -- shared Git state fingerprints (criteria 28, 34, Q-33) -----------------------


def fingerprints(lane: Path, change: str, own_invocation: str) -> dict:
    """The shared Git hooks, config and the change's other-invocation attempt refs, fingerprinted.

    Refs of the current invocation are excluded: the runner writes them itself
    during the attempt (Q-37).
    """
    git_dir = common_git_dir(lane)
    hooks = git_dir / "hooks"
    hook_files: dict[str, str] = {}
    if hooks.is_dir():
        for entry in sorted(hooks.iterdir()):
            if entry.is_file():
                hook_files[entry.name] = hashlib.sha256(entry.read_bytes()).hexdigest()
    config = hashlib.sha256(_git(lane, "config", "--list").encode("utf-8")).hexdigest()
    refs: dict[str, str] = {}
    prefix = f"{REFS_ROOT}/{change}/"
    for line in _git(lane, "for-each-ref", "--format=%(refname) %(objectname)", prefix).splitlines():
        name, _, oid = line.partition(" ")
        if f"/{lane_digest(lane)}/{own_invocation}/" in name:
            continue
        refs[name] = oid
    return {"hooks": hook_files, "config": config, "refs": refs}


def fingerprint_changes(before: dict, after: dict) -> list[str]:
    """The named differences between two fingerprints (criterion 28)."""
    changes: list[str] = []
    for name in sorted(set(before["hooks"]) | set(after["hooks"])):
        if before["hooks"].get(name) != after["hooks"].get(name):
            changes.append(f"git hook {name} changed")
    if before["config"] != after["config"]:
        changes.append("git config changed")
    for name in sorted(set(before["refs"]) | set(after["refs"])):
        if before["refs"].get(name) != after["refs"].get(name):
            changes.append(f"attempt ref {name} changed")
    return changes


# -- quarantine (criteria 29, 34, Q-45) -----------------------------------------


def quarantine(base_dir: Path, record: dict, reason: str) -> dict:
    """Mark an attempt quarantined: saved nothing, no further Git command in its worktree (Q-45)."""
    marked = {**record, "state": "quarantined"}
    dump_state(base_dir / RECORD_FILE, marked, RECORD_SCHEMA)
    (base_dir / "quarantine.txt").write_text(reason + "\n", encoding="utf-8")
    return marked


def _check_tampering(before: dict, lane: Path, change: str, invocation: str, base_dir: Path, record: dict) -> None:
    """Stop with a quarantine when the shared Git state changed during the attempt (criterion 28)."""
    changes = fingerprint_changes(before, fingerprints(lane, change, invocation))
    if changes:
        quarantine(base_dir, record, "; ".join(changes))
        raise AttemptStop("shared Git state changed during the attempt: " + "; ".join(changes))


# -- prune (criteria 7, 35, 36, 37, Q-46) ----------------------------------------


def validate_prune_record(record: dict, lane: Path, base_dir: Path) -> str | None:
    """Why prune may not act on a record, or None when every check holds (criterion 35).

    The worktree path must lie under the record's own invocation directory and,
    while it still exists, be a registered worktree of this repository (a
    landed attempt's worktree is already removed); the recorded environment
    paths must equal the lane's recomputed real paths; and the record's ref
    key must match its own invocation.
    """
    worktree = Path(record["worktree"])
    try:
        worktree.resolve().relative_to(base_dir.resolve())
    except ValueError:
        return f"the worktree path {record['worktree']} lies outside its invocation directory"
    if record["isolate"] and worktree.is_dir() and worktree.resolve() not in registered_worktrees(lane):
        return f"the worktree path {record['worktree']} is not a registered worktree of this repository"
    expected_venv, expected_pi = resolve_environments(lane)
    said_venv = str(expected_venv) if expected_venv is not None else ""
    said_pi = str(expected_pi) if expected_pi is not None else ""
    if record["venv"] != said_venv or record["pi"] != said_pi:
        return "the recorded environment paths differ from the lane's recomputed real paths"
    entry = index_entry(base_dir, f"attempt-{record['attempt']}")
    if entry is not None and not ref_matches_invocation(entry["ref"], record["change"], lane, record["invocation"]):
        return f"the saved ref key {entry['ref']} does not match the invocation {record['invocation']}"
    return None


def prune(root: Path, lane: Path, change: str, records: list[Path], *, state_override: Path | None = None) -> list[str]:
    """Restore a crashed run's leftovers at runner start, and prune dead attempts (criterion 7).

    Every attempt directory of this repository is judged: quarantined and
    unlocked attempts are reported and never removed, a live attempt is left
    alone, and a dead one has its model process group ended, its environment
    restored from the recorded checksum, its tree saved under its own
    invocation refs and its worktree removed. A crashed non-isolated attempt is
    only snapshotted - the lane is never reset here, and its dirty state keeps
    the next attempt refused until it is cleaned by hand (criterion 36).
    Reports are returned as lines.
    """
    reports: list[str] = []
    repo_root = attempts_root(state_override) / repository_id(root)
    if not repo_root.is_dir():
        return reports
    real_venv, real_pi = resolve_environments(lane)
    for real in (real_venv, real_pi):
        if real is not None:
            grant_owner_write(real)
    for base_dir in sorted(p for p in repo_root.glob(f"{lane_digest(lane)}/*") if p.is_dir()):
        record = read_record(base_dir)
        if record is None:
            reports.append(f"{base_dir}: the attempt record is missing or malformed; it is reported, not removed")
            continue
        if record["state"] == "quarantined":
            reason = (base_dir / "quarantine.txt").read_text(encoding="utf-8").strip()
            reports.append(f"{base_dir}: quarantined, left for inspection ({reason})")
            continue
        problem = validate_prune_record(record, lane, base_dir)
        if problem is not None:
            quarantine(base_dir, record, problem)
            reports.append(f"{base_dir}: quarantined ({problem})")
            continue
        lock = read_lock(base_dir)
        if lock is None:
            reports.append(f"{base_dir}: the attempt has no readable lock; it is reported, never removed")
            continue
        if owner_alive(lock["pid"], lock["start"]):
            continue
        if kill_process_group(int(record["model_pgid"]), record["model_start"]):
            reports.append(f"{base_dir}: the surviving model process group {record['model_pgid']} was ended")
        if (
            record["checksum"]
            and real_venv is not None
            and real_pi is not None
            and environment_checksum(real_venv, real_pi) != record["checksum"]
        ):
            recover_environment(lane, real_venv, real_pi, record["checksum"])
            reports.append(f"{base_dir}: the lane environment was recovered to the recorded checksum")
        label = f"attempt-{record['attempt']}"
        worktree = Path(record["worktree"])
        if record["isolate"] and worktree.is_dir():
            if index_entry(base_dir, label) is None:
                ref = saved_ref(change, lane, record["invocation"], record["attempt"])
                save_state(worktree, record["pinned"], ref, records, env_excludes(lane))
                record_index_entry(base_dir, label, ref, record["pinned"])
                reports.append(f"{base_dir}: the dead attempt's tree was saved at {ref}")
            remove_worktree(lane, worktree)
            reports.append(f"{base_dir}: the dead attempt's worktree was pruned")
        elif not record["isolate"]:
            ref = saved_ref(change, lane, record["invocation"], record["attempt"])
            save_state(lane, record["pinned"], ref, records, env_excludes(lane))
            record_index_entry(base_dir, label, ref, record["pinned"])
            reports.append(
                f"{base_dir}: the crashed non-isolated attempt was snapshotted at {ref}; the lane keeps "
                "its state and stays subject to the pre-attempt cleanliness check"
            )
        else:
            reports.append(f"{base_dir}: the dead attempt's worktree is already gone")
    return reports


# -- protected answer evidence (criterion 26) ------------------------------------


def store_answer(lane_git_dir: Path, change: str, invocation: str, attempt: int, answer: str) -> Path:
    """Store an attempt's answer in the lane's git directory, out of the model's reach (criterion 26).

    The file survives the attempt worktree's removal; it is created
    exclusively, so an earlier attempt's evidence is never overwritten.
    """
    directory = lane_git_dir / "stage2" / "attempts" / change
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / f"attempt-{attempt}-{invocation}.md"
    body = answer if answer.strip() else "(no answer was returned)\n"
    handle = os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(handle, "w", encoding="utf-8") as file:
        file.write(body if body.endswith("\n") else body + "\n")
    return destination


# -- landing (criteria 15, 30, 32, 44) -------------------------------------------


def time_section(text: str) -> str:
    """A document's `## Time used` section, heading included, up to the next heading."""
    lines = text.splitlines(keepends=True)
    start = next((i for i, line in enumerate(lines) if line.strip() == "## Time used"), None)
    if start is None:
        return ""
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "".join(lines[start:end])


def plan_with_time_from(attempt_plan: Path, lane_plan: Path) -> str:
    """The landing plan: the model's plan bytes with the lane's Time used section (criterion 32).

    The lane's section donates its entries first; entries the runner wrote into
    the attempt plan - the measured lines - are appended to the lane's section,
    so a lane time record is never replaced by the attempt's and no measured
    entry is lost (Q-44).
    """
    attempt_text = attempt_plan.read_text(encoding="utf-8")
    lane_section = time_section(lane_plan.read_text(encoding="utf-8"))
    attempt_section = time_section(attempt_text)
    fresh = [
        line
        for line in attempt_section.splitlines()
        if line.strip() and line.strip() != "## Time used" and line not in lane_section
    ]
    if not lane_section.strip():
        merged = attempt_section
    elif fresh:
        merged = lane_section.rstrip("\n") + "\n" + "\n".join(fresh) + "\n"
    else:
        merged = lane_section
    lines = attempt_text.splitlines(keepends=True)
    start = next((i for i, line in enumerate(lines) if line.strip() == "## Time used"), None)
    if start is None:
        return attempt_text
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "".join(lines[:start]) + merged + "".join(lines[end:])


def findings_delta(base: bytes, final: bytes) -> bytes | None:
    """What an attempt appended to findings.md, or None when it did not append (criterion 32).

    A file that does not start with the base bytes contributes nothing: the
    lane's own findings stand, and the model's edits to the runner-owned file
    are discarded at landing (Q-44).
    """
    if final.startswith(base):
        return final[len(base) :]
    return None


def _same_row(mine: str, theirs: str) -> bool:
    """Whether two differing lines are the same findings table row: pipe rows, one leading cell."""
    if not (mine.lstrip().startswith("|") and theirs.lstrip().startswith("|")):
        return False
    if mine.count("|") < 2 or theirs.count("|") < 2:
        return False
    return mine.strip().split("|")[1].strip() == theirs.strip().split("|")[1].strip()


def merge_findings(lane_text: str, attempt_text: str) -> str:
    """The landing findings: the lane's text plus the attempt's runner-written changes (criterion 32).

    The runner restores findings.md before every check, so an accepted attempt's file differs
    from the lane's only by what the runner itself wrote: the audit line, the runner's records,
    and the fixed statuses `before_commit` wrote into existing rows. The merge appends the
    attempt's new lines in order and takes the attempt's line where both sides hold a table row
    of the same id; a differing non-row line stays the lane's, so model content cannot enter
    through this merge.
    """
    lane_lines = lane_text.splitlines(keepends=True)
    attempt_lines = attempt_text.splitlines(keepends=True)
    matcher = difflib.SequenceMatcher(None, lane_lines, attempt_lines, autojunk=False)
    merged: list[str] = []
    for tag, lane_from, lane_to, attempt_from, attempt_to in matcher.get_opcodes():
        if tag == "equal":
            merged.extend(lane_lines[lane_from:lane_to])
        elif tag == "insert":
            merged.extend(attempt_lines[attempt_from:attempt_to])
        elif tag == "replace":
            lane_block = lane_lines[lane_from:lane_to]
            attempt_block = attempt_lines[attempt_from:attempt_to]
            if len(lane_block) == len(attempt_block) and all(
                _same_row(mine, theirs) for mine, theirs in zip(lane_block, attempt_block, strict=False)
            ):
                merged.extend(attempt_block)
            else:
                merged.extend(lane_block)
        else:
            merged.extend(lane_lines[lane_from:lane_to])
    return "".join(merged)


def land(lane: Path, pinned: str, worktree: Path, records: list[Path], *, message: str) -> str:
    """Land an accepted isolated attempt as exactly one commit on the unchanged lane HEAD.

    The landing tree is the attempt's tree with the runner-owned records taken
    from the lane: findings.md gains the attempt's runner-written delta (its
    model edits are discarded), and plan.md keeps the model's edits with its
    Time used section replaced by the lane's section (criterion 32). Accepted
    records therefore land inside the checkpoint (criterion 30). A lane that
    moved, or an attempt that carries a model commit beside the checkpoint,
    stops the run without rebase or cherry-pick (criterion 15).
    """
    head_now = _git(lane, "rev-parse", "HEAD").strip()
    if head_now != pinned:
        raise AttemptStop(
            f"the lane moved during the attempt (from {pinned[:12]} to {head_now[:12]}); the attempt "
            "is rejected and the run stops without rebase or cherry-pick"
        )
    attempt_head = _git(worktree, "rev-parse", "HEAD").strip()
    if _git(worktree, "rev-list", "--count", f"{pinned}..{attempt_head}").strip() != "1":
        raise AttemptStop(
            f"the attempt carries more than the runner's checkpoint ({pinned[:12]}..{attempt_head[:12]}); "
            "a model commit rejects the attempt and stops the run"
        )
    findings, plan = _record_pair(records)
    tree = _git(worktree, "rev-parse", f"{attempt_head}^{{tree}}").strip()
    landing_findings = _landing_findings(lane, worktree, attempt_head, findings)
    with tempfile.TemporaryDirectory(prefix="stage2-land-") as scratch:
        env = {"GIT_INDEX_FILE": str(Path(scratch) / "index")}
        _git(lane, "read-tree", tree, env=env)
        for path in env_excludes(lane):
            _git(lane, "reset", "-q", pinned, "--", path, env=env)
        _put_landing_blob(lane, tree, findings, landing_findings, env)
        if _git_ok(worktree, "cat-file", "-e", f"{attempt_head}:{plan.as_posix()}"):
            attempt_text = _git(worktree, "cat-file", "-p", f"{attempt_head}:{plan.as_posix()}")
            scratch_plan = Path(scratch) / "plan.md"
            scratch_plan.write_text(attempt_text, encoding="utf-8")
            body = plan_with_time_from(scratch_plan, lane / plan)
            _put_landing_blob(lane, tree, plan, body.encode("utf-8"), env)
        landing_tree = _git(lane, "write-tree", env=env).strip()
        landing = _git(lane, "commit-tree", landing_tree, "-p", pinned, "-m", message, env=env).strip()
    _git(lane, "reset", "--quiet", "--hard", landing)
    return landing


def _record_pair(records: list[Path]) -> tuple[Path, Path]:
    """The findings and plan records of a change, by name."""
    findings = next(path for path in records if path.name == "findings.md")
    plan = next(path for path in records if path.name == "plan.md")
    return findings, plan


def _landing_findings(lane: Path, worktree: Path, attempt_head: str, findings: Path) -> bytes:
    """The lane's findings plus the attempt's runner-written changes (criterion 32)."""
    lane_findings = (lane / findings).read_text(encoding="utf-8")
    rel = findings.as_posix()
    if not _git_ok(worktree, "cat-file", "-e", f"{attempt_head}:{rel}"):
        return lane_findings.encode("utf-8")
    final = _git(worktree, "cat-file", "-p", f"{attempt_head}:{rel}")
    return merge_findings(lane_findings, final).encode("utf-8")


def _put_landing_blob(lane: Path, tree: str, path: Path, body: bytes, env: dict) -> None:
    """Stage one landing blob with the tree's mode under a temporary index."""
    blob = _git(lane, "hash-object", "-w", "--stdin", env=env, stdin=body).strip()
    mode = "100644"
    if _git_ok(lane, "ls-tree", tree, "--", path.as_posix()):
        mode = _git(lane, "ls-tree", tree, "--", path.as_posix()).split()[0]
    _git(lane, "update-index", "--add", "--cacheinfo", f"{mode},{blob},{path.as_posix()}", env=env)


# -- route policy (criteria 11, 24, Q-41) ----------------------------------------


def limit_signatures(lane: Path, endpoint: str) -> list[dict]:
    """The endpoint's usage-limit signatures declared in `model-endpoints.yaml` (criterion 24).

    Each signature names an exit status, a message pattern, or both; anything
    else is an ordinary failure. The declarations are read at call time, and an
    endpoint without declarations has none.
    """
    try:
        data = yaml.safe_load((lane / "model-endpoints.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return []
    for entry in data.get("endpunkte") or []:
        if isinstance(entry, dict) and entry.get("name") == endpoint:
            signatures = entry.get("limit_signatures") or []
            return [item for item in signatures if isinstance(item, dict)]
    return []


def is_usage_limit(lane: Path, endpoint: str, exit_code: int | None, message: str) -> bool:
    """Whether a failure matches the endpoint's declared limit signatures (criterion 24)."""
    for signature in limit_signatures(lane, endpoint):
        exit_matches = signature.get("exit") is None or signature.get("exit") == exit_code
        pattern = signature.get("message")
        message_matches = pattern is None or re.search(str(pattern), message) is not None
        if exit_matches and message_matches:
            return True
    return False


def next_route(routes: list[tuple], index: int, *, limit: bool) -> tuple | None:
    """The next eligible route after the attempt at `index` failed (criterion 24).

    After a time or usage limit the next route uses a different endpoint, never
    the same endpoint again; every other failure simply takes the next declared
    route. None when no eligible route remains.
    """
    failed_endpoint = routes[index][0]
    for route in routes[index + 1 :]:
        if limit and route[0] == failed_endpoint:
            continue
        return route
    return None


# -- the in-lane fall-through bookkeeping (criteria 19, 33) -----------------------


class AttemptHooks:
    """The fall-through bookkeeping the runner's attempt loop calls in non-isolated mode.

    `after_failure` saves the eligible failed state, puts the lane's tracked
    files back at the pinned start, removes the attempt's new untracked files,
    leaves ignored files alone, commits the runner's records and returns the
    new pinned base. `before_retry` applies the saved state of the previous
    failed attempt as uncommitted changes and returns the base the next attempt
    runs on.
    """

    def __init__(
        self,
        lane: Path,
        change: str,
        records: list[Path],
        invocation: str,
        base_dir: Path,
        index_memory: dict | None = None,
    ):
        self.lane = lane
        self.change = change
        self.records = records
        self.invocation = invocation
        self.base_dir = base_dir
        self.saved: tuple[str, str] | None = None
        self.index_memory: dict = index_memory if index_memory is not None else {"change": change, "attempts": {}}

    def after_failure(self, attempt: int, route: str) -> str:
        """Save the failed state, restore the pinned lane, commit the records; return the new base."""
        del route  # the switch reason is recorded by the runner's own findings block
        pinned = _git(self.lane, "rev-parse", "HEAD").strip()
        ref = saved_ref(self.change, self.lane, self.invocation, attempt)
        save_state(self.lane, pinned, ref, self.records, env_excludes(self.lane))
        record_index_entry(self.base_dir, f"attempt-{attempt}", ref, pinned)
        self.index_memory["attempts"][f"attempt-{attempt}"] = {"ref": ref, "base": pinned}
        self.saved = (ref, pinned)
        restore_lane(self.lane, pinned, self.records, env_excludes(self.lane))
        commit_records(self.lane, self.records)
        return _git(self.lane, "rev-parse", "HEAD").strip()

    def before_retry(self, attempt: int) -> str:
        """Apply the previous failed state as uncommitted changes; return the base to run on."""
        del attempt
        if self.saved is None:
            return _git(self.lane, "rev-parse", "HEAD").strip()
        apply_saved_state(self.lane, self.saved[1], self.saved[0], self.records)
        return _git(self.lane, "rev-parse", "HEAD").strip()


# -- the lifecycle ---------------------------------------------------------------


def _relative(lane: Path, path: Path) -> Path:
    """A lane-relative spelling of `path`, whichever way it was written."""
    path = Path(path)
    if not path.is_absolute():
        return path
    try:
        return path.relative_to(lane)
    except ValueError:
        return Path(os.path.relpath(path, lane))


def _attempt_record(
    *,
    invocation: str,
    change: str,
    verb: str,
    route: str,
    attempt: int,
    pinned: str,
    worktree: Path,
    lane: Path,
    venv: Path | None,
    pi: Path | None,
    runner_pgid: int,
    runner_start: str,
    model_identity: Callable[[], tuple[int, str]] | None,
    checksum: str | None,
    isolate: bool,
    state: str,
) -> dict:
    """One attempt record with the process identities and the pre-attempt checksum (criterion 6)."""
    model_pgid, model_start = model_identity() if model_identity is not None else (runner_pgid, runner_start)
    return {
        "invocation": invocation,
        "change": change,
        "verb": verb,
        "route": route,
        "attempt": attempt,
        "pinned": pinned,
        "worktree": str(worktree),
        "repository_root": str(lane),
        "lane": str(lane),
        "venv": str(venv) if venv is not None else "",
        "pi": str(pi) if pi is not None else "",
        "runner_pgid": int(runner_pgid),
        "runner_start": runner_start,
        "model_pgid": int(model_pgid),
        "model_start": model_start,
        "checksum": checksum or "",
        "isolate": isolate,
        "state": state,
    }


def run_attempts(
    runner,
    ctx,
    verb: str,
    routes: list,
    build_prompt,
    baseline: str,
    key,
    ignored_before,
    *,
    commit_message: str,
    closing: str,
    isolate: bool = False,
    in_lane_fallthrough: bool = False,
    attempt_callbacks=None,
    pinned_pi: str | None = None,
    model_identity: Callable[[], tuple[int, str]] | None = None,
    state_override: Path | None = None,
    records: list[Path] | None = None,
    **rest,
) -> None:
    """The shared writing-attempt lifecycle every writing verb starts its model through.

    `runner` is the stage-2 runner module; `ctx` its attempt Context for the
    lane. Without isolation the whole multi-route loop is delegated to
    `runner.run_attempts` unchanged, wrapped in the invocation-level lifecycle:
    dead-attempt pruning, the invocation record and lock, the pre-attempt lane
    check and the environment checksums. With isolation each route runs in its
    own detached worktree with the per-attempt callbacks `attempt_callbacks`
    builds for the attempt's own Context, and this module owns the fall-through,
    the landing and the worktree's lifetime.

    A model failure falls through to the next declared route from the saved
    state (criterion 11); a leak refusal stops without fallback (criterion 12);
    a runner-internal failure - a moved lane, a saved-state merge conflict, an
    ineffective recovery, detected tampering - stops the whole run (criterion
    13). A run that ends with uncommitted records names them in its last output
    line (criterion 27).
    """
    lane = Path(ctx.root)
    record_paths = [_relative(lane, path) for path in (records if records is not None else [ctx.findings, ctx.plan])]
    venv, pi = resolve_environments(lane)
    checksum_before = environment_checksum(venv, pi)
    runner_pgid = os.getpgid(0)
    runner_start = process_start_time(os.getpid()) or ""
    invocation = invocation_id()
    for line in prune(lane, lane, ctx.change, record_paths, state_override=state_override):
        print(f"stage2-attempts: {line}")
    base_dir = attempt_base_dir(lane, lane, invocation, state_override=state_override)
    base_dir.mkdir(parents=True, exist_ok=True)
    hold = hold_refusal(lane, attempts_root(state_override) / repository_id(lane), os.getpid())
    if hold is not None:
        raise AttemptStop(hold)
    lock = write_lock(base_dir, pid=os.getpid(), start=runner_start, pgid=runner_pgid)
    record = _attempt_record(
        invocation=invocation,
        change=ctx.change,
        verb=verb,
        route=routes[0][2] if len(routes[0]) > 2 else "",
        attempt=0,
        pinned=baseline,
        worktree=base_dir,
        lane=lane,
        venv=venv,
        pi=pi,
        runner_pgid=runner_pgid,
        runner_start=runner_start,
        model_identity=model_identity,
        checksum=checksum_before,
        isolate=isolate,
        state="prepared",
    )
    write_record(base_dir, record)
    index_memory: dict = {"change": ctx.change, "attempts": {}}
    write_index(base_dir, index_memory)
    try:
        if isolate:
            final_record = _run_isolated(
                runner,
                ctx,
                verb,
                routes,
                build_prompt,
                key,
                ignored_before,
                record_paths,
                base_dir,
                invocation,
                lock=lock,
                record=record,
                index_memory=index_memory,
                checksum_before=checksum_before,
                attempt_callbacks=attempt_callbacks,
                commit_message=commit_message,
                closing=closing,
                venv=venv,
                pi=pi,
                pinned_pi=pinned_pi,
                model_identity=model_identity,
                **rest,
            )
            _finish_clean(base_dir, lock, final_record, index_memory, venv, pi)
        else:
            hooks = None
            if in_lane_fallthrough:
                hooks = AttemptHooks(lane, ctx.change, record_paths, invocation, base_dir, index_memory)
            runner.run_attempts(
                ctx,
                verb,
                routes,
                build_prompt,
                baseline,
                key,
                ignored_before,
                commit_message=commit_message,
                closing=closing,
                attempt_hooks=hooks,
                **rest,
            )
            _finish_clean(base_dir, lock, record, index_memory, venv, pi)
    except BaseException as error:
        _finish_failed(base_dir, record_paths, lane, error, owned=isolate or in_lane_fallthrough)
        raise


def _finish_clean(
    base_dir: Path,
    lock: dict,
    record: dict,
    index_memory: dict,
    venv: Path | None,
    pi: Path | None,
) -> None:
    """The ending of a run that landed: state compared, environment released (criteria 25, 29)."""
    diffs = state_differences(base_dir, record, lock, index_memory)
    if diffs:
        quarantine(base_dir, record, "; ".join(diffs))
        raise AttemptStop("; ".join(diffs))
    if venv is not None:
        grant_owner_write(venv)
    if pi is not None:
        grant_owner_write(pi)


def _finish_failed(base_dir: Path, records: list[Path], lane: Path, error: BaseException, *, owned: bool) -> None:
    """Name every uncommitted record in the final output line of a lifecycle-owned run (criterion 27).

    `owned` marks the modes where the lifecycle itself manages the records flow
    (an isolated run, or the in-lane fall-through); the plain delegation keeps
    the runner's own ending as it stands.
    """
    if not owned:
        return
    pending = {path.as_posix() for path in records}
    dirty = [path for path in porcelain_paths(lane) if path in pending]
    if not dirty:
        return
    line = f"stage2-attempts: uncommitted runner records remain ({base_dir.name}): {', '.join(dirty)}"
    print(line)
    if isinstance(error, Exception) and error.args and isinstance(error.args[0], str):
        error.args = (f"{error.args[0]}; {line}",)


def _record_switch(
    lane: Path, records: list[Path], verb: str, attempt: int, route: str, reason: str, ref: str | None
) -> None:
    """Write a failed attempt's switch block into the lane's findings.md (criteria 11 and 16)."""
    findings = next((path for path in records if path.name == "findings.md"), None)
    if findings is None:
        return
    lines = [f"### {verb} attempt {attempt} ({route}) — failed", "", f"- reason: {reason}"]
    if ref is not None:
        lines.append(f"- the next route starts from the saved state {ref}")
    destination = lane / findings
    with destination.open("a", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")


def _copy_findings_delta(lane: Path, worktree: Path, pinned: str, records: list[Path]) -> None:
    """Append a failed isolated attempt's runner-written findings records to the lane (criterion 16)."""
    findings, _ = _record_pair(records)
    rel = findings.as_posix()
    if not _git_ok(worktree, "cat-file", "-e", f"{pinned}:{rel}"):
        return
    base = _git(worktree, "cat-file", "-p", f"{pinned}:{rel}").encode("utf-8")
    if not (worktree / rel).exists():
        return
    final = (worktree / rel).read_bytes()
    delta = findings_delta(base, final)
    if delta:
        with (lane / rel).open("ab") as handle:
            handle.write(delta)


def _run_isolated(
    runner,
    ctx,
    verb: str,
    routes: list,
    build_prompt,
    key,
    ignored_before,
    records: list[Path],
    base_dir: Path,
    invocation: str,
    *,
    lock: dict,
    record: dict,
    index_memory: dict,
    checksum_before: str | None,
    attempt_callbacks,
    commit_message: str,
    closing: str,
    venv: Path | None,
    pi: Path | None,
    pinned_pi: str | None,
    model_identity,
    **rest,
) -> None:
    """The isolated path: one detached worktree per route, this module owning the fall-through."""
    lane = Path(ctx.root)
    change = ctx.change
    require_environment(venv, pi, pinned_pi)
    # The attempt's own call carries the callbacks the verb rebound to the attempt paths;
    # anything it also forwarded under those names would collide, so those leave `rest`.
    forwarded = {
        name: value
        for name, value in rest.items()
        if name not in {"answer_check", "before_commit", "after_commit", "snapshot_findings", "restore_findings"}
    }
    shared_before = fingerprints(lane, change, invocation)
    saved: tuple[str, str] | None = None
    limit = False
    position = 0
    attempt_number = 0
    while position < len(routes):
        endpoint = routes[position][0]
        route_name = routes[position][2]
        attempt_number += 1
        refuse_dirty_lane(lane, records)
        commit_records(lane, records)
        pinned = _git(lane, "rev-parse", "HEAD").strip()
        snapshot = lane_snapshot(lane, records)
        worktree = base_dir / f"wt-{attempt_number}"
        create_worktree(lane, worktree, pinned)
        links = link_environments(worktree, lane, venv, pi)
        link_rels = [link.relative_to(worktree).as_posix() for link in links]
        record = _attempt_record(
            invocation=invocation,
            change=change,
            verb=verb,
            route=route_name,
            attempt=attempt_number,
            pinned=pinned,
            worktree=worktree,
            lane=lane,
            venv=venv,
            pi=pi,
            runner_pgid=os.getpgid(0),
            runner_start=process_start_time(os.getpid()) or "",
            model_identity=model_identity,
            checksum=checksum_before,
            isolate=True,
            state="prepared",
        )
        write_record(base_dir, record)
        if venv is not None:
            make_read_only(venv)
        if pi is not None:
            make_read_only(pi)
        record = {**record, "state": "protected"}
        write_record(base_dir, record)
        if saved is not None:
            apply_saved_state(worktree, saved[1], saved[0], records)
        attempt_ctx = dataclasses.replace(ctx, root=worktree, folder=worktree / _relative(lane, ctx.folder))
        callbacks = attempt_callbacks(attempt_ctx, pinned) if attempt_callbacks is not None else {}
        prompt_builder = callbacks.get("build_prompt") or build_prompt
        try:
            runner.run_attempts(
                attempt_ctx,
                verb,
                [routes[position]],
                prompt_builder,
                pinned,
                key,
                ignored_before,
                commit_message=commit_message,
                closing=closing,
                evidence_git_dir=common_git_dir(lane),
                snapshot_findings=callbacks.get("snapshot_findings"),
                restore_findings=callbacks.get("restore_findings"),
                answer_check=callbacks.get("answer_check"),
                before_commit=callbacks.get("before_commit"),
                after_commit=callbacks.get("after_commit"),
                **forwarded,
            )
        except (AttemptStop, KeyboardInterrupt, SystemExit):
            _release(venv, pi)
            raise
        except runner.Refused as error:
            _release(venv, pi)
            record = {**record, "state": "failed"}
            write_record(base_dir, record)
            _copy_findings_delta(lane, worktree, pinned, records)
            _record_switch(lane, records, verb, attempt_number, route_name, str(error), None)
            commit_records(lane, records)
            remove_worktree(lane, worktree)
            raise
        except Exception as error:
            _release(venv, pi)
            _check_tampering(shared_before, lane, change, invocation, base_dir, record)
            changed = lane_changed_paths(snapshot, lane, records)
            if changed:
                raise AttemptStop("the lane changed during the attempt: " + ", ".join(changed)) from error
            rejected = checksum_before is not None and environment_checksum(venv, pi) != checksum_before
            if rejected:
                if venv is not None and pi is not None:
                    recover_environment(lane, venv, pi, checksum_before)
                record = {**record, "state": "rejected"}
                write_record(base_dir, record)
                _record_switch(
                    lane,
                    records,
                    verb,
                    attempt_number,
                    route_name,
                    f"environment checksum rejection: {error}",
                    None,
                )
                commit_records(lane, records)
                remove_worktree(lane, worktree)
                position += 1
                limit = False
                continue
            ref = saved_ref(change, lane, invocation, attempt_number)
            save_state(worktree, pinned, ref, records, link_rels)
            record_index_entry(base_dir, f"attempt-{attempt_number}", ref, pinned)
            index_memory["attempts"][f"attempt-{attempt_number}"] = {"ref": ref, "base": pinned}
            write_index(base_dir, index_memory)
            saved = (ref, pinned)
            record = {**record, "state": "failed"}
            write_record(base_dir, record)
            _copy_findings_delta(lane, worktree, pinned, records)
            _record_switch(lane, records, verb, attempt_number, route_name, str(error), ref)
            commit_records(lane, records)
            remove_worktree(lane, worktree)
            limit = is_usage_limit(lane, endpoint, getattr(error, "returncode", None), str(error))
            # After a time or usage limit the next route uses a different endpoint, never
            # the same endpoint again (spec, criterion 24); every other failure simply
            # takes the next declared route.
            following = next_route(routes, position, limit=limit)
            position = len(routes) if following is None else routes.index(following, position + 1)
            continue
        _release(venv, pi)
        _check_tampering(shared_before, lane, change, invocation, base_dir, record)
        changed = lane_changed_paths(snapshot, lane, records)
        if changed:
            raise AttemptStop("the lane changed during the attempt: " + ", ".join(changed))
        record = {**record, "state": "accepted"}
        write_record(base_dir, record)
        land(lane, pinned, worktree, records, message=commit_message)
        diffs = state_differences(base_dir, record, lock, index_memory)
        if diffs:
            quarantine(base_dir, record, "; ".join(diffs))
            raise AttemptStop("; ".join(diffs))
        remove_worktree(lane, worktree)
        return record
    raise runner.CallFailed(f"{closing} · every declared route failed")


def _release(venv: Path | None, pi: Path | None) -> None:
    """Give the real environment directories their owner write bit back (criteria 9 and 25)."""
    if venv is not None:
        grant_owner_write(venv)
    if pi is not None:
        grant_owner_write(pi)
