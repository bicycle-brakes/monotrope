"""The Pi 1.8.0 move in the model declaration (change pi-pin-1-8-0, maintainer answer Q-1 of 2026-12-10).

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
from test_model_endpoints import ENDPUNKTE, _assessment_entry, _erklaerung  # noqa: E402

Q1_REMOVED = ("beam-free", "mimo-v2.5", "mimo-v2.5-pro", "step-5-preview", "glm-5.2")
Q1_RETAINED_TERMS = Q1_REMOVED
# The terms-record comments keep the 2026-10-30 observation and cite the answer that struck the id
# (O3-1, criterion 14): no comment goes on calling a struck id "kept".
HISTORY_COMMENTS = {
    "glm-5.2": ("prepare-loop got 403, access disabled", "Q-6"),
    "mimo-v2.5": ("prepare-loop got 410, deprecated", "Q-1"),
    "mimo-v2.5-pro": ("prepare-loop got 410, deprecated", "Q-1"),
}
NEW_FREE_IDS = ("muse-ember-1.1-free", "subq-savant-1.4-free")
KEPT_EXCLUSIONS = ("hy4-flash-free", "longcat-2.5-free")


def obsolete_model_problems(text: str, entry: dict) -> list[str]:
    """Criteria 6, 7, 14 as the problems found: a struck id still declared, or its comment or record lost."""
    modelle = entry.get("modelle") or []
    terms = entry.get("modelle_terms") or {}
    problems = [f"{model} remains in opencode-go modelle" for model in Q1_REMOVED if model in modelle]
    problems += [f"{model}: its retained terms record is gone" for model in Q1_RETAINED_TERMS if model not in terms]
    go = text.find("  - name: opencode-go\n")
    start = text.find("    modelle:\n", go) if go >= 0 else -1
    end = text.find("    modelle_terms:\n", start) if start >= 0 else -1
    block = text[start:end] if 0 <= start < end else ""
    comment_ok = any(
        line.lstrip().startswith("#")
        and all(model in line for model in Q1_REMOVED)
        and "Q-1" in line
        and "Q-6" in line
        and "2026-12-10" in line
        for line in block.splitlines()
    )
    if not comment_ok:
        problems.append("the modelle list carries no one comment naming the five ids, Q-1, Q-6 and 2026-12-10")
    for model, (observation, question) in HISTORY_COMMENTS.items():
        lines = text.splitlines()
        key = f"      {model}:"
        if key not in lines:
            continue  # the lost record is already named above
        comment = lines[lines.index(key) - 1].strip()
        if not (
            comment.startswith("# Not reachable since 2026-10-30")
            and observation in comment
            and f"pi-pin-1-8-0 {question}, 2026-12-10" in comment
            and "kept, marked" not in comment
        ):
            problems.append(f"{model}: its terms comment lost the observation, cites no {question} or says kept")
    return problems


def test_pi_1_8_0_go_declarations_remove_obsolete_models() -> None:
    """Criteria 6, 7 and 14: the five struck ids leave the Go list, keep their terms records and leave dated comments."""
    text = ENDPUNKTE.read_text(encoding="utf-8")
    problems = obsolete_model_problems(text, _assessment_entry())
    assert problems == [], "; ".join(problems)
    for model in Q1_REMOVED:
        entry = _assessment_entry()
        entry["modelle"] = [*entry["modelle"], model]
        assert obsolete_model_problems(text, entry), f"{model}: a planted remainder passed"
    entry = _assessment_entry()
    entry["modelle_terms"] = {k: v for k, v in entry["modelle_terms"].items() if k != "step-5-preview"}
    assert obsolete_model_problems(text, entry), "a dropped terms record passed"
    assert obsolete_model_problems(text.replace("2026-12-10", "2026-12-11"), _assessment_entry()), (
        "a comment without the Q-1 date passed"
    )
    for model, (observation, _question) in HISTORY_COMMENTS.items():
        kept = f"# Not reachable since 2026-10-30: {observation}; kept, marked (kimi-admission Q-3).\n      {model}:"
        planted = text.replace(f"      {model}:", f"      {kept}", 1)
        assert obsolete_model_problems(planted, _assessment_entry()), f"{model}: a comment calling it kept passed"


def _free_policies(declaration: dict) -> dict[str, stage2_free.Policy]:
    """The two free rules of a declaration as shared policies, the way their callers build them."""
    entry = next(item for item in declaration["endpunkte"] if item.get("name") == "opencode-go")
    stage = entry["free_stage"]
    online = declaration["research_swarm"]["online_free"]
    return {
        "free_stage": stage2_free.Policy(
            provider=stage["provider"],
            suffix=stage.get("id_suffix", ""),
            include=tuple(str(item["id"]) for item in stage.get("include") or []),
            exclude=tuple(str(item["id"]) for item in stage.get("exclude") or []),
            include_adds=True,
        ),
        "online_free": stage2_free.Policy(
            provider=online["provider"],
            suffix=online["suffix"],
            include=tuple(str(item) for item in online.get("include") or []),
            exclude=tuple(str(item) for item in online.get("exclude") or []),
            include_adds=False,
        ),
    }


def _admitted_free(declaration: dict, rule: str) -> list[str]:
    """What one free rule selects from an offline catalog of the two new ids and the two kept exclusions."""
    ids = [*NEW_FREE_IDS, *KEPT_EXCLUSIONS]
    entry = next(item for item in declaration["endpunkte"] if item.get("name") == "opencode-go")
    result = stage2_free.select(
        [stage2_free.Candidate("opencode-go", model) for model in ids],
        _free_policies(declaration)[rule],
        fresh=set(ids),
        paid=[str(item) for item in entry.get("modelle") or []],
        exclusion=None,
    )
    return result.selected


def test_pi_1_8_0_new_free_models_follow_suffix_policy() -> None:
    """Criterion 10: both free rules admit the two new `-free` ids and the exclusion lists do not name them."""
    declaration = _erklaerung()
    for rule in ("free_stage", "online_free"):
        assert _admitted_free(declaration, rule) == list(NEW_FREE_IDS), f"{rule} does not admit exactly the new ids"
    planted = copy.deepcopy(declaration)
    entry = next(item for item in planted["endpunkte"] if item.get("name") == "opencode-go")
    entry["free_stage"]["exclude"] = [
        *entry["free_stage"]["exclude"],
        {"id": NEW_FREE_IDS[0], "date": "2026-12-10", "reason": "planted"},
    ]
    assert _admitted_free(planted, "free_stage") != list(NEW_FREE_IDS), "a planted exclusion passed free_stage"
    planted = copy.deepcopy(declaration)
    planted["research_swarm"]["online_free"]["exclude"].append(NEW_FREE_IDS[1])
    assert _admitted_free(planted, "online_free") != list(NEW_FREE_IDS), "a planted exclusion passed online_free"


def test_pi_1_8_0_keeps_free_exclusions() -> None:
    """Criterion 9: `hy4-flash-free` and `longcat-2.5-free` stay in both existing exclusion lists."""

    def missing(declaration: dict) -> list[str]:
        policies = _free_policies(declaration)
        return [
            f"{model} missing from {rule}"
            for rule, policy in policies.items()
            for model in KEPT_EXCLUSIONS
            if model not in policy.exclude
        ]

    declaration = _erklaerung()
    assert missing(declaration) == []
    for model in KEPT_EXCLUSIONS:
        planted = copy.deepcopy(declaration)
        entry = next(item for item in planted["endpunkte"] if item.get("name") == "opencode-go")
        entry["free_stage"]["exclude"] = [item for item in entry["free_stage"]["exclude"] if item["id"] != model]
        assert missing(planted), f"{model}: a planted drop from free_stage passed"
        planted = copy.deepcopy(declaration)
        online = planted["research_swarm"]["online_free"]
        online["exclude"] = [item for item in online["exclude"] if item != model]
        assert missing(planted), f"{model}: a planted drop from online_free passed"
