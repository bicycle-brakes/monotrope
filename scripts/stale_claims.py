#!/usr/bin/env python3
"""stale_claims.py - which claimed beads are stale, and what the handover has to list.

One check, three views, so that session start, night-run wake and handover cannot
disagree:

    python3 scripts/stale_claims.py              # session start
    python3 scripts/stale_claims.py --wake       # night-run wake: ends with the count for lane-watch.log
    python3 scripts/stale_claims.py --handover   # every claim, parked beads, recent exceptions

A claim is a bead in progress. It is stale when it records no branch, or when its
age is at least 168 hours. The age runs from the committer date of the newest
commit on `origin/<branch>` that is not on `origin/main`; without such a commit
from the newest `in_progress_since:` note line, and for a claim without that line
from `updated_at` (said so). A recorded branch that is missing on origin is a
finding of its own: not stale, never parked. `origin` and `main` stand for the
repository's remote and that remote's default branch.

The tracker state comes from the one access point, `bead_render.render_pfad`: a
preset `BEAD_RENDER` (disclosed as possibly lagging), otherwise a fresh render.

The check reads; it never parks and never writes the tracker. What it could not
read it names - an unread source is never reported as an empty result.

Exit: 0 everything read, 1 something could not be read.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bead_render  # noqa: E402
import plans_registry as reg  # noqa: E402
import venv_guard  # noqa: E402, F401
import yaml  # noqa: E402

LIMITS_FILE = "harness-limits.yaml"
STALE_AFTER = timedelta(hours=168)
EXCEPTION_WINDOW = timedelta(days=7)
PARKED = "parked"
NO_BRANCH = "no branch recorded"
# A non-first session's handover comment starts with this; the first writer's check lists the lane.
IDLE_PREFIX = "idle lane:"
DEFAULT_LANES = 3  # spec, Terms "N"
LAG_NOTICE = "tracker data come from the bead export, which may lag behind the live tracker"


class ReadError(Exception):
    """A source could not be read; the message says which."""


@dataclass
class Tracker:
    records: dict[str, dict]
    live: bool  # the records come from the live tracker
    writable: bool  # tools/bd is available for writes
    source: Path  # the render the records were read from
    notices: list[str] = field(default_factory=list)


@dataclass
class Claim:
    bead: str
    title: str
    assignee: str
    branch: str | None
    age: timedelta | None
    basis: str | None  # "commit", "claim" or "updated_at"
    stale: bool
    missing_branch: bool
    idle_note: str | None


@dataclass
class Report:
    claims: list[Claim]
    parked: list[dict]
    exceptions: list[tuple[str, str]]
    notices: list[str]
    errors: list[str]

    @property
    def stale(self) -> list[Claim]:
        return [c for c in self.claims if c.stale]


def git(root: Path, *args: str, timeout: float = 120) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, timeout=timeout, check=False
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return subprocess.CompletedProcess(["git", *args], 1, "", str(exc))


def main_checkout(root: Path) -> Path:
    """The main checkout of the repository `root` belongs to (`root` itself outside a worktree)."""
    done = git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    return Path(done.stdout.strip()).parent if done.returncode == 0 and done.stdout.strip() else root


def read_lanes(root: Path) -> int:
    """N from `harness-limits.yaml`: 3 when the file or the value is not there, an error when it is invalid."""
    path = root / LIMITS_FILE
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return DEFAULT_LANES
    except (OSError, UnicodeDecodeError, yaml.YAMLError) as exc:
        raise ReadError(f"{LIMITS_FILE} not readable: {type(exc).__name__}") from None
    if data is None or (isinstance(data, dict) and data.get("lanes") is None):
        return DEFAULT_LANES
    lanes = data.get("lanes") if isinstance(data, dict) else None
    if not isinstance(lanes, int) or isinstance(lanes, bool) or lanes < 1:
        raise ReadError(f"{LIMITS_FILE}: `lanes` must be a whole number of at least 1")
    return lanes


def shape_errors(records: dict[str, dict]) -> list[str]:
    """Where a record's fields are not what this check reads; an unknown shape is never read as empty."""

    def is_comment(comment: object) -> bool:
        return isinstance(comment, dict) and all(isinstance(comment.get(k), str) for k in ("text", "created_at"))

    found = []
    for bead, record in sorted(records.items()):
        for name in ("assignee", "notes", "updated_at"):
            if record.get(name) is not None and not isinstance(record[name], str):
                found.append(f"{bead}: `{name}` is not a text")
        labels = record.get("labels")
        if labels is not None and not (isinstance(labels, list) and all(isinstance(x, str) for x in labels)):
            found.append(f"{bead}: `labels` is not a list of texts")
        comments = record.get("comments")
        if comments is not None and not (isinstance(comments, list) and all(map(is_comment, comments))):
            found.append(f"{bead}: `comments` is not a list of entries with `text` and `created_at`")
        count = record.get("comment_count")
        if isinstance(count, int) and count > 0 and not comments:
            found.append(f"{bead}: comments are counted but not part of the render")
    return found


def read_tracker(root: Path) -> Tracker:
    """The tracker state of `root` through the one access point, `bead_render.render_pfad`."""
    bd = root / "tools" / "bd"
    writable = bd.is_file() and os.access(bd, os.X_OK)
    preset = bool(os.environ.get(bead_render.UMGEBUNGS_RENDER, "").strip())
    try:
        path = bead_render.render_pfad(root)
    except (OSError, RuntimeError) as exc:
        raise ReadError(f"Bead export missing or empty: {exc}") from None
    records = reg._bead_records(path)
    if records is None:
        raise ReadError(f"Bead export {path} missing or empty")
    wrong = shape_errors(records)
    if wrong:
        raise ReadError("tracker records do not have the expected shape: " + "; ".join(wrong[:5]))
    notices = [LAG_NOTICE] if preset else []
    return Tracker(records, live=not preset, writable=writable, source=path, notices=notices)


def note_lines(record: dict) -> list[str]:
    notes = record.get("notes")
    return notes.split("\n") if isinstance(notes, str) else []


def recorded_branch(record: dict) -> str | None:
    """The newest `branch: <name>` note line; older lines stay as history."""
    for line in reversed(note_lines(record)):
        match = re.fullmatch(r"branch:\s*(\S+)\s*", line)
        if match:
            return match.group(1)
    return None


def parse_time(text: object) -> datetime | None:
    if not isinstance(text, str):
        return None
    try:
        moment = datetime.fromisoformat(text.strip())
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.replace(tzinfo=UTC)


def claimed_since(record: dict) -> datetime | None:
    times = []
    for line in note_lines(record):
        match = re.fullmatch(r"in_progress_since:\s*(\S+)\s*", line)
        moment = parse_time(match.group(1)) if match else None
        if moment:
            times.append(moment)
    return max(times) if times else None


def is_parked(record: dict) -> bool:
    labels = record.get("labels")
    return record.get("status") == "open" and isinstance(labels, list) and PARKED in labels


def _idle_note(record: dict, since: datetime | None) -> str | None:
    """The newest `idle lane:` comment written after the latest claim."""
    found = None
    for comment in record.get("comments") or []:
        text = comment.get("text") if isinstance(comment, dict) else None
        if not isinstance(text, str):
            continue
        line = next((x.strip() for x in text.split("\n") if x.strip().startswith(IDLE_PREFIX)), None)
        written = parse_time(comment.get("created_at"))
        if line and (since is None or written is None or written >= since):
            found = line
    return found


def remote_name(root: Path) -> str:
    """`origin`, or the only remote of a clone that names it otherwise."""
    names = git(root, "remote").stdout.split()
    return names[0] if len(names) == 1 else "origin"


def base_ref(root: Path) -> str | None:
    """The remote-tracking ref of the remote's default branch, or None when it cannot be read."""
    prefix = f"refs/remotes/{remote_name(root)}/"
    head = git(root, "symbolic-ref", "--quiet", f"{prefix}HEAD").stdout.strip()
    for ref in (head, f"{prefix}main", f"{prefix}master"):
        if ref.startswith(prefix) and git(root, "rev-parse", "--verify", "--quiet", ref).returncode == 0:
            return ref
    return None


def _branch_refs(root: Path, fetch: bool, notices: list[str]) -> set[str] | None:
    """Names of the branches on the remote, or None when they or the default branch cannot be read."""
    remote = remote_name(root)
    if fetch:
        done = git(root, "fetch", "--quiet", "--prune", remote, timeout=60)
        if done.returncode != 0:
            notices.append("git fetch failed: branch data come from the cached refs")
    prefix = f"refs/remotes/{remote}/"
    done = git(root, "for-each-ref", "--format=%(refname)", prefix.rstrip("/"))
    if done.returncode != 0 or base_ref(root) is None:
        return None
    return {line[len(prefix) :] for line in done.stdout.split("\n") if line.startswith(prefix)}


def _commit_time(root: Path, branch: str) -> tuple[bool, datetime | None]:
    done = git(root, "log", "--format=%ct", f"{base_ref(root)}..refs/remotes/{remote_name(root)}/{branch}", "--")
    if done.returncode != 0:
        return False, None
    stamps = [int(line) for line in done.stdout.split() if line.isdigit()]
    return True, datetime.fromtimestamp(max(stamps), UTC) if stamps else None


def assess(root: Path, tracker: Tracker | None = None, now: datetime | None = None, fetch: bool = True) -> Report:
    """The one check every view renders."""
    now = now or datetime.now(UTC)
    report = Report([], [], [], [], [])
    if tracker is None:
        try:
            tracker = read_tracker(root)
        except ReadError as exc:
            report.errors.append(f"tracker not read: {exc}")
            return report
    report.notices.extend(tracker.notices)
    refs = _branch_refs(root, fetch, report.notices)
    if refs is None:
        report.errors.append("branch data not read: the remote's refs (including its default branch) are not readable")
    for bead in sorted(tracker.records):
        record = tracker.records[bead]
        for line in note_lines(record):
            match = re.match(r"over-limit:\s*(\S+)\s+reason:", line)
            moment = parse_time(match.group(1)) if match else None
            if moment and now - moment <= EXCEPTION_WINDOW:
                report.exceptions.append((bead, line.strip()))
        if is_parked(record):
            report.parked.append(record)
        if record.get("status") != "in_progress":
            continue
        branch = recorded_branch(record)
        since = claimed_since(record)
        missing = False
        committed = None
        readable = True
        if branch is not None:
            if refs is None:
                readable = False
            elif branch not in refs:
                missing = True
            else:
                readable, committed = _commit_time(root, branch)
                if not readable:
                    report.errors.append(f"branch data not read: history of {branch} ({bead})")
        if committed is not None:
            start, basis = committed, "commit"
        elif since is not None:
            start, basis = since, "claim"
        else:
            start, basis = parse_time(record.get("updated_at")), "updated_at"
        age = now - start if readable and start is not None else None
        if readable and start is None:
            report.errors.append(f"age not read: {bead} has neither a claim time nor updated_at")
        stale = branch is None or (not missing and age is not None and age >= STALE_AFTER)
        report.claims.append(
            Claim(
                bead=bead,
                title=str(record.get("title") or "(no title)"),
                assignee=str(record.get("assignee") or ""),
                branch=branch,
                age=age,
                basis=basis if age is not None else None,
                stale=stale,
                missing_branch=missing,
                idle_note=_idle_note(record, since),
            )
        )
    return report


def format_age(claim: Claim) -> str:
    if claim.age is None:
        return "age unknown"
    hours = max(0, int(claim.age.total_seconds() // 3600))
    basis = {"commit": "last commit", "claim": "claim time", "updated_at": "updated_at fallback, no claim time"}
    return f"age {hours // 24}d {hours % 24}h ({basis[claim.basis]})"


def claim_line(claim: Claim) -> str:
    return f"- {claim.bead} · {claim.title} · branch {claim.branch or NO_BRANCH} · {format_age(claim)}"


def render(report: Report, view: str = "start") -> str:
    lines: list[str] = [f"NOT READ: {error}" for error in report.errors]
    lines.extend(f"notice: {notice}" for notice in report.notices)
    count = f"stale claims: {len(report.stale)}" + (" (incomplete read)" if report.errors else "")
    if view == "handover":
        lines.append(f"Beads in progress: {len(report.claims)}" + (" (incomplete read)" if report.errors else ""))
        for claim in report.claims:
            mark = " · STALE" if claim.stale else ""
            mark += " · branch missing on origin" if claim.missing_branch else ""
            lines.append(claim_line(claim) + mark)
        lines.append(f"Parked beads: {len(report.parked)}")
        for record in report.parked:
            parking = [x for x in note_lines(record) if x.startswith("parked:")]
            detail = parking[-1] if parking else f"branch: {recorded_branch(record) or NO_BRANCH}"
            lines.append(f"- {record['id']} · {record.get('title') or '(no title)'} · {detail}")
        lines.append(f"Limit exceptions of the last 7 days: {len(report.exceptions)}")
        lines.extend(f"- {bead} · {line}" for bead, line in report.exceptions)
    else:
        lines.append(count)
        lines.extend(claim_line(claim) for claim in report.stale)
    missing = [c for c in report.claims if c.missing_branch]
    if missing and view != "handover":
        lines.append(f"branch missing on origin: {len(missing)}")
        lines.extend(claim_line(claim) for claim in missing)
    idle = [c for c in report.claims if c.idle_note]
    if idle:
        lines.append("idle lanes reported by another session, for the first writer to park:")
        lines.extend(f"- {c.bead} · {c.idle_note}" for c in idle)
    if view == "wake":
        lines.append(f"for the lane-watch.log summary line: {count}")
    return "\n".join(lines)


def main(argv: list[str] | None = None, root: Path | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    view = parser.add_mutually_exclusive_group()
    view.add_argument("--wake", action="store_true", help="night-run wake view")
    view.add_argument("--handover", action="store_true", help="session handover view")
    args = parser.parse_args(argv)
    root = root or reg.REPO
    report = assess(root)
    try:
        read_lanes(root)
    except ReadError as exc:
        report.errors.append(str(exc))
    print(render(report, "wake" if args.wake else "handover" if args.handover else "start"))
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
