#!/usr/bin/env python3
"""adoption.py — the day a repository adopted a gate that exempts older changes.

A gate that holds only the changes begun after it came (the class minimums of
`interview-minimums`) needs that day per repository, and the day is not the
kit's to give: `decisions/adoption.yaml` stays in its repository and maps a
gate id of `decisions/gates.yaml` to the day, an unquoted YAML date:

    schema_version: 1
    adopted:
      interview-minimums: 2026-10-08

A gate whose duty for one class starts on a later day keeps that day under
its own id with a suffix: `interview-minimums-architectural` holds the day from
which the architectural class owes its five (bead coding-harness-hg6w). Such a
key is no gate id of `decisions/gates.yaml`; the gate that owns the prefix is
its only reader, through `adopted_or_absent`, and its absence keeps the older
rule.

`adopted_on(root, gate)` reads gate adoption days. It neither writes nor guesses a
day: a record it cannot read, or a gate with no day in it, raises
`NotRecorded`, and the caller says "not measured" (ADR 0014, ADR 0013 for the
second reader, bead coding-harness-wpv). `adopted_or_absent(root, gate)`
serves the caller that keeps an older rule while an entry was never recorded:
absence returns `None`, while a record that cannot be read at all and a
present day that is no unquoted date still raise `NotRecorded` — an absent
entry and an invalid one must not read the same.

The commit identity window also binds an anchor commit to its unquoted date;
a missing date or malformed date refuses the record. `anchor_boundary` validates
the boundary, `anchor_day_fault` compares the anchor's UTC committer day, and
`anchor_window_size` counts the dated window. `AnchorRecord` carries the date.
"""

from __future__ import annotations

import os
import subprocess
import sys
from dataclasses import dataclass
from datetime import UTC, date, datetime
from pathlib import Path

import venv_guard  # noqa: F401
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_adr_answers  # noqa: E402 — the one strict YAML reader of the decisions files

RECORD = "decisions/adoption.yaml"
ANCHOR_KEY = "commit_identity_anchor"
_ANCHOR_DATE_REMEDY = f"under `{ANCHOR_KEY}`, add `date: <the anchor commit's committer day, UTC>` (unquoted)"
_ANCHOR_DATE_CORRECTION = f"under `{ANCHOR_KEY}`, correct `date: <the anchor commit's committer day, UTC>` (unquoted)"


class NotRecorded(Exception):  # noqa: N818 — a verdict, not an error class
    """The day cannot be read from the record. The message names the record and the line to add."""


def _remedy(gate: str) -> str:
    return f"{RECORD} needs `schema_version: 1` and, under `adopted:`, the line `  {gate}: YYYY-MM-DD` (unquoted)"


def _load_record(text: str, gate: str | None = None) -> object:
    """Read both consumers' record and identify impossible dates at their actual key."""
    try:
        return check_adr_answers.strict_load(text)
    except yaml.YAMLError as exc:
        remedy = f" — {_remedy(gate)}" if gate is not None else ""
        raise NotRecorded(f"{RECORD} is not valid YAML ({' '.join(str(exc).split())}){remedy}") from None
    except ValueError as exc:
        node = yaml.compose(text)
        if isinstance(node, yaml.MappingNode):
            for key, value in node.value:
                if key.value not in ("adopted", ANCHOR_KEY) or not isinstance(value, yaml.MappingNode):
                    continue
                for field, scalar in value.value:
                    if scalar.tag != "tag:yaml.org,2002:timestamp":
                        continue
                    try:
                        datetime.fromisoformat(scalar.value.replace("Z", "+00:00"))
                    except ValueError:
                        if key.value == ANCHOR_KEY and field.value == "date":
                            remedy = _ANCHOR_DATE_CORRECTION
                        else:
                            remedy = f"under `{key.value}:`, correct `{field.value}: YYYY-MM-DD` (unquoted)"
                        requested = f" — {_remedy(gate)}" if gate is not None else ""
                        raise NotRecorded(f"{RECORD} has an impossible date — {remedy}{requested}") from None
        remedy = f" — {_remedy(gate)}" if gate is not None else ""
        raise NotRecorded(f"{RECORD} has an invalid value ({' '.join(str(exc).split())}){remedy}") from None


def _adopted(root: Path, gate: str) -> dict:
    """The validated `adopted:` mapping of the record, or NotRecorded — the one strict read."""
    path = root / RECORD
    try:
        text = path.read_bytes().decode("utf-8")
    except FileNotFoundError:
        raise NotRecorded(f"{RECORD} does not exist — {_remedy(gate)}") from None
    except (OSError, UnicodeDecodeError) as exc:
        raise NotRecorded(f"{RECORD} cannot be read ({exc}) — {_remedy(gate)}") from None
    data = _load_record(text, gate)
    if not isinstance(data, dict):
        raise NotRecorded(f"{RECORD} is not a YAML mapping — {_remedy(gate)}")
    version = data.get("schema_version")
    if not (type(version) is int and version == 1):
        raise NotRecorded(f"{RECORD} lacks `schema_version: 1` (it holds {version!r}) — {_remedy(gate)}")
    adopted = data.get("adopted")
    if not isinstance(adopted, dict):
        raise NotRecorded(f"{RECORD} has no `adopted:` mapping — {_remedy(gate)}")
    return adopted


def _day(adopted: dict, gate: str) -> date:
    """The unquoted date recorded for `gate`, or NotRecorded — no entry, no guess."""
    if gate not in adopted:
        raise NotRecorded(f"{RECORD} holds no day for {gate} — {_remedy(gate)}")
    day = adopted[gate]
    if type(day) is not date:
        raise NotRecorded(f"{RECORD} holds {day!r} for {gate}, which is no unquoted date — {_remedy(gate)}")
    return day


@dataclass(frozen=True)
class AnchorRecord:
    """What the record says about the commit-identity check's window.

    `commit` holds the recorded commit, else None; `declared` says whether
    the record declares the key at all; `reason` is the named skip reason
    for a window that is not configured (decisions.md S-17). `day` is the
    date recorded beside the commit, set whenever `commit` is.
    """

    commit: str | None
    declared: bool
    reason: str
    day: date | None = None


def _anchor_record(text: str) -> AnchorRecord:
    """One record's text, read: the commit and day it names, or the named reason it names none.

    A record that cannot be parsed raises `NotRecorded` — the check fails, it
    does not guess — and so does a named commit without an unquoted date. A
    record without the key, or with a key that names no commit, is a window
    that is not configured: returned, not raised, so the history check skips
    with the named reason.
    """
    data = _load_record(text)
    if not isinstance(data, dict):
        raise NotRecorded(f"{RECORD} is not a YAML mapping")
    if ANCHOR_KEY not in data:
        return AnchorRecord(
            commit=None,
            declared=False,
            reason=f"no anchor is configured: {RECORD} names no `{ANCHOR_KEY}`",
        )
    value = data[ANCHOR_KEY]
    commit = value.get("commit") if isinstance(value, dict) else value
    if not isinstance(commit, str) or not commit.strip():
        return AnchorRecord(
            commit=None,
            declared=True,
            reason=f"no anchor is configured: `{ANCHOR_KEY}` in {RECORD} names no commit",
        )
    day = value.get("date") if isinstance(value, dict) else None
    if not isinstance(value, dict) or "date" not in value:
        raise NotRecorded(f"{RECORD} names an anchor commit without a date — {_ANCHOR_DATE_REMEDY}")
    if type(day) is not date:
        raise NotRecorded(
            f"{RECORD} holds {day!r} as the anchor date, which is no unquoted date — {_ANCHOR_DATE_CORRECTION}"
        )
    return AnchorRecord(commit=commit.strip(), declared=True, reason="", day=day)


# The refs that carry the maintainer's record: the local `main`, and `origin/main` for a
# hosted pull-request checkout, which has no local `main` at all (review row L1-4).
MAIN_REFS = ("main", "origin/main")


# The overrides every read carries (review row L2-7): `-c` outranks every configuration
# level, so a developer's or a repository's settings cannot quote a path or add lines to an
# answer this reader parses. The global configuration is not scrubbed: a CI checkout may need
# its `safe.directory` entry to read the repository at all.
READ_OVERRIDES = ("-c", "core.quotePath=false", "-c", "log.showSignature=false", "-c", "color.ui=never")
GIT_TIMEOUT_SECONDS = 60


def _git_read(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    """One read-only git call in `root`, kept whole so the caller reads its exit code.

    A call that does not answer in time, or cannot start, raises `NotRecorded`: an unread
    record is not an absent one (spec criterion 9).
    """
    try:
        return subprocess.run(
            ["git", *READ_OVERRIDES, "-C", str(root), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
            env={**os.environ, "LC_ALL": "C"},
            timeout=GIT_TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        raise NotRecorded(f"git {args[0]} did not answer within {GIT_TIMEOUT_SECONDS} s in {root}") from None
    except OSError as exc:
        raise NotRecorded(f"git {args[0]} could not be started in {root} ({exc})") from None


def _records_text_from_main(root: Path) -> list[str]:
    """The record's copies on `main` and `origin/main`, read through git, in that order.

    An older branch's tree predates the key the maintainer records on `main`
    (decisions.md#Q-2, reading A — the branch is skipped until main is merged
    in). Reading `main`'s copy is what lets such a branch name the anchor its
    history actually lacks, so reachability from the anchor decides (S-19,
    reading B), not which tree happens to be checked out.

    Only a definite absence is empty: `root` outside any git repository, a ref
    that does not exist, or a ref whose tree holds no record. Any other git
    failure — a damaged repository, an unreadable object — raises `NotRecorded`
    with git's diagnostic (spec criterion 9): an unread record is not an absent one.
    """
    inside = _git_read(root, "rev-parse", "--git-dir")
    if inside.returncode != 0:
        if "not a git repository" in inside.stderr:
            return []
        raise NotRecorded(f"git cannot read the repository at {root}: {' '.join(inside.stderr.split())}")
    texts: list[str] = []
    for ref in MAIN_REFS:
        # `--verify --quiet` exits 1, silently, exactly when the name does not resolve: the ref
        # is missing or its tree holds no record. Every other exit is a fault.
        probe = _git_read(root, "rev-parse", "--verify", "--quiet", f"{ref}:{RECORD}")
        if probe.returncode == 1 and not probe.stderr.strip():
            continue
        if probe.returncode != 0:
            raise NotRecorded(
                f"git cannot resolve {ref}:{RECORD} (exit {probe.returncode}): {' '.join(probe.stderr.split())}"
            )
        blob = _git_read(root, "cat-file", "blob", probe.stdout.strip())
        if blob.returncode != 0:
            raise NotRecorded(
                f"git cannot read {ref}:{RECORD} (exit {blob.returncode}): {' '.join(blob.stderr.split())}"
            )
        texts.append(blob.stdout)
    return texts


def anchor_boundary(day: date) -> int:
    """The first instant of the window: 00:00 UTC on `day`, in seconds since the epoch."""
    return int(datetime(day.year, day.month, day.day, tzinfo=UTC).timestamp())


def anchor_day_fault(root: Path, commit: str, day: date) -> str | None:
    """The named date fault when `day` is not the UTC day `commit` was committed on, else None.

    A mismatched recorded date returns a named fault. The caller asks only for a
    commit it can resolve. A git fault raises `NotRecorded`.
    """
    shown = _git_read(root, "log", "-1", "--format=%ct", f"{commit}^{{commit}}", "--")
    if shown.returncode != 0:
        raise NotRecorded(f"git cannot read the date of anchor {commit}: {' '.join(shown.stderr.split())}")
    try:
        committed = datetime.fromtimestamp(int(shown.stdout.strip()), tz=UTC).date()
    except (ValueError, OverflowError, OSError) as exc:
        raise NotRecorded(f"git names no committer date for anchor {commit} ({exc})") from None
    if committed == day:
        return None
    return (
        f"{RECORD} records the anchor date {day.isoformat()}, but anchor {commit[:12]} was committed on "
        f"{committed.isoformat()} (UTC)"
    )


def anchor_window_size(root: Path, commit: str, day: date) -> int | None:
    """How many non-merge commits of `commit..HEAD` were authored from `day` on; `None` off the branch.

    The window begins at 00:00 UTC on `day`, read from each commit's author instant.

    A branch older than the anchor does not contain it, so the history check skips there
    (archived `commit-identity` spec criterion 8) and this answer is `None`, never a failure. A git fault raises
    `NotRecorded`: the window could not be read, which is not an empty one.
    """
    git = ["git", "-c", "core.hooksPath=/dev/null", "-C", str(root)]
    try:
        ancestor = subprocess.run(
            [*git, "merge-base", "--is-ancestor", commit, "HEAD"], capture_output=True, check=False
        )
        if ancestor.returncode == 1:
            return None
        if ancestor.returncode != 0:
            raise NotRecorded(f"could not read ancestry of anchor {commit}")
        authored = subprocess.run(
            [*git, *READ_OVERRIDES, "log", "--no-merges", "--format=%at", f"{commit}..HEAD"],
            capture_output=True,
            text=True,
            check=True,
        )
        boundary = anchor_boundary(day)
        return sum(int(instant) >= boundary for instant in authored.stdout.splitlines())
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        raise NotRecorded(f"could not read the window after anchor {commit} ({exc})") from None


def commit_identity_anchor(root: Path, *, checkout_only: bool = False) -> AnchorRecord:
    """The commit `root` records under `commit_identity_anchor` (bead coding-harness-5ane.21).

    The key is the one place a repository configures the identity check's
    window (S-15, S-17); only the maintainer sets or moves it
    (decisions.md#Q-3). A mapping `{commit: ..., date: YYYY-MM-DD}` is read;
    a commit without an unquoted date, a plain commit string included, raises
    `NotRecorded`, and the record that named it is never replaced by another.
    A record that cannot be read or parsed raises `NotRecorded` — the check
    fails, it does not guess.

    When the checked-out tree itself names no commit — the record is missing
    from it, or the branch predates the key — the record is read from `main`
    as well, and from `origin/main` where a hosted checkout has no local
    `main`: the maintainer records the anchor there, and a branch that has
    not merged `main` skips over the anchor its history lacks, not over one
    it never saw (decisions.md#Q-2 reading A, S-19 reading B). `main` naming
    no commit either leaves the checkout's own reason standing; a git fault
    while reading `main` raises `NotRecorded`.
    """
    record: AnchorRecord | None
    try:
        record = _anchor_record((root / RECORD).read_bytes().decode("utf-8"))
    except FileNotFoundError:
        record = None
    except (OSError, UnicodeDecodeError) as exc:
        raise NotRecorded(f"{RECORD} cannot be read ({exc})") from None
    if not checkout_only and (record is None or record.commit is None):
        for from_main in _records_text_from_main(root):
            if not from_main.strip():
                continue
            main_record = _anchor_record(from_main)
            if main_record.commit is not None:
                return main_record
    if record is not None:
        return record
    return AnchorRecord(
        commit=None,
        declared=False,
        reason=f"no anchor is configured: {RECORD} does not exist",
    )


def adopted_on(root: Path, gate: str) -> date:
    """The day `root` adopted `gate`, or NotRecorded."""
    return _day(_adopted(root, gate), gate)


def adopted_or_absent(root: Path, gate: str) -> date | None:
    """The day `root` adopted `gate`, or None when the record holds no entry for it.

    An absent entry and a present invalid one must not read the same: the
    caller that keeps an older rule until a day is recorded reads here, and a
    recorded day it cannot read stops it. A record that cannot be read at all
    raises `NotRecorded`, exactly as `adopted_on` does."""
    adopted = _adopted(root, gate)
    if gate not in adopted:
        return None
    return _day(adopted, gate)
