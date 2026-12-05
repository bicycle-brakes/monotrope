#!/usr/bin/env python3
"""adoption.py — the day a repository adopted a gate that exempts older changes.

A gate that holds only the changes begun after it came (the class minimums of
`interview-minimums`) needs that day per repository, and the day is not the
kit's to give: `decisions/adoption.yaml` stays in its repository and maps a
gate id of `decisions/gates.yaml` to the day, an unquoted YAML date:

    schema_version: 1
    adopted:
      interview-minimums: 2026-10-08

`adopted_on(root, gate)` is the one reader. It neither writes nor guesses a
day: a record it cannot read, or a gate with no day in it, raises
`NotRecorded`, and the caller says "not measured" (ADR 0014, ADR 0013 for the
second reader, bead coding-harness-wpv).
"""

from __future__ import annotations

import os
import subprocess
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import venv_guard  # noqa: F401
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_adr_answers  # noqa: E402 — the one strict YAML reader of the decisions files

RECORD = "decisions/adoption.yaml"
ANCHOR_KEY = "commit_identity_anchor"


class NotRecorded(Exception):  # noqa: N818 — a verdict, not an error class
    """The day cannot be read from the record. The message names the record and the line to add."""


def _remedy(gate: str) -> str:
    return f"{RECORD} needs `schema_version: 1` and, under `adopted:`, the line `  {gate}: YYYY-MM-DD` (unquoted)"


def adopted_on(root: Path, gate: str) -> date:
    """The day `root` adopted `gate`, or NotRecorded."""
    path = root / RECORD
    try:
        text = path.read_bytes().decode("utf-8")
    except FileNotFoundError:
        raise NotRecorded(f"{RECORD} does not exist — {_remedy(gate)}") from None
    except (OSError, UnicodeDecodeError) as exc:
        raise NotRecorded(f"{RECORD} cannot be read ({exc}) — {_remedy(gate)}") from None
    try:
        data = check_adr_answers.strict_load(text)
    except (yaml.YAMLError, ValueError) as exc:  # ValueError: an impossible date such as 2026-02-30
        raise NotRecorded(f"{RECORD} is not valid YAML ({' '.join(str(exc).split())}) — {_remedy(gate)}") from None
    if not isinstance(data, dict):
        raise NotRecorded(f"{RECORD} is not a YAML mapping — {_remedy(gate)}")
    version = data.get("schema_version")
    if not (type(version) is int and version == 1):
        raise NotRecorded(f"{RECORD} lacks `schema_version: 1` (it holds {version!r}) — {_remedy(gate)}")
    adopted = data.get("adopted")
    if not isinstance(adopted, dict):
        raise NotRecorded(f"{RECORD} has no `adopted:` mapping — {_remedy(gate)}")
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
    for a window that is not configured (decisions.md S-17).
    """

    commit: str | None
    declared: bool
    reason: str


def _anchor_record(text: str) -> AnchorRecord:
    """One record's text, read: the commit it names, or the named reason it names none.

    A record that cannot be parsed raises `NotRecorded` — the check fails, it
    does not guess. A record without the key, or with a key that names no
    commit, is a window that is not configured: returned, not raised, so the
    history check skips with the named reason.
    """
    try:
        data = check_adr_answers.strict_load(text)
    except (yaml.YAMLError, ValueError) as exc:
        raise NotRecorded(f"{RECORD} is not valid YAML ({' '.join(str(exc).split())})") from None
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
    return AnchorRecord(commit=commit.strip(), declared=True, reason="")


def _record_text_from_main(root: Path) -> str | None:
    """The record's copy on `main`, read through git; None when `main` keeps none.

    An older branch's tree predates the key the maintainer records on `main`
    (decisions.md#Q-2, reading A — the branch is skipped until main is merged
    in). Reading `main`'s copy is what lets such a branch name the anchor its
    history actually lacks, so reachability from the anchor decides (S-19,
    reading B), not which tree happens to be checked out.
    """
    done = subprocess.run(
        ["git", "-C", str(root), "show", f"main:{RECORD}"],
        capture_output=True,
        text=True,
        errors="replace",
        check=False,
        env={**os.environ, "LC_ALL": "C"},
    )
    if done.returncode != 0 or not done.stdout.strip():
        return None
    return done.stdout


def commit_identity_anchor(root: Path) -> AnchorRecord:
    """The commit `root` records under `commit_identity_anchor` (bead coding-harness-5ane.21).

    The key is the one place a repository configures the identity check's
    window (S-15, S-17); only the maintainer sets or moves it
    (decisions.md#Q-3, #Q-6). A plain commit string or a mapping
    `{commit: ..., date: YYYY-MM-DD}` is read. A record that cannot be read
    or parsed raises `NotRecorded` — the check fails, it does not guess.

    When the checked-out tree itself names no commit — the record is missing
    from it, or the branch predates the key — the record is read from `main`
    as well: the maintainer records the anchor there, and a branch that has
    not merged `main` skips over the anchor its history lacks, not over one
    it never saw (decisions.md#Q-2 reading A, S-19 reading B). `main` naming
    no commit either leaves the checkout's own reason standing.
    """
    record: AnchorRecord | None
    try:
        record = _anchor_record((root / RECORD).read_bytes().decode("utf-8"))
    except FileNotFoundError:
        record = None
    except (OSError, UnicodeDecodeError) as exc:
        raise NotRecorded(f"{RECORD} cannot be read ({exc})") from None
    if record is None or record.commit is None:
        from_main = _record_text_from_main(root)
        if from_main is not None:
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
