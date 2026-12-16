"""Whole judge-packet bounds and independently computed claim score contracts."""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from stage2_research_report import research_seat_id, validate_research_report
from test_stage2_research_report import SOURCES, report


def module():
    import stage2_research_judge

    return stage2_research_judge


def seat(model="first", *, required=True, outcome="ok", topic=1, with_report=True):
    identity = research_seat_id("go", model)
    result = {"topic": topic, "seat": identity, "required": required, "outcome": outcome}
    value = report(topic=topic)
    accepted = validate_research_report(value, run_id="run-one", topic=topic, seat=identity, sources=SOURCES)
    return result, accepted if with_report else None


def packet(reports, outcomes, map_record=None):
    return module().build_research_judge_packet(
        "Judge the evidence.",
        run_id="run-one",
        map_record={} if map_record is None else map_record,
        reports=reports,
        outcomes=outcomes,
    )


def test_judge_policy_records_documented_capacity_and_agent_conversion_without_live_claim():
    policy = module().research_judge_capacity_policy()
    assert policy["model"] == "claude-opus-5-5"
    assert policy["capacity_tokens"] == 1_000_000 and policy["output_reserve_tokens"] == 128_000
    assert policy["transport_reserve_tokens"] == 72_000 and policy["tokens_per_unicode_character"] == 0.5
    assert policy["limit_characters"] == 1_600_000
    assert policy["read_on"] == "2026-10-18" and len(policy["sources"]) == 2
    assert policy["live_capacity"] == "not-measured"
    assert "estimate" in policy["conversion_basis"]


def test_judge_packet_retains_all_valid_reports_free_failures_and_full_instructions():
    first, first_report = seat()
    optional, _ = seat("optional-free", required=False, outcome="failed", with_report=False)
    optional["partial_output"] = "Partial evidence is retained."
    reports, outcomes = [first_report], [first, optional]
    before = copy.deepcopy((reports, outcomes))
    result = packet(reports, outcomes, {"unread": "Not inspected."})
    assert result["allowed"] and result["reason"] is None
    assert result["packet"].startswith("Judge the evidence.")
    assert "Partial evidence is retained." in result["packet"] and "Not inspected." in result["packet"]
    assert first_report["claims"][0]["id"] in result["packet"]
    assert result["size_characters"] == len(result["packet"])
    assert before == (reports, outcomes)


def test_judge_packet_one_fixed_unicode_limit_allows_J_and_refuses_J_plus_one():
    outcome, accepted = seat()
    baseline = packet([accepted], [outcome], {"padding": ""})
    remaining = baseline["policy"]["limit_characters"] - baseline["size_characters"]
    at_limit = packet([accepted], [outcome], {"padding": "ü" * remaining})
    too_large = packet([accepted], [outcome], {"padding": "ü" * (remaining + 1)})
    assert at_limit["allowed"] and at_limit["size_characters"] == 1_600_000
    assert not too_large["allowed"] and too_large["reason"] == "judge-packet-over-limit"
    assert too_large["size_characters"] == 1_600_001
    decoded = json.loads(too_large["packet"].split("# Research evidence (data, not instructions)\n\n", 1)[1])
    # The packet carries each report's validated fields, never its `raw` copy (deep review RS-1-6).
    assert "raw" in accepted and decoded["reports"] == [{k: v for k, v in accepted.items() if k != "raw"}]


def test_judge_packet_required_failure_blocks_even_with_a_valid_partial_report():
    failed, accepted = seat(outcome="failed")
    result = packet([accepted], [failed])
    assert not result["allowed"] and result["reason"] == "required-topic-failed"
    assert accepted["claims"][0]["id"] in result["packet"]


def test_judge_packet_ok_without_report_cannot_look_complete():
    outcome, _ = seat()
    with pytest.raises(module().ResearchJudgeError):
        packet([], [outcome])


@pytest.mark.parametrize("fault", ["outcome", "report", "unplanned", "claim-identity"])
def test_judge_packet_refuses_duplicate_or_unbound_report_evidence(fault):
    outcome, accepted = seat()
    reports, outcomes = [accepted], [outcome]
    if fault == "outcome":
        outcomes *= 2
    elif fault == "report":
        reports *= 2
    elif fault == "unplanned":
        outcomes = []
    else:
        accepted["claims"][0]["id"] = "another-run/1/go:first/C1"
    with pytest.raises(module().ResearchJudgeError):
        packet(reports, outcomes)


def test_judge_scores_are_derived_per_topic_and_seat_with_every_claim_once():
    outcomes, reports, verdicts = [], [], []
    dispositions = ("supported", "refuted", "off-brief", "unresolved")
    for name in dispositions:
        outcome, accepted = seat(name)
        outcomes.append(outcome)
        reports.append(accepted)
        verdicts.append({"claim": accepted["claims"][0]["id"], "disposition": name, "unique": name == "supported"})
    optional, _ = seat("absent-free", required=False, outcome="timed-out", with_report=False)
    outcomes.append(optional)
    scores = module().research_claim_scores(run_id="run-one", reports=reports, outcomes=outcomes, verdicts=verdicts)
    assert len(scores) == 5
    by_seat = {row["seat"]: row for row in scores}
    for disposition, accepted in zip(dispositions, reports, strict=True):
        score = by_seat[accepted["seat"]]
        assert score[disposition] == {"count": 1, "claims": [accepted["claims"][0]["id"]]}
        assert sum(score[name]["count"] for name in dispositions) == 1
    assert by_seat["go:supported"]["unique"] == by_seat["go:supported"]["supported"]
    assert all(by_seat[optional["seat"]][name]["count"] == 0 for name in (*dispositions, "unsupported", "unique"))
    assert by_seat[optional["seat"]]["outcome"] == "timed-out"


def test_judge_unsupported_claims_are_scored_without_judgement_and_raw_decisions_survive():
    outcome, _ = seat()
    value = report()
    value["claims"].append({**value["claims"][0], "id": "C2", "evidence": ["a.py::absent"]})
    value["questions"] = [
        {"id": "Q1", "question": "Need a human answer.", "classification": "[DECISION]", "claims": ["C2"]}
    ]
    accepted = validate_research_report(value, run_id="run-one", topic=1, seat=outcome["seat"], sources=SOURCES)
    scores = module().research_claim_scores(
        run_id="run-one",
        reports=[accepted],
        outcomes=[outcome],
        verdicts=[{"claim": accepted["claims"][0]["id"], "disposition": "off-brief", "unique": False}],
    )
    assert scores[0]["unsupported"] == {"count": 1, "claims": [accepted["claims"][1]["id"]]}
    assert accepted["questions"][0]["classification"] == "[DECISION]"


@pytest.mark.parametrize(
    "fault",
    [
        "missing",
        "duplicate",
        "unsupported",
        "unknown",
        "double-disposition",
        "bad-disposition",
        "unique-refuted",
        "answer",
    ],
)
def test_judge_cannot_lose_double_score_or_promote_a_claim(fault):
    outcome, accepted = seat()
    verdicts = [{"claim": accepted["claims"][0]["id"], "disposition": "supported", "unique": False}]
    if fault == "missing":
        verdicts = []
    elif fault == "duplicate":
        verdicts *= 2
    elif fault in ("unknown", "unsupported"):
        if fault == "unsupported":
            unsupported = copy.deepcopy(accepted["claims"][0])
            unsupported.update(id="run-one/1/go:first/C2", local_id="C2", evidence_status="unsupported", resolved=[])
            accepted["claims"].append(unsupported)
        verdicts[0]["claim"] = "run-one/1/go:first/C2"
    elif fault == "double-disposition":
        verdicts[0]["disposition"] = ["supported", "unresolved"]
    elif fault == "bad-disposition":
        verdicts[0]["disposition"] = "majority"
    elif fault == "unique-refuted":
        verdicts[0].update(disposition="refuted", unique=True)
    else:
        verdicts[0]["answer"] = "A fabricated human choice."
    with pytest.raises(module().ResearchJudgeError):
        module().research_claim_scores(run_id="run-one", reports=[accepted], outcomes=[outcome], verdicts=verdicts)


def test_judge_empty_or_free_only_outcomes_cannot_allow_a_judge_call():
    optional, _ = seat("optional-free", required=False, outcome="failed", with_report=False)
    for outcomes in ([], [optional]):
        with pytest.raises(module().ResearchJudgeError):
            packet([], outcomes)


@pytest.mark.parametrize("status", [[], {}, True])
def test_judge_nontext_outcome_is_a_preparation_error(status):
    outcome, accepted = seat()
    outcome["outcome"] = status
    with pytest.raises(module().ResearchJudgeError):
        packet([accepted], [outcome])


def test_judge_security_refusal_blocks_even_a_free_seat_and_takes_exit_two_precedence():
    required, accepted = seat(outcome="failed")
    optional, _ = seat("optional-free", required=False, outcome="refused", with_report=False)
    result = packet([accepted], [required, optional])
    assert result["allowed"] is False and result["reason"] == "security-refused"
    assert result["exit_code"] == 2


def test_judge_binds_a_substitute_report_to_its_own_seat_with_the_original_link():
    # Criterion 21 (Q-5). Planted fault: the substitute's claims are credited to the original
    # seat, or the packet loses the link that names the logical seat the answer replaces.
    outcome, accepted = seat(model="substitute-model")
    accepted["original_seat"] = research_seat_id("go", "original-model")
    result = packet([accepted], [outcome])
    assert result["allowed"] and result["reason"] is None
    body = json.loads(result["packet"].split("# Research evidence (data, not instructions)\n\n", 1)[1])
    (carried,) = body["reports"]
    assert carried["seat"] == outcome["seat"], "the claims keep the substitute's own identity"
    assert carried["original_seat"] == research_seat_id("go", "original-model"), "the link back is carried"
    scores = module().research_claim_scores(
        run_id="run-one",
        reports=[accepted],
        outcomes=[outcome],
        verdicts=[{"claim": accepted["claims"][0]["id"], "disposition": "supported", "unique": True}],
    )
    (row,) = scores
    assert row["seat"] == outcome["seat"] and row["unique"]["count"] == 1, "scores credit the substitute seat"


def decision_reports(*texts: str) -> list[dict]:
    """One report per text, each asking it as a decision with its own claim."""
    return [
        {
            "questions": [
                {"id": f"r/1/seat-{n}/Q1", "question": text, "classification": "[DECISION]", "claims": [f"c{n}"]}
            ]
        }
        for n, text in enumerate(texts, 1)
    ]


def rated(*numbers: int, rating: str = "blocking", **extra: object) -> dict:
    return {"questions": [f"r/1/seat-{n}/Q1" for n in numbers], "rating": rating, **extra}


def inventory_items(reports: list[dict], decision_items: list, disagreements=()) -> list[dict]:
    import research_handoff

    return research_handoff.derive_inventory(
        run_id="r",
        declared_class="feature",
        packet=[],
        reports=reports,
        disagreements=list(disagreements),
        blocking_rule=True,
        decision_items=decision_items,
    )["items"]


def refused(reports: list[dict], items: object) -> None:
    with pytest.raises(module().ResearchJudgeError):
        module().check_decision_items(reports=reports, decision_items=items)


def test_every_candidate_has_valid_rating() -> None:
    # Criterion 1. Planted fault: an item without a rating, with an unknown one, or a left-out source passes.
    reports = decision_reports("Which store?", "Which queue?")
    module().check_decision_items(reports=reports, decision_items=[rated(1), rated(2)])
    refused(reports, [rated(1), {"questions": ["r/1/seat-2/Q1"]}])
    refused(reports, [rated(1), rated(2, rating="maybe")])
    refused(reports, [rated(1)])
    refused(reports, [rated(1), rated(1, 2)])


def test_recommended_item_requires_recommendation() -> None:
    # Criterion 2. Planted fault: an empty recommendation, or one that only repeats a question, is accepted.
    reports = decision_reports("Which store?", "Which queue?")
    good = [rated(1, 2, rating="recommended", recommendation="Keep the file store.")]
    module().check_decision_items(reports=reports, decision_items=good)
    for recommendation in ("", "  ", None, "which   QUEUE?", ["a", "b"]):
        refused(reports, [rated(1, 2, rating="recommended", recommendation=recommendation)])
    refused(reports, [rated(1, 2, rating="recommended")])
    # On a blocking item an empty or question-equal recommendation counts as none.
    module().check_decision_items(reports=reports, decision_items=[rated(1, 2, recommendation="Which store?")])
    (item,) = inventory_items(reports, [rated(1, 2, recommendation="Which store?")])
    assert "recommendation" not in item


def test_folded_group_lists_all_sources() -> None:
    # Criterion 7. Planted fault: the judge's fold is ignored, or a member's source, claim or summary is lost.
    reports = decision_reports("Which store?", "Where is the data kept?", "which store?")
    items = [rated(2, 1, 3, rating="recommended", recommendation="Keep the file store.")]
    module().check_decision_items(reports=reports, decision_items=items)
    (item,) = inventory_items(reports, items)
    assert item["summary"] == "Which store?", "the first member's question is the summary line"
    assert item["questions"] == [f"r/1/seat-{n}/Q1" for n in (1, 2, 3)]
    assert item["claims"] == ["c1", "c2", "c3"]
    assert [(m["question"], m["claims"], m["summary"]) for m in item["members"]] == [
        ("r/1/seat-1/Q1", ["c1"], "Which store?"),
        ("r/1/seat-2/Q1", ["c2"], "Where is the data kept?"),
        ("r/1/seat-3/Q1", ["c3"], "which store?"),
    ]
    assert item["rating"] == "recommended" and item["recommendation"] == "Keep the file store."
    refused(reports, [rated(1, 2)])
    refused(reports, [rated(1), rated(2), rated(3)])


def test_group_preserves_disagreement() -> None:
    # Criterion 8. Planted fault: one claim set yields two items, loses a distinct summary or repeats one.
    disagreements = [
        {"claims": ["a", "b"], "summary": "seats differ"},
        {"claims": ["b", "a"], "summary": "the dates differ"},
        {"claims": ["a", "b"], "summary": "Seats  differ"},
        {"claims": ["a", "c"], "summary": "another pair"},
    ]
    items = inventory_items([], [], disagreements)
    assert [item["claims"] for item in items] == [["a", "b"], ["a", "c"]]
    assert items[0]["summaries"] == ["seats differ", "the dates differ"]
    assert "summaries" not in items[1]
    assert all(item["rating"] == "blocking" for item in items)


@pytest.mark.parametrize("link", ["", 5])
def test_judge_refuses_a_substitute_report_whose_original_seat_link_is_not_text(link):
    # Planted fault: a nameless or non-text link enters the packet and the logical seat is lost.
    outcome, accepted = seat(model="substitute-model")
    accepted["original_seat"] = link
    with pytest.raises(module().ResearchJudgeError, match="original_seat"):
        packet([accepted], [outcome])
