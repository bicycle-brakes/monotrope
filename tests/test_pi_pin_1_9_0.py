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
        if str(record.get("uebersprungen")) != STRUCK_ON:
            problems.append(f"{model}: not marked uebersprungen since {STRUCK_ON}")
        reason = str(record.get("grund") or "")
        if f"pi-pin-1-8-0 {question}" not in reason or "Q-9" not in reason:
            problems.append(f"{model}: its reason cites no {question} and Q-9 of pi-pin-1-8-0")
    return problems


def test_pi_1_9_0_go_declarations_remove_obsolete_models() -> None:
    """Criteria 6, 7 and 14: the five struck ids keep their terms records and are marked never selected."""
    assert obsolete_model_problems(_assessment_entry()) == []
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
        exclusion=None,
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
