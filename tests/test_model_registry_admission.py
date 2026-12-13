"""The model registry reader, the one shared admission decision and the one central endpoint list.

The 20 criterion proofs of the change `model-registry-admission` (bead coding-harness-wq1m). Local stand-ins
only: no network, no real Pi, no model call. Every proof plants its fault beside the intended behaviour.
"""

from __future__ import annotations

import ast
import copy
import datetime as dt
import inspect
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import model_admission  # noqa: E402
import model_registry  # noqa: E402
import runner_sources  # noqa: E402
import stage2  # noqa: E402
import stage2_availability as availability  # noqa: E402
import stage2_free  # noqa: E402
import stage2_research_run as research  # noqa: E402
import stage2_runs  # noqa: E402
import stage2_session  # noqa: E402
import stage2_swarm as swarm  # noqa: E402
from stage2_research_dispatch import Slot  # noqa: E402
from terms_fixtures import admissible_terms  # noqa: E402
from test_stage2 import LEAK, TEST_FLASH, TEST_FREE, TEST_LADDER, World, pin_spec_review, rows  # noqa: E402
from test_stage2 import world as stage2_world  # noqa: E402
from test_stage2_availability import enable, receipt  # noqa: E402
from test_stage2_research_availability import Fixture  # noqa: E402
from test_stage2_session import GO_BARE, GO_MODEL  # noqa: E402
from test_stage2_session import world as stage2_session_world  # noqa: E402

world = stage2_world
session_world = stage2_session_world

GO = "opencode-go"
SENTINEL = "planted: the shared decision refused"
RUNNER_FLASH_SIZE = stage2.FLASH_SIZE


def today() -> dt.date:
    return dt.date(2026, 12, 8)


def free_rule(**changes: object) -> dict:
    return {
        "provider": GO,
        "id_suffix": "-free",
        "include": [],
        "exclude": [],
        "input": "implementation-diff",
        **changes,
    }


def records(*ids: str) -> list[dict]:
    return [{"id": ident, "date": "2026-12-08", "reason": "planted"} for ident in ids]


def declaration() -> dict:
    """A synthetic declaration with one endpoint of every terms rule."""

    def endpoint(name: str, **more: object) -> dict:
        return {"name": name, "residenz": "eu", "darf_sehen": ["framework"], **more}

    return {
        "datenklassen": {"framework": {}, "public-web": {}, "kundencode": {}},
        "endpunkte": [
            endpoint(
                GO,
                modelle_terms={
                    "alpha": admissible_terms(anfragen_5h=300),
                    "scout": admissible_terms(anfragen_5h=900, purposes=["research"]),
                },
                free_stage=free_rule(),
            ),
            endpoint("openai-codex", modelle=["codex-model"]),
            endpoint("claude-code-plan", modelle=["claude-haiku-5-5", "claude-opus-5-5"]),
            endpoint(
                "glm-coding-plan",
                modelle=["glm-model"],
                modelle_terms={"glm-model": {"gelesen": "2026-11-15", "valid_until": "2099-01-01", "quelle": "s"}},
            ),
            endpoint("unruled-endpoint", modelle=["x-model"]),
        ],
        "ausgeschlossen": [],
    }


def entry_of(data: dict, name: str = GO) -> dict:
    return next(item for item in data["endpunkte"] if item["name"] == name)


def write_declaration(root: Path, data: dict) -> Path:
    (root / "model-endpoints.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    return root


def edit_declaration(root: Path, change) -> None:
    data = yaml.safe_load((root / "model-endpoints.yaml").read_text(encoding="utf-8"))
    change(data)
    write_declaration(root, data)


def decide(data: dict, endpoint: str, model: str, **more: object) -> str | None:
    return model_admission.decide(data, endpoint, model, terms=True, today=today, **more)


def registry_data() -> dict:
    return yaml.safe_load((REPO_ROOT / "model-registry.yaml").read_text(encoding="utf-8"))


def registry_root(tmp_path: Path, data: dict) -> Path:
    shutil.copyfile(REPO_ROOT / "model-endpoints.yaml", tmp_path / "model-endpoints.yaml")
    (tmp_path / "model-registry.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    return tmp_path


# ---------------------------------------------------------------------------
# The registry
# ---------------------------------------------------------------------------


def provenance_problems(document: object) -> list[str]:
    found: list[list] = []

    def walk(node: object) -> None:
        if isinstance(node, dict):
            if node.get("prefix") == "model-registry.yaml":
                found.append(node.get("allowed"))
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(document)
    if not found:
        return ["model-registry.yaml has no provenance rule"]
    return [f"model-registry.yaml allows {allowed}" for allowed in found if allowed != ["human-decided"]]


def test_registry_provenance_is_human_decided() -> None:
    document = yaml.safe_load((REPO_ROOT / "provenance.yaml").read_text(encoding="utf-8"))
    assert provenance_problems(document) == []
    assert provenance_problems({"rules": []}), "a missing rule passed"
    planted = {"rules": [{"prefix": "model-registry.yaml", "allowed": ["human-decided", "ai-drafted-reviewed"]}]}
    assert provenance_problems(planted), "an agent-editable class passed"


def _first_failure(data: dict) -> dict:
    return data["failure_patterns"][GO]["limit_or_unreachable"][0]


REGISTRY_FAULTS = {
    "no-steps": (lambda d: d.pop("steps"), "steps"),
    "no-manual": (lambda d: d.pop("manual"), "manual"),
    "extra-section": (lambda d: d.update(extra={}), "extra"),
    "schema-version": (lambda d: d.update(schema_version=2), "schema_version"),
    "manual-timeout": (lambda d: d["manual"]["verify"].update(timeout_seconds=5), "manual.verify"),
    "manual-attempts": (lambda d: d["manual"]["commit"].update(attempts=1), "manual.commit"),
    "manual-empty-model": (lambda d: d["manual"]["interview"].update(model=""), "manual.interview"),
    "manual-integer-phase": (lambda d: d["manual"]["verify"].update(phase=42), "manual.verify.phase"),
    "route-effort": (lambda d: d["steps"]["draft"]["routes"][0].update(effort="huge"), "steps.draft.routes[0]"),
    "route-key": (lambda d: d["steps"]["draft"]["routes"][0].update(extra=1), "steps.draft.routes[0]"),
    "route-model": (lambda d: d["steps"]["draft"]["routes"][0].update(model="ghost"), "steps.draft.routes[0]"),
    "route-attempts": (lambda d: d["steps"]["review"]["routes"][0].update(attempts=0), "attempts"),
    "later-route-without-when": (lambda d: d["steps"]["draft"]["routes"][1].pop("when"), "when"),
    "explore-data-class": (lambda d: d["steps"]["explore"].update(data_class="framework"), "steps.explore"),
    "class-missing": (lambda d: d["steps"]["explore"]["by_class"].pop("spike"), "by_class"),
    "class-target": (lambda d: d["steps"]["explore"]["by_class"].update(bounded="nowhere"), "by_class.bounded"),
    "unknown-data-class": (lambda d: d["steps"]["review"].update(data_class="secret"), "steps.review"),
    "timed-route-step": (lambda d: d["steps"]["review"].update(reviewer_timeout_seconds=1), "steps.review"),
    "unknown-step": (lambda d: d["steps"].update(deploy={}), "deploy"),
    "first-round-not-a-mapping": (lambda d: d["steps"]["spec_review"].update(first_round="x"), "first_round"),
    "role-field": (lambda d: d["research_swarm"]["roles"]["judge"].pop("effort"), "research_swarm.roles.judge"),
    "role-model": (
        lambda d: d["research_swarm"]["roles"]["judge"].update(model="ghost"),
        "research_swarm.roles.judge",
    ),
    "bare-preferred": (
        lambda d: d["research_swarm"]["seats"]["repository"].update(preferred=["claude-haiku-5-5"]),
        "preferred",
    ),
    "probe-retry": (
        lambda d: d["availability_probes"]["paid"].update(retry_timeout_seconds=1),
        "availability_probes.paid",
    ),
    "probe-zero": (lambda d: d["availability_probes"]["free"].update(timeout_seconds=0), "availability_probes.free"),
    "agent-model": (lambda d: d["agents"].update(explorer="claude-ghost"), "agents.explorer"),
    "agent-off-the-plan": (lambda d: d["agents"].update(explorer="gpt-6.1-terra"), "agents.explorer"),
    "failure-endpoint": (
        lambda d: d["failure_patterns"].update(ghost={"limit_or_unreachable": []}),
        "failure_patterns.ghost",
    ),
    "failure-key": (lambda d: d["failure_patterns"]["openai-codex"].update(other=[]), "failure_patterns.openai-codex"),
    "bad-regex": (lambda d: _first_failure(d).update(pattern="("), "pattern"),
    "exit-status-alone": (
        lambda d: (_first_failure(d).pop("pattern"), _first_failure(d).update(exit_status=[1])),
        "pattern",
    ),
    "evidence-context": (lambda d: _first_failure(d)["evidence"].pop("round"), "evidence"),
    "evidence-date": (lambda d: _first_failure(d)["evidence"].update(date="24.10.2026"), "date"),
}


def test_registry_validation_refuses_missing_and_malformed_records(tmp_path: Path) -> None:
    model_registry.load(REPO_ROOT)
    for name, (fault, named) in REGISTRY_FAULTS.items():
        data = registry_data()
        fault(data)
        with pytest.raises(model_registry.RegistryError) as refused:
            model_registry.load(registry_root(tmp_path, data))
        assert named in str(refused.value), (name, str(refused.value))
    # What stays loadable: the opaque reserved mapping, a run id as the context, a skipped Go model.
    data = registry_data()
    data["steps"]["spec_review"]["first_round"] = {"anything": [1]}
    data["steps"]["spec_review"]["routes"][1]["model"] = "claude-haiku-5-5"
    evidence = _first_failure(data)["evidence"]
    for key in ("change", "round", "model", "time"):
        evidence.pop(key, None)
    evidence["run"] = "run-1"
    model_registry.load(registry_root(tmp_path, data))


@pytest.mark.parametrize("value", [5, {"a": 1}, "", "  "])
def test_evidence_time_requires_nonempty_text(tmp_path: Path, value: object) -> None:
    data = registry_data()
    _first_failure(data)["evidence"]["time"] = value
    with pytest.raises(model_registry.RegistryError, match=r"evidence.*time"):
        model_registry.load(registry_root(tmp_path, data))


@pytest.mark.parametrize("target", [*model_registry.STEPS, "research_swarm"])
def test_class_target_accepts_every_declared_step(tmp_path: Path, target: str) -> None:
    data = registry_data()
    data["steps"]["explore"]["by_class"]["bounded"] = target
    try:
        model_registry.load(registry_root(tmp_path, data))
    except model_registry.RegistryError as error:
        pytest.fail(f"declared target {target!r} must load: {error}")


def test_class_target_refuses_unknown_step(tmp_path: Path) -> None:
    data = registry_data()
    data["steps"]["explore"]["by_class"]["bounded"] = "nowhere"
    with pytest.raises(model_registry.RegistryError, match=r"by_class.bounded"):
        model_registry.load(registry_root(tmp_path, data))


@pytest.mark.parametrize("target", [[], {"step": "review"}, 1, None])
def test_class_target_refuses_non_string_with_named_error(tmp_path: Path, target: object) -> None:
    data = registry_data()
    data["steps"]["explore"]["by_class"]["bounded"] = target
    try:
        with pytest.raises(model_registry.RegistryError, match=r"steps\.explore\.by_class\.bounded"):
            model_registry.load(registry_root(tmp_path, data))
    except TypeError as error:
        pytest.fail(f"non-string class target must raise a named RegistryError: {error}")


def test_registry_resolution_returns_declared_records_without_dispatch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def no_dispatch(*_args: object, **_kwargs: object) -> None:
        raise AssertionError("resolution started a program")

    monkeypatch.setattr(subprocess, "run", no_dispatch)
    monkeypatch.setattr(subprocess, "Popen", no_dispatch)
    data = registry_data()
    data["steps"]["review"]["routes"][0]["timeout_seconds"] = 77
    registry = model_registry.load(registry_root(tmp_path, data))
    assert registry.step("review") == data["steps"]["review"]
    assert registry.stage1("implement") == data["stage1"]["implement"]
    assert registry.probe("free") == data["availability_probes"]["free"]
    assert registry.research_role("judge") == data["research_swarm"]["roles"]["judge"]
    assert registry.seat("online") == data["research_swarm"]["seats"]["online"]
    assert registry.manual("verify") == data["manual"]["verify"]
    assert registry.agent("explorer") == data["agents"]["explorer"]
    assert registry.failure_patterns("openai-codex") == []
    registry.step("review")["routes"].clear()
    assert registry.step("review")["routes"], "a caller's mutation reached the registry"
    for resolve in (
        registry.step,
        registry.stage1,
        registry.probe,
        registry.research_role,
        registry.seat,
        registry.manual,
        registry.agent,
        registry.failure_patterns,
    ):
        with pytest.raises(model_registry.RegistryError, match="ghost"):
            resolve("ghost")


# ---------------------------------------------------------------------------
# The shared decision and its callers
# ---------------------------------------------------------------------------


def test_all_existing_admission_paths_delegate_to_shared_admission(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    data = declaration()
    root = write_declaration(tmp_path, data)
    # Caller-kept constraints run first, and a single fault keeps its text.
    assert swarm.invocation_problem(data, "reviewer", "nowhere", "alpha") == "unknown research role reviewer"
    excluded = copy.deepcopy(data)
    excluded["ausgeschlossen"] = [{"klasse": "framework", "modelle": ["alpha"]}]
    assert "Opus" in swarm.invocation_problem(excluded, "judge", GO, "alpha")
    assert decide(data, "nowhere", "alpha") == "model-endpoints.yaml declares no endpoint nowhere"

    asked: list[tuple[str, str]] = []

    def refuse(_data: object, endpoint: str, model: str, **_more: object) -> str:
        asked.append((endpoint, model))
        return SENTINEL

    monkeypatch.setattr(model_admission, "decide", refuse)
    entry = entry_of(data)
    paths = {
        "declaration": lambda: stage2.declaration_problem(root, GO, "alpha"),
        "public": lambda: stage2.public_declaration_problem(root, GO, "alpha"),
        "ladder": lambda: stage2.paid_problem(root, entry, "alpha"),
        "free": lambda: stage2.free_admission_problem(root, "a-free", ["a-free"]),
        "research": lambda: availability.research_declaration_problem(root, GO, "alpha"),
        "probe": lambda: availability.research_probe_problem(stage2, root, GO, "alpha"),
        "swarm-seat": lambda: swarm.invocation_problem(data, "repository", GO, "alpha"),
        "swarm-free": lambda: swarm.invocation_problem(data, "online_free", GO, "a-free", selected_free=["a-free"]),
        "runs": lambda: stage2_runs._problem(root, ("openai-codex", "codex-model", None)),
    }
    for name, path in paths.items():
        before = len(asked)
        assert path() == SENTINEL, f"{name} decided on its own"
        assert len(asked) == before + 1, name
    with pytest.raises(stage2.Refused, match=SENTINEL):
        stage2_session.resolve_endpoint(root, f"{GO}/alpha", stage2)
    saved = {"role": "repository", "endpoint": GO, "model": "alpha"}
    run = SimpleNamespace(root=root, runner=stage2, change="demo", free=[], entries={"saved": saved})
    verdict = research.Run.gate(run, Slot("saved", GO, True, (0,), 60, {}, "prompt"))
    assert verdict.blocked and verdict.record["refused"] == SENTINEL


def test_shared_admission_enforces_endpoint_purpose_exclusion_and_data_class() -> None:
    data = declaration()
    assert decide(data, GO, "alpha", purpose="review_ladder") is None
    assert "declares no endpoint" in decide(data, "nowhere", "alpha")
    assert "does not list" in decide(data, GO, "scout", purpose="review_ladder"), "a wrong purpose was admitted"
    assert "does not list" in decide(data, GO, "ghost")
    assert "may not see kundencode" in decide(data, GO, "alpha", data_class="kundencode")
    for data_class in ("framework", "public-web"):
        silent = declaration()
        entry_of(silent)["residenz"] = "nicht-erklaert"
        assert "residency" in decide(silent, GO, "alpha", data_class=data_class)
    excluded = declaration()
    excluded["ausgeschlossen"] = [{"was": "planted", "klasse": "framework", "modelle": ["alpha", "ghost"]}]
    assert "excluded" in decide(excluded, GO, "alpha")
    assert "excluded" in decide(excluded, GO, "ghost"), "exclusion comes before membership"
    assert decide(excluded, GO, "alpha", data_class="public-web") is None, "an exclusion binds its own class"


def test_shared_admission_fails_closed_on_missing_skipped_or_expired_terms(tmp_path: Path) -> None:
    faults = {
        "no-reading": lambda record: record.pop("gelesen"),
        "no-source": lambda record: record.pop("quelle"),
        "no-retention": lambda record: record.pop("aufbewahrung"),
        "training": lambda record: record.update(training="Used"),
        "skipped": lambda record: record.update(uebersprungen="2026-10-30", grund="planted"),
        "no-expiry": lambda record: record.pop("valid_until"),
        "native-date": lambda record: record.update(valid_until=dt.date(2099, 1, 1)),
        "expired": lambda record: record.update(valid_until="2026-12-07"),
    }
    for name, fault in faults.items():
        data = declaration()
        fault(entry_of(data)["modelle_terms"]["alpha"])
        assert decide(data, GO, "alpha"), f"{name}: the call was admitted"
    data = declaration()
    entry_of(data)["modelle_terms"]["alpha"]["valid_until"] = "2026-12-08"
    assert decide(data, GO, "alpha") is None, "the expiry day itself is valid"
    for name, fault in {
        "no-record": lambda entry: entry.pop("modelle_terms"),
        "no-source": lambda entry: entry["modelle_terms"]["glm-model"].pop("quelle"),
        "expired": lambda entry: entry["modelle_terms"]["glm-model"].update(valid_until="2026-12-07"),
    }.items():
        data = declaration()
        fault(entry_of(data, "glm-coding-plan"))
        assert decide(data, "glm-coding-plan", "glm-model"), f"subscription {name}: admitted"
    assert decide(declaration(), "glm-coding-plan", "glm-model") is None
    assert "no named terms" in decide(declaration(), "unruled-endpoint", "x-model")
    # A model exempt on the Claude plan inherits nothing on Go.
    data = declaration()
    entry_of(data)["modelle_terms"]["claude-haiku-5-5"] = {"purposes": ["review_ladder", "flash"]}
    root = write_declaration(tmp_path, data)
    assert decide(data, "claude-code-plan", "claude-haiku-5-5") is None
    assert "no dated reading" in stage2.declaration_problem(root, GO, "claude-haiku-5-5")
    assert stage2.paid_problem(root, entry_of(data), "claude-haiku-5-5")


@pytest.mark.parametrize("endpoint,model", [(GO, "alpha"), ("glm-coding-plan", "glm-model")])
@pytest.mark.parametrize("source", ["   ", [1]])
def test_terms_refuse_unusable_source(endpoint: str, model: str, source: object) -> None:
    data = declaration()
    entry_of(data, endpoint)["modelle_terms"][model]["quelle"] = source
    assert decide(data, endpoint, model), f"{endpoint} admitted an unusable terms source"


def test_codex_and_claude_require_no_model_terms_reading(tmp_path: Path) -> None:
    data = declaration()
    root = write_declaration(tmp_path, data)
    for endpoint, model in (("openai-codex", "codex-model"), ("claude-code-plan", "claude-opus-5-5")):
        assert "modelle_terms" not in entry_of(data, endpoint)
        assert stage2.declaration_problem(root, endpoint, model) is None
        assert "does not list" in stage2.declaration_problem(root, endpoint, "ghost"), "membership still binds"


def test_free_review_and_free_research_keep_terms_exemption(tmp_path: Path) -> None:
    data = declaration()
    root = write_declaration(tmp_path, data)
    assert "a-free" not in entry_of(data)["modelle_terms"]
    assert stage2.free_admission_problem(root, "a-free", ["a-free"]) is None
    assert swarm.invocation_problem(data, "online_free", GO, "a-free", selected_free=["a-free"]) is None
    assert "selection" in stage2.free_admission_problem(root, "a-free", [])
    assert swarm.invocation_problem(data, "online_free", GO, "a-free", selected_free=[])
    # The exemption is the free class's alone: the same id on the paid path stays out.
    assert stage2.declaration_problem(root, GO, "a-free")


def test_online_public_research_keeps_allowlist_exemption() -> None:
    data = declaration()
    entry_of(data)["darf_sehen"] = []
    assert swarm.invocation_problem(data, "online", GO, "alpha") is None
    assert swarm.invocation_problem(data, "online_free", GO, "a-free", selected_free=["a-free"]) is None
    assert "may not see framework" in swarm.invocation_problem(data, "repository", GO, "alpha")
    data["ausgeschlossen"] = [{"was": "planted", "klasse": "public-web", "modelle": ["alpha", "a-free"]}]
    assert "excluded" in swarm.invocation_problem(data, "online", GO, "alpha")
    assert swarm.invocation_problem(data, "online_free", GO, "a-free", selected_free=["a-free"])
    silent = declaration()
    entry_of(silent)["residenz"] = ""
    assert "residency" in swarm.invocation_problem(silent, "online", GO, "alpha")


@pytest.mark.parametrize("route", ["runner", "session"])
def test_existing_leak_check_runs_before_dispatch(
    route: str, request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The two worlds share their paths, so each case builds only its own.
    if route == "session":
        session = request.getfixturevalue("session_world")
        (session.tree / "src" / "late.txt").write_text(LEAK, encoding="utf-8")
        assert session.run() == 2
        assert session.calls() == []
        return
    world = request.getfixturevalue("world")
    # A fallback after two failed calls: the leak planted by the second call stops the Pi route.
    pin_spec_review(world)
    monkeypatch.setattr(stage2, "pause", lambda _seconds: None)
    world.script(claude=[{"exit": 1}, {"exit": 1, "plant": {"src/leak.txt": f"{LEAK}\n"}}], pi=[rows(1)])
    assert world.run("spec-review") == 2
    assert len(world.calls("claude")) == 2 and world.reviews("pi") == []
    # Primary calls, probes and the loop on a leaking tree.
    for verb in ("spec-review", "review", "review-loop", "probe"):
        assert world.run(verb) == 2, verb
    enable(world)
    assert world.run("prepare-loop") == 2
    assert len(world.calls("claude")) == 2 and world.calls("codex") == [] and world.reviews("pi") == []
    # The research swarm's send guard.
    saved = {"role": "repository", "endpoint": GO, "model": TEST_LADDER[0]}
    run = SimpleNamespace(root=world.root, runner=stage2, change="demo", free=[], entries={"saved": saved})
    verdict = research.Run.gate(run, Slot("saved", GO, True, (0,), 60, {}, LEAK))
    assert verdict.blocked and "leak check" in verdict.record["refused"]


def test_paid_review_and_research_candidates_stay_cost_ordered(tmp_path: Path) -> None:
    data = declaration()
    entry_of(data)["modelle_terms"] = {
        "unvalued": admissible_terms(),
        "dear": admissible_terms(anfragen_5h=100),
        "tie-b": admissible_terms(anfragen_5h=500),
        "cheap": admissible_terms(anfragen_5h=900),
        "tie-a": admissible_terms(anfragen_5h=500),
    }
    root = write_declaration(tmp_path, data)
    expected = ["cheap", "tie-a", "tie-b", "dear", "unvalued"]
    assert stage2.ladder(root) == expected, "declaration order overrode the cost order"
    assert stage2.new_state(root, {"selected": []})["paid"]["flash"] == expected[:3]
    # The research pool is ordered by the same rule.
    entry = entry_of(data)
    assert stage2.ordered_models(entry, list(entry["modelle_terms"])) == expected
    entry["modelle_terms"]["dear"]["anfragen_5h"] = 1000
    assert stage2.ordered_models(entry, list(entry["modelle_terms"]))[0] == "dear"


def agent_problems(declared: dict, directory: Path) -> list[str]:
    files = {}
    for path in sorted(directory.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        match = re.search(r"\A---\n.*?^model:[ \t]*(\S+)[ \t]*$.*?^---$", text, re.M | re.S)
        files[path.stem] = match.group(1) if match else None
    return [
        f"{name}: the file says {files.get(name)!r}, the registry {declared.get(name)!r}"
        for name in sorted({*files, *declared})
        if files.get(name) != declared.get(name)
    ]


def test_agent_frontmatter_models_match_registry(tmp_path: Path) -> None:
    declared = model_registry.load(REPO_ROOT).agents()
    assert agent_problems(declared, REPO_ROOT / ".claude" / "agents") == []
    copied = tmp_path / "agents"
    shutil.copytree(REPO_ROOT / ".claude" / "agents", copied)
    (copied / "stray.md").write_text("---\nname: stray\nmodel: claude-haiku-5-5\n---\n", encoding="utf-8")
    assert agent_problems(declared, copied), "an unlisted agent file passed"
    (copied / "stray.md").unlink()
    assert agent_problems({**declared, "gone": "claude-haiku-5-5"}, copied), "a stale registry entry passed"
    path = copied / "explorer.md"
    mutated = re.sub(r"(?m)^model:.*$", "model: claude-opus-5", path.read_text(encoding="utf-8"))
    path.write_text(mutated, encoding="utf-8")
    assert agent_problems(declared, copied), "a mutated frontmatter model passed"


# ---------------------------------------------------------------------------
# The central list
# ---------------------------------------------------------------------------


def test_purpose_subgroups_derive_from_central_list(
    world: World, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    data = declaration()
    entry = entry_of(data)
    entry["modelle"] = ["only-in-the-old-list"]
    entry["modelle_terms"]["parked"] = admissible_terms(uebersprungen="2026-10-30", grund="planted skip")
    entry["modelle_terms"]["fallback"] = admissible_terms(purposes=["spec_review_fallback"])
    assert model_admission.members(entry, "research") == ["alpha", "scout", "parked"]
    assert model_admission.members(entry, "review_ladder") == ["alpha", "parked"]
    assert model_admission.members(entry, "spec_review_fallback") == ["alpha", "parked", "fallback"]
    assert "only-in-the-old-list" not in model_admission.members(entry)
    root = tmp_path / "central"
    root.mkdir()
    write_declaration(root, data)
    assert stage2.ladder(root) == ["alpha"], "a skipped or wrong-purpose model was selected"
    assert any("parked" in named and "planted skip" in named for named in stage2.skipped_models(root))
    assert "planted skip" in stage2.declaration_problem(root, GO, "parked")
    assert model_admission.members(entry_of(data, "openai-codex"), "research") == ["codex-model"]
    for purposes in (None, [], "research", ["ghost"]):
        broken = declaration()
        entry_of(broken)["modelle_terms"]["alpha"]["purposes"] = purposes
        with pytest.raises(model_admission.DeclarationError, match="alpha"):
            model_admission.members(entry_of(broken), "research")
    foreign = declaration()
    entry_of(foreign, "glm-coding-plan")["modelle_terms"]["glm-model"]["purposes"] = ["research"]
    assert "glm-model" in model_admission.purpose_problem(foreign)

    # Every Go path runs on a declaration without the old `modelle` key.
    def go_has_no_list(path: Path) -> None:
        loaded = yaml.safe_load((path / "model-endpoints.yaml").read_text(encoding="utf-8"))
        assert "modelle" not in entry_of(loaded)

    enable(world)
    go_has_no_list(world.root)
    assert world.run("prepare-loop") == 0
    world.script(pi=[{"stdout": "No finding."}] * 2)
    assert world.run("review-loop", "demo", "--availability-reported", receipt(world)["report_id"]) == 0
    fixture = Fixture(world, monkeypatch)
    go_has_no_list(world.root)
    assert fixture.prepare() == 0
    assert stage2_session.resolve_endpoint(world.root, f"{GO}/{TEST_LADDER[0]}", stage2)[0][0] == GO


def test_free_selection_uses_shared_rule_and_central_paid_veto(tmp_path: Path) -> None:
    data = declaration()
    entry = entry_of(data)
    entry["modelle_terms"]["beam-free"] = admissible_terms(uebersprungen="2026-10-30", grund="planted")
    entry["free_stage"] = free_rule(include=records("extra-model"), exclude=records("old-free"))
    # A legacy block that would admit everything; nothing reads it.
    data["research_swarm"] = {"online_free": {"provider": GO, "suffix": "-free", "include": [], "exclude": []}}
    root = write_declaration(tmp_path, data)
    ids = ["alpha-free", "beam-free", "old-free", "extra-model", "plain-model"]
    selected = list(ids)
    admitted = {
        "review": [m for m in ids if stage2.free_admission_problem(root, m, selected) is None],
        "research": [
            m for m in ids if swarm.invocation_problem(data, "online_free", GO, m, selected_free=selected) is None
        ],
    }
    policy = model_admission.research_free_policy(data)
    assert policy["include"] == ["extra-model"] and policy["exclude"] == ["old-free"]
    review = stage2.free_policy(entry["free_stage"])
    assert review.include_adds and review.include == ("extra-model",) and review.exclude == ("old-free",)
    assert "beam-free" not in admitted["review"] and "beam-free" not in admitted["research"]
    assert admitted["research"] == ["alpha-free", "extra-model"]
    assert {"alpha-free", "extra-model"} <= set(admitted["review"])
    assert "paid model" in stage2.free_admission_problem(root, "beam-free", selected)
    # The review's frozen selection is the shared selection's: it never holds an excluded or paid id.
    chosen = stage2_free.select(
        [stage2_free.Candidate(GO, ident) for ident in ids],
        review,
        fresh=set(ids),
        paid=model_admission.declared_ids(entry),
        exclusion=None,
    )
    assert chosen.selected == ["alpha-free", "extra-model"]


def test_flash_membership_derives_from_ladder_and_refuses_tag_mismatch(tmp_path: Path) -> None:
    data = declaration()
    entry = entry_of(data)
    assert model_admission.members(entry, "flash") == model_admission.members(entry, "review_ladder") == ["alpha"]
    for purposes in (["flash"], ["review_ladder"]):
        broken = declaration()
        entry_of(broken)["modelle_terms"]["alpha"]["purposes"] = purposes
        assert "together" in model_admission.purpose_problem(broken)
        with pytest.raises(model_admission.DeclarationError, match="together"):
            model_admission.members(entry_of(broken), "flash")
        with pytest.raises(stage2.Refused, match="together"):
            stage2.ladder(write_declaration(tmp_path, broken))
        # Calls on other endpoints stay usable.
        assert decide(broken, "openai-codex", "codex-model") is None
        assert decide(broken, "claude-code-plan", "claude-opus-5-5") is None


def test_flash_selection_uses_reachability_and_cost_order(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    # The world fixture changes this constant; restore the runner value captured before fixtures.
    monkeypatch.setattr(stage2, "FLASH_SIZE", RUNNER_FLASH_SIZE)
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        monkeypatch.setattr(stage2, "FLASH_SIZE", 2)
    assert stage2.FLASH_SIZE == model_admission.FLASH_SIZE == 3
    fourth = "spare-model"

    def add(data: dict) -> None:
        entry_of(data)["modelle_terms"][fourth] = admissible_terms(anfragen_5h=1)
        entry_of(data).pop("availability_preflight", None)

    edit_declaration(world.root, add)
    assert stage2.new_state(world.root, {"selected": []})["paid"]["flash"] == list(TEST_LADDER)
    # A prepared run takes the three cheapest reachable ones.
    enable(world)
    unreachable = TEST_FLASH[1]
    world.script(
        pi=[
            {"model": model, **({"exit": 1, "stderr": "down"} if model == unreachable else {"stdout": "OK"})}
            for model in [*TEST_FREE, *TEST_LADDER, fourth]
        ],
        pi_overlay=[*TEST_FREE, *TEST_LADDER, fourth],
    )
    assert world.run("prepare-loop") == 0
    assert receipt(world)["state"]["paid"]["flash"] == [TEST_LADDER[0], TEST_LADDER[2], fourth]


def test_legacy_flash_swarm_block_is_never_read(world: World) -> None:
    def snapshot() -> tuple[dict, list[str]]:
        return stage2.new_state(world.root, {"selected": []}), stage2.skipped_models(world.root)

    before = snapshot()
    for planted in (["ghost-model"], [TEST_LADDER[2]], "not a list", []):
        edit_declaration(world.root, lambda data, value=planted: entry_of(data).update(flash_swarm=value))
        assert snapshot() == before, f"flash_swarm = {planted!r} changed the run"
    for path in sorted((REPO_ROOT / "scripts").rglob("*.py")):
        source = path.read_text(encoding="utf-8")
        assert not re.search(r"""[\[(]\s*["']flash_swarm["']""", source), f"{path.name} reads flash_swarm"


def test_session_accepts_any_active_endpoint_purpose(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(stage2, "terms_today", today)
    data = declaration()
    entry = entry_of(data)
    entry["modelle"] = []
    entry["modelle_terms"][GO_BARE] = admissible_terms(purposes=["research"])
    entry["modelle_terms"]["parked"] = admissible_terms(uebersprungen="2026-10-30", grund="planted skip")
    entry["modelle_terms"]["stale"] = admissible_terms(valid_until="2026-12-07")
    root = write_declaration(tmp_path, data)
    resolved, _transport, selection = stage2_session.resolve_endpoint(root, GO_MODEL, stage2)
    assert resolved[:2] == (GO, GO_BARE) and selection == GO_MODEL
    assert stage2_session.resolve_endpoint(root, "codex-model", stage2)[0][0] == "openai-codex"
    for model, reason in (("parked", "planted skip"), ("stale", "expired"), ("ghost", "invents no approval")):
        with pytest.raises(stage2.Refused, match=reason):
            stage2_session.resolve_endpoint(root, f"{GO}/{model}", stage2)


# ---------------------------------------------------------------------------
# Failure patterns and parity with the active runner
# ---------------------------------------------------------------------------


def test_failure_pattern_evidence_and_empty_endpoint_lists(tmp_path: Path) -> None:
    registry = model_registry.load(REPO_ROOT)
    patterns = registry.failure_patterns(GO)
    assert patterns
    for item in patterns:
        evidence = item["evidence"]
        assert evidence.get("run") or {"change", "round", "model"} <= set(evidence)
        assert evidence["date"] and re.search(item["pattern"], evidence["line"], re.IGNORECASE)
    for endpoint in ("openai-codex", "claude-code-plan"):
        assert registry.failure_patterns(endpoint) == [], f"{endpoint} has a pattern without an observed failure"
    faults = {
        "no-evidence": lambda d: _first_failure(d).pop("evidence"),
        "no-date": lambda d: _first_failure(d)["evidence"].pop("date"),
        "no-line": lambda d: _first_failure(d)["evidence"].pop("line"),
        "no-context": lambda d: _first_failure(d)["evidence"].pop("change"),
        "another-line": lambda d: _first_failure(d)["evidence"].update(line="call failed: exit 1"),
        "guessed": lambda d: d["failure_patterns"]["openai-codex"].update(limit_or_unreachable=[{"pattern": "limit"}]),
    }
    for name, fault in faults.items():
        data = registry_data()
        fault(data)
        root = registry_root(tmp_path, data)
        with pytest.raises(model_registry.RegistryError) as refused:
            model_registry.load(root)
        assert "failure_patterns" in str(refused.value), name


def runner_calls(tree: ast.AST, function: str) -> list[ast.Call]:
    """The calls of one runner function, spelled `name` or `<module>.name`."""
    return [
        node for node in ast.walk(tree) if isinstance(node, ast.Call) and runner_sources.name_of(node.func) == function
    ]


def test_runner_calls_see_a_call_qualified_by_a_module_of_the_map(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """runner-modules criterion 13. Planted fault: a moved caller's `<module>.name` call is not counted."""
    monkeypatch.setattr(runner_sources, "ROOT", runner_sources.plant(tmp_path, "", ""))
    tree = ast.parse("stage2_planted.run_work_model(1)\nrun_work_model(2)\nother.run_work_model(3)\n")
    assert [call.args[0].value for call in runner_calls(tree, "run_work_model")] == [1, 2]


def parity_problems(registry: model_registry.Registry) -> list[str]:
    """Every registry value that differs from its active runner counterpart."""
    problems: list[str] = []

    def same(name: str, declared: object, active: object) -> None:
        if declared != active:
            problems.append(f"{name}: registry {declared!r}, runner {active!r}")

    def route(call: tuple, effort: str | None, *, timeout=None, attempts=1, pause=None) -> tuple:
        return (call[0], call[1], effort, timeout, attempts, pause)

    def routes(name: str, record: dict, active: list[tuple]) -> None:
        found = [
            (
                item["endpoint"],
                item["model"],
                item["effort"],
                item["timeout_seconds"],
                item["attempts"],
                item.get("retry_pause_seconds"),
            )
            for item in record["routes"]
        ]
        same(name, found, active)
        same(f"{name} data_class", record["data_class"], "framework")
        same(f"{name} when", [bool(item.get("when")) for item in record["routes"][1:]], [True] * (len(active) - 1))

    config = stage2.spec_review_call_config(REPO_ROOT)

    def calls(verb: str, function: str) -> list[ast.Call]:
        return runner_calls(ast.parse(inspect.getsource(getattr(stage2, verb))), function)

    explore_tree = ast.parse(inspect.getsource(stage2.explore))
    explore_endpoints = [
        runner_sources.name_of(node.value)
        for node in ast.walk(explore_tree)
        if isinstance(node, ast.Assign)
        and runner_sources.name_of(node.value) is not None
        and any(isinstance(t, ast.Name) and t.id == "endpoint" for t in node.targets)
    ]
    explore_route = [route(getattr(stage2, name), getattr(stage2, name)[2]) for name in explore_endpoints]
    routes("bounded_explore", registry.step("bounded_explore"), explore_route[:1])
    # The one declared deferred difference (to `model-registry-routes`): the draft's last route is Sonnet
    # at medium effort here, while the runner still falls back to GLM.
    draft = registry.step("draft")
    deferred = ("claude-code-plan", "claude-sonnet-5-5", "medium", None, 1, None)

    def listed_routes(verb: str, *, stage1: bool = False) -> list[tuple]:
        tree = ast.parse(inspect.getsource(getattr(stage2, verb)))
        branches = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "routes" for target in node.targets)
            and isinstance(node.value, ast.List)
        ]
        selected = branches[-1] if stage1 and verb != "draft" else branches[0]
        result = []
        for item in selected.value.elts:
            assert isinstance(item, ast.Tuple) and runner_sources.name_of(item.elts[0]) is not None
            endpoint = getattr(stage2, runner_sources.name_of(item.elts[0]))
            effort = stage2.CODEX_EFFORTS[verb] if endpoint == stage2.CODEX else endpoint[2]
            result.append(route(endpoint, effort))
        return result

    active_draft = listed_routes("draft")
    # Only the final GLM fallback has the explicitly deferred registry counterpart.
    if active_draft and active_draft[-1][:2] == ("glm-coding-plan", "glm-5.4"):
        active_draft[-1] = deferred
    routes("draft", draft, active_draft)
    limit = config["timeout_seconds"]
    routes(
        "spec_review",
        registry.step("spec_review"),
        [
            *[
                route(
                    getattr(stage2, runner_sources.name_of(call.args[2])),
                    getattr(stage2, runner_sources.name_of(call.args[2]))[2],
                    timeout=limit,
                    attempts=len(calls("spec_review", "run_work_model")),
                    pause=config["pause_seconds"],
                )
                for call in calls("spec_review", "run_work_model")[:1]
            ],
            *[
                (config["fallback_endpoint"], config["fallback_model"], None, limit, 1, None)
                for _ in calls("spec_review", "run_fallback_review")
            ],
        ],
    )
    routes("implement", registry.step("implement"), listed_routes("implement"))
    routes("repair", registry.step("repair"), listed_routes("repair"))
    # The verdict call lives in `_review_verdict`, which `review` calls after its budget checks
    # (review-fewer-rounds); both are read so the route is found wherever it stands.
    review_calls = [
        call
        for function in ("review", "_review_verdict")
        for call in calls(function, "begin_call")
        if isinstance(call.args[1], ast.Constant) and call.args[1].value == "review"
    ]
    routes(
        "review",
        registry.step("review"),
        [
            route(getattr(stage2, runner_sources.name_of(call.args[2])), stage2.CODEX_EFFORTS["review"])
            for call in review_calls
        ],
    )
    loop = registry.step("review_loop")
    same(
        "review_loop",
        loop,
        {
            "data_class": "framework",
            "policy": "cost_filled",
            "endpoint": stage2.OPENCODE,
            "reviewer_timeout_seconds": stage2.REVIEWER_MINUTES * 60,
        },
    )
    same(
        "explore.by_class",
        registry.step("explore")["by_class"],
        {k: "research_swarm" if k in stage2.SWARM_CLASSES else "bounded_explore" for k in stage2.CLASSES},
    )
    for name in ("explore", "implement", "repair"):
        active = explore_route[1:] if name == "explore" else listed_routes(name, stage1=True)
        routes(f"stage1 {name}", registry.stage1(name), active)
    for name, first, retry in (
        ("paid", availability.PROBE_SECONDS, availability.PROBE_RETRY_SECONDS),
        ("free", availability.FREE_PROBE_SECONDS, availability.FREE_PROBE_RETRY_SECONDS),
    ):
        same(f"probe {name}", registry.probe(name), {"timeout_seconds": first, "retry_timeout_seconds": retry})
    data = yaml.safe_load((REPO_ROOT / "model-endpoints.yaml").read_text(encoding="utf-8"))
    roles = availability.research_roles({"seats": {"repository": [], "online": []}}, data)
    for name in ("topic_author", "finder_merge", "judge"):
        active = {key: roles[name][key] for key in ("endpoint", "model", "effort")}
        same(f"role {name}", registry.research_role(name), {"data_class": swarm.ROLE_CLASS[name], **active})
    for name in ("repository", "online"):
        seats = data["research_swarm"][f"{name}_seats"]
        expected = {
            "data_class": swarm.ROLE_CLASS[name],
            "policy": "cost_filled",
            "endpoint": next(seat["endpoint"] for seat in seats if "model" not in seat),
        }
        pinned = [seat for seat in seats if "model" in seat]
        if pinned:
            expected["preferred"] = pinned
        same(f"seat {name}", registry.seat(name), expected)
    patterns = registry.failure_patterns(GO)
    statuses = {1, *(status for item in patterns for status in item.get("exit_status", []))}
    statuses.add(max(statuses) + 1)
    for line in ("429 Too Many Requests", "Rate limit", "Unavailable"):
        for status in statuses:
            declared = any(
                re.search(item["pattern"], line, re.IGNORECASE)
                and ("exit_status" not in item or status in item["exit_status"])
                for item in patterns
            )
            same(f"failure pattern on {line!r} at exit {status}", declared, bool(stage2._RATE_LIMITED.search(line)))
    return problems


def test_draft_parity_detects_removed_active_route(monkeypatch: pytest.MonkeyPatch) -> None:
    original = inspect.getsource
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":

        def altered_source(obj: object) -> str:
            source = original(obj)
            if obj is stage2.draft:
                needle = '        (CODEX, "codex-repair", "the first draft attempt failed"),\n'
                assert needle in source
                return source.replace(needle, "", 1)
            return source

        monkeypatch.setattr(inspect, "getsource", altered_source)
    assert parity_problems(model_registry.load(REPO_ROOT)) == []


@pytest.mark.parametrize(
    ("verb", "needle"),
    [
        ("explore", "        endpoint = HAIKU\n"),
        ("spec_review", "run_fallback_review(\n"),
        ("_review_verdict", '    begin_call(ctx, "review", CODEX, prompt, reason=scope_note)\n'),
        ("implement", '            (CODEX, None, "codex", "first implement post-run check failed"),\n'),
        ("repair", '            (CODEX, None, "codex-repair", "first Codex post-run check failed"),\n'),
    ],
)
def test_route_parity_detects_removed_active_route(monkeypatch: pytest.MonkeyPatch, verb: str, needle: str) -> None:
    original = inspect.getsource
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":

        def altered_source(obj: object) -> str:
            source = original(obj)
            if obj is getattr(stage2, verb):
                assert needle in source
                return source.replace(needle, "removed_route(\n" if verb == "spec_review" else "", 1)
            return source

        monkeypatch.setattr(inspect, "getsource", altered_source)
    assert parity_problems(model_registry.load(REPO_ROOT)) == []


def test_registry_values_match_active_runner_with_declared_exceptions(tmp_path: Path) -> None:
    assert parity_problems(model_registry.load(REPO_ROOT)) == []
    faults = {
        "attempts": lambda d: d["steps"]["review"]["routes"][0].update(attempts=2),
        "effort": lambda d: d["steps"]["implement"]["routes"][0].update(effort="high"),
        "data-class": lambda d: d["steps"]["repair"].update(data_class="public-web"),
        "stage1": lambda d: d["stage1"]["repair"]["routes"][0].update(effort="high"),
        "class-routing": lambda d: d["steps"]["explore"]["by_class"].update(spike="research_swarm"),
        "seat-policy": lambda d: d["research_swarm"]["seats"]["repository"].pop("preferred"),
        "role": lambda d: d["research_swarm"]["roles"]["judge"].update(effort="high"),
        "probe": lambda d: d["availability_probes"]["paid"].update(timeout_seconds=61),
        "reviewer-limit": lambda d: d["steps"]["review_loop"].update(reviewer_timeout_seconds=60),
        "pattern": lambda d: _first_failure(d).update(pattern="endpoint is unavailable"),
    }
    for name, fault in faults.items():
        data = registry_data()
        fault(data)
        assert parity_problems(model_registry.load(registry_root(tmp_path, data))), f"{name}: the divergence passed"


def test_review_free_admission_honours_current_exclusion(tmp_path: Path) -> None:
    data = declaration()
    model = "later-free"
    write_declaration(tmp_path, data)
    assert stage2.free_admission_problem(tmp_path, model, [model]) is None
    entry_of(data)["free_stage"]["exclude"] = records(model)
    write_declaration(tmp_path, data)
    problem = stage2.free_admission_problem(tmp_path, model, [model])
    assert problem and "excluded" in problem
    problem = swarm.invocation_problem(data, "online_free", GO, model, selected_free=[model])
    assert problem and "excluded" in problem


def test_non_go_terms_do_not_declare_members() -> None:
    data = declaration()
    entry = entry_of(data, "glm-coding-plan")
    del entry["modelle"]
    assert "glm-model" not in model_admission.declared_ids(entry)
    assert decide(data, "glm-coding-plan", "glm-model") is not None


def test_registry_rejects_non_go_terms_only_model() -> None:
    data = declaration()
    del entry_of(data, "glm-coding-plan")["modelle"]
    declared = model_registry._Declaration(data)
    with pytest.raises(model_registry.RegistryError, match="glm-model"):
        declared.model("glm-coding-plan", "glm-model", "route")


def test_registry_refuses_duplicate_top_level_keys(tmp_path: Path) -> None:
    root = registry_root(tmp_path, registry_data())
    path = root / "model-registry.yaml"
    path.write_text(path.read_text(encoding="utf-8") + "\nsteps: {}\n", encoding="utf-8")
    with pytest.raises(model_registry.RegistryError, match="duplicate.*steps"):
        model_registry.load(root)


def test_supplied_endpoint_cannot_override_current_declaration():
    data = declaration()
    stale = copy.deepcopy(entry_of(data))
    removed = copy.deepcopy(data)
    removed["endpunkte"] = [entry for entry in removed["endpunkte"] if entry["name"] != GO]
    problem = decide(removed, GO, "alpha", entry=stale)
    assert problem and "declares no endpoint" in problem
    entry_of(data)["modelle_terms"]["alpha"]["uebersprungen"] = True
    assert decide(data, GO, "alpha", entry=stale), "current skipped terms must refuse the call"


def test_nonfinite_costs_are_unvalued_and_sort_last():
    entry = entry_of(declaration())
    for model, value in [("nan", float("nan")), ("inf", float("inf")), ("neg_inf", float("-inf"))]:
        entry["modelle_terms"][model] = {"anfragen_5h": value}
        assert model_admission.request_value(entry, model) is None
    assert model_admission.ordered_models(entry, ["nan", "inf", "neg_inf", "alpha"]) == [
        "alpha",
        "inf",
        "nan",
        "neg_inf",
    ]


@pytest.mark.parametrize("change", ["exclude", "paid"])
def test_free_research_probe_rechecks_declaration_on_retry(tmp_path, monkeypatch, change):
    data = declaration()
    write_declaration(tmp_path, data)
    calls = []
    selection = SimpleNamespace(runner=stage2, root=tmp_path, key="key", change="test", audit=[], models_store={})
    monkeypatch.setattr(availability, "free_research_probe_text", lambda _root: "probe")

    def probe(runner, root, _change_name, model, _key, _audit, _store, *, admission, **_kwargs):
        problem = admission(root, model)
        if problem:
            raise runner.CallFailed(problem)
        calls.append(model)
        if len(calls) == 1:
            if change == "exclude":
                entry_of(data)["free_stage"]["exclude"] = [model]
            else:
                entry_of(data)["modelle_terms"][model] = admissible_terms()
            write_declaration(root, data)
            raise runner.CallFailed("stopped by timeout")

    monkeypatch.setattr(availability, "probe_go", probe)
    reachable, failed = availability.probe_free_research(selection, ["new-free"])
    assert reachable == [], "a model refused by the current declaration must not dispatch again"
    assert len(calls) == 1
    assert "new-free" in failed


def test_paid_go_decision_checks_expired_terms_without_opt_in():
    data = declaration()
    entry_of(data)["modelle_terms"]["alpha"]["valid_until"] = "2000-01-01"
    problem = model_admission.decide(data, GO, "alpha", today=today)
    assert problem is not None and "expir" in problem.lower()


def test_paid_go_swarm_invocation_checks_expired_terms():
    data = declaration()
    entry_of(data)["modelle_terms"]["scout"]["valid_until"] = "2000-01-01"
    problem = swarm.invocation_problem(data, "online", GO, "scout")
    assert problem is not None and "expir" in problem.lower()


def test_endpoint_terms_are_enforced_without_caller_opt_in() -> None:
    data = declaration()
    entry_of(data, "glm-coding-plan")["modelle_terms"]["glm-model"]["valid_until"] = "2000-01-01"
    assert model_admission.decide(data, "glm-coding-plan", "glm-model"), "expired subscription admitted"
    assert model_admission.decide(data, "unruled-endpoint", "x-model"), "endpoint without terms rule admitted"


def test_research_declaration_enforces_subscription_terms(tmp_path: Path) -> None:
    data = declaration()
    entry_of(data, "glm-coding-plan")["modelle_terms"]["glm-model"]["valid_until"] = "2000-01-01"
    root = write_declaration(tmp_path, data)
    assert availability.research_declaration_problem(root, "glm-coding-plan", "glm-model"), (
        "research admitted an expired subscription"
    )


@pytest.mark.parametrize(
    ("path", "bad"),
    [
        (("endpunkte",), 5),
        (("endpunkte", 0), 5),
        (("endpunkte", 0, "modelle_terms"), []),
        (("endpunkte", 0, "modelle_terms", "alpha"), 5),
        (("endpunkte", 1, "modelle"), 5),
        (("datenklassen",), []),
    ],
)
def test_malformed_endpoint_shapes_are_named_before_admission_and_registry(tmp_path, path, bad):
    data = declaration()
    parent = data
    for key in path[:-1]:
        parent = parent[key]
    parent[path[-1]] = bad
    (tmp_path / "model-endpoints.yaml").write_text(yaml.safe_dump(data))
    shutil.copy(REPO_ROOT / "model-registry.yaml", tmp_path / "model-registry.yaml")
    name = str(path[0] if len(path) == 1 else path[-1])
    try:
        read = model_admission.read(tmp_path)
        problem = model_admission.decide(read, GO, "alpha")
    except (TypeError, AttributeError, KeyError) as error:
        pytest.fail(f"malformed {name} must be refused by name, not raise {type(error).__name__}")
    assert isinstance(problem, str) and name in problem
    try:
        model_registry.load(tmp_path)
    except model_registry.RegistryError as error:
        assert name in str(error)
    except (TypeError, AttributeError, KeyError) as error:
        pytest.fail(f"malformed {name} must be refused by name, not raise {type(error).__name__}")
    else:
        pytest.fail(f"malformed {name} must be refused")
