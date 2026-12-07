"""The question protocol's frontier rules stand in the workflow and agree where prompts restate them.

Bead coding-harness-e4zd. These tests check declarations: that each rule sentence stands in
the workflow's question-protocol section, that the prompts restating a rule carry its key
phrase, and that the kit template points to the workflow instead of restating it. They do not
grade individual questions; phase-6 review reads the restatements for conflicting meaning.
"""

from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WORKFLOW = REPO / "docs" / "WORKFLOW.md"
PROMPTS = REPO / "prompts"
TEMPLATE = REPO / "templates" / "agents-working-pace.md"


def _flat(text: str) -> str:
    return " ".join(text.split())


def question_protocol(text: str) -> str:
    """The workflow's question-protocol section, from its heading to the next heading of its level."""
    match = re.search(r"^### The question protocol\n(.*?)(?=^### )", text, flags=re.S | re.M)
    return _flat(match.group(1)) if match else ""


def _section() -> str:
    return question_protocol(WORKFLOW.read_text(encoding="utf-8"))


# Each criterion's key phrase, as the workflow states it.
RULES = {
    "settled prerequisites": "Only a question whose prerequisites are settled is on the frontier.",
    "most new questions": "brings the most open questions onto the frontier if its recommended answer is taken",
    "tie breaks": "a tie goes to the question blocking more lanes (changes), then to the one first dated in a bead note, an `asked:` line or a handover",
    "undated last": "A question no one has dated yet ranks after the dated ones.",
    "yes accepts": '"yes" or "Ja", equally with "ok", accepts the recommendation and its shown downside',
    "adr literal": "The ADR question keeps its literal meaning",
    "real alternatives": "up to two real alternatives; it says so when only one exists and invents none",
    "extra alternatives": "it names the two strongest and the number omitted",
    "no alternative": "A decision with no defensible alternative is not asked",
    "one list": "one list in that ranking, each question answerable on its own, with at most the first frontier question per change",
    "unattached": "A question that belongs to no change stands under its bead, or as its own entry if it has none.",
    "merge requests": "A merge request is listed apart from the questions and counts toward neither their ranking nor their cap.",
    "urgent": "A security question, a leak-check block or a stop blocking every lane is still asked at once",
    "urgent prerequisite": "if it has an open prerequisite, that prerequisite is asked first",
    "widening card": "it keeps its six fixed lines and its last line is worded so that yes accepts the wider scope",
    "first appetite": "the lane goes on with a doubled appetite and the appetite question enters the 15:00 block for information",
    "second appetite": "At twice the original appetite the change is cut to a draft pull request that lists the open findings",
}


def missing_rules(section: str) -> list[str]:
    return [name for name, phrase in RULES.items() if _flat(phrase) not in section]


def test_question_rule_restatements_agree() -> None:
    """Criterion 8: the workflow states every rule, and a section without one is caught."""
    section = _section()
    assert section, "the workflow has no question-protocol section"
    assert missing_rules(section) == []
    for name, phrase in RULES.items():
        planted = section.replace(_flat(phrase), "")
        assert name in missing_rules(planted), f"dropping the {name!r} rule went unnoticed"


def test_frontier_requires_settled_prerequisites() -> None:
    """Criterion 1."""
    assert _flat(RULES["settled prerequisites"]) in _section()


def test_frontier_maximizes_new_questions() -> None:
    """Criterion 2."""
    assert _flat(RULES["most new questions"]) in _section()


def test_frontier_tie_breaks() -> None:
    """Criterion 3, with the undated question ranking last."""
    assert _flat(RULES["tie breaks"]) in _section()
    assert _flat(RULES["undated last"]) in _section()


def test_yes_and_ok_accept_shown_downside() -> None:
    """Criterion 4, and its restatements in the spec and interview prompts."""
    assert _flat(RULES["yes accepts"]) in _section()
    assert 'If you say "yes" (Ja, ok)' in (PROMPTS / "02-spec.md").read_text(encoding="utf-8")
    assert "yes (Ja, ok) accepts the recommendation" in _flat(
        (PROMPTS / "01a-interview.md").read_text(encoding="utf-8")
    )


def test_real_alternatives() -> None:
    """Criterion 5."""
    assert _flat(RULES["real alternatives"]) in _section()
    assert "up to two real alternatives" in _flat((PROMPTS / "02-spec.md").read_text(encoding="utf-8"))


def test_decision_block_frontier_order() -> None:
    """Criterion 6."""
    assert _flat(RULES["one list"]) in _section()


def test_urgent_questions_keep_frontier() -> None:
    """Criterion 7."""
    assert _flat(RULES["urgent"]) in _section()


def test_existing_question_safeguards_remain() -> None:
    """Criterion 9: context, downside and one question at a time stay in force."""
    text = _flat(WORKFLOW.read_text(encoding="utf-8"))
    assert "**Every question carries its context** (ADR 0018)" in text
    assert "The interview asks the downside the maintainer accepts with every question" in text
    assert "one question at a time holds per change" in _section()


def test_extra_alternatives_are_counted() -> None:
    """Criterion 10."""
    assert _flat(RULES["extra alternatives"]) in _section()
    assert "name the strongest two and the number omitted" in _flat(
        (PROMPTS / "02-spec.md").read_text(encoding="utf-8")
    )


def test_urgent_prerequisite_inherits_urgency() -> None:
    """Criterion 11."""
    assert _flat(RULES["urgent prerequisite"]) in _section()


def test_adr_answer_remains_literal() -> None:
    """Criterion 12."""
    assert _flat(RULES["adr literal"]) in _section()
    assert "the answer is recorded exactly as stated" in _section()
    assert "The ADR question keeps its literal yes/no meaning" in _flat(
        (PROMPTS / "01a-interview.md").read_text(encoding="utf-8")
    )


def test_no_defensible_alternative_is_information() -> None:
    """Criterion 13."""
    assert _flat(RULES["no alternative"]) in _section()


def test_unattached_question_grouping() -> None:
    """Criterion 14."""
    assert _flat(RULES["unattached"]) in _section()


def test_merge_requests_are_separate() -> None:
    """Criterion 15."""
    assert _flat(RULES["merge requests"]) in _section()


def test_widening_card_yes() -> None:
    """Criterion 16, and its restatement in the plan prompt."""
    assert _flat(RULES["widening card"]) in _section()
    assert "keeps its six fixed lines" in _flat((PROMPTS / "03-plan.md").read_text(encoding="utf-8"))


def test_first_appetite_checkpoint() -> None:
    """Criterion 17, and its restatement in the implement prompt."""
    assert _flat(RULES["first appetite"]) in _section()
    assert "goes on with a doubled appetite" in _flat((PROMPTS / "04-implement.md").read_text(encoding="utf-8"))


def test_second_appetite_checkpoint() -> None:
    """Criterion 18."""
    assert _flat(RULES["second appetite"]) in _section()
    assert "the change is cut to a draft pull request" in _flat(
        (PROMPTS / "04-implement.md").read_text(encoding="utf-8")
    )


def test_kit_points_to_decision_block() -> None:
    """Criterion 19: the kit template points to the workflow section and restates none of its rules."""
    text = _flat(TEMPLATE.read_text(encoding="utf-8"))
    assert 'section "The question protocol"' in text
    for name in ("one list", "merge requests", "tie breaks"):
        assert _flat(RULES[name]) not in text, f"the template restates the {name!r} rule"
