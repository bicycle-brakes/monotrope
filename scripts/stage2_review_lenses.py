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
import json
import random
import sys
from datetime import date
from pathlib import Path
from typing import Any

TEXT_ONLY_DIRS = ("scripts/", "tests/", "prompts/", "decisions/")
SELF_CHECK_SENTENCE = "Before you answer, re-check every row against the diff and drop any finding you cannot evidence."
SEVERITY_ORDER = {"BLOCKER": 0, "MAJOR": 1, "MINOR": 2}
REPAIR_CATEGORIES = ("logic", "state", "tests", "security", "false-statement")
DEFERRED_CATEGORIES = {"maintainability": "weekly-clean-up", "clear-style": "weekly-clean-up", "taste": "pr-limit"}
WAITING_STOP_SECONDS = 5 * 60 * 60
OVERTAKE_MIN_ROWS = 20
EXPORT_PATH = Path("docs/research/review-fewer-rounds-calibration.jsonl")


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
    implementer_used = False
    for model in order:
        family = policy["model_families"].get(model)
        if family is None or family in seen_families:
            continue
        if family in implementer_families:
            if implementer_used or policy["free_seats"] == 1:
                continue  # a sole free reviewer sits in no implementer family (criterion 3)
            implementer_used = True
        seats.append(model)
        seen_families.add(family)
        if len(seats) == policy["free_seats"]:
            break
    return {"seats": seats, "shortfall": max(0, policy["free_seats"] - len(seats)), "seed": seed, "pool": list(pool)}


def shared_answer_problems(seats: list[dict]) -> list[str]:
    """Two seats of one lens must answer independently: identical answers are a finding, not evidence."""
    problems: list[str] = []
    answers = [json.dumps(seat.get("rows"), sort_keys=True) for seat in seats if seat.get("status") == "done"]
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
            problem = None
            family = families.get(attempt["model"])
            if family is not None and family in implementer_families:
                problem = f"the sole reviewer {attempt['model']} belongs to the implementer family {family}"
            if problem:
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


def resume_problems(state: dict, policy: dict, digest: str, revision: str) -> list[str]:
    """A resumed run keeps its frozen policy and revision; an edited central file does not touch it."""
    problems: list[str] = []
    if state.get("policy_digest") != digest:
        problems.append("the central declaration changed since this run was prepared; the run keeps its frozen policy")
    if state.get("revision") != revision:
        problems.append(f"the input revision changed from {state.get('revision')} to {revision} within one run")
    if state.get("frozen_policy") != json.loads(json.dumps(policy, sort_keys=True, ensure_ascii=True)):
        problems.append("the frozen policy no longer matches the run record")
    return problems


def pending_seats(state: dict, kind: str) -> list[dict]:
    """The seats of one round kind that have not completed; a resume never replays completed ones."""
    pending: list[dict] = []
    for lens in state["rounds"].get(kind, {}).get("lenses", {}).values():
        for seat in lens.get("seats", []):
            if seat.get("status") != "done":
                pending.append(seat)
    free = state["rounds"].get(kind, {})
    for seat in free.get("seats", []):
        if seat.get("status") != "done":
            pending.append(seat)
    return pending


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


# ---------------------------------------------------------------------------
# Overlap diagnostics
# ---------------------------------------------------------------------------


def overlap_diagnostics(per_defect_seat_counts: list[int]) -> dict:
    """The estimator panel of one lens for its actual seat count (criterion 8).

    `per_defect_seat_counts[i]` is how many seats found accepted defect `i`.
    Two seats: S = f1 + f2, share = f1/S, jackknife = S + f1/2, no Chao. Three
    seats: jackknife = S + 2*f1/3, Chao only when f2 > 0. One seat: no share
    and no estimator. Zero denominators stay None, never a fabricated ratio.
    """
    S = len(per_defect_seat_counts)
    f1 = sum(1 for count in per_defect_seat_counts if count == 1)
    f2 = sum(1 for count in per_defect_seat_counts if count == 2)
    panel: dict[str, Any] = {
        "seats": None,
        "S": S,
        "f1": f1,
        "f2": f2,
        "singleton_share": None,
        "jackknife": None,
        "chao": None,
    }
    if S == 0:
        panel["seats"] = 0
        return panel
    panel["singleton_share"] = f1 / S
    if S == 1:
        panel["seats"] = 1
        panel["singleton_share"] = None  # one seat defines no overlap; the None is explicit
        panel["jackknife"] = None
        return panel
    if S == 2:
        panel["seats"] = 2
        panel["jackknife"] = S + f1 / 2
        return panel
    panel["seats"] = S
    panel["jackknife"] = S + 2 * f1 / 3
    if f2 > 0:
        panel["chao"] = S + f1 * f1 / (2 * f2)
    return panel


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


def free_round_due(state: dict, policy: dict, klass: str, *, text_only: bool = False) -> bool:
    """Whether the free second round runs (criteria 9, 11, 26, 30).

    Shadow: every eligible full change gets it, regardless of per-lens signals,
    unless the minor-only early end applies — at least one accepted finding,
    all findings MINOR, every repair-requiring MINOR actually repaired, and the
    exception enabled. Live: any complete lens whose share exceeds the approved
    threshold triggers exactly one free round; an undefined share never does.
    Bounded and text-only changes never get a second round.
    """
    if text_only or klass == "bounded":
        return False
    if policy["mode"] == "shadow":
        accepted = round1_accepted_rows(state)
        if not policy["minor_early_end"]:
            return True
        if not accepted:
            return True
        if any(row["severity"] != "MINOR" for row in accepted):
            return True
        # every MINOR *requiring repair* under criterion 13 must be repaired;
        # clean-up and taste deferrals do not block the early end
        return any(
            minor_disposition(row) == "repair" and row.get("disposition_detail") != "repaired" for row in accepted
        )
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
    being outside the repair diff defers nothing.
    """
    rows: list[dict] = []
    for seat in state["rounds"].get("free-round", {}).get("seats", []):
        rows.extend(row for row in seat.get("admitted", []) if row.get("disposition") == "accepted")
    return repairs_required(rows)


# ---------------------------------------------------------------------------
# Phase-6 budget
# ---------------------------------------------------------------------------


def phase6_refusal(
    state: dict, policy: dict, *, night: bool = False, authorization_id: str | None = None
) -> str | None:
    """Why phase 6 may not run another re-check, or None when it may (criterion 15).

    The ordinary budget is `phase6_rechecks`. The night exception adds one
    re-check in total and needs one evidenced repaired mechanism linked to all
    unresolved rows. Each maintainer authorization is single-use and belongs to
    one repair revision; a newly chosen repair is never denied because an
    earlier authorization was spent.
    """
    phase6 = state["phase6"]
    if phase6["rechecks_used"] < policy["phase6_rechecks"]:
        return None
    if night:
        if phase6["night_used"]:
            return "the night exception already ran once for this run"
        if not phase6.get("night_mechanism"):
            return "the night exception needs one evidenced repaired mechanism linked to all unresolved rows"
        return None
    if authorization_id is not None:
        record = next((item for item in phase6["authorizations"] if item["id"] == authorization_id), None)
        if record is None:
            return f"authorization {authorization_id} is not recorded for this run"
        if record["used"]:
            return f"authorization {authorization_id} was already used; each choice is single-use"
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
    """One explicit maintainer choice permits exactly one re-check of its repair revision."""
    state["phase6"]["authorizations"].append(
        {"id": authorization_id, "mechanism": mechanism, "repair_revision": repair_revision, "used": False}
    )


def repair_instruction_problems(instruction: str, linked_mechanisms: set[str]) -> list[str]:
    """Two confirmed findings of one mechanism demand a mechanism fix, not the latest case (criterion 16)."""
    if len(linked_mechanisms) < 2:
        return []
    named = [mechanism for mechanism in linked_mechanisms if mechanism in instruction]
    if "mechanism" not in instruction or len(named) != len(linked_mechanisms):
        return [
            "linked findings share a defective mechanism; the repair instruction must demand a mechanism fix "
            f"covering {', '.join(sorted(linked_mechanisms))}"
        ]
    return []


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
        entry: dict[str, Any] = {"overtake": False}
        fixed_count = counters.get(fixed)
        for model, count in sorted(counters.items()):
            if model == fixed:
                continue
            if fixed_count and fixed_count["triaged"] >= OVERTAKE_MIN_ROWS and count["triaged"] >= OVERTAKE_MIN_ROWS:
                fixed_share = fixed_count["accepted"] / fixed_count["triaged"]
                share = count["accepted"] / count["triaged"]
                if share > fixed_share:
                    entry = {"overtake": True, "lens": lens, "model": model, "share": share, "fixed_share": fixed_share}
        report["lenses"][lens] = entry
    return report


# ---------------------------------------------------------------------------
# Weekly clean-up and calibration
# ---------------------------------------------------------------------------


def weekly_cleanup_report(rows: list[dict], week: str, bead_source_ids: set[str]) -> list[str]:
    """Deferred clear-style and maintainability MINORs of one closed ISO week not named in its bead (criterion 21).

    `rows` carry {source_id: "<change>/<row>", category, week, status}. Fixed
    rows and taste-only rows never appear; rows of other weeks stay out.
    """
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
    return sorted(outstanding)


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
            if "duplicate" not in reasons:
                seen.add(name)
            continue
        seen.add(name)
        eligible.append(name)
    return {"eligible": eligible, "excluded": excluded, "count": len(eligible)}


def export_calibration(records: list[dict], root: Path) -> Path:
    """Idempotent JSONL export of collected run evidence; the file is rewritten from the records."""
    path = root / EXPORT_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(record, sort_keys=True, ensure_ascii=True) for record in records]
    path.write_text("".join(f"{line}\n" for line in lines), encoding="utf-8")
    return path


def round2_provenance(row: dict, repair_files: set[str] | None) -> str:
    """Whether a round-2 defect existed before the round-1 repair, was introduced by it, or is unknown.

    Only pre-existing defects count as observed misses; unknown stays explicit
    (criterion 9's reporting and the [DETAIL] on origins).
    """
    if repair_files is None:
        return "unknown"
    file = row.get("file") or ""
    return "pre-existing" if file not in repair_files else "repair-introduced"


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------


def focused_prompt(lens: dict, diff: str, files: list[str] | None = None) -> str:
    """One physical focused call's prompt: the lens questions, the evidence self-check, the answer format."""
    questions = "\n".join(f"- {question['text']}" for question in lens["questions"])
    return (
        "You review one defect class. Answer only this lens.\n\n"
        f"Lens: {lens['id']}\nCheck questions:\n{questions}\n\n"
        f"{SELF_CHECK_SENTENCE}\n\n"
        "Report one row per finding with columns id, severity, category, file, line, "
        "mechanism, trigger, invariant; use line 0 and the expected path for an absent item. "
        "Report at most five MINOR rows; MAJOR and BLOCKER rows are exempt from the cap.\n\n"
        f"## The diff ({', '.join(files) if files else 'whole change'})\n\n{diff}"
    )


def free_round_prompt(diff: str, files: list[str] | None = None) -> str:
    """One physical free-round call's prompt: the whole diff, no lens questions, the self-check."""
    return (
        "You review the whole change. Find what the focused lenses would miss.\n\n"
        f"{SELF_CHECK_SENTENCE}\n\n"
        "Report one row per finding with columns id, severity, category, file, line, "
        "mechanism, trigger, invariant; use line 0 and the expected path for an absent item. "
        "Report at most five MINOR rows; MAJOR and BLOCKER rows are exempt from the cap.\n\n"
        f"## The diff ({', '.join(files) if files else 'whole change'})\n\n{diff}"
    )


def prompt_problems(prompts: list[str]) -> list[str]:
    """Every physical call prompt must carry the evidence self-check (criterion 29)."""
    return [
        f"prompt {index} omits the self-check a reviewer must run before answering"
        for index, prompt in enumerate(prompts)
        if SELF_CHECK_SENTENCE not in prompt
    ]


# ---------------------------------------------------------------------------
# CLI: the orchestrator's report, authorization and export entry points
# ---------------------------------------------------------------------------


def _load_state(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    """`report` prints shares and diagnostics, `authorize` records one maintainer choice, `export` writes JSONL."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0], allow_abbrev=False)
    parser.add_argument("--root", default=".", type=Path, help="repository root (default: the working directory)")
    sub = parser.add_subparsers(dest="command", required=True)
    report = sub.add_parser("report", help="print per-model and per-lens shares of a run state")
    report.add_argument("--state", required=True, type=Path)
    authorize = sub.add_parser("authorize", help="record one maintainer re-check authorization")
    authorize.add_argument("--state", required=True, type=Path)
    authorize.add_argument("--id", required=True)
    authorize.add_argument("--mechanism", required=True)
    authorize.add_argument("--repair-revision", required=True)
    cleanup = sub.add_parser("cleanup", help="list uncollected deferred rows for a closed ISO week")
    cleanup.add_argument("--rows", required=True, type=Path)
    cleanup.add_argument("--week", required=True)
    cleanup.add_argument("--collected", default="", help="comma-separated source IDs in the cleanup bead")
    export = sub.add_parser("export", help="export collected run evidence as JSONL")
    export.add_argument("--records", required=True, type=Path)
    args = parser.parse_args(argv)
    if args.command == "report":
        state = _load_state(args.state)
        rows = round1_accepted_rows(state)
        print(json.dumps({"accepted_rows": len(rows), "shares": model_lens_shares(rows)}, indent=2, sort_keys=True))
        return 0
    if args.command == "authorize":
        state = _load_state(args.state)
        add_authorization(state, args.id, args.mechanism, args.repair_revision)
        args.state.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 0
    if args.command == "cleanup":
        try:
            year, week = args.week.split("-W")
            monday = date.fromisocalendar(int(year), int(week), 1)
            if monday.toordinal() + 6 >= date.today().toordinal():
                parser.error("cleanup week must be closed")
        except ValueError:
            parser.error("week must be a valid ISO week, YYYY-Www")
        rows = _load_state(args.rows)
        print(json.dumps(weekly_cleanup_report(rows, args.week, set(filter(None, args.collected.split(","))))))
        return 0
    records = [json.loads(line) for line in args.records.read_text(encoding="utf-8").splitlines() if line.strip()]
    print(export_calibration(records, args.root))
    return 0


if __name__ == "__main__":
    sys.exit(main())
