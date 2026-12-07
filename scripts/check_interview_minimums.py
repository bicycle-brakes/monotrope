#!/usr/bin/env python3
"""check_interview_minimums.py — the phase-1a interview is owed where minimums stand.

The rules are the maintainer's ten decisions of 2026-10-08
(`plans/changes/archive/2026-10-08-interview-minimums/decisions.md`):

- a `feature` owes at least three counted interview records;
- a change that claims a file under `docs/adr/` in its spec header
  (`adr_files`) and whose diff edits it owes five, whatever its class; a
  feature that is also an ADR change owes five in total, never the sum (Q-1);
- a `spike` owes three counted records — learning goal, time budget,
  expected outcome — or a skip record with its reason (Q-3);
- a `bounded` change owes at least one counted record or a skip record with
  its reason (Q-6);
- an `architectural` change owes five from its own adoption day, whether or
  not its diff edits an ADR: `decisions/adoption.yaml` records that day under
  `interview-minimums-architectural`, the later of it and the gate's day
  decides, and the effective day itself stays exempt. A repository without
  the entry keeps the old rule — no architectural class minimum — and the
  gate reports the not-adopted minimum on every run that measures an
  architectural change dated after the gate's day; an entry that is present
  but cannot be read stops the run (exit 3). An ADR edit a change does not
  claim is the unclaimed finding, not the five (ADR 0014).

Counted means: `status: answered`, `answered_by: maintainer`, and the first
occurrence of its question id in the file (Q-5). Agent answers, open
questions and repeated confirmations do not count. A skip record is a
`## SKIP · interview` block with `status: skipped` and a non-empty `reason:`;
a skip without its reason is not a skip. This check counts documented human
answers; it cannot see who wrote them — the merge confirms them (ADR 0008),
exactly the limit `check_adr_answers.py` states for its own file.

Prospective only (Q-4, Q-8): a change is subject when its spec `date` is
later than the repository's adoption day (`decisions/adoption.yaml`, read
through `scripts/adoption.py`; ADR 0014); the stock, active and archived,
stays exempt. A repository without that record is not measured (exit 3).
The architectural minimum runs on its own entry in the same record, and the
later of the two days governs it — a change between the days owes nothing.

The diff is the `stage2.change_diff()` states — `git diff <base>` covers
committed, staged and unstaged paths, untracked files come from
`ls-files --others` — restricted to `docs/adr/**`. An ADR edit belongs to the
change of the diff that claims the file under `adr_files` in its spec header
(ADR 0014): the claim alone decides, never the folders the diff touches and
never an ADR's text. An edit no change of the diff claims, or two claim, is a
finding; each claimant owes its five records. A claim that cannot be read is a
finding in every spec. A subject feature's answer to the ADR question agrees
with its claim: "yes" with at least one claimed file, "no" with none.

Base rule (Q-7): a genuine checkout of `main` compares against the first
parent (`HEAD^`); every other state — feature branch, detached HEAD,
worktree — compares against `merge-base(HEAD, origin/main)`. When no base
can be built, the gate says so with exit 3 instead of guessing green
(bead coding-harness-4t8's rule: unmeasured is red on a block gate).

Usage:
    python3 scripts/check_interview_minimums.py                # this repository
    python3 scripts/check_interview_minimums.py --root DIR     # another tree (tests)
    python3 scripts/check_interview_minimums.py --change NAME  # one change (the spec gate)
Exit: 0 = nothing found, 1 = findings, 3 = could not measure.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import venv_guard  # noqa: F401
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adoption  # noqa: E402 — the one reader of the adoption record
import check_adr_answers  # noqa: E402 — the one reader of the answer format

REPO_ROOT = Path(__file__).resolve().parent.parent

# The id of this gate in decisions/gates.yaml: the key of its adoption day. A
# change is subject when its spec date is strictly later than that day (Q-8).
GATE = "interview-minimums"

# The architectural minimum runs on its own entry of the same record, read
# separately: the later of the two days decides and exempts that day itself.
# An entry that is present but invalid stops the run; an absent one keeps the
# old rule, and the run reports the not-adopted minimum when it measures an
# architectural change dated after the gate's day.
ARCH_GATE = "interview-minimums-architectural"

CHANGES_DIR = "plans/changes"
ARCHIVE = "archive"
ADR_DIR = "docs/adr"

CLASSES = ("spike", "bounded", "feature", "architectural")
# The class minimums once a repository has adopted them. The architectural
# minimum holds only from its own adoption day (`ARCH_GATE` above); without
# that entry the old rule stands — an architectural change owes no class
# minimum — and the run reports the not-adopted minimum instead.
MINIMUMS = {"feature": 3, "spike": 3, "bounded": 1, "architectural": 5}

# A first line `---`, the header, the next line that is `---` — the same
# block rule check_adr_answers.py parses spec headers with, byte for byte,
# so the two gates cannot disagree about what a header is.
_BLOCK = re.compile(r"\A﻿?---\r?\n(.*?)^---[ \t]*\r?$", re.S | re.M)
_CLASS_LINE = re.compile(
    r"""^class:[ \t]+(?:"([^"\n]*)"|'([^'\n]*)'|([^\s"'#]\S*))(?:[ \t]+\#.*)?[ \t]*\r?$""",
    re.M,
)
_DATE_LINE = re.compile(r"^date:[ \t]*(\S+)(?:[ \t]+\#.*)?[ \t]*\r?$", re.M)

# One interview record: `## Q-<id> · <title>` and its field lines. One skip
# record: `## SKIP · interview` with `status: skipped` and a `reason:`.
# The `## ` itself is split away before these match the heading.
_RECORD = re.compile(r"^(Q-[^\s·]+)[ \t]*·[ \t]*(.*)$")
_SKIP_HEADING = re.compile(r"^SKIP[ \t]*·[ \t]*interview[ \t]*$")
_FIELDS = ("asked", "answer", "answered_by", "status", "reason")
_FIELD_LINE = re.compile(r"^(?P<name>" + "|".join(_FIELDS) + r"):[ \t]*(?P<value>.*)$")


def required_minimum(klass: str, arch_adopted: bool) -> int:
    """The counted records a class owes. The one reader of `MINIMUMS`: the
    architectural five holds only where the repository recorded its own
    adoption day (`ARCH_GATE`); without it the old rule — none — stands."""
    if klass == "architectural" and not arch_adopted:
        return 0
    return MINIMUMS[klass]


class CannotMeasure(Exception):  # noqa: N818 — a verdict, not an error class
    """The question cannot be answered here. Exit 3, nothing measured."""


# ---------------------------------------------------------------------------
# git
# ---------------------------------------------------------------------------


def _git(root: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=False)
    if done.returncode != 0:
        raise CannotMeasure(f"git {' '.join(args)} failed: {done.stderr.strip()}")
    return done.stdout.strip()


def _mainline_ci() -> bool:
    """True in the hosted run that pushes the main line: the derived workflow
    checks out a detached HEAD, so the branch name cannot speak there."""
    return os.environ.get("GITHUB_REF") == "refs/heads/main"


def _base(root: Path) -> str:
    """The comparison base (decisions.md Q-7 and its addendum, loop row L1-2,
    phase-6 rows F-13/F-14/F-15): the first parent on the main line — a
    genuine `main` checkout or the hosted main-line run — else the merge base
    with `origin/main`. A detached HEAD sitting at `origin/main` cannot
    delimit the committed landfall and is NOT MEASURED (exit 3), never
    silently green: on a named branch HEAD equal to the merge base proves
    nothing was committed beyond main, detached it proves nothing."""
    branch = _git(root, "rev-parse", "--abbrev-ref", "HEAD")
    if branch == "main" or _mainline_ci():
        return _git(root, "rev-parse", "HEAD^")
    merge_base = _git(root, "merge-base", "HEAD", "origin/main")
    if branch != "HEAD":
        # a named branch: HEAD == merge base proves nothing was committed
        # beyond main, so the merge base (even when equal to HEAD) is exact
        return merge_base
    if merge_base != _git(root, "rev-parse", "HEAD"):
        return merge_base
    raise CannotMeasure(
        "detached HEAD at origin/main — the committed delta since the base "
        "cannot be delimited; check out main or a named branch"
    )


def _changed_paths(root: Path) -> set[str]:
    """Everything the measured diff holds: committed and unstaged paths
    against the base, the staged index state against the base (phase-6 row
    F-16 — a staged edit whose working file matches the base hides from the
    working-tree diff), and untracked files — the change_diff states."""
    base = _base(root)
    flags = ["--name-only", "--no-renames", "-z"]
    worktree = _git(root, "diff", *flags, base).split("\0")
    index = _git(root, "diff", "--cached", *flags, base).split("\0")
    untracked = _git(root, "ls-files", "-z", "--others", "--exclude-standard").split("\0")
    return {name for name in [*worktree, *index, *untracked] if name}


def _active_changes(root: Path) -> list[Path]:
    """Every change folder that carries a spec — active and archived. The
    adoption day decides who is subject, not the folder's place (phase-6 row
    F-11): a change dated after it owes its interview also once archived,
    while the stock stays exempt wherever it lies."""
    changes = root / CHANGES_DIR
    if not changes.is_dir():
        return []
    folders = [p for p in changes.iterdir() if p.is_dir() and p.name != ARCHIVE and (p / "spec.md").is_file()]
    archive = changes / ARCHIVE
    if archive.is_dir():
        folders.extend(p for p in archive.iterdir() if p.is_dir() and (p / "spec.md").is_file())
    return sorted(folders)


def _spec_class_and_date(spec: Path) -> tuple[str, date | None]:
    """The `class:` and `date:` of a spec header; class "" when absent."""
    try:
        text = spec.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        # `_claim` has already reported the spec as unreadable, so the run is
        # red; this second read must not abort it and lose the findings (F-7)
        return "", None
    block = _BLOCK.match(text)
    if not block:
        return "", None
    header = block.group(1)
    class_match = _CLASS_LINE.search(header)
    klass = class_match.group(1) or class_match.group(2) or class_match.group(3) if class_match else ""
    date_match = _DATE_LINE.search(header)
    spec_date = None
    if date_match:
        # quoted dates and trailing comments are valid YAML metadata — strip
        # them before reading (phase-6 row F-10); a date that still does not
        # parse leaves spec_date None, and the change is then measured rather
        # than silently exempted
        raw = date_match.group(1).split("#", 1)[0].strip().strip("\"'")
        try:
            spec_date = date.fromisoformat(raw)
        except ValueError:
            spec_date = None
    return klass, spec_date


# CommonMark fences, the rule check_criterion_ledger.py and check_question_context.py apply: a fenced
# example is documentation, never a record to count (bead coding-harness-k2r).
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
_FENCE_CLOSE = re.compile(r"^ {0,3}(`{3,}|~{3,})[ \t]*$")


def _unfenced(text: str) -> str:
    """The text with every line inside a fenced code block, fences included, blanked out."""
    lines = text.split("\n")
    marker, length = "", 0
    for i, line in enumerate(lines):
        bare = line.rstrip("\r")  # a CRLF file: the fence is matched without its \r
        if marker:
            closed = _FENCE_CLOSE.match(bare)
            if closed and closed.group(1)[0] == marker and len(closed.group(1)) >= length:
                marker, length = "", 0
            lines[i] = ""
            continue
        opened = _FENCE.match(bare)
        # CommonMark: the info string of a backtick fence holds no backtick (tildes may).
        if opened and not (opened.group(1)[0] == "`" and "`" in bare[opened.end() :]):
            marker, length = opened.group(1)[0], len(opened.group(1))
            lines[i] = ""
    return "\n".join(lines)


def _blocks(text: str) -> list[tuple[str, dict[str, str]]]:
    """Every `## ` block outside a fence as (heading, fields), in document order."""
    found: list[tuple[str, dict[str, str]]] = []
    for block in re.split(r"^## ", _unfenced(text), flags=re.M)[1:]:
        heading = block.split("\n", 1)[0]
        fields: dict[str, str] = {}
        for line in block[len(heading) :].splitlines():
            match = _FIELD_LINE.match(line)
            if match:
                fields[match.group("name")] = match.group("value").strip()
        found.append((heading, fields))
    return found


def _parse_records(text: str) -> tuple[list[tuple[str, dict[str, str]]], list[dict[str, str]]]:
    """Interview records as (id, fields) in document order, and skip records; fenced examples are not read."""
    records: list[tuple[str, dict[str, str]]] = []
    skips: list[dict[str, str]] = []
    for heading, fields in _blocks(text):
        record = _RECORD.match(heading)
        if record:
            records.append((record.group(1), fields))
        elif _SKIP_HEADING.match(heading):
            skips.append(fields)
    return records, skips


def _counted_indices(records: list[tuple[str, dict[str, str]]]) -> list[int]:
    """The positions of the records the minimum counts: distinct maintainer answers, the first
    counted occurrence of an id winning (Q-5; loop row L1-1). A block without a stated question
    and answer is not an interview record, whatever its other fields claim (phase-6 row F-12)."""
    seen: set[str] = set()
    kept: list[int] = []
    for index, (record_id, fields) in enumerate(records):
        if fields.get("status") != "answered":
            continue
        if fields.get("answered_by") != "maintainer":
            continue
        if not fields.get("asked", "").strip() or not fields.get("answer", "").strip():
            continue
        if record_id in seen:
            continue
        seen.add(record_id)
        kept.append(index)
    return kept


def _counted(records: list[tuple[str, dict[str, str]]]) -> int:
    """Distinct maintainer answers, as `_counted_indices` selects them."""
    return len(_counted_indices(records))


def maintainer_answers(text: str) -> list[dict[str, str]]:
    """The interview records the maintainer answered, exactly as the minimum counts them, with their titles.

    Each entry holds `id`, `title` (the heading text after the `·`) and the record's fields. The
    reading is `_parse_records`' and the selection `_counted_indices`': answered, by the maintainer,
    with a stated question and answer, the first occurrence of an id only; a fenced example is no
    record. Callers that need a decision of a given kind (the runner's fourth spec-review round)
    read it here, never by searching text.
    """
    titled = [(record, fields) for heading, fields in _blocks(text) if (record := _RECORD.match(heading))]
    records = [(record.group(1), fields) for record, fields in titled]
    found: list[dict[str, str]] = []
    for index in _counted_indices(records):
        record, fields = titled[index]
        found.append({**fields, "id": record.group(1), "title": record.group(2).strip()})
    return found


def _has_reasoned_skip(skips: list[dict[str, str]]) -> bool:
    return any(s.get("status") == "skipped" and s.get("reason", "").strip() for s in skips)


# ---------------------------------------------------------------------------
# the measurement
# ---------------------------------------------------------------------------


def _claim(spec: Path) -> tuple[list[str], str | None]:
    """The paths a spec header claims under `adr_files`, and why the claim
    cannot be read. Every spec header is parsed as YAML and the claim is decided
    by the parsed key `adr_files`, in whatever spelling YAML allows (escaped,
    quoted, explicit-key form; phase-6 row F-6) — no textual prefilter can
    cover them. A header that does not parse cannot be decided, so it is
    reported; a header that parses without the key claims nothing."""
    try:
        text = spec.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [], f"the spec cannot be read ({exc})"
    block = _BLOCK.match(text)
    if not block:
        return [], None
    try:
        data = check_adr_answers.strict_load(block.group(1))
    except (yaml.YAMLError, ValueError) as exc:  # ValueError: an impossible date such as 2026-02-30
        return [], f"the header is not valid YAML ({' '.join(str(exc).split())})"
    if not isinstance(data, dict):
        return [], "the header is not a mapping"
    if "adr_files" not in data:
        return [], None
    value = data["adr_files"]
    if not isinstance(value, list):
        return [], "the value is not a list"
    paths: list[str] = []
    for item in value:
        if not isinstance(item, str):
            return [], f"the item {item!r} is not text"
        if not _claimable(item):
            return [], f"the item {item!r} is not a path of a file under {ADR_DIR}/"
        if item in paths:
            return [], f"the path {item} stands twice"
        paths.append(item)
    return paths, None


def _claimable(path: str) -> bool:
    if not path.startswith(ADR_DIR + "/"):
        return False
    return all(seg not in ("", ".", "..") for seg in path[len(ADR_DIR) + 1 :].split("/"))


def _name(folder: Path) -> str:
    """The change's name: the folder's, without the date of an archived one."""
    if folder.parent.name == ARCHIVE:
        return re.sub(r"^\d{4}-\d{2}-\d{2}-", "", folder.name)
    return folder.name


def _disagreement(root: Path, name: str, claim: list[str]) -> list[str]:
    """A feature's recorded answer against its claim: "yes" claims at least one
    ADR file, "no" claims none. An answer the gate adr-answers refuses, or does
    not find, says nothing here."""
    path = root / check_adr_answers.answer_rel(name)
    if not path.is_file():
        return []
    data, problems = check_adr_answers.load_answer(path)
    if problems or data.get("change") != name:
        return []
    if data["answer"] == "yes" and not claim:
        return [
            f"{name}: answers yes to the ADR question but claims no ADR file — list it under "
            "adr_files in its spec header, or correct the answer in a decision pull request"
        ]
    if data["answer"] == "no" and claim:
        return [
            f"{name}: answers no to the ADR question but claims {', '.join(claim)} — remove the "
            "claim (it contradicts the answer), or correct the answer in a decision pull request"
        ]
    return []


def measure(root: Path, only: str | None = None) -> tuple[list[str], int]:
    """Findings and the number of changes measured; raises CannotMeasure."""
    try:
        day = adoption.adopted_on(root, GATE)
    except adoption.NotRecorded as cannot:
        raise CannotMeasure(str(cannot)) from None
    try:
        arch_day = adoption.adopted_or_absent(root, ARCH_GATE)
    except adoption.NotRecorded as cannot:
        # an entry that is present but invalid stops the whole run — a broken
        # human-decided record must never read as a measured verdict
        raise CannotMeasure(str(cannot)) from None
    # the later of the two days governs the architectural class minimum and
    # exempts that day itself; without the entry the old rule stands
    arch_cutoff = max(day, arch_day) if arch_day is not None else None
    changed = _changed_paths(root)
    adr_paths = sorted(p for p in changed if p.startswith(ADR_DIR + "/"))
    # The changes of the diff: active folders holding any path of it.
    touched: set[str] = set()
    for path in changed:
        parts = path.split("/")
        if path.startswith(CHANGES_DIR + "/") and len(parts) > 3 and parts[2] != ARCHIVE:
            touched.add(parts[2])

    findings: list[str] = []
    folders = _active_changes(root)
    claims: dict[str, list[str]] = {}  # active change -> its claim
    claimed_by_folder: dict[Path, list[str]] = {}
    unreadable: set[Path] = set()  # folders whose claim is already a finding
    for folder in folders:
        paths, problem = _claim(folder / "spec.md")
        claimed_by_folder[folder] = paths
        if problem:
            unreadable.add(folder)
            findings.append(
                f"{(folder / 'spec.md').relative_to(root).as_posix()}: adr_files cannot be read — {problem}; "
                f"the form is adr_files: [{ADR_DIR}/<file>, …]"
            )
        if folder.parent.name != ARCHIVE:
            claims[folder.name] = paths

    # Each ADR edit belongs to the change of the diff that claims it, and to
    # no other whichever of its files the diff touches.
    owners: set[str] = set()
    for path in adr_paths:
        claimants = sorted(name for name in touched if path in claims.get(name, []))
        if not claimants:
            findings.append(
                f"{path} changed, but no change in this diff claims it — list it under "
                "adr_files in the spec header of the change it belongs to, whose "
                "decisions.md carries five answers"
            )
        elif len(claimants) > 1:
            findings.append(
                f"{path} is claimed by {', '.join(claimants)} in one diff — one change "
                "claims an edit and a correct claim is never removed to settle it; split the pull request — "
                "the amendment in one, the edit to the other change's folder in another"
            )
        else:
            owners.add(claimants[0])

    measured = 0
    named_found = False
    named_measured = False
    named_arch_exempt: date | None = None  # the architectural day that exempted the named change
    old_rule_architectural = 0  # architectural changes measured while the entry is absent

    # The ADR duty attaches to the work, not to the folder's age or class
    # (G-2, G-5; loop row L1-3): each owner owes five counted records whatever
    # its class and whatever its spec date — the adoption day exempts a
    # folder's own class minimums, never a new ADR edit.
    for owner in sorted(owners):
        measured += 1
        if only and owner == only:
            named_found = True
            named_measured = True
        owner_klass, owner_date = _spec_class_and_date(root / CHANGES_DIR / owner / "spec.md")
        if arch_day is None and owner_klass == "architectural" and owner_date is not None and owner_date > day:
            old_rule_architectural += 1
        decisions = root / CHANGES_DIR / owner / "decisions.md"
        text = decisions.read_text(encoding="utf-8") if decisions.is_file() else ""
        counted = _counted(_parse_records(text)[0])
        if counted < 5:
            findings.append(
                f"{owner} (ADR change): {counted} of 5 counted interview "
                "record(s) in decisions.md — five are owed whatever the class"
            )

    for folder in folders:
        name = _name(folder)
        if only and name != only:
            continue
        named_found = True
        klass, spec_date = _spec_class_and_date(folder / "spec.md")
        subject = spec_date is None or spec_date > day
        # the architectural minimum holds from its own adoption day: a change
        # dated after the gate's day and on or before that day — the day
        # itself included — is exempt where the gate day alone would measure it
        arch_exempt = (
            klass == "architectural"
            and arch_cutoff is not None
            and spec_date is not None
            and day < spec_date <= arch_cutoff
        )
        if klass == "feature" and subject and folder not in unreadable:
            # the answer and the claim agree (ADR 0014); a missing or refused
            # answer is the gate adr-answers' finding, not a second one here,
            # and an unreadable claim is reported once, above
            findings.extend(_disagreement(root, name, claimed_by_folder[folder]))
        if name in owners and folder.parent.name != ARCHIVE:
            continue  # already measured above
        if klass not in CLASSES:
            continue
        if arch_exempt:
            if only:
                named_arch_exempt = arch_day
            continue  # exempt by the architectural day — the output names it
        if not subject:
            continue  # Q-4/Q-8: the stock stays exempt — a change whose date
            # cannot be read is measured, never silently exempted (F-10)
        measured += 1
        if only:
            named_measured = True
        if arch_day is None and klass == "architectural" and spec_date is not None and spec_date > day:
            old_rule_architectural += 1
        decisions = folder / "decisions.md"
        text = decisions.read_text(encoding="utf-8") if decisions.is_file() else ""
        records, skips = _parse_records(text)
        counted = _counted(records)
        skip_ok = _has_reasoned_skip(skips)

        required = required_minimum(klass, arch_day is not None)
        if klass == "bounded":
            if counted < 1 and not skip_ok:  # Q-6
                findings.append(
                    f"{name} (bounded): neither an interview record answered by the "
                    "maintainer nor a reasoned skip stands in decisions.md"
                )
            continue
        if klass == "spike":
            if counted < required and not skip_ok:  # Q-3
                findings.append(
                    f"{name} (spike): {counted} of {required} counted interview "
                    "record(s) and no reasoned skip in decisions.md"
                )
            continue
        if klass == "architectural" and arch_day is None:
            continue  # the old rule: no architectural class minimum until the
            # repository records the day for it — the run reports that below
        if required and counted < required:
            findings.append(f"{name} ({klass}): {counted} of {required} counted interview record(s) in decisions.md")

    if only:
        # Loop row L1-6 and phase-6 row F-17: the spec gate's verdict belongs
        # to the named change alone — a passing unrelated measurement does
        # not answer for it, and a folder that exists but is exempt by the
        # adoption day is named, not silent.
        if not named_found:
            findings.append(f"--change {only}: no change folder under {CHANGES_DIR}/ — nothing was measured")
        elif not named_measured:
            if named_arch_exempt is not None:
                print(
                    f"interview-minimums: {only} is exempt by the architectural "
                    f"adoption day ({named_arch_exempt.isoformat()}) — the class "
                    "minimums do not hold for it."
                )
            else:
                print(
                    f"interview-minimums: {only} is exempt by the adoption day "
                    f"({day.isoformat()}) — the class minimums do not hold for it."
                )
    if arch_day is None and old_rule_architectural:
        print(
            f"interview-minimums: the five-answer architectural minimum is not adopted here "
            f"({adoption.RECORD} holds no day for {ARCH_GATE}) — {old_rule_architectural} "
            f"architectural change(s) dated after {day.isoformat()} were measured under the old rule."
        )
    return findings, measured


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="another tree (tests)")
    parser.add_argument("--change", type=str, default=None, help="measure one change only (the spec gate)")
    args = parser.parse_args()
    try:
        findings, measured = measure(args.root, args.change)
    except CannotMeasure as cannot:
        print(f"interview-minimums NOT MEASURED: {cannot} — exit 3, nothing measured.")
        return 3
    if findings:
        print(f"{len(findings)} finding(s):")
        for finding in findings:
            print(f"  - {finding}")
        return 1
    print(
        f"interview-minimums ok: {measured} change(s) measured"
        + (f", {args.change} green" if args.change else "")
        + f"; adoption day {adoption.adopted_on(args.root, GATE).isoformat()}, stock exempt."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
