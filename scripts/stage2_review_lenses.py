"""Focused-review run evidence: rosters, seats, triage, diagnostics, budgets, reports.

The library holds every mechanism the focused loop needs beyond the policy
validator (`stage2_review_policy.py`): seeded seat draws, frozen run state and
resume drift refusal, chunk coverage, answer admission (location and MINOR
cap), union triage with mechanism groups, overlap diagnostics per seat count,
the free-round due decision, MINOR dispositions, the phase-6 re-check budget
with its night and maintainer exceptions, repair-origin provenance, per-model
and per-lens shares, the fixed-seat overtake comparison, the weekly clean-up
report, and the calibration export contract.

Every function is offline: it reads and writes plain dicts, JSON and small
text files. `stage2.py` persists the run state inside its loop record; no
function here calls a model.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import random
import re
import sys
import tempfile
from datetime import date, datetime
from pathlib import Path
from typing import Any

import stage2_review_policy

TEXT_ONLY_DIRS = ("scripts/", "tests/", "prompts/", "decisions/")
SELF_CHECK_SENTENCE = "Before you answer, re-check every row against the diff and drop any finding you cannot evidence."
SEVERITY_ORDER = {"BLOCKER": 0, "MAJOR": 1, "MINOR": 2}
REPAIR_CATEGORIES = ("logic", "state", "tests", "security", "false-statement")
DEFERRED_CATEGORIES = {"maintainability": "weekly-clean-up", "clear-style": "weekly-clean-up", "taste": "pr-limit"}
WAITING_STOP_SECONDS = 5 * 60 * 60
OVERTAKE_MIN_ROWS = 20
EXPORT_PATH = Path("docs/research/review-fewer-rounds-calibration.jsonl")
# The phase-6 budget lives beside the loop record and outlives its release: the
# first review releases `loop.md`, and every later re-check still reads the
# run's spent budget, night evidence and authorizations from here (criterion 15).
PHASE6_STORE = "phase6.json"
PHASE6_SCHEMA = "phase6-budget/v1"
PHASE6_KEYS = {"rechecks_used", "night_used", "night_mechanism", "authorizations"}
# The orchestrator's record that confirmed phase-6 rows share one defective mechanism (criterion 16).
LINKS_STORE = "mechanism-links.json"
LINKS_SCHEMA = "mechanism-links/v1"
# A loop row's Where cell: the first `path:line` in it; line 0 names an absent item.
LOCATION = re.compile(r"([^\s`:,;()\[\]|]+):(\d+)")
# States the form `LOCATION` accepts; two tests in tests/test_stage2_review_lenses.py hold the two together.
LOCATION_SENTENCE = (
    "Begin the Where cell with `path:line`, for example `scripts/example.py:42`; further places may follow it. "
    "The path has no whitespace, backtick, colon, comma, semicolon, parenthesis, bracket or pipe in it, "
    "and the line is a number; line 0, as in `docs/example.md:0`, names an item that is absent. "
    "The form `path::function`, a section name or a line range in words is not a location, "
    "and a row whose Where cell holds no `path:line` is not admitted."
)
# The established form of a duplicate: `rejected — duplicate of L1-2`.
DUPLICATE_STATUS = re.compile(r"^rejected\s*[—–-]+\s*duplicate of\s+([A-Za-z0-9]+-\d+)", re.I)
ROUND2_ORIGINS = ("pre-existing", "repair-introduced", "unknown")


def text_only_change(paths: list[str]) -> bool:
    """True when every changed path is Markdown outside the code directories (criterion 30)."""
    if not paths:
        return False
    for path in paths:
        if not path.endswith(".md"):
            return False
        if any(path.startswith(part) for part in TEXT_ONLY_DIRS):
            return False
    return True


# ---------------------------------------------------------------------------
# Seated rosters
# ---------------------------------------------------------------------------


def draw_challenger(lens_id: str, policy: dict, reachable: set[str], seed: int) -> dict:
    """The independent per-lens challenger draw: one seeded pick from the eligible reachable pool.

    The fixed seat (`seat1_model`) is never redrawn; the draw is recorded with
    its seed and the eligible pool it drew from, so a resumed run or a review
    can recompute it (criterion 2).
    """
    fixed = policy["seat1_model"]
    pool = [model for model in policy["challenger_pool"] if model in reachable and model != fixed]
    picked = None
    if pool:
        picked = random.Random(f"{lens_id}:{seed}").choice(pool)
    return {"lens": lens_id, "seed": seed, "pool": list(pool), "picked": picked}


def focused_roster(policy: dict, lens_id: str, reachable: set[str], seed: int) -> dict:
    """The lens's seats: the fixed seat plus the drawn challenger, with the substitution ladder."""
    draw = draw_challenger(lens_id, policy, reachable, seed)
    lens = next(item for item in policy["lenses"] if item["id"] == lens_id)
    ladder = [model for model in lens["substitutes"] if model != draw.get("picked")]
    return {
        "lens": lens_id,
        "seats": [policy["seat1_model"], draw["picked"]] if draw["picked"] else [policy["seat1_model"]],
        "draw": draw,
        "substitutes": ladder,
    }


def free_roster(policy: dict, reachable: set[str], seed: int, implementer_families: set[str]) -> dict:
    """Up to `free_seats` models of distinct families from the reachable free pool (criterion 25).

    At most one seat per implementer family; the OpenAI family and the Codex
    endpoint are already refused by the policy validator. A family shortfall is
    reported, not silently filled.
    """
    pool = [model for model in policy["free_pool"] if model in reachable]
    order = list(pool)
    random.Random(f"free:{seed}").shuffle(order)
    seats: list[str] = []
    seen_families: set[str] = set()
    for model in order:
        family = policy["model_families"].get(model)
        if family is None or family in seen_families:
            continue
        candidates = [*seats, model]
        if policy["free_seats"] == 1:
            if stage2_review_policy.sole_seat_family_problem(policy, model, implementer_families):
                continue
        elif len(candidates) > 1 and stage2_review_policy.seat_family_problems(
            policy, candidates, implementer_families
        ):
            continue
        seats.append(model)
        seen_families.add(family)
        if len(seats) == policy["free_seats"]:
            break
    if len(seats) == 1 and stage2_review_policy.sole_seat_family_problem(policy, seats[0], implementer_families):
        seats.clear()
    return {"seats": seats, "shortfall": max(0, policy["free_seats"] - len(seats)), "seed": seed, "pool": list(pool)}


def shared_answer_problems(seats: list[dict]) -> list[str]:
    """Two seats of one lens must answer independently: identical answers are a finding, not evidence."""
    problems: list[str] = []
    answers = [
        json.dumps(seat.get("rows"), sort_keys=True)
        for seat in seats
        if seat.get("status") == "done" and seat.get("rows")
    ]
    if len(answers) != len(set(answers)):
        problems.append("two seats of one lens returned the same answer; the seats are not independent")
    return problems


def substitution_problems(attempts: list[dict], policy: dict, implementer_families: set[str]) -> list[str]:
    """Every replacement must be declared and family-eligible; a failed seat is never counted clean."""
    problems: list[str] = []
    known = {policy["seat1_model"], *policy["challenger_pool"]}
    for lens in policy["lenses"]:
        known = known | set(lens["substitutes"])
    for attempt in attempts:
        seat = attempt.get("replaces")
        if seat is not None and attempt["model"] not in known:
            problems.append(f"{attempt['model']} is not a declared substitute for {seat}")
        families = policy["model_families"]
        if families.get(attempt["model"]) is None:
            problems.append(f"{attempt['model']} has no declared family")
        if len(attempt.get("seated_models", [attempt["model"]])) == 1:
            problem = stage2_review_policy.sole_seat_family_problem(policy, attempt["model"], implementer_families)
            if problem and families.get(attempt["model"]) is not None:
                problems.append(problem)
        if attempt.get("status") == "failed":
            problems.append(f"{attempt['model']} failed on {attempt.get('lens')}; the seat is not clean")
    return problems


def chunk_coverage_problems(chunks: list[dict], expected_files: list[str]) -> list[str]:
    """A seat split into chunks still covers every file exactly once and every chunk succeeded."""
    problems: list[str] = []
    seen: list[str] = []
    for chunk in chunks:
        if chunk.get("status") != "done":
            problems.append(f"chunk {chunk.get('label')} did not succeed; the seat answer is incomplete")
        seen.extend(chunk.get("files", []))
    duplicated = sorted({path for path in seen if seen.count(path) > 1})
    if duplicated:
        problems.append(f"chunks cover some files twice: {', '.join(duplicated)}")
    missing = sorted(set(expected_files) - set(seen))
    if missing:
        problems.append(f"chunks miss files: {', '.join(missing)}")
    return problems


def waiting_stop_due(state: dict, now: float) -> bool:
    """A run whose roster never completed stops five hours after the waiting state was persisted."""
    since = state.get("waiting_since")
    return since is not None and now - since >= WAITING_STOP_SECONDS


# ---------------------------------------------------------------------------
# Frozen state and resume
# ---------------------------------------------------------------------------


def new_run_state(policy: dict, digest: str, revision: str, plan: dict) -> dict:
    """The frozen run state: policy copy, digest, input revision, the scheduled rounds, empty results."""
    return {
        "policy_digest": digest,
        "frozen_policy": json.loads(json.dumps(policy, sort_keys=True, ensure_ascii=True)),
        "revision": revision,
        "plan": plan,
        "rounds": {},
        "waiting_since": None,
        "phase6": {"rechecks_used": 0, "night_used": False, "night_mechanism": None, "authorizations": []},
    }


def resume_problems(lenses_run: dict, frozen_digest: str) -> list[str]:
    """Why a resumed run may not continue on its frozen policy, or [] (criterion 6).

    The runner calls this on every invocation of a focused run, before any
    stage: `frozen_digest` is the digest of the run's frozen policy copy as it
    stands now. The central file is never read for a running run, so an edit
    there changes nothing; a frozen copy that no longer hashes to the digest
    pinned when the run was prepared refuses instead of running on settings
    nobody prepared. The input revision of one round is compared where the
    round's saved seats are resumed (`stage2._resumed_seats`).
    """
    pinned = lenses_run.get("policy_digest")
    if not isinstance(pinned, str) or not pinned:
        return ["the run pins no policy digest, so its frozen policy cannot be checked"]
    if pinned != frozen_digest:
        return [
            "the run's frozen policy no longer matches the digest pinned when the run was prepared; "
            "the run does not continue on changed settings"
        ]
    return []


# ---------------------------------------------------------------------------
# Answer admission and triage
# ---------------------------------------------------------------------------


def _has_location(row: dict) -> bool:
    file = row.get("file")
    line = row.get("line")
    return isinstance(file, str) and bool(file.strip()) and isinstance(line, int) and line >= 0


def admit_rows(rows: list[dict], cap: int) -> tuple[list[dict], list[dict]]:
    """Split a seat answer into admitted and non-admitted rows (criteria 27 and 28).

    Every raw row survives in the return value. A row without file and line is
    not admitted (line 0 names an absent item and is a location). The MINOR cap
    applies in consolidated answer order after severity ordering; MAJOR and
    BLOCKER are exempt.
    """
    admitted: list[dict] = []
    rejected: list[dict] = []
    minors = 0
    for row in sorted(rows, key=lambda item: SEVERITY_ORDER.get(item.get("severity"), 3)):
        reason = None
        if not _has_location(row):
            reason = "no file and line (line 0 names an absent item)"
        elif row.get("severity") == "MINOR":
            if minors >= cap:
                reason = f"MINOR cap of {cap} reached for this seat answer"
            else:
                minors += 1
        if reason is None:
            admitted.append(row)
        else:
            rejected.append({**row, "not_admitted_because": reason})
    return admitted, rejected


def location_of(where: str) -> tuple[str | None, int | None]:
    """The file and line a loop row's Where cell names: its first `path:line`, or (None, None)."""
    match = LOCATION.search(where or "")
    if match is None:
        return None, None
    return match.group(1), int(match.group(2))


def admit_loop_rows(rows: list[list[str]], cap: int) -> tuple[list[list[str]], list[tuple[list[str], str]]]:
    """The runner's admission of one seat answer's parsed rows (criteria 27 and 28).

    `rows` are the six-cell rows the runner parsed (ID, Severity, Dimension,
    Origin, Where, Finding). The location comes from the Where cell; the cap
    and the severity order are `admit_rows`'s. Admitted rows come back in
    severity order and go to triage; every other row comes back with its
    reason, for the round's report, never for triage.
    """
    shaped = []
    for index, row in enumerate(rows):
        file, line = location_of(row[4] if len(row) > 4 else "")
        severity = (row[1] if len(row) > 1 else "").strip().upper()
        shaped.append({"severity": severity, "file": file, "line": line, "index": index})
    admitted, rejected = admit_rows(shaped, cap)
    return (
        [rows[item["index"]] for item in admitted],
        [(rows[item["index"]], item["not_admitted_because"]) for item in rejected],
    )


def union_triage(rows: list[dict]) -> list[dict]:
    """Group admitted rows by (mechanism, trigger, invariant); rows without the triple stay singletons.

    A group needs the same recorded mechanism, trigger and violated invariant —
    a shared file or category groups nothing. Group ids are stable: `g-1` in
    first-seen order, singleton rows keep a group of their own.
    """
    groups: dict[tuple, str] = {}
    grouped: list[dict] = []
    for row in rows:
        key = (row.get("mechanism"), row.get("trigger"), row.get("invariant"))
        if not all(key):
            grouped.append({**row, "group": None, "group_size": 1})
            continue
        if key not in groups:
            groups[key] = f"g-{len(groups) + 1}"
        members = sum(
            1 for other in rows if (other.get("mechanism"), other.get("trigger"), other.get("invariant")) == key
        )
        grouped.append({**row, "group": groups[key], "group_size": members})
    return grouped


def source_row(
    *,
    ident: str | None,
    round_number: int,
    stage: str,
    lens: str,
    seat: str,
    cells: list[str],
    reason: str | None = None,
) -> dict:
    """One reviewer row as the run keeps it (criterion 7): its seat, its lens, its admission.

    An admitted row carries the loop id triage decides; a row not admitted keeps
    the reviewer's own id as `source` and its reason, and never reaches triage.
    The mechanism triple and the group stay empty until the orchestrator groups
    the defect (`group_defects`).
    """
    file, line = location_of(cells[4] if len(cells) > 4 else "")
    return {
        "id": ident,
        "source": cells[0] if cells else "",
        "round": round_number,
        "stage": stage,
        "lens": lens,
        "seat": seat,
        "severity": (cells[1] if len(cells) > 1 else "").strip().upper(),
        "file": file,
        "line": line,
        "admitted": reason is None,
        "reason": reason,
        "provenance": None,
        "mechanism": None,
        "trigger": None,
        "invariant": None,
        "group": None,
    }


def group_defects(rows: list[dict], ids: list[str], mechanism: str, trigger: str, invariant: str) -> list[dict]:
    """Record one orchestrator-assigned defect group in the run's source rows (criterion 7).

    Every named id must be an admitted source row of the run: a row that was
    not admitted never reached triage and is never grouped. A group needs the
    same recorded mechanism, trigger and violated invariant, so a row that
    already records a different triple is refused - a shared file or category
    never groups. Group ids come from `union_triage` over all rows; every row,
    admitted or not, stays in the list.
    """
    values = (mechanism.strip(), trigger.strip(), invariant.strip())
    if not all(values):
        raise ValueError("a defect group records its mechanism, its trigger and its violated invariant, each non-empty")
    wanted = list(dict.fromkeys(item.strip() for item in ids if item.strip()))
    if not wanted:
        raise ValueError("a defect group names at least one row")
    admitted = {row.get("id"): row for row in rows if row.get("admitted") and row.get("id")}
    for ident in wanted:
        row = admitted.get(ident)
        if row is None:
            raise ValueError(f"{ident} is not an admitted source row of this run; only triaged rows are grouped")
        recorded = (row.get("mechanism"), row.get("trigger"), row.get("invariant"))
        if any(recorded) and recorded != values:
            raise ValueError(
                f"{ident} already records another mechanism, trigger or invariant; a group needs the same three"
            )
    for ident in wanted:
        admitted[ident].update(mechanism=values[0], trigger=values[1], invariant=values[2])
    for row, grouped in zip(rows, union_triage(rows), strict=True):
        row["group"] = grouped["group"]
    return rows


# ---------------------------------------------------------------------------
# Overlap diagnostics
# ---------------------------------------------------------------------------


def seat_panel(per_defect_seat_counts: list[int], seats: int) -> dict:
    """The estimator panel of one lens for the number of seats that actually served it (criterion 8).

    Two seats: share = f1/S, jackknife = S + f1/2; three seats: jackknife =
    S + 2*f1/3; Chao S + f1*f1/(2*f2) only when f2 > 0. One seat defines no
    overlap: no share and no estimator. S = 0 defines no share. Every
    undefined value stays None, never a fabricated ratio.
    """
    counts = [min(int(count), seats) for count in per_defect_seat_counts if int(count) > 0] if seats > 0 else []
    S = len(counts)
    f1 = sum(1 for count in counts if count == 1)
    f2 = sum(1 for count in counts if count == 2)
    panel: dict[str, Any] = {
        "seats": seats,
        "S": S,
        "f1": f1,
        "f2": f2,
        "singleton_share": None,
        "jackknife": None,
        "chao": None,
    }
    if seats < 2:
        return panel
    panel["jackknife"] = S + f1 / 2 if seats == 2 else S + 2 * f1 / 3
    if S > 0:
        panel["singleton_share"] = f1 / S
    if f2 > 0:
        panel["chao"] = S + f1 * f1 / (2 * f2)
    return panel


def lens_panel(rows: list[dict], seats: int) -> dict:
    """One lens's panel from its triaged loop rows: {id, reviewer, status} each.

    A taken or fixed row is one accepted defect found by its reviewer; a row
    rejected as `duplicate of <id>` of that defect adds its own reviewer to
    the defect, so two seats on one defect count once each, never twice.
    """
    found: dict[str, set[str]] = {}
    for row in rows:
        status = (row.get("status") or "").strip().lower()
        if status.startswith(("taken", "fixed")):
            found.setdefault(str(row.get("id")), set()).add(str(row.get("reviewer") or ""))
    for row in rows:
        match = DUPLICATE_STATUS.match((row.get("status") or "").strip())
        if match and match.group(1) in found:
            found[match.group(1)].add(str(row.get("reviewer") or ""))
    return seat_panel([len(reviewers) for reviewers in found.values()], seats)


def overlap_diagnostics(per_defect_seat_counts: list[int], seats: int | None = None) -> dict:
    """The estimator panel of one lens (criterion 8).

    With `seats`, the panel is `seat_panel`'s for that many serving seats.
    Without it, the seat count is read from the defect list, as before:
    `per_defect_seat_counts[i]` is how many seats found accepted defect `i`.
    Two seats: S = f1 + f2, share = f1/S, jackknife = S + f1/2, no Chao. Three
    seats: jackknife = S + 2*f1/3, Chao only when f2 > 0. One seat: no share
    and no estimator. Zero denominators stay None, never a fabricated ratio.
    """
    inferred = len(per_defect_seat_counts) if seats is None else seats
    return seat_panel(per_defect_seat_counts, inferred)


def live_triggered(panel: dict, policy: dict) -> bool | None:
    """The live re-review decision of one complete lens; an undefined share never triggers."""
    if panel.get("singleton_share") is None:
        return None
    if policy["comparison"] == "gt":
        return panel["singleton_share"] > policy["threshold"]
    return panel["singleton_share"] >= policy["threshold"]


# ---------------------------------------------------------------------------
# Rounds and dispositions
# ---------------------------------------------------------------------------


def round1_accepted_rows(state: dict) -> list[dict]:
    """Every admitted, triaged, accepted row of the focused round, whatever lens reported it.

    Reads the decision-shaped evidence (`rounds.focused.lenses`) and a
    persisted run state's `lens` record alike. A seat that carries no answer
    rows — a drawn roster entry, which names its model only — contributes
    none; the run's answers live in its released rounds and the rebuilt
    evidence.
    """
    rows: list[dict] = []
    lenses = (state.get("rounds") or {}).get("focused", {}).get("lenses", {}) or state.get("lens") or {}
    for lens in lenses.values():
        for seat in lens.get("seats", []):
            if not isinstance(seat, dict):
                continue
            rows.extend(row for row in seat.get("admitted", []) if row.get("disposition") == "accepted")
    return rows


def minor_early_end(state: dict, policy: dict) -> bool:
    """Whether the minor-only early end applies: enabled, at least one accepted finding, all MINOR,
    and every MINOR that requires repair under criterion 13 repaired; clean-up and taste deferrals
    do not block it (criterion 9)."""
    if not policy["minor_early_end"]:
        return False
    accepted = round1_accepted_rows(state)
    if not accepted or any(row["severity"] != "MINOR" for row in accepted):
        return False
    return not any(
        minor_disposition(row) == "repair" and row.get("disposition_detail") != "repaired" for row in accepted
    )


def free_round_due(state: dict, policy: dict, klass: str, *, text_only: bool = False) -> bool:
    """Whether the free second round runs (criteria 9, 11, 26, 30).

    Shadow: every eligible full change gets it, regardless of per-lens signals,
    unless the minor-only early end applies — at least one accepted finding,
    all findings MINOR, every repair-requiring MINOR actually repaired, and the
    exception enabled. Live: any complete lens whose share exceeds the approved
    threshold triggers exactly one free round; an undefined share never does.
    Bounded and text-only changes never get a second round.
    """
    if not any(
        r["kind"] == "free-round" for r in stage2_review_policy.seat_plan(policy, klass, text_only=text_only)["rounds"]
    ):
        return False
    if minor_early_end(state, policy):
        # A full change that met the minor-only early end gets no second round,
        # in shadow and in live mode alike (criteria 9 and 11).
        return False
    if policy["mode"] == "shadow":
        return True
    for lens in state["rounds"].get("focused", {}).get("lenses", {}).values():
        panel = lens.get("panel")
        if panel is None or panel.get("seats") is None:
            continue
        if live_triggered(panel, policy):
            return True
    return False


def minor_disposition(row: dict) -> str:
    """The disposition of one MINOR row by the defect's nature, not its lens (criterion 13).

    Logic, state, tests, security and false statements — and any category
    outside the deferred list — require repair. Maintainability and clear style
    go to the weekly clean-up; taste is a pull-request limit.
    """
    category = row.get("category")
    if category in DEFERRED_CATEGORIES:
        return DEFERRED_CATEGORIES[category]
    return "repair"


def repairs_required(accepted_rows: list[dict]) -> list[dict]:
    """The accepted rows whose disposition demands a repair, minors by nature plus MAJOR and BLOCKER."""
    required = []
    for row in accepted_rows:
        if row["severity"] != "MINOR" or minor_disposition(row) == "repair":
            required.append(row)
    return required


def pending_final_repairs(state: dict) -> list[dict]:
    """The repairs round 2's triage demands: at most one final repair, nothing deferred (criterion 12).

    A MAJOR or BLOCKER reported on the whole diff is required wherever it sits —
    being outside the repair diff defers nothing. A row already repaired
    (`disposition_detail: repaired`) is no longer pending; the runner refuses
    phase 6 while any row is (`stage2.final_repair_refusal`).
    """
    rows: list[dict] = []
    for seat in state["rounds"].get("free-round", {}).get("seats", []):
        rows.extend(row for row in seat.get("admitted", []) if row.get("disposition") == "accepted")
    return [row for row in repairs_required(rows) if row.get("disposition_detail") != "repaired"]


# ---------------------------------------------------------------------------
# Phase-6 budget
# ---------------------------------------------------------------------------


def night_evidence_problem(evidence: object) -> str | None:
    """Why the recorded night evidence is no evidence: one mechanism, its repair revision, its linked rows."""
    if (
        not isinstance(evidence, dict)
        or not isinstance(evidence.get("mechanism"), str)
        or not evidence["mechanism"].strip()
        or not isinstance(evidence.get("repair_revision"), str)
        or not evidence["repair_revision"].strip()
        or not isinstance(evidence.get("rows"), list)
        or not evidence["rows"]
        or not all(isinstance(item, str) and item for item in evidence["rows"])
    ):
        return "the night exception needs one evidenced repaired mechanism linked to all unresolved rows"
    return None


def phase6_refusal(
    state: dict,
    policy: dict,
    *,
    night: bool = False,
    authorization_id: str | None = None,
    revision: str | None = None,
) -> str | None:
    """Why phase 6 may not run another re-check, or None when it may (criterion 15).

    The ordinary budget is `phase6_rechecks`. The night exception adds one
    re-check in total and needs one evidenced repaired mechanism linked to all
    unresolved rows. Each maintainer authorization is single-use and belongs to
    one repair revision; a newly chosen repair is never denied because an
    earlier authorization was spent. `revision` is the commit the re-check
    would review: an exception recorded for another revision does not run.
    """
    phase6 = state["phase6"]
    if phase6["rechecks_used"] < policy["phase6_rechecks"]:
        return None
    if night:
        if phase6["night_used"]:
            return "the night exception already ran once for this run"
        evidence = phase6.get("night_mechanism")
        problem = night_evidence_problem(evidence)
        if problem:
            return problem
        if not revision:
            return "the night exception requires the reviewed repair revision"
        if evidence["repair_revision"] != revision:
            return (
                f"the night evidence names repair revision {evidence['repair_revision']}, but this re-check "
                f"would review {revision}"
            )
        return None
    if authorization_id is not None:
        record = next((item for item in phase6["authorizations"] if item["id"] == authorization_id), None)
        if record is None:
            return f"authorization {authorization_id} is not recorded for this run"
        if record["used"]:
            return f"authorization {authorization_id} was already used; each choice is single-use"
        if not revision:
            return "the authorization requires the reviewed repair revision"
        if record["repair_revision"] != revision:
            return (
                f"authorization {authorization_id} belongs to repair revision {record['repair_revision']}, "
                f"but this re-check would review {revision}"
            )
        return None
    return (
        f"the ordinary re-check budget of {policy['phase6_rechecks']} is spent; "
        "stop with unresolved rows and a concrete proposal, or ask the maintainer"
    )


def record_phase6_review(state: dict, *, night: bool = False, authorization_id: str | None = None) -> None:
    """Consume the budget route a review actually took, once."""
    phase6 = state["phase6"]
    if night:
        phase6["night_used"] = True
        return
    if authorization_id is not None:
        record = next(item for item in phase6["authorizations"] if item["id"] == authorization_id)
        record["used"] = True
        return
    phase6["rechecks_used"] += 1


def add_authorization(state: dict, authorization_id: str, mechanism: str, repair_revision: str) -> None:
    """One explicit maintainer choice permits exactly one re-check of its repair revision.

    An id already recorded is refused: recording it again would replay a spent choice.
    """
    if not authorization_id.strip() or not mechanism.strip() or not repair_revision.strip():
        raise ValueError("an authorization needs its id, its mechanism and its repair revision")
    if any(item["id"] == authorization_id for item in state["phase6"]["authorizations"]):
        raise ValueError(f"authorization {authorization_id} is recorded already; a new choice takes a new id")
    state["phase6"]["authorizations"].append(
        {"id": authorization_id, "mechanism": mechanism, "repair_revision": repair_revision, "used": False}
    )


def record_night_evidence(
    state: dict, mechanism: str, repair_revision: str, rows: list[str], unresolved: list[str]
) -> None:
    """Record the night exception's evidence: one repaired mechanism linked to every unresolved row.

    `unresolved` are the open rows of the last phase-6 verdict; the named rows
    must be exactly those. A spent night exception takes no new evidence.
    """
    phase6 = state["phase6"]
    if phase6["night_used"]:
        raise ValueError("the night exception already ran once for this run")
    if not mechanism.strip() or not repair_revision.strip():
        raise ValueError("the night evidence needs its mechanism and its repair revision")
    named = sorted(dict.fromkeys(item.strip() for item in rows if item.strip()))
    open_rows = sorted(dict.fromkeys(unresolved))
    if not open_rows:
        raise ValueError("the last phase-6 verdict holds no unresolved row; the night exception has nothing to check")
    if named != open_rows:
        raise ValueError(
            "the night exception links one mechanism to all unresolved rows: named "
            f"{', '.join(named) or 'none'}, unresolved {', '.join(open_rows)}"
        )
    phase6["night_mechanism"] = {"mechanism": mechanism, "repair_revision": repair_revision, "rows": named}


def fresh_phase6() -> dict:
    """An unspent phase-6 budget."""
    return {"rechecks_used": 0, "night_used": False, "night_mechanism": None, "authorizations": []}


def phase6_problems(phase6: object) -> list[str]:
    """The schema of the phase-6 budget a program reads back (house rule 11)."""
    if not isinstance(phase6, dict):
        return ["the phase-6 budget is not a mapping"]
    problems = []
    if set(phase6) != PHASE6_KEYS:
        problems.append(f"the phase-6 budget holds the keys {sorted(phase6)}, not {sorted(PHASE6_KEYS)}")
        return problems
    if not isinstance(phase6["rechecks_used"], int) or isinstance(phase6["rechecks_used"], bool):
        problems.append("rechecks_used is not an integer")
    elif phase6["rechecks_used"] < 0:
        problems.append("rechecks_used is negative")
    if not isinstance(phase6["night_used"], bool):
        problems.append("night_used is not a boolean")
    if phase6["night_mechanism"] is not None and night_evidence_problem(phase6["night_mechanism"]):
        problems.append("night_mechanism is neither null nor one mechanism with its revision and rows")
    authorizations = phase6["authorizations"]
    if not isinstance(authorizations, list):
        problems.append("authorizations is not a list")
    else:
        ids = []
        for item in authorizations:
            if (
                not isinstance(item, dict)
                or set(item) != {"id", "mechanism", "repair_revision", "used"}
                or not all(isinstance(item[key], str) and item[key] for key in ("id", "mechanism", "repair_revision"))
                or not isinstance(item["used"], bool)
            ):
                problems.append("an authorization is not {id, mechanism, repair_revision, used}")
                continue
            ids.append(item["id"])
        if len(ids) != len(set(ids)):
            problems.append("an authorization id is recorded twice")
    return problems


def run_identity(lenses_run: dict) -> str:
    """The focused run a phase-6 budget belongs to: its recorded run id, else a digest of its draws."""
    run_id = lenses_run.get("run_id")
    if isinstance(run_id, str) and run_id:
        return run_id
    draws = {
        lens_id: (lens.get("draw") or {}).get("seed") if isinstance(lens, dict) else None
        for lens_id, lens in sorted((lenses_run.get("lens") or {}).items())
    }
    basis = {"policy_digest": lenses_run.get("policy_digest"), "revision": lenses_run.get("revision"), "draws": draws}
    return "sha256:" + hashlib.sha256(json.dumps(basis, sort_keys=True).encode("utf-8")).hexdigest()


def seeded_phase6(lenses_run: dict) -> dict:
    """The run's own phase-6 budget as its Loop state carries it, or an unspent one."""
    phase6 = lenses_run.get("phase6")
    if phase6_problems(phase6):
        return fresh_phase6()
    return copy.deepcopy(phase6)


def load_phase6_store(directory: Path) -> dict | None:
    """The phase-6 budget store beside the loop record, or None when there is none; a broken one raises ValueError."""
    path = directory / PHASE6_STORE
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    except (OSError, UnicodeDecodeError) as error:
        raise ValueError(f"{path} cannot be read ({error})") from None
    try:
        data = json.loads(text)
    except ValueError as error:
        raise ValueError(f"{path} is not JSON ({error})") from None
    if (
        not isinstance(data, dict)
        or set(data) != {"schema", "run", "phase6"}
        or data["schema"] != PHASE6_SCHEMA
        or not isinstance(data["run"], str)
        or not data["run"]
    ):
        raise ValueError(f"{path} is not a {PHASE6_SCHEMA} store")
    problems = phase6_problems(data["phase6"])
    if problems:
        raise ValueError(f"{path}: {'; '.join(problems)}")
    return data


def save_phase6_store(directory: Path, run: str, phase6: dict) -> None:
    """Write the store whole or not at all: a temporary file beside it, then an atomic rename."""
    problems = phase6_problems(phase6)
    if problems:
        raise ValueError("; ".join(problems))
    directory.mkdir(parents=True, exist_ok=True)
    text = json.dumps({"schema": PHASE6_SCHEMA, "run": run, "phase6": phase6}, indent=2, sort_keys=True) + "\n"
    handle, temporary = tempfile.mkstemp(prefix=f".{PHASE6_STORE}.", suffix=".tmp", dir=directory)
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write(text)
        Path(temporary).replace(directory / PHASE6_STORE)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise


def repair_instruction_problems(instruction: str, mechanism: str, linked_rows: list[str]) -> list[str]:
    """Two confirmed findings of one mechanism demand a mechanism fix, not the latest case (criterion 16).

    `linked_rows` are the phase-6 rows the orchestrator recorded as sharing
    `mechanism` (`add_link`). With two or more, the repair instruction - the
    row's Status - must ask for a mechanism fix and name the mechanism; an
    instruction that names only the latest case is refused.
    """
    if len(set(linked_rows)) < 2:
        return []
    lowered = instruction.lower()
    if "mechanism" not in lowered or mechanism.lower() not in lowered:
        return [
            f"rows {', '.join(sorted(set(linked_rows)))} share the defective mechanism {mechanism}; the repair "
            f"instruction must demand a mechanism fix naming {mechanism}, not only the latest case"
        ]
    return []


def links_problems(data: object) -> list[str]:
    """The schema of the mechanism-link store a program reads back (house rule 11)."""
    if (
        not isinstance(data, dict)
        or set(data) != {"schema", "links"}
        or data["schema"] != LINKS_SCHEMA
        or not isinstance(data["links"], list)
    ):
        return [f"the store is not a {LINKS_SCHEMA} store"]
    problems = []
    for item in data["links"]:
        if (
            not isinstance(item, dict)
            or set(item) != {"mechanism", "rows"}
            or not isinstance(item["mechanism"], str)
            or not item["mechanism"].strip()
            or not isinstance(item["rows"], list)
            or len(set(item["rows"])) < 2
            or not all(isinstance(row, str) and row for row in item["rows"])
        ):
            problems.append("a link is not {mechanism, rows} with at least two distinct rows")
    return problems


def load_links(directory: Path) -> list[dict]:
    """The recorded mechanism links beside the loop record; none when absent, ValueError when broken."""
    path = directory / LINKS_STORE
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    except (OSError, UnicodeDecodeError, ValueError) as error:
        raise ValueError(f"{path} cannot be read ({error})") from None
    problems = links_problems(data)
    if problems:
        raise ValueError(f"{path}: {'; '.join(problems)}")
    return data["links"]


def add_link(links: list[dict], mechanism: str, rows: list[str]) -> list[dict]:
    """Link two or more confirmed phase-6 rows to one defective mechanism; a row belongs to one mechanism."""
    name = mechanism.strip()
    named = list(dict.fromkeys(row.strip() for row in rows if row.strip()))
    if not name or len(named) < 2:
        raise ValueError("a mechanism link names its mechanism and at least two confirmed rows")
    for item in links:
        clash = sorted(set(item["rows"]) & set(named))
        if clash and item["mechanism"] != name:
            raise ValueError(f"{', '.join(clash)} already belong to the mechanism {item['mechanism']}")
    merged = [dict(item) for item in links]
    for item in merged:
        if item["mechanism"] == name:
            item["rows"] = list(dict.fromkeys([*item["rows"], *named]))
            return merged
    merged.append({"mechanism": name, "rows": named})
    return merged


def save_links(directory: Path, links: list[dict]) -> None:
    """Write the link store whole or not at all, as the phase-6 budget store is written."""
    data = {"schema": LINKS_SCHEMA, "links": links}
    problems = links_problems(data)
    if problems:
        raise ValueError("; ".join(problems))
    directory.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, indent=2, sort_keys=True) + "\n"
    handle, temporary = tempfile.mkstemp(prefix=f".{LINKS_STORE}.", suffix=".tmp", dir=directory)
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write(text)
        Path(temporary).replace(directory / LINKS_STORE)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise


# ---------------------------------------------------------------------------
# Measurement
# ---------------------------------------------------------------------------


def model_lens_shares(rows: list[dict]) -> dict:
    """Accepted-row share per model and lens: accepted divided by all triaged rows, with sample counts.

    Non-admitted rows are excluded. A model or lens with zero triaged rows
    reports `None`, never a fabricated ratio (criterion 18).
    """
    shares: dict[str, Any] = {}
    for key in ("by_model", "by_lens"):
        shares[key] = {}
    for scope, field in (("by_model", "model"), ("by_lens", "lens")):
        for name in sorted({row.get(field) for row in rows if row.get(field)}):
            triaged = [
                row for row in rows if row.get(field) == name and row.get("disposition") in ("accepted", "rejected")
            ]
            accepted = [row for row in triaged if row["disposition"] == "accepted"]
            shares[scope][name] = {
                "share": (len(accepted) / len(triaged)) if triaged else None,
                "accepted": len(accepted),
                "triaged": len(triaged),
            }
    return shares


def state_share_rows(state: dict) -> list[dict] | None:
    """Every triaged row of a decision-shaped state's focused round, with its model and lens (criterion 18).

    The model is the row's own, else its seat's; the lens is the row's own
    (its primary lens), else the lens that seated it. Accepted and rejected
    rows both stay, so the share's denominator is the triaged rows, never the
    accepted ones alone. None when the state holds no focused answer rows —
    a runner-persisted state keeps its rows' dispositions in the loop record,
    so its shares are read with `report --change`, never guessed here.
    """
    focused = (state.get("rounds") or {}).get("focused")
    if not isinstance(focused, dict) or not isinstance(focused.get("lenses"), dict):
        return None
    rows: list[dict] = []
    for lens_id, lens in focused["lenses"].items():
        for seat in (lens or {}).get("seats", []):
            if not isinstance(seat, dict):
                continue
            for row in seat.get("admitted", []):
                if not isinstance(row, dict):
                    continue
                rows.append({**row, "model": row.get("model") or seat.get("model"), "lens": row.get("lens") or lens_id})
    return rows


def measurement_problems(measures: dict) -> list[str]:
    """Availability is recorded, not invented: absent token or time measures are named."""
    problems = []
    for key, value in measures.items():
        if value is None:
            problems.append(f"{key} was not measured; the run records the gap instead of a guess")
    return problems


def seat1_overtake(rows: list[dict], policy: dict) -> dict:
    """Has a challenger overtaken the fixed seat on some lens since `seat1_since`? (criterion 18)

    `rows` are released per-run row records: {run, source_row, model, lens,
    date, disposition}. Rows deduplicate by (run, source_row); a lens compares
    only when both models hold at least `OVERTAKE_MIN_ROWS` triaged rows; the
    challenger overtakes when its share is strictly higher.
    """
    fixed = policy["seat1_model"]
    since = policy["seat1_since"]
    deduped: dict[tuple, dict] = {}
    for row in rows:
        deduped.setdefault((row.get("run"), row.get("source_row")), row)
    report: dict[str, Any] = {"lenses": {}}
    lenses = sorted({row["lens"] for row in deduped.values() if row.get("lens")})
    for lens in lenses:
        pool = [
            row
            for row in deduped.values()
            if (
                row["lens"] == lens
                and row.get("date", "") >= since
                and row.get("disposition") in ("accepted", "rejected")
            )
        ]
        counters: dict[str, dict] = {}
        for row in pool:
            counters.setdefault(row["model"], {"accepted": 0, "triaged": 0})
            counters[row["model"]]["triaged"] += 1
            counters[row["model"]]["accepted"] += row["disposition"] == "accepted"
        fixed_count = counters.get(fixed)
        fixed_share = (
            fixed_count["accepted"] / fixed_count["triaged"]
            if fixed_count and fixed_count["triaged"] >= OVERTAKE_MIN_ROWS
            else None
        )
        overtakes: list[dict[str, Any]] = []
        for model, count in sorted(counters.items()):
            if model == fixed or fixed_share is None or count["triaged"] < OVERTAKE_MIN_ROWS:
                continue
            share = count["accepted"] / count["triaged"]
            if share > fixed_share:
                overtakes.append({"model": model, "share": share})
        # One shape whatever the outcome: every overtaking challenger is listed (none when empty).
        report["lenses"][lens] = {
            "overtake": bool(overtakes),
            "lens": lens,
            "fixed_share": fixed_share,
            "overtakes": overtakes,
        }
    return report


# ---------------------------------------------------------------------------
# Weekly clean-up and calibration
# ---------------------------------------------------------------------------


def weekly_cleanup_report(
    rows: list[dict], week: str, bead_source_ids: set[str], *, root: Path | None = None
) -> list[str]:
    """Deferred clear-style and maintainability MINORs of one closed ISO week not named in its bead (criterion 21).

    `rows` carry {source_id: "<change>/<row>", category, week, status}. Fixed
    rows and taste-only rows never appear; rows of other weeks stay out.
    """
    if root is not None:
        import stage2

        history = stage2._git_output(
            root,
            "log",
            "--first-parent",
            "-m",
            "--diff-filter=A",
            "--format=%H %cI",
            "--name-only",
            "origin/main",
            "--",
            "plans/changes/",
        )
        merged: dict[str, str] = {}
        current_week = ""
        for line in history.splitlines():
            match = re.fullmatch(r"[0-9a-f]+ (.+)", line)
            if match:
                iso = datetime.fromisoformat(match.group(1).replace("Z", "+00:00")).date().isocalendar()
                current_week = f"{iso.year}-W{iso.week:02d}"
            elif re.fullmatch(r"plans/changes/[^/]+/findings\.md", line):
                merged[line] = current_week
        for path, merge_week in merged.items():
            if merge_week != week:
                continue
            text = stage2._git_output(root, "show", f"origin/main:{path}")
            for resolved in stage2.resolve_finding_rows(None, text):
                item = stage2._decision_row(resolved.cells)
                if item and item["severity"] == "MINOR" and item["disposition_detail"] == "deferred":
                    rows.append(
                        {
                            "source_id": f"{Path(path).parent.name}/{item['id']}",
                            "week": merge_week,
                            "status": "deferred",
                            "category": item["category"],
                        }
                    )
    outstanding = []
    for row in rows:
        if minor_disposition(row) != "weekly-clean-up":
            continue
        if row.get("week") != week:
            continue
        if row.get("status") != "deferred":
            continue
        if row.get("source_id") in bead_source_ids:
            continue
        outstanding.append(row["source_id"])
    return sorted(set(outstanding))


def calibration_candidates(records: list[dict]) -> dict:
    """Which changes feed the ten-change calibration report (criterion 10).

    Complete full changes only: not bounded, not text-only, every seat and
    triage and a phase-6 verdict recorded, not early-ended, not stopped, no
    duplicates. Everything else is counted separately, never silently dropped.
    """
    eligible: list[str] = []
    seen: set[str] = set()
    excluded: dict[str, list[str]] = {}
    for record in records:
        name = record.get("name")
        reasons: list[str] = []
        if record.get("mode") != "shadow":
            reasons.append("not-shadow")
        if record.get("text_only"):
            reasons.append("text-only")
        if record.get("klass") == "bounded":
            reasons.append("bounded")
        if not record.get("complete"):
            reasons.append("incomplete")
        if record.get("early_ended"):
            reasons.append("early-ended")
        if record.get("stopped"):
            reasons.append("stopped")
        if name in seen:
            reasons.append("duplicate")
        if reasons:
            excluded.setdefault(name, reasons)
            continue
        seen.add(name)
        eligible.append(name)
    return {"eligible": eligible, "excluded": excluded, "count": len(eligible)}


def calibration_record(record: dict) -> dict:
    """One eligible change's export line: identity, per-lens figures, round-2 provenance, measurements.

    `record["lenses"]` maps a lens id to {seats, defect_seat_counts}; the
    figures are computed here, never copied from the input. `round2` lists the
    accepted free-round defects as {id, severity, provenance}; a provenance
    outside the three known values stays explicit as `unknown`. Shares and
    measurements the run did not record are named `not measured`.
    """
    lenses: dict[str, dict] = {}
    for lens_id, lens in sorted((record.get("lenses") or {}).items()):
        seats = lens.get("seats") if isinstance(lens, dict) else None
        seats = seats if isinstance(seats, int) and not isinstance(seats, bool) and seats > 0 else 0
        counts = lens.get("defect_seat_counts") if isinstance(lens, dict) else None
        panel = seat_panel([int(count) for count in counts or []], seats)
        panel["zero_findings"] = panel["S"] == 0
        # An undefined Chao value calls for re-review in that diagnostic comparison (Q-45).
        panel["chao_calls_rereview"] = (panel["chao"] is None or panel["chao"] > panel["S"]) if seats >= 2 else None
        lenses[lens_id] = panel
    round2_rows = []
    for row in record.get("round2") or []:
        origin = row.get("provenance") if row.get("provenance") in ROUND2_ORIGINS else "unknown"
        severity = str(row.get("severity") or "").upper()
        round2_rows.append({"id": row.get("id"), "severity": severity, "provenance": origin})
    return {
        "kind": "change",
        "name": record.get("name"),
        "class": record.get("klass"),
        "mode": record.get("mode", "shadow"),
        "policy_digest": record.get("policy_digest"),
        "lenses": lenses,
        "round2": {
            **{origin: sum(1 for row in round2_rows if row["provenance"] == origin) for origin in ROUND2_ORIGINS},
            "rows": round2_rows,
        },
        "shares": record.get("shares", "not measured"),
        "measurements": record.get("measurements", "not measured"),
    }


def _serious_round2(change: dict, origin: str) -> bool:
    """Whether an exported change holds an accepted MAJOR or BLOCKER of that origin in round 2."""
    return any(
        row["severity"] in ("MAJOR", "BLOCKER") and row["provenance"] == origin for row in change["round2"]["rows"]
    )


def calibration_summary(exported: list[dict], excluded: dict[str, list[str]]) -> dict:
    """The evidence the maintainer reads: threshold sensitivity, misses and exclusions; it decides nothing.

    For each candidate threshold - every observed distinct singleton share - a
    change would stop when no lens's defined share lies above it (an
    undefined share calls for nothing). Of those, the summary counts the
    changes with an accepted pre-existing MAJOR/BLOCKER in round 2, and
    separately those with such a defect of unknown origin.
    """
    shares = sorted(
        {
            lens["singleton_share"]
            for change in exported
            for lens in change["lenses"].values()
            if lens["singleton_share"] is not None
        }
    )
    thresholds = []
    for threshold in shares:
        stopping = [
            change
            for change in exported
            if not any(
                lens["singleton_share"] is not None and lens["singleton_share"] > threshold
                for lens in change["lenses"].values()
            )
        ]
        thresholds.append(
            {
                "threshold": threshold,
                "comparison": "gt",
                "would_stop": len(stopping),
                "would_stop_with_pre_existing_major_miss": sum(
                    1 for change in stopping if _serious_round2(change, "pre-existing")
                ),
                "would_stop_with_unknown_origin_major": sum(
                    1 for change in stopping if _serious_round2(change, "unknown")
                ),
            }
        )
    zero = [
        f"{change['name']}/{lens_id}"
        for change in exported
        for lens_id, lens in change["lenses"].items()
        if lens["zero_findings"]
    ]
    return {
        "kind": "summary",
        "eligible": len(exported),
        "excluded": dict(sorted(excluded.items(), key=lambda item: str(item[0]))),
        "zero_finding_lenses": sorted(zero),
        "thresholds": thresholds,
        "decision": "none; the maintainer decides any live threshold through the central configuration",
    }


def export_calibration(records: list[dict], root: Path) -> Path:
    """Idempotent JSONL export: one line per eligible complete shadow change, then the summary (criterion 10).

    The eligibility filter is `calibration_candidates`; every excluded case is
    named with its reasons in the summary, never silently dropped. The file is
    rewritten from the records, so the same evidence writes the same bytes.
    """
    candidates = calibration_candidates(records)
    eligible = set(candidates["eligible"])
    chosen: dict[str, dict] = {}
    for record in records:
        name = record.get("name")
        if name in eligible and name not in chosen and calibration_candidates([record])["eligible"]:
            chosen[name] = calibration_record(record)
    exported = [chosen[name] for name in sorted(chosen)]
    lines = [*exported, calibration_summary(exported, candidates["excluded"])]
    path = root / EXPORT_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(f"{json.dumps(line, sort_keys=True, ensure_ascii=True)}\n" for line in lines), encoding="utf-8"
    )
    return path


def round2_provenance(row: dict, repair_files: set[str] | None) -> str:
    """Whether a round-2 defect existed before the round-1 repair, was introduced by it, or is unknown.

    Only pre-existing defects count as observed misses; unknown stays explicit
    (criterion 9's reporting and the [DETAIL] on origins).
    """
    _ = row, repair_files
    return "unknown"


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# CLI: the orchestrator's report, authorization and export entry points
# ---------------------------------------------------------------------------


def _load_state(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    """`report` prints shares, `authorize` and `night` record a phase-6 exception, `export` writes JSONL.

    `authorize` and `night` write into the change's saved phase-6 run state
    through the runner (`stage2.record_phase6_exception`), under the record's
    lock: the state `review --authorization` and `review --night` read.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0], allow_abbrev=False)
    parser.add_argument("--root", default=".", type=Path, help="repository root (default: the working directory)")
    sub = parser.add_subparsers(dest="command", required=True)
    report = sub.add_parser("report", help="print per-model and per-lens shares of a run state")
    source = report.add_mutually_exclusive_group(required=True)
    source.add_argument("--state", type=Path, help="a saved decision-shaped state file")
    source.add_argument("--change", help="the change whose focused run wrote its rows and measurements")
    group = sub.add_parser("group", help="record one defect group: rows with one mechanism, trigger and invariant")
    group.add_argument("--change", required=True)
    group.add_argument("--rows", required=True, help="comma-separated loop ids of the grouped rows")
    group.add_argument("--mechanism", required=True)
    group.add_argument("--trigger", required=True)
    group.add_argument("--invariant", required=True)
    link = sub.add_parser("link", help="record that confirmed phase-6 rows share one defective mechanism")
    link.add_argument("--change", required=True)
    link.add_argument("--mechanism", required=True)
    link.add_argument("--rows", required=True, help="comma-separated ids of at least two phase-6 rows")
    authorize = sub.add_parser("authorize", help="record one maintainer re-check authorization in the run")
    authorize.add_argument("--change", required=True)
    authorize.add_argument("--id", required=True)
    authorize.add_argument("--mechanism", required=True)
    authorize.add_argument("--repair-revision", required=True)
    night = sub.add_parser("night", help="record the night exception's one repaired mechanism in the run")
    night.add_argument("--change", required=True)
    night.add_argument("--mechanism", required=True)
    night.add_argument("--repair-revision", required=True)
    night.add_argument("--rows", required=True, help="comma-separated ids of every unresolved phase-6 row")
    cleanup = sub.add_parser("cleanup", help="list uncollected deferred rows for a closed ISO week")
    cleanup.add_argument("--rows", type=Path, help="optional supplemental rows")
    cleanup.add_argument("--week", required=True)
    cleanup.add_argument("--collected", default="", help="comma-separated source IDs in the cleanup bead")
    export = sub.add_parser("export", help="export collected run evidence as JSONL")
    export.add_argument("--records", required=True, type=Path)
    args = parser.parse_args(argv)
    if args.command == "report" and args.state is not None:
        state = _load_state(args.state)
        rows = state_share_rows(state)
        if rows is None:
            print(
                "refused: the state holds no focused answer rows; a runner's run state keeps their dispositions "
                "in the loop record - use `report --change <change>`.",
                file=sys.stderr,
            )
            return 2
        accepted = [row for row in rows if row.get("disposition") == "accepted"]
        print(json.dumps({"accepted_rows": len(accepted), "shares": model_lens_shares(rows)}, indent=2, sort_keys=True))
        return 0
    if args.command in ("report", "group", "link"):
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import stage2  # the runner owns the record directory, its lock and its rows

        try:
            if args.command == "report":
                print(json.dumps(stage2.focused_report(args.root.resolve(), args.change), indent=2, sort_keys=True))
            elif args.command == "group":
                stage2.record_defect_group(
                    args.root.resolve(),
                    args.change,
                    args.rows.split(","),
                    mechanism=args.mechanism,
                    trigger=args.trigger,
                    invariant=args.invariant,
                )
            else:
                stage2.record_mechanism_link(args.root.resolve(), args.change, args.mechanism, args.rows.split(","))
        except stage2.Refused as error:
            print(f"refused: {error}", file=sys.stderr)
            return 2
        return 0
    if args.command in ("authorize", "night"):
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import stage2  # the runner owns the record directory and its lock

        try:
            stage2.record_phase6_exception(
                args.root.resolve(),
                args.change,
                mechanism=args.mechanism,
                repair_revision=args.repair_revision,
                authorization_id=args.id if args.command == "authorize" else None,
                rows=None if args.command == "authorize" else args.rows.split(","),
            )
        except stage2.Refused as error:
            print(f"refused: {error}", file=sys.stderr)
            return 2
        return 0
    if args.command == "cleanup":
        try:
            year, week = args.week.split("-W")
            monday = date.fromisocalendar(int(year), int(week), 1)
            if monday.toordinal() + 6 >= date.today().toordinal():
                parser.error("cleanup week must be closed")
        except ValueError:
            parser.error("week must be a valid ISO week, YYYY-Www")
        rows = _load_state(args.rows) if args.rows else []
        print(
            json.dumps(
                weekly_cleanup_report(
                    rows, args.week, set(filter(None, args.collected.split(","))), root=args.root.resolve()
                )
            )
        )
        return 0
    records = [json.loads(line) for line in args.records.read_text(encoding="utf-8").splitlines() if line.strip()]
    print(export_calibration(records, args.root))
    return 0


if __name__ == "__main__":
    sys.exit(main())
