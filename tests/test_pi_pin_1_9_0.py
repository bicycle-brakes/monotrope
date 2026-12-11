"""The Pi 1.9.0 move in the model declaration (change pi-pin-1-8-0, maintainer answers Q-1, Q-6, Q-7 of 2026-12-10).

These cases check this repository's own Go list and its free selection rules, so they live outside
`tests/test_model_endpoints.py`: the kit carries that file into foreign repositories, where these cases
can only be red, and the kit's exemption list may only shrink (night run 2026-12-10-a).
"""

from __future__ import annotations

import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import model_admission  # noqa: E402
import stage2_free  # noqa: E402
from test_model_endpoints import ENDPUNKTE, _assessment_entry, _erklaerung  # noqa: E402,F401

STRUCK = {
    "beam-free": "Q-1",
    "mimo-v2.5": "Q-1",
    "mimo-v2.5-pro": "Q-1",
    "step-5-preview": "Q-1",
    "glm-5.2": "Q-6",
}
STRUCK_ON = "2026-12-10"
NEW_FREE_IDS = ("muse-ember-1.1-free", "subq-savant-1.4-free")
KEPT_EXCLUSIONS = ("hy4-flash-free", "longcat-2.5-free")

# Retained readings from origin/main at 04dde2115; only the strike fields may change.
RETAINED = {
    "beam-free": {
        "purposes": ["research", "review_ladder", "flash", "spec_review_fallback"],
        "gelesen": "2026-11-14",
        "valid_until": "2026-12-14",
        "quelle": "privacy table of the Go page, https://opencode.ai/docs/go (https://opencode.ai/v2/docs/console/go/)",
        "aufbewahrung": "30 days",
        "training": "Not used",
    },
    "mimo-v2.5": {
        "purposes": ["research", "review_ladder", "flash", "spec_review_fallback"],
        "gelesen": "2026-11-14",
        "valid_until": "2026-12-14",
        "quelle": "privacy table of the Go page, https://opencode.ai/docs/go",
        "aufbewahrung": "0 days",
        "training": "Not used",
        "anfragen_5h": 30100,
        "anfragen_gelesen": "2026-11-14",
        "anfragen_quelle": "estimated requests table of the Go page, https://opencode.ai/docs/go",
    },
    "mimo-v2.5-pro": {
        "purposes": ["research", "review_ladder", "flash", "spec_review_fallback"],
        "gelesen": "2026-11-14",
        "valid_until": "2026-12-14",
        "quelle": "privacy table of the Go page, https://opencode.ai/docs/go",
        "aufbewahrung": "0 days",
        "training": "Not used",
        "anfragen_5h": 3250,
        "anfragen_gelesen": "2026-11-14",
        "anfragen_quelle": "estimated requests table of the Go page, https://opencode.ai/docs/go",
    },
    "step-5-preview": {
        "purposes": ["research", "review_ladder", "flash", "spec_review_fallback"],
        "gelesen": "2026-11-14",
        "valid_until": "2026-12-14",
        "quelle": "privacy table of the Go page, https://opencode.ai/docs/go; re-read "
        "2026-11-08: 'Step 5 Preview | Not used | 0 days'; listed in the live Go "
        "catalog 2026-11-08; endpoint OpenAI-compatible chat completions",
        "aufbewahrung": "0 days",
        "training": "Not used",
        "anfragen_5h": 430,
        "anfragen_gelesen": "2026-11-14",
        "anfragen_quelle": "estimated requests table of the Go page, https://opencode.ai/docs/go",
    },
    "glm-5.2": {
        "purposes": ["research", "review_ladder", "flash", "spec_review_fallback"],
        "gelesen": "2026-11-14",
        "valid_until": "2026-12-14",
        "quelle": "privacy table of the Go page, https://opencode.ai/docs/go",
        "aufbewahrung": "0 days",
        "training": "Not used",
        "anfragen_5h": 880,
        "anfragen_gelesen": "2026-11-14",
        "anfragen_quelle": "estimated requests table of the Go page, https://opencode.ai/docs/go",
    },
}


def obsolete_model_problems(entry: dict) -> list[str]:
    """Criteria 6, 7, 14 as the problems found (form Q-9): a struck id lost its record, or its mark or reason.

    Since the one central list (model-registry-core Q-40) a record cannot leave its subgroups and stay;
    the maintainer's answer Q-9 keeps the five records and marks them `uebersprungen`, so they are never
    selected while their dated readings stay as evidence.
    """
    terms = entry.get("modelle_terms") or {}
    problems = []
    for model, question in STRUCK.items():
        record = terms.get(model)
        if not isinstance(record, dict) or not record.get("gelesen"):
            problems.append(f"{model}: its retained terms record is gone")
            continue
        reading = {key: value for key, value in record.items() if key not in ("uebersprungen", "grund")}
        if reading != RETAINED[model]:
            problems.append(f"{model}: retained reading changed")
        if str(record.get("uebersprungen")) != STRUCK_ON:
            problems.append(f"{model}: not marked uebersprungen since {STRUCK_ON}")
        reason = str(record.get("grund") or "")
        if f"pi-pin-1-8-0 {question}" not in reason or "Q-9" not in reason:
            problems.append(f"{model}: its reason cites no {question} and Q-9 of pi-pin-1-8-0")
    return problems


def test_pi_1_9_0_go_declarations_remove_obsolete_models() -> None:
    """Criteria 6, 7 and 14: the five struck ids keep their terms records and are marked never selected."""
    assert obsolete_model_problems(_assessment_entry()) == []
    for model, record in RETAINED.items():
        for field in record:
            planted = _assessment_entry()
            planted["modelle_terms"][model][field] = "planted"
            assert obsolete_model_problems(planted), f"{model}: changed {field} passed"
    for model in STRUCK:
        entry = _assessment_entry()
        del entry["modelle_terms"][model]["uebersprungen"]
        assert obsolete_model_problems(entry), f"{model}: a planted unmarked record passed"
        entry = _assessment_entry()
        entry["modelle_terms"][model]["grund"] = "planted"
        assert obsolete_model_problems(entry), f"{model}: a planted reason without the answer passed"
    entry = _assessment_entry()
    del entry["modelle_terms"]["step-5-preview"]
    assert obsolete_model_problems(entry), "a dropped terms record passed"


def _free_policy(declaration: dict) -> stage2_free.Policy:
    """The one free rule (`free_stage`) of a declaration as the shared policy, the way its callers build it."""
    entry = next(item for item in declaration["endpunkte"] if item.get("name") == "opencode-go")
    stage = entry["free_stage"]
    return stage2_free.Policy(
        provider=stage["provider"],
        suffix=stage.get("id_suffix", ""),
        include=tuple(str(item["id"]) for item in stage.get("include") or []),
        exclude=tuple(str(item["id"]) for item in stage.get("exclude") or []),
        include_adds=True,
    )


def _admitted_free(declaration: dict) -> list[str]:
    """What the free rule selects from an offline catalog of the two new ids and the two kept exclusions."""
    ids = [*NEW_FREE_IDS, *KEPT_EXCLUSIONS]
    entry = next(item for item in declaration["endpunkte"] if item.get("name") == "opencode-go")
    result = stage2_free.select(
        [stage2_free.Candidate("opencode-go", model) for model in ids],
        _free_policy(declaration),
        fresh=set(ids),
        paid=[str(item) for item in entry.get("modelle_terms") or {}],
        exclusion=lambda model: model_admission.exclusion_problem(declaration, model),
    )
    return result.selected


def test_pi_1_9_0_new_free_models_follow_suffix_policy() -> None:
    """Criterion 10: the free rule admits the two new `-free` ids and its exclusion list does not name them."""
    declaration = _erklaerung()
    assert _admitted_free(declaration) == list(NEW_FREE_IDS), "free_stage does not admit exactly the new ids"
    planted = copy.deepcopy(declaration)
    entry = next(item for item in planted["endpunkte"] if item.get("name") == "opencode-go")
    entry["free_stage"]["exclude"] = [
        *entry["free_stage"]["exclude"],
        {"id": NEW_FREE_IDS[0], "date": "2026-12-10", "reason": "planted"},
    ]
    assert _admitted_free(planted) != list(NEW_FREE_IDS), "a planted exclusion passed free_stage"
    for model in NEW_FREE_IDS:
        planted = copy.deepcopy(declaration)
        planted.setdefault("ausgeschlossen", []).append({"was": "planted", "modelle": [model]})
        assert model not in _admitted_free(planted), f"{model}: declaration-wide exclusion passed"


def test_pi_1_9_0_keeps_free_exclusions() -> None:
    """Criterion 9: `hy4-flash-free` and `longcat-2.5-free` stay in the one shared exclusion list."""

    def missing(declaration: dict) -> list[str]:
        policy = _free_policy(declaration)
        return [f"{model} missing from free_stage" for model in KEPT_EXCLUSIONS if model not in policy.exclude]

    declaration = _erklaerung()
    assert missing(declaration) == []
    for model in KEPT_EXCLUSIONS:
        planted = copy.deepcopy(declaration)
        entry = next(item for item in planted["endpunkte"] if item.get("name") == "opencode-go")
        entry["free_stage"]["exclude"] = [item for item in entry["free_stage"]["exclude"] if item["id"] != model]
        assert missing(planted), f"{model}: a planted drop from free_stage passed"


def comment_problems(text: str) -> list[str]:
    """Compare all three retained comments with the 2026-10-30 observations on main."""
    comments = {
        "glm-5.2": "      # Not reachable since 2026-10-30: prepare-loop got 403, access disabled; kept, marked (kimi-admission Q-3).",
        "mimo-v2.5": "      # Not reachable since 2026-10-30: prepare-loop got 410, deprecated; kept, marked (kimi-admission Q-3).",
        "mimo-v2.5-pro": "      # Not reachable since 2026-10-30: prepare-loop got 410, deprecated; kept, marked (kimi-admission Q-3).",
    }
    lines = text.splitlines()
    return [model for model, comment in comments.items() if f"{comment}\n      {model}:" not in "\n".join(lines)]


def test_retained_comments_match_main() -> None:
    text = (Path(__file__).resolve().parent.parent / "model-endpoints.yaml").read_text(encoding="utf-8")
    assert comment_problems(text) == []
    for model in ("glm-5.2", "mimo-v2.5", "mimo-v2.5-pro"):
        marker = f"\n      {model}:"
        preceding, following = text.split(marker, 1)
        prefix, _, comment = preceding.rpartition("\n")
        planted = prefix + "\n" + comment + " changed" + marker + following
        assert model in comment_problems(planted), f"{model}: changed comment passed"


def test_retained_evidence_coverage() -> None:
    """The ledger names every preserved comment and the record guard rejects changed readings."""
    plan = (Path(__file__).resolve().parent.parent / "plans/changes/pi-pin-1-8-0/plan.md").read_text(encoding="utf-8")
    ledger = next(line for line in plan.splitlines() if line.startswith("- 14:"))
    assert "all three preceding comments" in ledger, "criterion 14 must name all three retained comments"
    test_retained_comments_match_main()
    test_pi_1_9_0_go_declarations_remove_obsolete_models()
