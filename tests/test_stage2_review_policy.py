"""The one validated `review_loop` declaration: refuse before any call, drive scheduling by value.

Offline tests over fixture endpoint files: no model is called; only the last test
reads the real `model-endpoints.yaml`. Every test drives the policy boundary —
`load_policy` for the refusals, `seat_plan` and the family helpers for the
scheduling a changed value must change.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import stage2_review_lenses as lenses  # noqa: E402
import stage2_review_policy as policy  # noqa: E402

GO_MODELS = ["deepseek-v4.1-flash", "glm-5.3-flash", "qwen3.8-flash", "minimax-m3", "kimi-k3"]
FAMILIES = {
    "deepseek-v4.1-flash": "deepseek",
    "glm-5.3-flash": "glm",
    "qwen3.8-flash": "qwen",
    "minimax-m3": "minimax",
    "kimi-k3": "kimi",
    "gpt-6.1-terra": "openai",
    "gpt-6-luna": "openai",
}
CITATION_SOURCE = "docs/research/2026-11-08-lens-seat-measurement.md"
QUESTIONS = "questions"


def endpoints_document() -> dict[str, Any]:
    """A synthetic endpoint declaration: the Go set, its cost order and the excluded Codex endpoint."""
    terms: dict[str, Any] = {}
    costs = {
        "deepseek-v4.1-flash": 43330,
        "glm-5.3-flash": 6320,
        "qwen3.8-flash": 5400,
        "minimax-m3": 3200,
        "kimi-k3": 110,
    }
    for model in GO_MODELS:
        terms[model] = {
            "gelesen": "2026-11-14",
            "valid_until": "2099-12-14",
            "quelle": "a synthetic test record",
            "anfragen_5h": costs[model],
            "anfragen_gelesen": "2026-11-14",
            "anfragen_quelle": "the same synthetic record",
        }
    return {
        "schema_version": 1,
        "endpunkte": [
            {"name": policy.GO, "modelle": list(GO_MODELS), "modelle_terms": terms},
            {"name": policy.CODEX_ENDPOINT, "modelle": ["gpt-6.1-terra"]},
        ],
    }


def declaration() -> dict[str, Any]:
    """A valid declaration: the five approved lenses, two seats, the shadow free round."""
    return {
        "lenses": [
            {
                "id": lens_id,
                QUESTIONS: [{"text": text, "source": "decisions.md#Q-13"} for text in texts],
                "substitutes": ["glm-5.3-flash", "qwen3.8-flash", "minimax-m3"],
            }
            for lens_id, texts in policy.APPROVED_LENSES
        ],
        "model_families": dict(FAMILIES),
        "lens_seats": 2,
        "rounds": 2,
        "free_seats": 3,
        "seat1_model": "deepseek-v4.1-flash",
        "seat1_since": "2026-11-08",
        "seat1_citation": {"source": CITATION_SOURCE, "date": "2026-11-08"},
        "challenger_pool": ["glm-5.3-flash", "qwen3.8-flash", "minimax-m3"],
        "free_pool": ["glm-5.3-flash", "qwen3.8-flash", "minimax-m3"],
        "free_substitutes": ["kimi-k3", "minimax-m3", "qwen3.8-flash"],
        "finding_cap": 5,
        "minor_early_end": True,
        "mode": "shadow",
        "live_decision": None,
        "calibration_report": None,
        "trigger": "singleton_share",
        "comparison": "gt",
        "threshold": 0.5,
        "phase6_rechecks": 1,
    }


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """A fixture repository whose central file carries a valid declaration."""
    base = tmp_path / "repo"
    (base / "docs" / "research").mkdir(parents=True)
    (base / CITATION_SOURCE).write_text("# The 2026-11-08 aggregate measurement\n", encoding="utf-8")
    write_declaration(base, declaration())
    return base


def write_declaration(root: Path, section: dict[str, Any]) -> None:
    """Write the fixture endpoint file with the given `review_loop` section."""
    document = endpoints_document()
    document[policy.SECTION] = section
    (root / policy.ENDPOINTS_FILE).write_text(yaml.safe_dump(document, allow_unicode=True), encoding="utf-8")


def write_raw_declaration(root: Path, text: str) -> None:
    """Write the fixture endpoint file verbatim, for duplicate-key and non-mapping cases."""
    document = yaml.safe_dump(endpoints_document(), allow_unicode=True)
    (root / policy.ENDPOINTS_FILE).write_text(document + f"{policy.SECTION}:\n{text}", encoding="utf-8")


def valid(root: Path) -> dict:
    loaded = policy.load_policy(root)
    assert loaded is not None, "the fixture declaration must load"
    assert policy.validate_policy(loaded, root) == []
    return loaded


# ---------------------------------------------------------------------------
# Criterion 1 — the approved initial list and sourced additions
# ---------------------------------------------------------------------------


def test_initial_and_added_questions_have_sources(root: Path) -> None:
    """The initial list is the approved Q-13 texts verbatim; an addition needs a phase-6 finding source."""
    loaded = valid(root)
    for lens, (lens_id, texts) in zip(loaded["lenses"], policy.APPROVED_LENSES, strict=False):
        assert lens["id"] == lens_id
        assert [question["text"] for question in lens[QUESTIONS]] == list(texts)

    # A rewritten approved question without a finding source is refused: citing
    # an approval does not approve a rewritten Q-13 question.
    edited = declaration()
    edited["lenses"][0][QUESTIONS][0]["text"] = "Does every criterion hold, roughly?"
    write_declaration(root, edited)
    with pytest.raises(policy.PolicyRefused, match="not on the approved list"):
        policy.load_policy(root)

    # The same addition passes only when its source resolves to a row in a
    # merged change's findings.
    findings = root / "plans" / "changes" / "merged-change" / "findings.md"
    findings.parent.mkdir(parents=True)
    findings.write_text(
        "| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |\n"
        "|----|----------|-----------|--------|-------|---------|----------|--------|--------------|\n"
        "| P6-9 | MAJOR | SPEC | base | src/app.py:1 | the uncovered defect | codex | taken | no |\n",
        encoding="utf-8",
    )
    edited["lenses"][0][QUESTIONS][0]["source"] = "plans/changes/merged-change/findings.md#P6-9"
    write_declaration(root, edited)
    loaded = valid(root)
    assert loaded["lenses"][0][QUESTIONS][0]["source"].endswith("#P6-9")

    # A source that resolves to no row refuses: the addition would be unsourced.
    edited["lenses"][0][QUESTIONS][0]["source"] = "plans/changes/merged-change/findings.md#P6-404"
    write_declaration(root, edited)
    with pytest.raises(policy.PolicyRefused, match="resolves to no row"):
        policy.load_policy(root)


# ---------------------------------------------------------------------------
# Criterion 3 — the implementer family limit and the unknown family
# ---------------------------------------------------------------------------


def test_family_limit_and_unknown_family(root: Path) -> None:
    """Two seats of one implementer family refuse; a sole self-family seat refuses; a diverse group stands."""
    # The two OpenAI models share the `openai` family; making it the implementer
    # family plants the fault the criterion names.
    implementers = {"openai"}
    # Two members of one implementer family on one lens: refused.
    problems = policy.seat_family_problems(valid(root), ["gpt-6.1-terra", "gpt-6-luna"], implementers)
    assert problems and "at most one seat per implementer family" in problems[0]
    # A sole reviewer from an implementer family: refused.
    problems = policy.seat_family_problems(valid(root), ["gpt-6.1-terra"], implementers)
    assert problems and "sole reviewer" in problems[0]
    # A diverse group that happens to hold one self-family member: no conflict.
    assert policy.seat_family_problems(valid(root), ["deepseek-v4.1-flash", "glm-5.3-flash"], implementers) == []

    # An undeclared family refuses seating everywhere the policy meets a model.
    loaded = valid(root)
    assert policy.family_of(loaded, "deepseek-v4.1-flash") == "deepseek"
    assert policy.family_of(loaded, "undeclared-model") is None
    with pytest.raises(policy.PolicyRefused, match="no declared family"):
        edited = declaration()
        del edited["model_families"]["qwen3.8-flash"]
        write_declaration(root, edited)
        policy.load_policy(root)


# ---------------------------------------------------------------------------
# Criterion 4 — a changed configuration value changes scheduling, not code
# ---------------------------------------------------------------------------


def test_changed_configuration_drives_scheduling(root: Path) -> None:
    """Every editable value changes the boundary `seat_plan` and the cap return; no edit touches code."""
    base = valid(root)
    full = policy.seat_plan(base, "architectural", text_only=False)
    assert [stage["kind"] for stage in full["rounds"]] == ["focused", "free-round"]
    assert full["rounds"][0]["seats"] == 2 and full["rounds"][1]["seats"] == 3

    # A wider lens seat count shows up as more seats per lens.
    wider = dict(base, lens_seats=3)
    assert policy.seat_plan(wider, "architectural", text_only=False)["rounds"][0]["seats"] == 3

    # rounds: 1 (live only) drops the free round.
    one_round = dict(base, rounds=1, mode="live")
    assert [stage["kind"] for stage in policy.seat_plan(one_round, "architectural", text_only=False)["rounds"]] == [
        "focused"
    ]

    # A bounded change never gets the free round, at either setting.
    assert [stage["kind"] for stage in policy.seat_plan(base, "bounded", text_only=False)["rounds"]] == ["focused"]
    assert [stage["kind"] for stage in policy.seat_plan(one_round, "bounded", text_only=False)["rounds"]] == ["focused"]

    # A text-only change gets no loop round at all.
    assert policy.seat_plan(base, "architectural", text_only=True)["rounds"] == []

    # The cap and the early end change what the runner's boundaries do: the admission of a seat answer
    # (tests/test_stage2.py::test_an_edited_finding_cap_reaches_a_fresh_run drives the runner) and the
    # free-round decision.
    assert base["finding_cap"] == 5 and base["minor_early_end"] is True
    minors = [["N", "MINOR", "SPEC", "base", f"spec.md:{n}", "finding"] for n in range(1, 7)]
    assert len(lenses.admit_loop_rows(minors, base["finding_cap"])[0]) == 5
    assert len(lenses.admit_loop_rows(minors, dict(base, finding_cap=3)["finding_cap"])[0]) == 3
    repaired_minor = {"severity": "MINOR", "disposition": "accepted", "disposition_detail": "repaired"}
    evidence = {"rounds": {"focused": {"lenses": {"lens": {"seats": [{"admitted": [repaired_minor]}]}}}}}
    assert lenses.free_round_due(evidence, base, "architectural") is False, "the minor-only early end did not apply"
    assert lenses.free_round_due(evidence, dict(base, minor_early_end=False), "architectural") is True

    # Fewer free seats shrink the free round, and the validator demands the pool still covers them.
    smaller = dict(base, free_seats=2)
    assert policy.seat_plan(smaller, "architectural", text_only=False)["rounds"][1]["seats"] == 2


# ---------------------------------------------------------------------------
# Criterion 5 — an invalid declaration refuses before any model call
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("lens_seats", 4),
        ("rounds", 3),
        ("free_seats", 0),
        ("finding_cap", 21),
        ("phase6_rechecks", 2),
        ("threshold", 1.5),
        ("mode", "solo"),
        ("trigger", "jackknife"),
        ("comparison", "lt"),
        ("minor_early_end", "yes"),
    ],
)
def test_an_out_of_range_value_is_named_and_refused(root: Path, field: str, value: object) -> None:
    with pytest.raises(policy.PolicyRefused, match=field):
        write_declaration(root, dict(declaration(), **{field: value}))
        policy.load_policy(root)


def test_invalid_policy_blocks_before_calls(root: Path) -> None:
    """Unknown keys, duplicates, contradictions and live approvals refuse with the field named."""
    with pytest.raises(policy.PolicyRefused, match="unknown keys"):
        write_declaration(root, dict(declaration(), seat3_model="qwen3.8-flash"))
        policy.load_policy(root)
    with pytest.raises(policy.PolicyRefused, match="missing keys"):
        edited = declaration()
        del edited["finding_cap"]
        write_declaration(root, edited)
        policy.load_policy(root)
    with pytest.raises(policy.PolicyRefused, match="does not read as YAML"):
        write_raw_declaration(root, "  finding_cap: 5\n  finding_cap: 6\n")
        policy.load_policy(root)
    with pytest.raises(policy.PolicyRefused, match="shadow mode"):
        write_declaration(root, dict(declaration(), rounds=1))
        policy.load_policy(root)
    with pytest.raises(policy.PolicyRefused, match="live mode requires"):
        write_declaration(root, dict(declaration(), mode="live"))
        policy.load_policy(root)
    # A live mode with both references resolves them; a mismatched approval value refuses.
    report = root / "docs" / "research" / "calibration.md"
    report.write_text("# calibration\n", encoding="utf-8")
    decision = root / "plans" / "changes" / "live-decision" / "decisions.md"
    decision.parent.mkdir(parents=True)
    decision.write_text(
        "```yaml\nreview_loop_approval:\n  trigger: singleton_share\n  comparison: gt\n  threshold: 0.5\n```\n",
        encoding="utf-8",
    )
    live = dict(
        declaration(),
        mode="live",
        live_decision="plans/changes/live-decision/decisions.md",
        calibration_report="docs/research/calibration.md",
    )
    write_declaration(root, live)
    assert policy.load_policy(root) is not None
    write_declaration(root, dict(live, threshold=0.9))
    with pytest.raises(policy.PolicyRefused, match="review_loop_approval.threshold"):
        policy.load_policy(root)
    # The section absent entirely: no refusal, the legacy route keeps running.
    (root / policy.ENDPOINTS_FILE).write_text(
        yaml.safe_dump(endpoints_document(), allow_unicode=True), encoding="utf-8"
    )
    assert policy.load_policy(root) is None


# ---------------------------------------------------------------------------
# Criterion 24 — one interim section, no competing authority
# ---------------------------------------------------------------------------


def test_interim_policy_single_source(root: Path) -> None:
    """The policy lives only in `model-endpoints.yaml:review_loop`; a competing file is not read."""
    competitor = root / "review-policy.yaml"
    competitor.write_text(yaml.safe_dump(dict(declaration(), finding_cap=17)), encoding="utf-8")
    assert valid(root)["finding_cap"] == 5, "a second policy file must not become authoritative"
    # The skeleton is not a prerequisite: the interim section alone loads.
    assert policy.SECTION in yaml.safe_load((root / policy.ENDPOINTS_FILE).read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Criteria 6 and 23 — sourced additions and the frozen run
# ---------------------------------------------------------------------------


def test_addition_source_and_frozen_runs(root: Path) -> None:
    """A frozen run keeps its policy against an edited central declaration."""
    loaded = valid(root)
    frozen = policy.freeze(loaded)
    digest = policy.policy_digest(frozen)
    assert digest == policy.policy_digest(loaded)

    edited = dict(loaded, finding_cap=9, threshold=0.7)
    write_declaration(root, edited)
    assert policy.load_policy(root)["finding_cap"] == 9  # fresh runs see the edit
    # The frozen copy is untouched by the edit, and its digest still pins the run.
    assert frozen["finding_cap"] == 5
    assert policy.policy_digest(frozen) == digest
    assert policy.policy_digest(policy.freeze(policy.load_policy(root))) != digest

    # An added lens rides along only when every question it carries is sourced.
    findings = root / "plans" / "changes" / "merged-change" / "findings.md"
    findings.parent.mkdir(parents=True, exist_ok=True)
    findings.write_text(
        "| P6-9 | MAJOR | SPEC | base | src/app.py:1 | the uncovered defect | codex | taken | no |\n",
        encoding="utf-8",
    )
    added = dict(
        loaded,
        lenses=[
            *loaded["lenses"],
            {
                "id": "derived-lens",
                QUESTIONS: [
                    {
                        "text": "Is the new defect class covered?",
                        "source": "plans/changes/merged-change/findings.md#P6-9",
                    }
                ],
                "substitutes": ["glm-5.3-flash"],
            },
        ],
    )
    write_declaration(root, added)
    assert [lens["id"] for lens in policy.load_policy(root)["lenses"]][-1] == "derived-lens"
    unsourced = dict(
        added,
        lenses=[
            *added["lenses"][:-1],
            {
                **added["lenses"][-1],
                QUESTIONS: [{"text": "Is the new defect class covered?", "source": "a chat said so"}],
            },
        ],
    )
    write_declaration(root, unsourced)
    with pytest.raises(policy.PolicyRefused, match="phase-6 finding"):
        policy.load_policy(root)


def test_repository_references_cannot_escape(root: Path, tmp_path: Path) -> None:
    outside = tmp_path / "outside.md"
    outside.write_text("review_loop_approval:\n  trigger: singleton_share\n  comparison: gt\n  threshold: 0.5\n")
    inside = root / "approval.md"
    inside.write_text(outside.read_text())
    # Both references name an existing file outside the repository, so a refusal is the escape rule,
    # not a missing file (L6-2).
    assert root.resolve() not in outside.resolve().parents
    assert (root / "../outside.md").resolve() == outside.resolve()
    assert outside.is_file()
    for key in ("live_decision", "calibration_report", "seat1_citation"):
        for ref in (str(outside), "../outside.md"):
            edited = declaration()
            if key == "seat1_citation":
                edited[key] = {"source": ref, "date": "2026-11-08"}
            else:
                edited.update(mode="live", live_decision="approval.md", calibration_report="approval.md")
                edited[key] = ref
            write_declaration(root, edited)
            with pytest.raises(policy.PolicyRefused, match=key):
                policy.load_policy(root)


def test_the_shipped_review_loop_section_loads() -> None:
    """Criterion 4 (lens 4, L4-4). Planted fault: an unknown key or a model without a family in the shipped file."""
    root = Path(__file__).resolve().parent.parent
    shipped = policy.load_policy(root)
    assert shipped is not None, "model-endpoints.yaml carries no review_loop section"
    assert shipped["lenses"], "the shipped declaration schedules no lens"


def test_policy_refusal_exit_code(root: Path) -> None:
    (root / policy.ENDPOINTS_FILE).unlink()
    assert policy.main(["--check", "--root", str(root)]) == 2


@pytest.mark.parametrize(
    ("field", "value"),
    [(key, "wrong") for key in policy.INTEGER_RANGES]
    + [
        ("threshold", []),
        ("minor_early_end", []),
        ("mode", []),
        ("trigger", {}),
        ("comparison", []),
        ("lenses", None),
        ("model_families", []),
        ("seat1_model", []),
        ("seat1_since", []),
        ("seat1_citation", []),
        ("challenger_pool", None),
        ("free_pool", None),
        ("free_substitutes", None),
        ("live_decision", []),
        ("calibration_report", []),
    ],
)
def test_wrong_policy_types_refuse_with_field_before_calls(root: Path, field: str, value: object) -> None:
    write_declaration(root, dict(declaration(), **{field: value}))
    try:
        policy.load_policy(root)
    except policy.PolicyRefused as error:
        assert field in str(error)
    except TypeError as error:
        pytest.fail(f"{field} must be refused with a diagnostic, not crash: {error}")
    else:
        pytest.fail(f"{field} must be refused before a model call")
