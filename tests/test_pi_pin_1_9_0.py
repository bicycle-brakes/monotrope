"""The Pi 1.9.0 move in the model declaration (change pi-pin-1-8-0, maintainer answers Q-1, Q-6, Q-7 of 2026-12-10).

These cases check this repository's own Go list and its free selection rules, so they live outside
`tests/test_model_endpoints.py`: the kit carries that file into foreign repositories, where these cases
can only be red, and the kit's exemption list may only shrink (night run 2026-12-10-a).
"""

from __future__ import annotations

import copy
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import model_admission  # noqa: E402
import pytest
import stage2_free  # noqa: E402
import yaml
from test_model_endpoints import ENDPUNKTE, _assessment_entry, _erklaerung  # noqa: E402,F401
from test_pi_contract import GO_NATIVE, contract_address_policy  # noqa: E402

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

ROOT = Path(__file__).resolve().parent.parent


def base_text() -> str:
    """Read the declaration from the merge base with main."""
    base = subprocess.check_output(["git", "merge-base", "HEAD", "origin/main"], cwd=ROOT, text=True).strip()
    return subprocess.check_output(["git", "show", f"{base}:model-endpoints.yaml"], cwd=ROOT, text=True)


def retained_records() -> dict:
    declaration = yaml.safe_load(base_text())
    entry = next(item for item in declaration["endpunkte"] if item.get("name") == "opencode-go")
    return {
        model: {
            key: value for key, value in entry["modelle_terms"][model].items() if key not in ("uebersprungen", "grund")
        }
        for model in STRUCK
    }


def retained_record_lines(text: str) -> dict[str, list[str]]:
    """Keep the literal record lines, excluding only the two permitted strike lines."""
    root = yaml.compose(text)

    def member(node: yaml.MappingNode, key: str) -> yaml.Node:
        return next(value for name, value in node.value if name.value == key)

    endpoints = member(root, "endpunkte")
    entry = next(node for node in endpoints.value if member(node, "name").value == "opencode-go")
    terms = member(entry, "modelle_terms")
    lines = text.splitlines(keepends=True)
    records = {}
    for key, value in terms.value:
        if key.value in STRUCK:
            record = lines[key.start_mark.line : value.end_mark.line]
            records[key.value] = [
                line for line in record if not line.startswith(("        uebersprungen:", "        grund:"))
            ]
    return records


def obsolete_model_problems(entry: dict, text: str | None = None) -> list[str]:
    """Criteria 6, 7, 14 as the problems found (form Q-9): a struck id lost its record, or its mark or reason.

    Since the one central list (model-registry-core Q-40) a record cannot leave its subgroups and stay;
    the maintainer's answer Q-9 keeps the five records and marks them `uebersprungen`, so they are never
    selected while their dated readings stay as evidence.
    """
    terms = entry.get("modelle_terms") or {}
    problems = []
    retained = retained_records()
    original_lines = retained_record_lines(base_text())
    current_lines = retained_record_lines(text if text is not None else (ROOT / "model-endpoints.yaml").read_text())
    for model, question in STRUCK.items():
        record = terms.get(model)
        if not isinstance(record, dict) or not record.get("gelesen"):
            problems.append(f"{model}: its retained terms record is gone")
            continue
        reading = {key: value for key, value in record.items() if key not in ("uebersprungen", "grund")}
        if reading != retained[model] or current_lines.get(model) != original_lines.get(model):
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
    for model, record in retained_records().items():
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
    return model_admission.free_policy(entry["free_stage"])


def _admitted_free(declaration: dict, *, base: str = GO_NATIVE) -> list[str]:
    """What the free rule selects from an offline catalog of the two new ids and the two kept exclusions."""
    ids = [*NEW_FREE_IDS, *KEPT_EXCLUSIONS]
    entry = next(item for item in declaration["endpunkte"] if item.get("name") == "opencode-go")
    result = stage2_free.select(
        [
            stage2_free.Candidate(
                "opencode-go",
                model,
                {"id": model, "provider": "opencode-go", "api": "openai-completions", "baseUrl": base},
            )
            for model in ids
        ],
        _free_policy(declaration),
        fresh=set(ids),
        paid=model_admission.declared_ids(entry),
        exclusion=lambda model: model_admission.exclusion_problem(declaration, model),
        address=contract_address_policy(),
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
    """Compare each retained comment with the merge base."""

    def preceding(source: str, model: str) -> str:
        return source.split(f"\n      {model}:", 1)[0].rsplit("\n", 1)[-1]

    base = base_text()
    return [
        model for model in ("glm-5.2", "mimo-v2.5", "mimo-v2.5-pro") if preceding(text, model) != preceding(base, model)
    ]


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
    """The witness checks the retained comments, including a planted alteration."""
    text = (ROOT / "model-endpoints.yaml").read_text(encoding="utf-8")
    if os.getenv("STAGE2_PLANT_FAULT") == "1":
        text = text.replace("      glm-5.2:", "      # planted\n      glm-5.2:", 1)
    assert comment_problems(text) == []


def test_retained_merge_base_guard(monkeypatch: pytest.MonkeyPatch) -> None:
    original = base_text()
    if os.getenv("STAGE2_PLANT_FAULT") == "1":
        original = original.replace("      beam-free:", "      beam-free:\n        planted: true", 1)
    monkeypatch.setattr(sys.modules[__name__], "base_text", lambda: original)
    assert obsolete_model_problems(_assessment_entry()) == []


@pytest.mark.parametrize("fault", ["policy", "paid", "destination"])
def test_shared_free_policy_guard(monkeypatch: pytest.MonkeyPatch, fault: str) -> None:
    base = GO_NATIVE
    if os.getenv("STAGE2_PLANT_FAULT") == "1":
        if fault == "policy":
            original = model_admission.free_policy
            monkeypatch.setattr(model_admission, "free_policy", lambda rule: original({**rule, "id_suffix": "-wrong"}))
        elif fault == "paid":
            monkeypatch.setattr(model_admission, "declared_ids", lambda _entry: list(NEW_FREE_IDS))
        else:
            base = "https://untrusted.invalid/v1"
    assert _admitted_free(_erklaerung(), base=base) == list(NEW_FREE_IDS)


@pytest.mark.parametrize("model", STRUCK)
@pytest.mark.parametrize("fault", ["quoting", "spacing"])
def test_retained_record_text_guard(model: str, fault: str) -> None:
    text = (ROOT / "model-endpoints.yaml").read_text(encoding="utf-8")
    if os.getenv("STAGE2_PLANT_FAULT") == "1":
        marker = f"      {model}:\n"
        before, after = text.split(marker, 1)
        if fault == "quoting":
            after = after.replace('gelesen: "2026-11-14"', "gelesen: '2026-11-14'", 1)
        else:
            after = after.replace("purposes: [", "purposes:  [", 1)
        text = before + marker + after
    assert obsolete_model_problems(_assessment_entry(), text) == []
