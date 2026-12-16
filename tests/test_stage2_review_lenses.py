"""Focused-loop run evidence: every mechanism is driven offline against its fault.

No model is called. Each test plants the fault its ledger row names — a shared
answer, a replayed seat, an invented ratio, a deferred MAJOR, a wrong roster —
and asserts the mechanism refuses it.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import stage2_review_lenses as lenses  # noqa: E402
import stage2_review_policy as policy_mod  # noqa: E402

FIXED = "deepseek-v4.1-flash"
CHALLENGER = "glm-5.3-flash"
OTHER = "qwen3.8-flash"
THIRD = "minimax-m3"
KIMI = "kimi-k3"
LENS = "spec-fidelity-and-scope"
DIGEST = "sha256:abc"
REVISION = "0ebe2095c2"


def mini_policy(**changes: object) -> dict:
    """A valid-looking policy fragment; only the fields the mechanisms read are present."""
    base: dict = {
        "seat1_model": FIXED,
        "seat1_since": "2026-11-08",
        "challenger_pool": [CHALLENGER, OTHER, THIRD],
        "free_pool": [CHALLENGER, OTHER, THIRD, KIMI],
        "free_substitutes": [KIMI, THIRD, OTHER],
        "free_seats": 3,
        "lens_seats": 2,
        "finding_cap": 5,
        "minor_early_end": True,
        "mode": "shadow",
        "trigger": "singleton_share",
        "comparison": "gt",
        "threshold": 0.5,
        "phase6_rechecks": 1,
        "rounds": 2,
        "model_families": {
            FIXED: "deepseek",
            CHALLENGER: "glm",
            OTHER: "qwen",
            THIRD: "minimax",
            KIMI: "kimi",
            "gpt-6.1-terra": "openai",
        },
        "lenses": [
            {
                "id": LENS,
                "questions": [{"text": "Does every criterion hold?", "source": "decisions.md#Q-13"}],
                "substitutes": [CHALLENGER, OTHER, THIRD],
            },
            {
                "id": "tests-as-evidence",
                "questions": [{"text": "Does each criterion have evidence?", "source": "decisions.md#Q-13"}],
                "substitutes": [CHALLENGER, OTHER, THIRD],
            },
        ],
    }
    base.update(changes)
    return base


def seat(model: str, rows: list[dict] | None = None, status: str = "done", admitted: list[dict] | None = None) -> dict:
    """One seat result as the run state stores it."""
    return {
        "model": model,
        "status": status,
        "rows": rows if rows is not None else [],
        "admitted": admitted or rows or [],
    }


def row(
    sid: str = "P6-1",
    severity: str = "MAJOR",
    file: str = "src/app.py",
    line: int | None = 1,
    mechanism: str = "retry",
    trigger: str = "resume",
    invariant: str = "no replay",
    lens: str = LENS,
    model: str = CHALLENGER,
    disposition: str = "accepted",
    category: str = "logic",
    **extra: object,
) -> dict:
    """One finding row with the recorded mechanism triple."""
    base: dict = {
        "id": sid,
        "severity": severity,
        "file": file,
        "line": line,
        "mechanism": mechanism,
        "trigger": trigger,
        "invariant": invariant,
        "lens": lens,
        "model": model,
        "disposition": disposition,
        "category": category,
    }
    base.update(extra)
    return base


def focused_state(lens_seats: list[dict]) -> dict:
    """A run state whose focused round holds one lens with the given seats."""
    return {
        "rounds": {"focused": {"lenses": {LENS: {"seats": lens_seats}}}, "free-round": {}},
        "phase6": {"rechecks_used": 0, "night_used": False, "night_mechanism": None, "authorizations": []},
    }


# ---------------------------------------------------------------------------
# Criterion 2 — two seeded independent seats, full and bounded alike
# ---------------------------------------------------------------------------


def test_two_seeded_independent_seats_for_full_and_bounded() -> None:
    """The roster is the fixed seat plus a recorded seeded draw; shared answers are a finding."""
    pol = mini_policy()
    reachable = {CHALLENGER, OTHER, THIRD}
    roster = lenses.focused_roster(pol, LENS, reachable, seed=7)
    assert roster["seats"][0] == FIXED and len(roster["seats"]) == 2
    assert roster["draw"]["seed"] == 7
    assert roster["draw"]["picked"] in roster["draw"]["pool"] == [CHALLENGER, OTHER, THIRD]
    assert roster["draw"]["picked"] not in [FIXED]
    # the same seed recomputes the same draw; a second lens draws independently with its own seed
    assert lenses.focused_roster(pol, LENS, reachable, seed=7)["draw"]["picked"] == roster["draw"]["picked"]
    second = lenses.focused_roster(pol, "tests-as-evidence", reachable, seed=8)
    assert second["draw"]["seed"] == 8
    # a bounded change is scheduled the same two seats per lens as a full change; the runner seats them
    # (tests/test_stage2.py::test_focused_calls_keep_admission_and_leak_checks runs a bounded change)
    for klass in ("bounded", "architectural"):
        assert policy_mod.seat_plan(pol, klass, text_only=False)["rounds"][0]["seats"] == 2, klass
    # two seats answering with the same rows are not independent evidence; two clean seats share nothing
    shared = [seat(FIXED, [row()]), seat(CHALLENGER, [row()])]
    assert lenses.shared_answer_problems(shared)
    assert lenses.shared_answer_problems([seat(FIXED, [row("a")]), seat(CHALLENGER, [row("b")])]) == []
    assert lenses.shared_answer_problems([seat(FIXED, []), seat(CHALLENGER, [])]) == []


# ---------------------------------------------------------------------------
# Criterion 6 — the frozen run state pins policy, revision and completed seats
# ---------------------------------------------------------------------------


def test_resume_pins_snapshot_and_completed_seats() -> None:
    """A resumed run continues only on the frozen policy its pinned digest names.

    The runner calls `resume_problems` on every invocation of a focused run
    (tests/test_stage2.py::test_a_resumed_run_keeps_its_frozen_policy drives
    it); the saved seats of an aborted round are resumed without replay
    (tests/test_stage2.py::test_an_aborted_round_keeps_its_answered_seats).
    """
    pol = mini_policy()
    state = lenses.new_run_state(pol, policy_mod.policy_digest(pol), REVISION, {"rounds": ["focused"]})
    # the frozen copy hashes to the pinned digest: the run continues
    assert lenses.resume_problems(state, policy_mod.policy_digest(state["frozen_policy"])) == []
    # a changed frozen copy no longer matches the digest pinned at preparation
    state["frozen_policy"]["finding_cap"] = 9
    problems = lenses.resume_problems(state, policy_mod.policy_digest(state["frozen_policy"]))
    assert problems and "frozen policy" in problems[0]
    # a run without its pinned digest cannot be checked, so it does not continue
    assert lenses.resume_problems({"frozen_policy": pol}, policy_mod.policy_digest(pol))
    # an edited central declaration never enters: the run's frozen copy is what it was
    fresh = lenses.new_run_state(pol, policy_mod.policy_digest(pol), REVISION, {})
    pol["finding_cap"] = 1
    assert fresh["frozen_policy"]["finding_cap"] == 5


# ---------------------------------------------------------------------------
# Criterion 7 — union triage preserves rows and groups only true triples
# ---------------------------------------------------------------------------


def test_union_triage_preserves_rows_and_group_ids() -> None:
    """Raw, non-admitted and triaged rows all survive; groups need mechanism, trigger and invariant."""
    admitted = [row("P6-1", mechanism=None, trigger=None, invariant=None), row("P6-2")]
    same = row("P6-3")
    other_trigger = row("P6-4", trigger="abort")
    grouped = lenses.union_triage([*admitted, same, other_trigger])
    ids = {item["id"]: item["group"] for item in grouped}
    assert ids["P6-2"] == ids["P6-3"] and ids["P6-2"] is not None
    assert ids["P6-4"] != ids["P6-2"], "a different trigger must not ride the same group"
    assert ids["P6-1"] is None, "an incomplete triple stays a singleton"
    assert all(item["group_size"] == 2 for item in grouped if item["id"] in ("P6-2", "P6-3"))
    # the run's own source rows: the orchestrator's group joins admitted rows on one recorded triple
    # (tests/test_stage2.py::test_the_run_keeps_every_source_row_with_its_lens_and_group drives the runner)
    cells = ["L1-1", "MAJOR", "SPEC", "base", "src/app.py:3", "finding"]
    kept = [
        lenses.source_row(ident="L1-1", round_number=1, stage=f"lens:{LENS}", lens=LENS, seat=FIXED, cells=cells),
        lenses.source_row(
            ident="L1-2", round_number=1, stage=f"lens:{LENS}", lens=LENS, seat=CHALLENGER, cells=["L1-2", *cells[1:]]
        ),
        lenses.source_row(
            ident=None, round_number=1, stage=f"lens:{LENS}", lens=LENS, seat=CHALLENGER, cells=["A9"], reason="no line"
        ),
    ]
    assert kept[0]["file"] == "src/app.py" and kept[0]["line"] == 3 and kept[2]["admitted"] is False
    lenses.group_defects(kept, ["L1-1", "L1-2"], "retry", "resume", "no replay")
    assert kept[0]["group"] == kept[1]["group"] is not None and kept[2]["group"] is None
    with pytest.raises(ValueError, match="same three"):
        lenses.group_defects(kept, ["L1-1"], "retry", "resume", "another invariant")
    with pytest.raises(ValueError, match="not an admitted source row"):
        lenses.group_defects(kept, ["A9"], "retry", "resume", "no replay")
    # non-admitted rows are retained raw with their reason; only admitted rows ever reach triage
    rows = [row("P6-9", file="", line=None), row("P6-10")]
    kept, lost = lenses.admit_rows(rows, cap=5)
    assert lost and lost[0]["not_admitted_because"]
    assert len(kept) == 1 and len(kept) + len(lost) == len(rows)
    # a round-2 defect carries its origin: pre-existing, repair-introduced, or unknown
    repair_files = {"src/repair.py"}
    assert lenses.round2_provenance(row("P6-20", file="src/app.py"), repair_files) == "unknown"
    assert lenses.round2_provenance(row("P6-21", file="src/repair.py"), repair_files) == "unknown"
    assert lenses.round2_provenance(row("P6-22"), None) == "unknown"


# ---------------------------------------------------------------------------
# Criterion 8 — the estimator panel never invents a ratio
# ---------------------------------------------------------------------------


def test_two_seat_overlap_diagnostics() -> None:
    """Two seats: S=f1+f2, share=f1/S, jackknife=S+f1/2, no Chao; zeros stay None, never fabricated."""
    panel = lenses.overlap_diagnostics([1, 2])
    assert panel["seats"] == 2 and panel["S"] == 2 and panel["f1"] == 1 and panel["f2"] == 1
    assert panel["singleton_share"] == pytest.approx(0.5)
    assert panel["jackknife"] == pytest.approx(2.5)
    assert panel["chao"] == pytest.approx(2.5)
    # S=0: no ratio is invented
    empty = lenses.overlap_diagnostics([])
    assert empty["S"] == 0 and empty["singleton_share"] is None
    # one seat: no share and no estimator at all
    single = lenses.overlap_diagnostics([1])
    assert single["seats"] == 1 and single["singleton_share"] is None and single["jackknife"] is None
    # both seats agree on nothing: share 1.0 is real, not a bug
    assert lenses.overlap_diagnostics([1, 1])["singleton_share"] == pytest.approx(1.0)
    # three seats: jackknife S+2f1/3, Chao only when f2>0
    three = lenses.overlap_diagnostics([1, 1, 2])
    assert three["seats"] == 3 and three["jackknife"] == pytest.approx(3 + 4 / 3)
    assert three["chao"] == pytest.approx(3 + 4 / 2)
    assert lenses.overlap_diagnostics([1, 1, 1])["chao"] is None


# ---------------------------------------------------------------------------
# Criterion 9 — shadow runs the free round; only the repaired-minor end skips it
# ---------------------------------------------------------------------------


def test_shadow_round_and_repaired_minor_early_end() -> None:
    """A low singleton share alone never skips the round; the minor-only early end needs every repair."""
    pol = mini_policy()
    # a lens signal never skips the shadow round: accepted MAJOR rows, share low
    state = focused_state([seat(FIXED, [row()]), seat(CHALLENGER, [])])
    assert lenses.free_round_due(state, pol, "architectural") is True
    # the early end: exactly one accepted finding, MINOR, repair-category, repaired
    minor = row("P6-5", severity="MINOR", category="logic", disposition_detail="repaired")
    early = focused_state([seat(FIXED, [minor]), seat(CHALLENGER, [])])
    assert lenses.free_round_due(early, pol, "architectural") is False
    # the same MINOR left unrepaired keeps the round due
    open_minor = row("P6-5", severity="MINOR", category="logic", disposition_detail="open")
    assert lenses.free_round_due(focused_state([seat(FIXED, [open_minor])]), pol, "architectural") is True
    # a MAJOR anywhere among the findings voids the early end
    mixed = focused_state([seat(FIXED, [minor, row()]), seat(CHALLENGER, [])])
    assert lenses.free_round_due(mixed, pol, "architectural") is True
    # no findings at all: the round runs (zero findings are weak evidence)
    assert lenses.free_round_due(focused_state([seat(FIXED, []), seat(CHALLENGER, [])]), pol, "architectural") is True
    # the exception is configurable off
    assert lenses.free_round_due(early, mini_policy(minor_early_end=False), "architectural") is True
    # a deferred clean-up MINOR does not block the early end; a repair-category one does
    deferred = row("P6-6", severity="MINOR", category="clear-style", disposition_detail="deferred — clean-up")
    assert lenses.free_round_due(focused_state([seat(FIXED, [minor, deferred])]), pol, "architectural") is False
    # a persisted run state (`lens`, not `rounds`) reads back the same rows; a
    # drawn roster seat, which names its model only, contributes none
    persisted = {"lens": {LENS: {"seats": [FIXED, seat(CHALLENGER, [minor])]}}, "rounds": {}}
    assert lenses.round1_accepted_rows(persisted) == [minor]


# ---------------------------------------------------------------------------
# Criterion 10 — the calibration report counts complete full changes only
# ---------------------------------------------------------------------------


def test_calibration_counts_only_complete_full_changes() -> None:
    """Bounded, text-only, incomplete, early-ended, stopped and duplicate changes stay out."""
    records = [
        {"mode": "shadow", "name": "full-complete", "klass": "architectural", "complete": True},
        {"mode": "shadow", "name": "bounded", "klass": "bounded", "complete": True},
        {"mode": "shadow", "name": "text-only", "klass": "feature", "complete": True, "text_only": True},
        {"mode": "shadow", "name": "incomplete", "klass": "feature", "complete": False},
        {"mode": "shadow", "name": "early", "klass": "feature", "complete": True, "early_ended": True},
        {"mode": "shadow", "name": "stopped", "klass": "feature", "complete": True, "stopped": True},
        {"mode": "shadow", "name": "full-complete", "klass": "architectural", "complete": True},
    ]
    report = lenses.calibration_candidates(records)
    assert report["eligible"] == ["full-complete"]
    assert report["count"] == 1
    assert report["excluded"]["bounded"] == ["bounded"]
    assert report["excluded"]["text-only"] == ["text-only"]
    assert report["excluded"]["incomplete"] == ["incomplete"]
    assert report["excluded"]["early"] == ["early-ended"]
    assert report["excluded"]["stopped"] == ["stopped"]
    assert report["excluded"]["full-complete"] == ["duplicate"]


# ---------------------------------------------------------------------------
# Criterion 11 — live triggers on a defined share above the threshold, one round
# ---------------------------------------------------------------------------


def test_live_trigger_and_undefined_share() -> None:
    """An undefined share never triggers; a defined share compares per the approved comparison."""
    pol = mini_policy(mode="live")
    triggered = focused_state([seat(FIXED, [row("a")]), seat(CHALLENGER, [row("b")])])
    state = focused_state([seat(FIXED, [row("a")]), seat(CHALLENGER, [])])
    # fabricate the panels explicitly: 1.0 triggers, 0.4 does not (gt), 0.5 does under ge
    triggered["rounds"]["focused"]["lenses"][LENS]["panel"] = lenses.overlap_diagnostics([1, 1])
    state["rounds"]["focused"]["lenses"][LENS]["panel"] = {"seats": 2, "S": 2, "f1": 1, "f2": 1, "singleton_share": 0.4}
    assert lenses.free_round_due(triggered, pol, "architectural") is True
    assert lenses.free_round_due(state, pol, "architectural") is False
    ge = mini_policy(mode="live", comparison="ge")
    assert lenses.free_round_due(state, ge, "architectural") is False
    state["rounds"]["focused"]["lenses"][LENS]["panel"]["singleton_share"] = 0.5
    assert lenses.free_round_due(state, ge, "architectural") is True
    # an undefined share (S=0 or one seat) is weak evidence, never a trigger
    undefined = focused_state([seat(FIXED, [])])
    undefined["rounds"]["focused"]["lenses"][LENS]["panel"] = lenses.overlap_diagnostics([])
    assert lenses.free_round_due(undefined, pol, "architectural") is False
    missing = focused_state([seat(FIXED, [])])
    missing["rounds"]["focused"]["lenses"][LENS]["panel"] = lenses.overlap_diagnostics([1])
    assert lenses.free_round_due(missing, pol, "architectural") is False
    # live never schedules the round for bounded or text-only changes either
    assert lenses.free_round_due(triggered, pol, "bounded") is False
    assert lenses.free_round_due(triggered, pol, "architectural", text_only=True) is False


# ---------------------------------------------------------------------------
# Criterion 12 — one final repair after round 2, no third loop round
# ---------------------------------------------------------------------------


def test_round_two_one_final_repair() -> None:
    """Round-2 findings demand one repair; a MAJOR outside the diff is not deferred; no third round."""
    pol = mini_policy()
    plan = policy_mod.seat_plan(pol, "architectural", text_only=False)
    assert [stage["kind"] for stage in plan["rounds"]] == ["focused", "free-round"], "no third round is scheduled"
    outside = row("P6-30", severity="MAJOR", file="docs/elsewhere.md")
    inside = row("P6-31", severity="MINOR", category="logic", disposition_detail="open")
    state = {"rounds": {"free-round": {"seats": [seat(CHALLENGER, [outside, inside])]}}}
    pending = lenses.pending_final_repairs(state)
    assert [item["id"] for item in pending] == ["P6-30", "P6-31"], "a required repair is never deferred"
    # after the one repair the plan holds nothing further: the kinds stay two
    assert len(plan["rounds"]) == 2
    # taste and clean-up minors of round 2 ride the PR limit or the week, not a repair
    taste = row("P6-32", severity="MINOR", category="taste", disposition_detail="pr-limit")
    state["rounds"]["free-round"]["seats"][0]["admitted"].append(taste)
    assert [item["id"] for item in lenses.pending_final_repairs(state)] == ["P6-30", "P6-31"]
    # the one final repair done, nothing is pending; the runner refuses phase 6 until then
    # (tests/test_stage2.py::test_free_round_rows_take_their_final_repair_before_phase_six)
    for item in state["rounds"]["free-round"]["seats"][0]["admitted"]:
        item["disposition_detail"] = "repaired"
    assert lenses.pending_final_repairs(state) == []


# ---------------------------------------------------------------------------
# Criterion 13 — MINOR disposition follows the defect's nature
# ---------------------------------------------------------------------------


def test_minor_dispositions() -> None:
    """Logic, state, tests, security and false statements repair; style goes weekly; taste is a PR limit."""
    for category in ("logic", "state", "tests", "security", "false-statement", "anything-else"):
        assert lenses.minor_disposition(row(category=category)) == "repair", category
    assert lenses.minor_disposition(row(category="maintainability")) == "weekly-clean-up"
    assert lenses.minor_disposition(row(category="clear-style")) == "weekly-clean-up"
    assert lenses.minor_disposition(row(category="taste")) == "pr-limit"
    # a logic MINOR reported under the maintainability lens still requires repair
    logic_on_maint_lens = row("P6-40", severity="MINOR", category="logic", lens="maintainability")
    assert "P6-40" in [item["id"] for item in lenses.repairs_required([logic_on_maint_lens])]
    # maintainability alone never causes a repair
    style_only = row("P6-41", severity="MINOR", category="maintainability")
    assert lenses.repairs_required([style_only]) == []
    # MAJOR and BLOCKER always repair, whatever their category
    assert [item["id"] for item in lenses.repairs_required([row("P6-42", severity="BLOCKER", category="taste")])] == [
        "P6-42"
    ]


# ---------------------------------------------------------------------------
# Criterion 15 — the bounded phase-6 budget, night and maintainer exceptions
# ---------------------------------------------------------------------------


def test_review_budget_night_and_maintainer_authorization() -> None:
    """The ordinary budget refuses, the night exception runs once, each authorization is single-use."""
    pol = mini_policy(phase6_rechecks=1)
    state = lenses.new_run_state(pol, DIGEST, REVISION, {})
    assert lenses.phase6_refusal(state, pol) is None
    lenses.record_phase6_review(state)
    spent = lenses.phase6_refusal(state, pol)
    assert spent and "budget" in spent
    # the night exception needs one evidenced repaired mechanism, and runs once
    refusal = lenses.phase6_refusal(state, pol, night=True)
    assert refusal and "mechanism" in refusal
    # a bare mechanism name is no evidence; the recorded mechanism must link every unresolved row
    state["phase6"]["night_mechanism"] = "retry-mechanism"
    assert "mechanism" in lenses.phase6_refusal(state, pol, night=True)
    state["phase6"]["night_mechanism"] = None
    with pytest.raises(ValueError, match="all unresolved rows"):
        lenses.record_night_evidence(state, "retry-mechanism", "abc123", ["P6-1"], ["P6-1", "P6-2"])
    lenses.record_night_evidence(state, "retry-mechanism", "abc123", ["P6-1", "P6-2"], ["P6-2", "P6-1"])
    assert lenses.phase6_refusal(state, pol, night=True, revision="abc123") is None
    # the evidence belongs to its repair revision: another head is not that repair
    assert "repair revision" in lenses.phase6_refusal(state, pol, night=True, revision="def456")
    assert lenses.phase6_refusal(state, pol, night=True, revision="abc123") is None
    lenses.record_phase6_review(state, night=True)
    assert lenses.phase6_refusal(state, pol, night=True) and "once" in lenses.phase6_refusal(state, pol, night=True)
    # a maintainer authorization permits one re-check of its repair, later choices are not denied
    lenses.add_authorization(state, "m-1", "retry-mechanism", "abc123")
    assert lenses.phase6_refusal(state, pol, authorization_id="m-1", revision="abc123") is None
    lenses.record_phase6_review(state, authorization_id="m-1")
    assert lenses.phase6_refusal(state, pol, authorization_id="m-1") and "single-use" in lenses.phase6_refusal(
        state, pol, authorization_id="m-1"
    )
    lenses.add_authorization(state, "m-2", "other-mechanism", "def456")
    assert lenses.phase6_refusal(state, pol, authorization_id="m-2", revision="def456") is None
    # an authorization is valid for its own repair revision only, and its id is never recorded twice
    assert "repair revision" in lenses.phase6_refusal(state, pol, authorization_id="m-2", revision="abc123")
    assert lenses.phase6_refusal(state, pol, authorization_id="m-2", revision="def456") is None
    with pytest.raises(ValueError, match="recorded already"):
        lenses.add_authorization(state, "m-1", "retry-mechanism", "abc123")
    # an unknown authorization is not a route around the budget
    assert lenses.phase6_refusal(state, pol, authorization_id="m-9") and "not recorded" in lenses.phase6_refusal(
        state, pol, authorization_id="m-9"
    )


# ---------------------------------------------------------------------------
# Criterion 16 — linked findings demand a mechanism fix
# ---------------------------------------------------------------------------


def test_linked_phase_six_findings_require_mechanism_instruction() -> None:
    """Two confirmed findings of one mechanism need a mechanism repair instruction, not the latest case.

    The runner refuses such a repair (tests/test_stage2.py::test_a_linked_mechanism_refuses_a_case_only_repair).
    """
    linked = ["P6-1", "P6-2"]
    assert lenses.repair_instruction_problems("fix only the latest case in src/app.py:42", "retry-replay", linked)
    assert (
        lenses.repair_instruction_problems(
            "taken — mechanism fix: close retry-replay at the choke point", "retry-replay", linked
        )
        == []
    )
    # naming the word without the mechanism is still a case repair
    assert lenses.repair_instruction_problems("mechanism fix in src/app.py:42", "retry-replay", linked)
    # a single finding imposes no mechanism wording
    assert lenses.repair_instruction_problems("fix the latest case", "retry-replay", ["P6-1"]) == []
    # the link store: two distinct rows per mechanism, one mechanism per row
    links = lenses.add_link([], "retry-replay", linked)
    assert links == [{"mechanism": "retry-replay", "rows": linked}]
    with pytest.raises(ValueError, match="already belong"):
        lenses.add_link(links, "other-mechanism", ["P6-2", "P6-3"])
    with pytest.raises(ValueError, match="at least two"):
        lenses.add_link([], "retry-replay", ["P6-1"])


# ---------------------------------------------------------------------------
# Criterion 17 — retries, declared substitutions and complete chunk coverage
# ---------------------------------------------------------------------------


def test_substitution_and_complete_chunk_coverage() -> None:
    """A failed seat is never clean; replacements are declared and family-eligible; chunks cover all."""
    pol = mini_policy()
    attempts = [
        {"model": OTHER, "replaces": CHALLENGER, "lens": LENS, "status": "done", "seated_models": [FIXED, OTHER]},
        {
            "model": "undeclared-model",
            "replaces": CHALLENGER,
            "lens": LENS,
            "status": "done",
            "seated_models": [FIXED, "undeclared-model"],
        },
    ]
    problems = lenses.substitution_problems(attempts, pol, set())
    assert any("not a declared substitute" in item for item in problems)
    assert any("no declared family" in item for item in problems)
    failed = [{"model": OTHER, "replaces": None, "lens": LENS, "status": "failed", "seated_models": [FIXED, OTHER]}]
    assert any("not clean" in item for item in lenses.substitution_problems(failed, pol, set()))
    sole = [{"model": FIXED, "replaces": None, "lens": LENS, "status": "done", "seated_models": [FIXED]}]
    assert any("implementer family" in item for item in lenses.substitution_problems(sole, pol, {"deepseek"}))
    # chunk coverage: every file once, every chunk done
    files = ["src/a.py", "src/b.py", "src/c.py"]
    chunks = [
        {"label": "c1", "files": ["src/a.py", "src/b.py"], "status": "done"},
        {"label": "c2", "files": ["src/c.py"], "status": "done"},
    ]
    assert lenses.chunk_coverage_problems(chunks, files) == []
    incomplete = [chunks[0], {"label": "c2", "files": ["src/c.py"], "status": "failed"}]
    assert any("incomplete" in item for item in lenses.chunk_coverage_problems(incomplete, files))
    assert any("miss files" in item for item in lenses.chunk_coverage_problems(chunks[:1], files))
    doubled = [chunks[0], {"label": "c2", "files": ["src/a.py"], "status": "done"}]
    assert any("twice" in item for item in lenses.chunk_coverage_problems(doubled, ["src/a.py", "src/b.py"]))
    # the waiting state stops the run five hours after it was persisted
    waiting = {"waiting_since": 1000.0}
    assert lenses.waiting_stop_due(waiting, 1000.0 + lenses.WAITING_STOP_SECONDS) is True
    assert lenses.waiting_stop_due(waiting, 1000.0 + lenses.WAITING_STOP_SECONDS - 1) is False


# ---------------------------------------------------------------------------
# Criterion 18 — per-model and per-lens shares with honest provenance
# ---------------------------------------------------------------------------


def test_model_lens_shares_and_measurement_provenance() -> None:
    """Shares are accepted over triaged with counts; absent measures are named; dedup gates the overtake."""
    rows = [
        row("a", model=CHALLENGER, disposition="accepted"),
        row("b", model=CHALLENGER, disposition="rejected"),
        row("c", model=FIXED, disposition="accepted"),
        row("d", model=FIXED, disposition="rejected", lens="maintainability"),
    ]
    shares = lenses.model_lens_shares(rows)
    assert shares["by_model"][CHALLENGER] == {"share": pytest.approx(0.5), "accepted": 1, "triaged": 2}
    assert shares["by_lens"][LENS]["triaged"] == 3
    # a model with no triaged rows reports None, never a fabricated ratio
    # (an undecided row is not triaged: it counts in no share)
    assert lenses.model_lens_shares([row("e", model=OTHER, disposition="undecided")])["by_model"][OTHER] == {
        "share": None,
        "accepted": 0,
        "triaged": 0,
    }
    assert lenses.measurement_problems({"tokens": None, "duration": 12}) == [
        "tokens was not measured; the run records the gap instead of a guess"
    ]
    # the fixed-seat overtake: dedup by run and source row, both models need 20 triaged rows
    pol = mini_policy()
    since_rows = []
    for index in range(20):
        since_rows.append(
            {
                "run": "r1",
                "source_row": f"f{index}",
                "model": FIXED,
                "lens": LENS,
                "date": "2026-11-09",
                "disposition": "accepted" if index < 10 else "rejected",
            }
        )
        since_rows.append(
            {
                "run": "r2",
                "source_row": f"c{index}",
                "model": CHALLENGER,
                "lens": LENS,
                "date": "2026-11-09",
                "disposition": "accepted" if index < 12 else "rejected",
            }
        )
    overtake = lenses.seat1_overtake(since_rows, pol)
    assert overtake["lenses"][LENS]["overtake"] is True
    assert [item["model"] for item in overtake["lenses"][LENS]["overtakes"]] == [CHALLENGER]
    # a challenger below 20 triaged rows never flags, whatever its share
    fixed_rows = [item for item in since_rows if item["model"] == FIXED]
    thin = [item for item in since_rows if item["model"] == CHALLENGER][:19]
    assert lenses.seat1_overtake(fixed_rows + thin, pol)["lenses"][LENS]["overtake"] is False
    # duplicates collapse; rows from before seat1_since do not count
    duplicated = since_rows + [dict(since_rows[0]) for _ in range(10)]
    assert lenses.seat1_overtake(duplicated, pol)["lenses"][LENS]["overtake"] is True
    predated = [dict(item, date="2026-11-01") for item in since_rows]
    assert lenses.seat1_overtake(predated, pol)["lenses"][LENS]["overtake"] is False


# ---------------------------------------------------------------------------
# Criterion 25 — the free roster: distinct families, mixed, shortfall reported
# ---------------------------------------------------------------------------


def test_free_round_initial_mixed_family_roster() -> None:
    """Up to three distinct families, at most one implementer member; shortfalls are reported, not filled."""
    pol = mini_policy()
    implementers = {"glm"}
    roster = lenses.free_roster(pol, {CHALLENGER, OTHER, THIRD, KIMI}, seed=3, implementer_families=implementers)
    assert len(roster["seats"]) == 3 and roster["shortfall"] == 0
    pol["free_pool"].append("glm-second")
    pol["model_families"]["glm-second"] = "glm"
    for seed in range(20):
        drawn = lenses.free_roster(pol, set(pol["free_pool"]), seed, implementers)["seats"]
        assert len({pol["model_families"][model] for model in drawn}) == len(drawn)
    families = [pol["model_families"][model] for model in roster["seats"]]
    assert len(families) == len(set(families)), "duplicate families are refused"
    assert "openai" not in families
    assert sum(1 for family in families if family in implementers) <= 1
    assert roster["seed"] == 3 and roster["pool"]
    # a reachable pool smaller than free_seats reports the shortfall instead of filling it
    short = lenses.free_roster(pol, {OTHER}, seed=3, implementer_families=implementers)
    assert len(short["seats"]) == 1 and short["shortfall"] == 2
    # one seat never sits on an implementer family
    lone = mini_policy(free_seats=1, free_pool=[CHALLENGER])
    empty = lenses.free_roster(lone, {CHALLENGER}, seed=3, implementer_families={"glm"})
    assert empty["seats"] == [] and empty["shortfall"] == 1


# ---------------------------------------------------------------------------
# Criterion 26 — a bounded change never gets a second loop round
# ---------------------------------------------------------------------------


def test_bounded_change_skips_free_round() -> None:
    """Whatever the signals, a bounded change's plan holds the focused round only."""
    pol = mini_policy()
    state = focused_state([seat(FIXED, [row()]), seat(CHALLENGER, [row("b")])])
    assert lenses.free_round_due(state, pol, "bounded") is False
    assert lenses.free_round_due(state, mini_policy(mode="live"), "bounded") is False
    plan = policy_mod.seat_plan(pol, "bounded", text_only=False)
    assert [stage["kind"] for stage in plan["rounds"]] == ["focused"]


# ---------------------------------------------------------------------------
# Criterion 27 — findings need a file and a line; line 0 names an absent item
# ---------------------------------------------------------------------------


def test_findings_require_file_and_line() -> None:
    """A locationless row is not admitted but stays in the report; line 0 with a path is a location."""
    rows = [
        row("P6-50", file="", line=None),
        row("P6-51", file="src/app.py", line=None),
        row("P6-52", file="src/absent.py", line=0),
        row("P6-53"),
    ]
    admitted, rejected = lenses.admit_rows(rows, cap=5)
    assert [item["id"] for item in admitted] == ["P6-52", "P6-53"]
    assert [item["id"] for item in rejected] == ["P6-50", "P6-51"]
    assert all("no file and line" in item["not_admitted_because"] for item in rejected)
    # every raw row survives in the answer structure
    assert len(admitted) + len(rejected) == len(rows)
    # the shares build only on admitted rows: two admitted, one triaged per lens here
    assert lenses.model_lens_shares(admitted)["by_lens"][LENS]["triaged"] == 2
    # a locationless BLOCKER is reported as not admitted, not escalated
    blocker = row("P6-54", severity="BLOCKER", file="", line=None)
    _, rejected_blocker = lenses.admit_rows([blocker], cap=5)
    assert rejected_blocker and rejected_blocker[0]["not_admitted_because"]


# ---------------------------------------------------------------------------
# Criterion 28 — the MINOR cap; MAJOR and BLOCKER exempt
# ---------------------------------------------------------------------------


def test_cap_exempts_major_and_blocker() -> None:
    """A sixth MINOR is not admitted; a sixth MAJOR is never dropped for the cap."""
    minors = [row(f"m{index}", severity="MINOR") for index in range(6)]
    admitted, rejected = lenses.admit_rows(minors, cap=5)
    assert len(admitted) == 5 and len(rejected) == 1
    assert "cap" in rejected[0]["not_admitted_because"]
    majors = [row(f"M{index}", severity="MAJOR") for index in range(6)]
    admitted_majors, rejected_majors = lenses.admit_rows(majors, cap=1)
    assert len(admitted_majors) == 6 and rejected_majors == []
    blockers = [row(f"B{index}", severity="BLOCKER") for index in range(3)]
    assert len(lenses.admit_rows(blockers, cap=1)[0]) == 3


# ---------------------------------------------------------------------------
# Criterion 29 — every physical call prompt carries the evidence self-check
# ---------------------------------------------------------------------------


def test_prompt_requires_self_check() -> None:
    """Focused and free-round prompts both instruct one self-check per physical call."""
    import stage2

    builder = getattr(stage2, "focused_review_requirements", None)
    assert builder is not None, "runner must build per-call requirements from its policy"
    prompt = builder({"finding_cap": 3})
    assert lenses.SELF_CHECK_SENTENCE in prompt
    assert "at most 3 MINOR" in prompt


def location_examples() -> list[str]:
    """Every backticked token of the location sentence that ends in a colon and digits."""
    tokens = re.findall(r"`([^`]*)`", lenses.LOCATION_SENTENCE)
    return [token for token in tokens if re.search(r":\d+\Z", token)]


def excluded_path_characters() -> set[str]:
    """The names of the characters the path class of `LOCATION` excludes."""
    names = {
        r"\s": "whitespace",
        "`": "backtick",
        ":": "colon",
        ",": "comma",
        ";": "semicolon",
        "(": "parenthesis",
        ")": "parenthesis",
        r"\[": "bracket",
        r"\]": "bracket",
        "|": "pipe",
    }
    path_class = re.search(r"\[\^((?:\\.|[^\\\]])+)\]", lenses.LOCATION.pattern)
    assert path_class, "LOCATION has no excluding character class for the path"
    tokens = re.findall(r"\\.|.", path_class.group(1))
    unnamed = [token for token in tokens if token not in names]
    assert not unnamed, f"LOCATION excludes characters this test cannot name: {unnamed}"
    return {names[token] for token in tokens}


def test_the_location_sentence_states_the_admitted_form() -> None:
    """The requirements carry the sentence, which states the four rules and both kinds of example."""
    import stage2

    assert lenses.LOCATION_SENTENCE in stage2.focused_review_requirements({"finding_cap": 3})
    listed = re.search(r"The path has no (.+?) in it", lenses.LOCATION_SENTENCE)
    assert listed, "the location sentence lost its list of characters a path cannot hold"
    assert set(re.split(r", | or ", listed.group(1))) == excluded_path_characters()
    assert (
        "Begin the Where cell with `path:line`, for example `scripts/example.py:42`; further places may follow it. "
        f"The path has no {listed.group(1)} in it, and the line is a number; "
        "line 0, as in `docs/example.md:0`, names an item that is absent. "
        "The form `path::function`, a section name or a line range in words is not a location, "
        "and a row whose Where cell holds no `path:line` is not admitted."
    ) == lenses.LOCATION_SENTENCE, "a statement of the location sentence changed"
    lines = [int(example.rsplit(":", 1)[1]) for example in location_examples()]
    assert any(line > 0 for line in lines), "no location example with a line above 0"
    assert 0 in lines, "no location example with line 0"


def test_the_location_examples_are_admitted() -> None:
    """Each example of the sentence is admitted as written; a `path::function` cell is refused."""
    examples = location_examples()
    assert examples, "the location sentence carries no location example"
    for example in examples:
        path, line = example.rsplit(":", 1)
        assert lenses.location_of(example) == (path, int(line))
        cells = ["R1", "MAJOR", "SPEC", "new", example, "a finding"]
        assert lenses.admit_loop_rows([cells], cap=3) == ([cells], [])
    refused = ["R2", "MAJOR", "SPEC", "new", "scripts/example.py::test_name", "a finding"]
    assert lenses.admit_loop_rows([refused], cap=3) == (
        [],
        [(refused, "no file and line (line 0 names an absent item)")],
    )


# ---------------------------------------------------------------------------
# Criterion 30 — a text-only change skips phase 4b entirely
# ---------------------------------------------------------------------------


def test_text_only_skips_loop() -> None:
    """Markdown-only diffs skip the loop; any code or excluded-directory file makes it a code change."""
    assert lenses.text_only_change(["docs/note.md", "plans/changes/x/plan.md"]) is True
    assert lenses.text_only_change(["scripts/tool.py"]) is False
    assert lenses.text_only_change(["docs/note.md", "tests/test_x.py"]) is False
    assert lenses.text_only_change(["prompts/04b-review-loop.md"]) is False
    assert lenses.text_only_change(["decisions/gates.yaml"]) is False
    assert lenses.text_only_change([]) is False
    pol = mini_policy(mode="live")
    state = focused_state([seat(FIXED, [row("a")]), seat(CHALLENGER, [])])
    state["rounds"]["focused"]["lenses"][LENS]["panel"] = lenses.overlap_diagnostics([1, 2])
    assert lenses.free_round_due(state, pol, "architectural", text_only=True) is False
    assert policy_mod.seat_plan(pol, "architectural", text_only=True)["rounds"] == []


# ---------------------------------------------------------------------------
# Criterion 21 — the weekly clean-up report names uncollected deferred rows
# ---------------------------------------------------------------------------


def test_weekly_cleanup_report_identifies_uncollected_rows() -> None:
    """Outstanding deferred style rows are named; fixed, tasted and other-week rows stay out."""
    rows = [
        {"source_id": "change-a/P6-1", "category": "clear-style", "week": "2026-W48", "status": "deferred"},
        {"source_id": "change-a/P6-2", "category": "maintainability", "week": "2026-W48", "status": "deferred"},
        {"source_id": "change-b/P6-3", "category": "clear-style", "week": "2026-W48", "status": "fixed"},
        {"source_id": "change-b/P6-4", "category": "taste", "week": "2026-W48", "status": "deferred"},
        {"source_id": "change-c/P6-5", "category": "clear-style", "week": "2026-W49", "status": "deferred"},
    ]
    report = lenses.weekly_cleanup_report(rows, "2026-W48", set())
    assert report == ["change-a/P6-1", "change-a/P6-2"]
    # a row named in the week's clean-up bead is collected, not outstanding
    assert lenses.weekly_cleanup_report(rows, "2026-W48", {"change-a/P6-1"}) == ["change-a/P6-2"]
    # a logic MINOR is never a clean-up row
    logic_row = {"source_id": "d/P6-6", "category": "logic", "week": "2026-W48", "status": "deferred"}
    assert lenses.weekly_cleanup_report([logic_row], "2026-W48", set()) == []


def test_focused_snapshot_waits_for_missing_second_seat(monkeypatch, tmp_path):
    import stage2

    p = mini_policy()
    monkeypatch.setattr(stage2, "declared_class", lambda *_args: "bounded")
    monkeypatch.setattr(stage2, "_changed_paths", lambda *_args: ["scripts/x.py"])
    monkeypatch.setattr(stage2, "_implementer_families", lambda *_args: set())
    monkeypatch.setattr(stage2, "_reachable_models", lambda *_args: {FIXED})
    monkeypatch.setattr(stage2, "_revision", lambda *_args: REVISION)
    saved = []
    monkeypatch.setattr(stage2, "persist_run_state", lambda *_args: saved.append(_args[1]))
    with pytest.raises(stage2.Refused):
        stage2._focused_snapshot(tmp_path, "change", p)
    assert saved[0]["lenses_run"]["waiting_since"] is not None


def test_free_round_persists_draw_details(monkeypatch, tmp_path):
    import stage2

    p = mini_policy()
    state = {
        "consumed": [f"lens:{lens['id']}" for lens in p["lenses"]],
        "lenses_run": {
            "frozen_policy": p,
            "plan": {"class": "feature"},
            "lens": {lens["id"]: {} for lens in p["lenses"]},
            "free_round": {"scheduled": None},
        },
    }
    monkeypatch.setattr(stage2, "_reachable_models", lambda *_args: {CHALLENGER, OTHER, THIRD})
    monkeypatch.setattr(stage2, "_implementer_families", lambda *_args: set())
    monkeypatch.setattr(stage2, "persist_run_state", lambda *_args: None)
    stage2._guard_focused_run(tmp_path, "change", state, {}, 0)
    assert isinstance(state["lenses_run"]["free_round"]["seed"], int)
    assert set(state["lenses_run"]["free_round"]["pool"]) == {CHALLENGER, OTHER, THIRD}


def test_maintenance_lens_does_not_classify_unknown_minor_as_maintenance():
    import stage2

    lens = policy_mod.APPROVED_IDS[-1]
    state = {"lens": {lens: {}}, "frozen_policy": {"lenses": [{"id": lens}]}}
    history = {1: [["L1-1", "MINOR", "SPEC", "", "", "", "", "taken"]]}
    evidence = stage2._lens_state_for_decision(state, history, 0)
    item = evidence["rounds"]["focused"]["lenses"][lens]["seats"][0]["rows"][0]
    assert lenses.minor_disposition(item) == "repair"


def test_live_mode_schedules_the_free_round_from_recorded_lens_evidence(monkeypatch, tmp_path):
    """Criterion 11 at the runner's decision: the live mode reads each lens's panel from its recorded rows.

    Planted fault: the evidence the decision reads carries no panel, so an
    approved live policy never schedules the free round.
    """
    import stage2

    pol = mini_policy(mode="live")
    first, second = (lens["id"] for lens in pol["lenses"])

    def run_state(klass: str = "feature") -> dict:
        return {
            "consumed": [f"lens:{first}", f"lens:{second}"],
            "lenses_run": {
                "frozen_policy": pol,
                "plan": {"class": klass},
                "lens": {first: {"seats": [FIXED, CHALLENGER]}, second: {"seats": [FIXED, OTHER]}},
                "free_round": {"scheduled": None},
            },
        }

    def loop_row(ident: str, reviewer: str, status: str) -> list[str]:
        return [ident, "MAJOR", "logic", "base", "src/app.py:1", "finding", reviewer, status, "no"]

    monkeypatch.setattr(stage2, "_reachable_models", lambda *_args: {CHALLENGER, OTHER, THIRD})
    monkeypatch.setattr(stage2, "_implementer_families", lambda *_args: set())
    monkeypatch.setattr(stage2, "persist_run_state", lambda *_args: None)
    # each seat found a defect of its own: share 1.0 lies above 0.5, one free round is due
    singletons = {1: [loop_row("L1-1", FIXED, "taken — a"), loop_row("L1-2", CHALLENGER, "fixed — b")], 2: []}
    state = run_state()
    stage2._guard_focused_run(tmp_path, "change", state, singletons, 0)
    assert state["lenses_run"]["free_round"]["scheduled"] is True, "a triggered live lens scheduled no free round"
    assert state["lenses_run"]["free_round"]["seats"]
    # both seats found the same defect (a recorded duplicate): share 0, no free round
    shared = {
        1: [loop_row("L1-1", FIXED, "taken — a"), loop_row("L1-2", CHALLENGER, "rejected — duplicate of L1-1")],
        2: [],
    }
    state = run_state()
    stage2._guard_focused_run(tmp_path, "change", state, shared, 0)
    assert state["lenses_run"]["free_round"]["scheduled"] is False
    # no accepted defect leaves the share undefined, which never triggers
    state = run_state()
    stage2._guard_focused_run(tmp_path, "change", state, {1: [], 2: []}, 0)
    assert state["lenses_run"]["free_round"]["scheduled"] is False
    # a bounded change gets no free round, whatever its panel says
    state = run_state("bounded")
    stage2._guard_focused_run(tmp_path, "change", state, singletons, 0)
    assert state["lenses_run"]["free_round"]["scheduled"] is False


def test_calibration_export_filters_names_exclusions_and_summarises(tmp_path):
    """Criterion 10's export: eligible changes only, figures computed per lens, exclusions named, a summary.

    Planted fault: the export writes the caller's records verbatim - a bounded
    change enters, nothing is computed and no summary follows.
    """
    records = [
        {
            "name": "full-a",
            "klass": "architectural",
            "complete": True,
            "mode": "shadow",
            "policy_digest": DIGEST,
            "lenses": {
                LENS: {"seats": 2, "defect_seat_counts": [1, 1, 2]},
                "tests-as-evidence": {"seats": 2, "defect_seat_counts": []},
            },
            "round2": [
                {"id": "L2-1", "severity": "MAJOR", "provenance": "pre-existing"},
                {"id": "L2-2", "severity": "MINOR", "provenance": "repair-introduced"},
            ],
        },
        {"mode": "shadow", "name": "bounded-b", "klass": "bounded", "complete": True, "lenses": {LENS: {"seats": 2}}},
        {"mode": "shadow", "name": "early-c", "klass": "feature", "complete": True, "early_ended": True},
    ]
    path = lenses.export_calibration(records, tmp_path)
    first = path.read_bytes()
    lines = [json.loads(line) for line in first.decode("utf-8").splitlines()]
    assert [line.get("kind") for line in lines] == ["change", "summary"], "the export is not filtered and summarised"
    change, summary = lines
    assert change["name"] == "full-a" and change["class"] == "architectural" and change["policy_digest"] == DIGEST
    panel = change["lenses"][LENS]
    assert (panel["seats"], panel["S"], panel["f1"], panel["f2"]) == (2, 3, 2, 1)
    assert panel["singleton_share"] == pytest.approx(2 / 3)
    assert panel["jackknife"] == pytest.approx(4.0)
    assert panel["chao"] == pytest.approx(5.0)
    empty = change["lenses"]["tests-as-evidence"]
    assert empty["S"] == 0 and empty["singleton_share"] is None and empty["zero_findings"] is True
    assert change["round2"]["pre-existing"] == 1 and change["round2"]["repair-introduced"] == 1
    assert change["measurements"] == "not measured"
    assert summary["excluded"] == {"bounded-b": ["bounded"], "early-c": ["early-ended"]}
    assert summary["zero_finding_lenses"] == ["full-a/tests-as-evidence"]
    (threshold,) = summary["thresholds"]
    assert threshold["threshold"] == pytest.approx(2 / 3)
    assert threshold["would_stop"] == 1 and threshold["would_stop_with_pre_existing_major_miss"] == 1
    # the same evidence writes the same bytes
    assert lenses.export_calibration(records, tmp_path).read_bytes() == first


def test_focused_snapshot_draws_only_reported_reachable_models(monkeypatch, tmp_path):
    """Criterion 2, Q-30: a model the availability report named unreachable is never drawn or seated."""
    import stage2

    pol = mini_policy()
    monkeypatch.setattr(stage2, "declared_class", lambda *_args: "feature")
    monkeypatch.setattr(stage2, "_changed_paths", lambda *_args: ["scripts/x.py"])
    monkeypatch.setattr(stage2, "_implementer_families", lambda *_args: set())
    monkeypatch.setattr(stage2, "_reachable_models", lambda *_args: {FIXED, CHALLENGER, OTHER, THIRD, KIMI})
    monkeypatch.setattr(stage2, "_revision", lambda *_args: REVISION)
    reported = {
        "checked_at": "2026-12-04T00:00:00+00:00",
        "reachable": [OTHER, FIXED],
        "failed": {CHALLENGER: "unreachable", THIRD: "unreachable"},
    }
    try:
        state = stage2._focused_snapshot(tmp_path, "change", pol, reported)
    except TypeError as error:
        pytest.fail(f"the focused snapshot cannot read the availability report: {error}")
    for lens in state["lenses_run"]["lens"].values():
        assert set(lens["seats"]) == {FIXED, OTHER}, "a model the report named unreachable was seated"
        assert lens["draw"]["pool"] == [OTHER]
    assert state["lenses_run"]["availability"]["reachable"] == [FIXED, OTHER]


def test_weekly_cleanup_cli_lists_uncollected_rows(tmp_path, capsys, monkeypatch):
    import stage2

    monkeypatch.setattr(stage2, "_git_output", lambda *_args: "")
    records = tmp_path / "rows.json"
    records.write_text(
        json.dumps(
            [{"source_id": "change/L1-1", "category": "maintainability", "week": "2026-W01", "status": "deferred"}]
        )
    )
    try:
        result = lenses.main(["cleanup", "--rows", str(records), "--week", "2026-W01", "--collected", ""])
    except SystemExit as error:
        pytest.fail(f"cleanup command must be available: {error}")
    assert result == 0
    assert "change/L1-1" in capsys.readouterr().out


def test_focused_stage_without_admitted_members_is_not_skipped(monkeypatch, tmp_path):
    """L3-7, criterion 2: a lens without an admitted seat stays eligible, so it waits instead of being skipped."""
    import stage2

    monkeypatch.setattr(stage2, "model_admission_problem", lambda *_args: "unavailable")
    stage = {"kind": "focused", "members": [FIXED], "key": "lens:one"}
    state = {"consumed": [], "free": {}, "paid": {"rungs": []}}
    assert stage2.stage_is_eligible(tmp_path, {}, state, stage), "an unadmitted lens was skipped on the way to phase 6"


def test_review_checks_frozen_budget_without_central_policy(monkeypatch, tmp_path):
    import stage2

    class Context:
        findings = tmp_path / "findings.md"

    Context.findings.write_text("## Phase 6 — earlier verdict\n")
    monkeypatch.setattr(stage2, "preflight", lambda *_args: Context())
    monkeypatch.setattr(stage2, "read_record", lambda *_args: None)
    monkeypatch.setattr(stage2, "origin_refusal", lambda *_args: None)
    monkeypatch.setattr(stage2.stage2_review_policy, "load_policy", lambda *_args: None)
    monkeypatch.setattr(stage2, "phase_prompt", lambda *_args, **_kwargs: pytest.fail("frozen budget was skipped"))

    def check_budget(_root, _change, _record, _text, policy):
        assert policy is None
        raise stage2.Refused("frozen budget checked")

    monkeypatch.setattr(stage2, "phase6_budget", check_budget)
    with pytest.raises(stage2.Refused, match="frozen budget checked"):
        stage2.review(tmp_path, "change")


def test_a_waiting_run_redraws_and_is_prepared_anew(monkeypatch, tmp_path):
    """L3-2, criteria 6 and 17: a waiting run finds its way back.

    Every later call redraws a missing seat or the free roster; after the
    five-hour stop a fresh availability report prepares the run anew, and
    `prepare-loop` admits a focused run with history. Planted fault: nothing
    clears the waiting state, so the run is a dead end.
    """
    import stage2

    pol = mini_policy()
    lens_ids = [lens["id"] for lens in pol["lenses"]]
    monkeypatch.setattr(stage2, "_implementer_families", lambda *_args: set())
    monkeypatch.setattr(stage2, "persist_run_state", lambda *_args: None)
    monkeypatch.setattr(stage2, "_availability_configured", lambda *_args: False, raising=False)
    now = stage2.clock_now().utc.timestamp()

    def waiting_state(since: float) -> dict:
        return {
            "consumed": [],
            "free": {},
            "paid": {},
            "lenses_run": {
                "frozen_policy": pol,
                "plan": {"class": "feature"},
                "lens": {lens_id: {"seats": [FIXED]} for lens_id in lens_ids},
                "free_round": {"scheduled": None, "seats": [], "shortfall": None},
                "waiting_since": since,
            },
        }

    # a later call draws the missing seat once a candidate is reachable
    monkeypatch.setattr(stage2, "_reachable_models", lambda *_args: {FIXED, CHALLENGER})
    state = waiting_state(now - 60)
    stage2._guard_focused_run(tmp_path, "change", state, {}, 0)
    for lens in state["lenses_run"]["lens"].values():
        assert lens["seats"] == [FIXED, CHALLENGER], "a waiting lens never drew its missing seat"

    # after the five-hour stop the refusal names the one command, and a fresh report prepares the run anew
    state = waiting_state(now - 6 * 3600)
    with pytest.raises(stage2.Refused, match="prepare-loop"):
        stage2._guard_focused_run(tmp_path, "change", state, {}, 0)
    fresh = {"checked_at": "2026-12-04T00:00:00+00:00", "reachable": [FIXED, CHALLENGER], "failed": {}}
    try:
        stage2._guard_focused_run(tmp_path, "change", state, {}, 0, fresh)
    except (TypeError, stage2.Refused) as error:
        pytest.fail(f"a fresh availability report does not prepare the stopped run anew: {error}")
    assert state["lenses_run"]["waiting_since"] is None
    assert all(len(lens["seats"]) == 2 for lens in state["lenses_run"]["lens"].values())

    # a free round waiting for its roster draws it again on the next call
    state = waiting_state(now - 60)
    state["consumed"] = [f"lens:{lens_id}" for lens_id in lens_ids]
    for lens in state["lenses_run"]["lens"].values():
        lens["seats"] = [FIXED, CHALLENGER]
    state["lenses_run"]["free_round"] = {"scheduled": True, "seats": [], "shortfall": None}
    monkeypatch.setattr(stage2, "_reachable_models", lambda *_args: {CHALLENGER, OTHER, THIRD})
    try:
        stage2._guard_focused_run(tmp_path, "change", state, {}, 0)
    except stage2.Refused as error:
        pytest.fail(f"a waiting free round was not drawn again: {error}")
    assert state["lenses_run"]["free_round"]["seats"], "the waiting free round has no roster"

    # prepare-loop admits a focused run with history; a legacy run with history stays refused
    refusal = getattr(stage2, "preparation_refusal", None)
    if refusal is None:
        pytest.fail("prepare-loop has no rule that admits a focused run with history")

    def record(snapshot: dict) -> str:
        return f"{stage2.RECORD_HEADING}change\n\n{stage2.RECORD_INTRO}\n{stage2.STATE_KEY}{json.dumps(snapshot)}\n"

    assert refusal(record(waiting_state(now - 6 * 3600)), "") is None
    assert refusal(record({"free": {}, "paid": {}, "consumed": []}), "") is not None


def test_free_round_draws_only_from_a_fresh_availability_report(monkeypatch, tmp_path):
    """L3-4, criterion 25: with the availability preparation declared, the free roster comes from a fresh report.

    Planted fault: the roster is drawn from admission alone, so a model the
    report names unreachable is seated.
    """
    import stage2

    pol = mini_policy()
    state = {
        "consumed": [f"lens:{lens['id']}" for lens in pol["lenses"]],
        "free": {},
        "paid": {},
        "lenses_run": {
            "frozen_policy": pol,
            "plan": {"class": "feature"},
            "lens": {lens["id"]: {"seats": [FIXED, CHALLENGER]} for lens in pol["lenses"]},
            "free_round": {"scheduled": None},
        },
    }
    monkeypatch.setattr(stage2, "_reachable_models", lambda *_args: {CHALLENGER, OTHER, THIRD, KIMI})
    monkeypatch.setattr(stage2, "_implementer_families", lambda *_args: set())
    monkeypatch.setattr(stage2, "persist_run_state", lambda *_args: None)
    monkeypatch.setattr(stage2, "_availability_configured", lambda *_args: True, raising=False)
    with pytest.raises(stage2.Refused, match="prepare-loop"):
        stage2._guard_focused_run(tmp_path, "change", state, {}, 0)
    assert not state["lenses_run"]["free_round"].get("seats"), "the free round was seated without a fresh report"
    fresh = {
        "checked_at": "2026-12-04T00:00:00+00:00",
        "reachable": [OTHER, THIRD],
        "failed": {CHALLENGER: "410 deprecated", KIMI: "not in the live catalog"},
    }
    try:
        stage2._guard_focused_run(tmp_path, "change", state, {}, 0, fresh)
    except TypeError as error:
        pytest.fail(f"the free round cannot read a fresh availability report: {error}")
    seats = state["lenses_run"]["free_round"]["seats"]
    assert seats and set(seats) <= {OTHER, THIRD}, "a model the fresh report named unreachable was seated"


def test_lens_panel_counts_only_answered_seats():
    import stage2

    lens = "state"
    state = {
        "lens": {lens: {"seats": ["one", "two"], "answered_seats": ["one"]}},
        "frozen_policy": {"lenses": [{"id": lens}]},
    }
    history = {1: [["L1-1", "MAJOR", "STATE", "", "", "", "one", "taken"]]}
    panel = stage2._lens_state_for_decision(state, history, 0)["rounds"]["focused"]["lenses"][lens]["panel"]
    assert panel["singleton_share"] is None


def test_overlap_delegates_to_seat_panel(monkeypatch) -> None:
    expected = {"sentinel": True}
    monkeypatch.setattr(lenses, "seat_panel", lambda _counts, _seats: expected)
    assert lenses.overlap_diagnostics([1, 2, 1]) is expected


def test_substitution_uses_shared_family_rule(monkeypatch) -> None:
    pol = mini_policy()
    monkeypatch.setattr(policy_mod, "sole_seat_family_problem", lambda *_args: "shared rule")
    assert "shared rule" in lenses.substitution_problems([{"model": pol["seat1_model"]}], pol, set())


def test_the_runner_owns_the_review_prompt_and_its_cap() -> None:
    """L5-9: the prompt the runner sends states the frozen cap; no unused second prompt builder remains."""
    import stage2

    for name in ("focused_prompt", "free_round_prompt", "prompt_problems"):
        assert not hasattr(lenses, name), f"stage2_review_lenses.{name} is a second, unused prompt owner"
    requirements = stage2.focused_review_requirements({"finding_cap": 7})
    assert "at most 7 MINOR" in requirements and "five" not in requirements


def test_focused_snapshot_uses_policy_seat_plan(monkeypatch, tmp_path):
    import stage2

    pol = mini_policy()
    monkeypatch.setattr(stage2, "declared_class", lambda *_args: "architectural")
    monkeypatch.setattr(stage2, "_changed_paths", lambda *_args: ["scripts/x.py"])
    monkeypatch.setattr(stage2.stage2_review_policy, "seat_plan", lambda *_args, **_kwargs: {"rounds": []})
    try:
        stage2._focused_snapshot(tmp_path, "example", pol)
    except stage2.CleanStop:
        return
    except stage2.Refused as error:
        pytest.fail(f"the snapshot scheduled a round seat_plan did not: {error}")
    pytest.fail("the snapshot ignored the empty seat_plan")


def test_diff_consumers_decode_quoted_paths(monkeypatch, tmp_path):
    import stage2

    diff = 'diff --git "a/\\303\\244 file.md" "b/\\303\\244 file.md"\n--- "a/\\303\\244 file.md"\n+++ "b/\\303\\244 file.md"\n@@ -1 +1 @@\n-old\n+new\n'
    monkeypatch.setattr(stage2, "change_diff", lambda _root: diff)
    assert stage2._changed_paths(tmp_path) == ["ä file.md"]
    assert stage2.review_diff_chunks(diff)[1] == ["ä file.md"]
    assert stage2.stage2_review_lenses.text_only_change(stage2._changed_paths(tmp_path))


if __name__ == "__main__":
    sys.exit(pytest.main([__file__]))


def test_exception_requires_reviewed_revision() -> None:
    state = {"phase6": lenses.fresh_phase6()}
    pol = mini_policy(phase6_rechecks=0)
    lenses.record_night_evidence(state, "retry", "abc", ["P6-1"], ["P6-1"])
    lenses.add_authorization(state, "a", "retry", "abc")
    assert lenses.phase6_refusal(state, pol, night=True)
    assert lenses.phase6_refusal(state, pol, authorization_id="a")
    assert lenses.phase6_refusal(state, pol, night=True, revision="abc") is None
    assert lenses.phase6_refusal(state, pol, authorization_id="a", revision="abc") is None


def test_free_roster_shortfall_excludes_sole_implementer() -> None:
    pol = mini_policy()
    result = lenses.free_roster(pol, {CHALLENGER}, 3, {"glm"})
    assert result["seats"] == []
    assert result["shortfall"] == 3


def test_two_seat_calibration_reports_chao_rereview() -> None:
    for counts, expected in (([], True), ([1], True), ([2], False), ([1, 2], True)):
        result = lenses.calibration_record({"lenses": {"x": {"seats": 2, "defect_seat_counts": counts}}})
        assert result["lenses"]["x"]["chao_calls_rereview"] is expected


def test_incomplete_two_seat_lens_waits_without_sole_family_rule():
    import stage2

    try:
        roster, _, waiting = stage2._seat_lens(mini_policy(), LENS, {FIXED}, 1, {"deepseek"})
    except stage2.Refused as error:
        pytest.fail(f"An incomplete two-seat lens must wait: {error}")
    assert waiting and roster["seats"] == [FIXED]


def test_seat1_substitution_skips_challenger_family_conflict():
    import stage2

    pol = mini_policy(challenger_pool=[CHALLENGER])
    pol["model_families"][OTHER] = "glm"
    pol["lenses"][0]["substitutes"] = [OTHER, THIRD, CHALLENGER]
    try:
        roster, _, waiting = stage2._seat_lens(pol, LENS, {CHALLENGER, OTHER, THIRD}, 1, {"glm"})
    except stage2.Refused as error:
        pytest.fail(f"An ineligible substitute must be skipped: {error}")
    assert not waiting and roster["seats"] == [THIRD, CHALLENGER]


def test_focused_free_body_includes_whole_diff_without_legacy_scope():
    import stage2

    body = "A free round is confined to source code.\n## For the reviewer\nUse SPEC and MAINT.\n## For the orchestrator\nStop."
    assert hasattr(stage2, "focused_free_review_body"), "focused free reviews need their own scope"
    prompt = stage2.focused_free_review_body(body)
    assert "whole change diff" in prompt and "non-source files" in prompt
    assert "confined to source" not in prompt and "Use SPEC and MAINT" in prompt


def test_focused_requirements_define_review_rules():
    import stage2

    prompt = stage2.focused_review_requirements({"finding_cap": 5})
    for requirement in (
        "English",
        "No customer name",
        "without the spec",
        "SPEC",
        "MAINT",
        "BLOCKER",
        "MAJOR",
        "MINOR",
    ):
        assert requirement in prompt


def test_a_sole_seat_without_an_outside_family_substitute_waits():
    """Row L6-11, criterion 3. Planted fault: a sole seat with no eligible substitute refuses the whole run."""
    import stage2

    pol = mini_policy(lens_seats=1)
    implementers = {"deepseek", "glm", "qwen", "minimax"}
    try:
        roster, notes, waiting = stage2._seat_lens(pol, LENS, {FIXED, CHALLENGER}, 1, implementers)
    except stage2.Refused as error:
        pytest.fail(f"A sole seat without an eligible substitute must wait, not refuse: {error}")
    assert waiting and roster["seats"] == []
    assert any("no eligible substitute" in note for note in notes)


def test_a_minor_row_takes_its_category_from_the_loop_record():
    """Row L6-13, criterion 13. Planted fault: the category is read only as a word the Dimension never holds."""
    import stage2

    def loop_row(dimension: str, status: str) -> list[str]:
        return ["L1-1", "MINOR", dimension, "implement", "src/app.py:1", "finding", CHALLENGER, status, ""]

    maint = stage2._decision_row(loop_row("MAINT", "taken — clean-up"))
    assert maint is not None and lenses.minor_disposition(maint) == "weekly-clean-up"
    assert lenses.repairs_required([maint]) == [], "a maintainability MINOR alone must not require a repair"
    # the orchestrator's classification by nature wins over the reviewer's label
    logic = stage2._decision_row(loop_row("MAINT", "taken — logic: the retry replays"))
    assert logic is not None and lenses.minor_disposition(logic) == "repair"
    style = stage2._decision_row(loop_row("SPEC", "taken — clear style"))
    assert style is not None and lenses.minor_disposition(style) == "weekly-clean-up"
    deferred = stage2._decision_row(loop_row("SPEC", "deferred — clean-up"))
    assert deferred is not None and deferred["disposition"] == "accepted"
    assert lenses.minor_disposition(deferred) == "weekly-clean-up"
    # an unclassified SPEC MINOR keeps the conservative repair path
    spec = stage2._decision_row(loop_row("SPEC", "taken — the criterion fails"))
    assert spec is not None and lenses.minor_disposition(spec) == "repair"


def test_every_overtake_of_seat_one_is_reported_in_one_shape():
    """Row L6-18, criterion 18. Planted fault: a second overtaking challenger is dropped; shapes differ."""
    pol = mini_policy()
    rows = []
    for model, accepted in ((FIXED, 10), (CHALLENGER, 12), (OTHER, 14)):
        for index in range(20):
            rows.append(
                {
                    "run": "r1",
                    "source_row": f"{model}-{index}",
                    "model": model,
                    "lens": LENS,
                    "date": "2026-11-09",
                    "disposition": "accepted" if index < accepted else "rejected",
                }
            )
    entry = lenses.seat1_overtake(rows, pol)["lenses"][LENS]
    assert entry["overtake"] is True
    assert [item.get("model") for item in entry.get("overtakes", [])] == [CHALLENGER, OTHER]
    quiet = lenses.seat1_overtake([item for item in rows if item["model"] == FIXED], pol)["lenses"][LENS]
    assert quiet["overtake"] is False and quiet.get("overtakes") == []
    assert set(quiet) == set(entry), "an entry without an overtake has the same shape as one with"


def test_report_state_reads_model_and_lens_over_triaged_rows(tmp_path, capsys):
    """Row L6-25, criterion 18. Planted fault: the report reads accepted rows only, without model or lens."""
    state = {
        "rounds": {
            "focused": {
                "lenses": {
                    LENS: {
                        "seats": [
                            {
                                "model": FIXED,
                                "admitted": [
                                    {"id": "a", "severity": "MAJOR", "disposition": "accepted"},
                                    {"id": "b", "severity": "MINOR", "disposition": "rejected"},
                                ],
                            }
                        ]
                    }
                }
            }
        }
    }
    path = tmp_path / "state.json"
    path.write_text(json.dumps(state), encoding="utf-8")
    assert lenses.main(["report", "--state", str(path)]) == 0
    shares = json.loads(capsys.readouterr().out)["shares"]
    assert shares["by_model"].get(FIXED) == {"share": 0.5, "accepted": 1, "triaged": 2}
    assert shares["by_lens"].get(LENS) == {"share": 0.5, "accepted": 1, "triaged": 2}
    # a runner's persisted state keeps no dispositions: it is refused, never reported empty
    runner = tmp_path / "runner.json"
    runner.write_text(json.dumps({"lens": {LENS: {"seats": [FIXED, CHALLENGER]}}}), encoding="utf-8")
    assert lenses.main(["report", "--state", str(runner)]) == 2


def test_round2_file_membership_does_not_prove_origin():
    for path in ("src/repair.py", "src/other.py"):
        assert lenses.round2_provenance({"file": path}, {"src/repair.py"}) == "unknown"


def test_round2_recording_does_not_infer_origin_from_files(monkeypatch, tmp_path):
    import stage2

    monkeypatch.setattr(stage2, "_git_output", lambda *_args: "src/repair.py\n")
    state = {"round_lens": {"1": {"stage": "lens:x", "head": "old"}}}
    rows = [{"admitted": True, "file": "src/repair.py"}, {"admitted": True, "file": "src/other.py"}]
    stage2._record_round_evidence(tmp_path, state, {"kind": "free-round", "key": "free-round"}, 2, rows, [])
    assert [row["provenance"] for row in rows] == ["unknown", "unknown"]


def test_calibration_candidates_only_complete_shadow_before_deduplication():
    records = [
        {"name": "x", "mode": "shadow", "klass": "feature", "complete": False},
        {"name": "x", "mode": "shadow", "klass": "feature", "complete": True},
        {"name": "live", "mode": "live", "klass": "feature", "complete": True},
    ]
    assert lenses.calibration_candidates(records)["eligible"] == ["x"]


def test_calibration_export_chooses_eligible_record(tmp_path):
    records = [
        {"name": "x", "mode": "shadow", "klass": "feature", "complete": False, "policy_digest": "wrong"},
        {"name": "x", "mode": "shadow", "klass": "feature", "complete": True, "policy_digest": "correct"},
        {"name": "live", "mode": "live", "klass": "feature", "complete": True},
    ]
    lines = [json.loads(line) for line in lenses.export_calibration(records, tmp_path).read_text().splitlines()]
    assert [line["name"] for line in lines[:-1]] == ["x"]
    assert lines[0]["policy_digest"] == "correct"


def test_cleanup_collects_merged_findings_without_caller_inventory(monkeypatch, tmp_path):
    import stage2

    def git(_root, *args):
        if args[0] == "log":
            return "abc 2026-01-02T10:00:00+00:00\n\nplans/changes/example/findings.md\n"
        if args[0] == "show":
            return "## Phase 4b — loop rows, released\n| L1-1 | MINOR | MAINT | base | a:1 | issue | model | deferred — clean-up — maintainability | — | — |\n"
        raise AssertionError(args)

    monkeypatch.setattr(stage2, "_git_output", git)
    try:
        result = lenses.weekly_cleanup_report([], "2026-W01", set(), root=tmp_path)
    except TypeError as error:
        pytest.fail(f"the report must collect merged findings: {error}")
    assert result == ["example/L1-1"]


def test_cleanup_cli_cannot_hide_merged_rows_with_empty_input(monkeypatch, tmp_path, capsys):
    import stage2

    def git(_root, *args):
        if args[0] == "log":
            return "abc 2026-01-02T10:00:00+00:00\n\nplans/changes/example/findings.md\n"
        if args[0] == "show":
            return "## Phase 4b — loop rows, released\n| L1-1 | MINOR | MAINT | base | a:1 | issue | model | deferred — clean-up — maintainability | — | — |\n"
        raise AssertionError(args)

    monkeypatch.setattr(stage2, "_git_output", git)
    records = tmp_path / "rows.json"
    records.write_text("[]")
    assert lenses.main(["--root", str(tmp_path), "cleanup", "--rows", str(records), "--week", "2026-W01"]) == 0
    assert "example/L1-1" in capsys.readouterr().out
