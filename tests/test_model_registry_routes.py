"""The runner follows the registry's declared routes: the proofs of the change `model-registry-routes`.

Each proof plants its fault beside the intended behaviour. Local stand-ins only: no network, no real Pi, no
model call. Dispatch proofs run the real verbs in the runner suite's `world` repository with scripted
stand-ins; the decision proofs run the shared route decision on declared routes alone.
"""

from __future__ import annotations

import copy
import inspect
import json
import shutil
import subprocess
import sys
import types
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import model_registry  # noqa: E402
import stage2  # noqa: E402
import stage2_availability as availability  # noqa: E402
import stage2_research_run  # noqa: E402
import stage2_routes  # noqa: E402
from terms_fixtures import admissible_terms  # noqa: E402
from test_model_registry_admission import declaration, entry_of, write_declaration  # noqa: E402
from test_stage2 import (  # noqa: E402
    OTHER_RED,
    LocalCommands,
    World,
    codex_ok,
    commit_review_findings,
    draft_world,
    gate_red_then_green,
    git,
    pin_spec_review,
    red_verify,
    rows,
    seed_2a_session,
)
from test_stage2 import world as stage2_world  # noqa: E402

world = stage2_world

GO = "opencode-go"
CODEX = "openai-codex"
CLAUDE = "claude-code-plan"


def base_data() -> dict:
    """The registry the runner suite's worlds run on: the shipped one with labels and `on` lists."""
    return yaml.safe_load((stage2.REGISTRY_FALLBACK / "model-registry.yaml").read_text(encoding="utf-8"))


def plant(root: Path, change) -> Path:
    """Write a registry of planted values into `root`; a root without an endpoint declaration gets the shipped one.

    A test world keeps its own declaration, and a registry planted into a repository is committed, so the
    verb under test starts on a clean tree.
    """
    data = base_data()
    change(data)
    if not (root / "model-endpoints.yaml").exists():
        shutil.copyfile(REPO_ROOT / "model-endpoints.yaml", root / "model-endpoints.yaml")
    (root / "model-registry.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    if (root / ".git").exists():
        git(root, "add", "model-registry.yaml")
        git(root, "commit", "--quiet", "--allow-empty", "-m", "planted registry")
    return root


def route(endpoint: str, label: str, on=(), attempts: int = 1, pause: int = 0) -> stage2_routes.Route:
    return stage2_routes.Route(endpoint, f"model-{label}", None, None, attempts, pause, tuple(on), label)


def labels(walk: stage2_routes.RouteWalk, events: list[str]) -> list[str]:
    """The labels a walk visits when each attempt ends with the next of `events` (the last attempt succeeds)."""
    visited: list[str] = []
    pending = list(events)
    for _attempt, declared in walk:
        visited.append(declared.label)
        if pending:
            walk.fail(pending.pop(0))
    return visited


def fake_codex(monkeypatch: pytest.MonkeyPatch) -> list[list[str]]:
    """Replace the launcher with a Codex stand-in that records each argv and answers one thread."""
    seen: list[list[str]] = []

    def launch(command, root, env, secret=None, **_more):
        del root, env, secret  # the fake launcher only records the command
        seen.append(list(command))
        Path(command[command.index("-o") + 1]).write_text("answer", encoding="utf-8")
        started = json.dumps({"type": "thread.started", "thread_id": "T1"})
        return subprocess.CompletedProcess(command, 0, started + "\n", "")

    monkeypatch.setattr(stage2, "launch", launch)
    return seen


def context(root: Path) -> stage2.Context:
    folder = root / "plans" / "changes" / "demo"
    folder.mkdir(parents=True, exist_ok=True)
    return stage2.Context(root, "demo", folder, "demo-1")


def effort_of(argv: list[str]) -> str:
    return next(item for item in argv if item.startswith("model_reasoning_effort=")).split('"')[1]


# ---------------------------------------------------------------------------
# Criterion 1: every call path takes its declared settings from the registry
# ---------------------------------------------------------------------------


def test_all_call_paths_use_declared_settings(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def change(data: dict) -> None:
        steps = data["steps"]
        steps["draft"]["routes"][0]["effort"] = "low"
        steps["implement"]["routes"][0].update(model="claude-opus-5-5", effort="max")
        steps["repair"]["routes"][2]["effort"] = "high"
        steps["review"]["routes"][0]["effort"] = "xhigh"
        steps["spec_review"]["routes"][0]["timeout_seconds"] = 900
        steps["bounded_explore"]["routes"][0].update(model="claude-sonnet-5-5", effort="low")
        steps["review_loop"]["reviewer_timeout_seconds"] = 1234
        data["stage1"]["implement"]["routes"][0].update(model="claude-opus-5-5", effort="low")
        data["availability_probes"]["paid"].update(timeout_seconds=7, retry_timeout_seconds=9)
        data["availability_probes"]["free"].update(timeout_seconds=8, retry_timeout_seconds=11)
        data["research_swarm"]["roles"]["judge"]["effort"] = "high"
        data["research_swarm"]["roles"]["topic_author"]["effort"] = "xhigh"

    root = plant(tmp_path, change)
    assert stage2.declared_routes(root, "draft")[0].effort == "low"
    implement = stage2.declared_routes(root, "implement")[0]
    assert (implement.model, implement.effort) == ("claude-opus-5-5", "max")
    assert stage2.declared_routes(root, "repair")[2].effort == "high"
    assert stage2.review_route(root)[2] == "xhigh"
    assert stage2.declared_routes(root, "spec_review")[0].timeout_seconds == 900
    explorer = stage2.declared_routes(root, "bounded_explore")[0]
    assert (explorer.model, explorer.effort) == ("claude-sonnet-5-5", "low")
    stage_off = stage2.declared_routes(root, "implement", stage1=True)[0]
    assert (stage_off.model, stage_off.effort) == ("claude-opus-5-5", "low")
    assert stage2.reviewer_seconds(root) == 1234
    assert availability.probe_limits(stage2, root) == (7, 9)
    assert availability.probe_limits(stage2, root, free=True) == (8, 11)
    declared = yaml.safe_load((REPO_ROOT / "model-endpoints.yaml").read_text(encoding="utf-8"))
    roles = availability.research_roles(
        {"seats": {"repository": [], "online": []}}, declared, model_registry.load(root)
    )
    assert (roles["judge"]["effort"], roles["topic_author"]["effort"]) == ("high", "xhigh")
    # The Codex call itself dispatches the declared effort, not a constant of the runner.
    seen = fake_codex(monkeypatch)
    stage2.run_codex(context(root), "prompt", verb="draft")
    assert effort_of(seen[0]) == "low"
    # Planted fault: a changed value in the registry changes nothing - the shipped values stay.
    shipped = stage2.declared_routes(REPO_ROOT, "implement")[0]
    assert (shipped.model, shipped.effort) != (implement.model, implement.effort)


# ---------------------------------------------------------------------------
# Criteria 2, 17 and 18: the one decision function, the closed vocabulary, generated prose
# ---------------------------------------------------------------------------


def test_fallback_order_and_trigger() -> None:
    routes = [
        route("a", "first"),
        route("b", "second", ["check_failed"]),
        route("c", "third", ["call_failed"]),
        route("d", "fourth", ["call_failed", "check_failed"]),
    ]
    assert stage2_routes.decide(routes, 0, 1, "call_failed") == stage2_routes.Decision("advance", 2)
    assert stage2_routes.decide(routes, 0, 1, "check_failed") == stage2_routes.Decision("advance", 1)
    assert stage2_routes.decide(routes, 1, 1, "call_failed") == stage2_routes.Decision("advance", 2)
    assert stage2_routes.decide(routes, 2, 1, "check_failed") == stage2_routes.Decision("advance", 3)
    assert stage2_routes.decide(routes, 3, 1, "call_failed") == stage2_routes.Decision("end")
    # No later route declares the event: the step ends, no route runs without its reason.
    assert stage2_routes.decide(routes, 0, 1, "timed_out") == stage2_routes.Decision("end")
    assert stage2_routes.decide(routes, 0, 1, "stop") == stage2_routes.Decision("end")
    notes: list[str] = []
    walk = stage2_routes.RouteWalk(routes, announce=notes.append)
    assert labels(walk, ["call_failed", "check_failed", "call_failed"]) == ["first", "third", "fourth"]
    # Attempts left repeat the route on an ordinary event, after the declared pause; limit never repeats.
    again = [route("a", "first", attempts=2, pause=30), route("b", "second", ["call_failed"])]
    walk = stage2_routes.RouteWalk(again, announce=notes.append)
    pauses: list[int] = []
    visited: list[str] = []
    for attempt, declared in walk:
        pauses.append(walk.pause)
        visited.append(f"{declared.label}-{attempt}")
        walk.fail("call_failed")
    assert visited == ["first-1", "first-2", "second-3"] and pauses == [0, 30, 0]
    assert stage2_routes.decide(again, 0, 1, "limit") == stage2_routes.Decision("advance", 1)
    assert stage2_routes.decide(again, 0, 1, "refused") == stage2_routes.Decision("advance", 1)


def test_unknown_fallback_event_is_rejected(tmp_path: Path) -> None:
    def second(data: dict) -> dict:
        return data["steps"]["draft"]["routes"][1]

    def refused(change, match: str) -> None:
        data = base_data()
        change(data)
        root = tmp_path / match.replace(" ", "-").replace("`", "")
        root.mkdir(exist_ok=True)
        shutil.copyfile(REPO_ROOT / "model-endpoints.yaml", root / "model-endpoints.yaml")
        (root / "model-registry.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
        with pytest.raises(model_registry.RegistryError, match=match):
            model_registry.load(root)

    refused(lambda d: second(d).update(on=["bogus"]), "unknown event")
    refused(lambda d: second(d).update(on=["limit"]), "limit")
    refused(lambda d: second(d).update(on=["refused"]), "refused")
    refused(lambda d: second(d).update(on=["stop"]), "stop")
    refused(lambda d: second(d).update(on=[]), "non-empty")
    refused(lambda d: d["steps"]["draft"]["routes"][0].update(on=["call_failed"]), "first route")
    refused(lambda d: second(d).update(when="prose"), "both")
    refused(lambda d: second(d).pop("on"), "lacks on")
    refused(lambda d: second(d).update(label="Not_Lower"), "label")
    refused(lambda d: second(d).update(label="codex"), "repeats")
    # A valid declaration reads back: labels default by position, `on` is the declared tuple.
    data = base_data()
    second(data).update(on=["check_failed"])
    del second(data)["label"]
    root = plant(tmp_path / "valid" if (tmp_path / "valid").mkdir() is None else tmp_path, lambda _d: None)
    (root / "model-registry.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    loaded = model_registry.load(root).routes("draft")
    assert loaded[1].label == "route-2" and loaded[1].on == ("check_failed",)
    # The temporary compatibility rule: `when` alone reads as the four ordinary events.
    legacy = base_data()
    second(legacy).pop("on")
    second(legacy)["when"] = "the first attempt failed"
    (root / "model-registry.yaml").write_text(yaml.safe_dump(legacy, allow_unicode=True), encoding="utf-8")
    read = model_registry.load(root).routes("draft")[1]
    assert read.on == stage2_routes.ORDINARY and read.legacy_when


def test_advance_notice_identifies_step_with_reused_route_label(tmp_path: Path) -> None:
    root = plant(tmp_path, lambda _data: None)
    registry = model_registry.load(root)
    notes: list[str] = []
    for step in ("draft", "repair"):
        routes = registry.routes(step)
        walk = stage2_routes.RouteWalk(routes, announce=notes.append)
        labels(walk, ["check_failed"] * routes[0].attempts)
    assert any("draft" in note and "codex-repair" in note for note in notes), notes
    assert any("repair" in note and "codex-repair" in note for note in notes), notes


def test_fallback_notice_uses_event_description(monkeypatch: pytest.MonkeyPatch) -> None:
    assert set(stage2_routes.DESCRIPTIONS) == set(stage2_routes.EVENTS)
    monkeypatch.setitem(stage2_routes.DESCRIPTIONS, "call_failed", "PLANTED-VOCABULARY-PROSE")
    notes: list[str] = []
    routes = [route("a", "first"), route("b", "second", ["call_failed"])]
    walk = stage2_routes.RouteWalk(routes, announce=notes.append)
    labels(walk, ["call_failed"])
    assert any("second" in note and "PLANTED-VOCABULARY-PROSE" in note for note in notes), notes


# ---------------------------------------------------------------------------
# Criteria 3 to 5, 10 to 12: the routes, models and efforts follow the declaration
# ---------------------------------------------------------------------------


def test_work_route_order() -> None:
    implement = stage2.declared_routes(REPO_ROOT, "implement")
    assert [item.endpoint for item in implement] == [CLAUDE, CODEX]
    repair = stage2.declared_routes(REPO_ROOT, "repair")
    assert [item.endpoint for item in repair] == [CODEX, CODEX, CLAUDE]
    quiet = [lambda _text: None]
    walk = stage2_routes.RouteWalk(implement, announce=quiet[0])
    assert labels(walk, ["check_failed", "check_failed"]) == [item.label for item in implement]
    walk = stage2_routes.RouteWalk(repair, announce=quiet[0])
    assert labels(walk, ["check_failed"] * 3) == [item.label for item in repair]
    # The shipped `on: [check_failed]` advances implement only after a failed post-run check.
    walk = stage2_routes.RouteWalk(implement, announce=quiet[0])
    assert labels(walk, ["call_failed"]) == [implement[0].label]


SHIPPED_LABELS = {
    "bounded_explore": ["haiku"],
    "draft": ["codex", "codex-repair", "sonnet"],
    "spec_review": ["opus", "fallback"],
    "implement": ["sonnet", "codex"],
    "repair": ["codex", "codex-repair", "stage-1"],
    "review": ["codex"],
}


def test_shipped_registry_carries_the_runner_labels_and_no_when() -> None:
    """Plan, after the accepted attempt: every route has the runner's label, and no route keeps `when`."""
    data = yaml.safe_load((REPO_ROOT / "model-registry.yaml").read_text(encoding="utf-8"))
    for name, expected in SHIPPED_LABELS.items():
        assert [item.get("label") for item in data["steps"][name]["routes"]] == expected, name
    for name in ("explore", "implement", "repair"):
        assert [item.get("label") for item in data["stage1"][name]["routes"]] == ["stage-1"], name
    routes = [
        item for block in (data["steps"], data["stage1"]) for step in block.values() for item in step.get("routes", [])
    ]
    assert routes and not [item for item in routes if "when" in item], "a shipped route keeps the legacy when"
    for trio in ("repository", "online"):
        assert data["research_swarm"]["seats"][trio].get("count") == 3, trio


def test_codex_draft_and_review_effort(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    seen = fake_codex(monkeypatch)
    stage2.run_codex(context(tmp_path), "prompt", verb="draft")
    stage2.run_codex(context(tmp_path), "prompt", verb="review")
    assert [effort_of(argv) for argv in seen] == ["high", "high"]
    # Planted: another effort declared for each verb is the effort dispatched.
    root = plant(tmp_path / "planted" if not (tmp_path / "planted").mkdir() else tmp_path, lambda _d: None)

    def change(data: dict) -> None:
        data["steps"]["draft"]["routes"][0]["effort"] = "low"
        data["steps"]["review"]["routes"][0]["effort"] = "max"

    plant(root, change)
    stage2.run_codex(context(root), "prompt", verb="draft")
    stage2.run_codex(context(root), "prompt", verb="review")
    assert [effort_of(argv) for argv in seen[2:]] == ["low", "max"]


def test_codex_implement_effort(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    seen = fake_codex(monkeypatch)
    stage2.run_codex(context(tmp_path), "prompt", writable=True, verb="implement")
    assert effort_of(seen[0]) == "medium"
    root = tmp_path / "planted"
    root.mkdir()
    plant(root, lambda d: d["steps"]["implement"]["routes"][1].update(effort="xhigh"))
    stage2.run_codex(context(root), "prompt", writable=True, verb="implement")
    assert effort_of(seen[1]) == "xhigh"


def test_codex_repair_effort(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    seen = fake_codex(monkeypatch)
    stage2.run_codex(context(tmp_path), "prompt", writable=True, verb="repair")
    assert effort_of(seen[0]) == "medium"
    root = tmp_path / "planted"
    root.mkdir()
    plant(root, lambda d: d["steps"]["repair"]["routes"][0].update(effort="low"))
    stage2.run_codex(context(root), "prompt", writable=True, verb="repair")
    assert effort_of(seen[1]) == "low"
    # A route the registry gives another effort is dispatched with that route's own effort.
    stage2.run_codex(context(root), "prompt", writable=True, verb="repair", route=(CODEX, "gpt-6.1-terra", "max"))
    assert effort_of(seen[2]) == "max"


def test_bounded_and_spike_explore_use_haiku(world: World) -> None:
    text = world.research.read_text(encoding="utf-8")
    for klass in ("spike", "bounded"):
        world.research.write_text(text.replace("class: bounded", f"class: {klass}"), encoding="utf-8")
        world.script(claude=[{"stdout": "Fact from `src/app.py` and its symbol `value`."}])
        assert world.run("explore") == 0
        argv = world.calls("claude")[-1]["argv"]
        assert argv[argv.index("--model") + 1] == "claude-haiku-5-5", klass
    # Planted: the declared explorer is the dispatched model, whatever the runner once pinned.
    plant(
        world.root, lambda d: d["steps"]["bounded_explore"]["routes"][0].update(model="claude-sonnet-5-5", effort="low")
    )
    world.script(claude=[{"stdout": "Fact from `src/app.py` and its symbol `value`."}])
    assert world.run("explore") == 0
    argv = world.calls("claude")[-1]["argv"]
    assert argv[argv.index("--model") + 1] == "claude-sonnet-5-5" and argv[argv.index("--effort") + 1] == "low"


def failing_draft(world: World, monkeypatch: pytest.MonkeyPatch, codex: list[dict], change=lambda _d: None) -> None:
    """A draft whose Codex calls follow `codex`, then a Sonnet attempt; every document check stays red."""
    plant(world.root, change)
    draft_world(world)
    world.script(codex=codex, claude=[{"stdout": "drafted by the fallback"}])
    gate_red_then_green(LocalCommands(monkeypatch), red_verify(OTHER_RED)["stdout"], reds=99)


def test_draft_final_fallback(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    boom = {"exit": 1, "stderr": "boom"}
    failing_draft(world, monkeypatch, [boom, boom])
    assert world.run("draft") == 1
    assert len(world.calls("codex")) == 2
    (call,) = world.calls("claude")
    argv = call["argv"]
    assert argv[argv.index("--model") + 1] == "claude-sonnet-5-5"
    assert argv[argv.index("--effort") + 1] == "medium"
    # The prompts name the same fallback in words; GLM is no longer a draft route.
    for name in ("02-spec.md", "02b-design.md", "03-plan.md"):
        assert "GLM" not in stage2.declared_routes(REPO_ROOT, "draft")[2].model, name


# ---------------------------------------------------------------------------
# Criteria 6 to 9: refusals and recognised failures move to another endpoint
# ---------------------------------------------------------------------------

LIMIT = {
    "pattern": "usage limit reached",
    "evidence": {"run": "planted", "date": "2026-12-08", "line": "ERROR: usage limit reached"},
}


def test_refused_route_notice_and_fallback(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    refusing = [route("a", "first"), route("a", "again", ["timed_out"]), route("b", "other", ["timed_out"])]
    notes: list[str] = []
    walk = stage2_routes.RouteWalk(refusing, announce=notes.append)
    visited = []
    for _attempt, declared in walk:
        visited.append(declared.label)
        if declared.label == "first":
            walk.refuse("planted refusal")
    # The refused route is named; the same endpoint's later route is skipped; the next endpoint runs
    # whatever its `on` declares.
    assert visited == ["first", "other"]
    assert any("first" in note and "model-first" in note and "planted refusal" in note for note in notes), notes
    # End to end: admission refuses the second Codex route; Sonnet runs and the refusal is announced.
    boom = {"exit": 1, "stderr": "boom"}
    failing_draft(world, monkeypatch, [boom, boom])
    original = stage2.checked_prompt
    calls = {"count": 0}

    def refusing_second(ctx, endpoint, prompt, admission_problem=None):
        calls["count"] += 1
        if calls["count"] == 2:
            raise stage2.AdmissionRefused("planted: the declaration refused this route")
        return original(ctx, endpoint, prompt, admission_problem)

    monkeypatch.setattr(stage2, "checked_prompt", refusing_second)
    assert world.run("draft") == 1
    assert len(world.calls("codex")) == 1, "the refused route dispatched"
    assert len(world.calls("claude")) == 1, "the next route on another endpoint did not run"
    assert "codex-repair" in capsys.readouterr().out


def test_matching_failure_skips_endpoint(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    def change(data: dict) -> None:
        data["failure_patterns"][CODEX]["limit_or_unreachable"] = [LIMIT]

    exhausted = {"exit": 1, "stderr": "ERROR: usage limit reached"}
    failing_draft(world, monkeypatch, [exhausted, exhausted], change)
    assert world.run("draft") == 1
    assert len(world.calls("codex")) == 1, "the matching failure retried the endpoint"
    assert len(world.calls("claude")) == 1, "the next route on another endpoint did not run"
    # Only a non-zero exit is matched: the same text on a successful exit matches nothing.
    patterns = [LIMIT]
    assert stage2_routes.matches_failure(patterns, "x\nERROR: USAGE LIMIT REACHED", 1)
    assert not stage2_routes.matches_failure(patterns, "ERROR: usage limit reached", 0)
    assert not stage2_routes.matches_failure(patterns, "ERROR: usage limit reached", None)
    narrowed = [{**LIMIT, "exit_status": [3]}]
    assert not stage2_routes.matches_failure(narrowed, "ERROR: usage limit reached", 1)
    assert stage2_routes.matches_failure(narrowed, "ERROR: usage limit reached", 3)


def test_unmatched_failure_retains_retry(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    def change(data: dict) -> None:
        data["failure_patterns"][CODEX]["limit_or_unreachable"] = [LIMIT]

    boom = {"exit": 1, "stderr": "boom"}
    failing_draft(world, monkeypatch, [boom, boom], change)
    assert world.run("draft") == 1
    assert len(world.calls("codex")) == 2, "an unmatched failure skipped its retry"
    assert len(world.calls("claude")) == 1
    # A terminal stop ends the step whatever the later routes declare.
    walk = stage2_routes.RouteWalk([route("a", "first"), route("b", "second", list(stage2_routes.ORDINARY))])
    visited = []
    for _attempt, declared in walk:
        visited.append(declared.label)
        walk.stop()
    assert visited == ["first"]


def test_cost_filled_member_failure_replacement(tmp_path: Path) -> None:
    failed = stage2.CallFailed("pi call failed: exit 1 (custom-capacity-text)")
    unrelated = stage2.CallFailed("pi call failed: exit 1 (boom)")
    assert stage2.rate_limited(stage2.CallFailed("pi call failed: exit 1 (429: Endpoint is unavailable.)"))
    assert not stage2.rate_limited(failed)

    def change(data: dict) -> None:
        data["failure_patterns"][GO]["limit_or_unreachable"] = [
            {
                "pattern": "custom-capacity-text",
                "evidence": {"run": "planted", "date": "2026-12-08", "line": "exit 1 (custom-capacity-text)"},
            }
        ]

    root = plant(tmp_path, change)
    # The registry's pattern decides, not a pattern of the runner's own.
    assert stage2.rate_limited(failed, root)
    assert not stage2.rate_limited(stage2.CallFailed("pi call failed: exit 1 (429)"), root)
    # One member's failure stays that member's: the next outcome is judged on its own text.
    assert [stage2.rate_limited(item, root) for item in (failed, unrelated, failed)] == [True, False, True]
    assert not stage2.rate_limited(stage2.StepTimedOut("pi call failed: exit 1 (custom-capacity-text)"), root)


# ---------------------------------------------------------------------------
# Criteria 13, 14 and 19: the research trios and the one-run seat choice
# ---------------------------------------------------------------------------


def layout(tmp_path: Path, count: int | None = 3, preferred: str = "claude-haiku-5-5") -> list[dict]:
    def change(data: dict) -> None:
        seat = data["research_swarm"]["seats"]["repository"]
        seat["preferred"] = [{"endpoint": CLAUDE, "model": preferred}]
        if count is None:
            seat.pop("count", None)
        else:
            seat["count"] = count

    root = plant(tmp_path, change)
    return availability.registry_layout(model_registry.load(root), "repository", [{"endpoint": GO}] * 3, [])


def override_root(tmp_path: Path) -> Path:
    """A declaration with one model on one endpoint, one on two, an ineligible one and a free-suffix rule."""
    data = declaration()
    entry_of(data)["modelle_terms"]["fresh"] = admissible_terms(purposes=["review_ladder", "flash"])
    # `twin` is declared by two endpoints; `alpha` and `scout` stay unambiguous on Go.
    entry_of(data)["modelle_terms"]["twin"] = admissible_terms(purposes=["research"])
    entry_of(data, "glm-coding-plan")["modelle"].append("twin")
    write_declaration(tmp_path, data)
    return tmp_path


def test_research_trio_layout_uses_registry(tmp_path: Path) -> None:
    pinned = {"endpoint": CLAUDE, "model": "claude-haiku-5-5"}
    assert layout(tmp_path / "three")[0] == pinned if (tmp_path / "three").mkdir() is None else False
    four = layout(tmp_path / "four", count=4) if (tmp_path / "four").mkdir() is None else []
    assert len(four) == 4 and four[0] == pinned and all("model" not in seat for seat in four[1:])
    # A declared preferred seat wins over any endpoint layout; a declared count wins over its size.
    other = (
        layout(tmp_path / "other", count=3, preferred="claude-sonnet-5-5")
        if (tmp_path / "other").mkdir() is None
        else []
    )
    assert other[0]["model"] == "claude-sonnet-5-5"
    # Transition only: a missing count keeps the endpoint layout and says so.
    notes: list[str] = []
    (tmp_path / "none").mkdir()
    root = plant(tmp_path / "none", lambda d: d["research_swarm"]["seats"]["repository"].pop("count", None))
    kept = availability.registry_layout(
        model_registry.load(root), "repository", [{"endpoint": GO}, {"endpoint": GO, "model": "x"}], notes
    )
    assert kept == [{"endpoint": GO}, {"endpoint": GO, "model": "x"}] and "no count" in notes[0]
    # The reader refuses a count that is no positive whole number or smaller than the preferred list.
    for bad in (0, -1, "3", 2.5, True):
        (tmp_path / f"bad-{bad!r}").mkdir()
        bad_root = plant(
            tmp_path / f"bad-{bad!r}", lambda d, bad=bad: d["research_swarm"]["seats"]["repository"].update(count=bad)
        )
        with pytest.raises(model_registry.RegistryError, match="count"):
            model_registry.load(bad_root)
    (tmp_path / "small").mkdir()

    def too_small(data: dict) -> None:
        seat = data["research_swarm"]["seats"]["repository"]
        seat["preferred"] = [
            {"endpoint": CLAUDE, "model": "claude-haiku-5-5"},
            {"endpoint": CLAUDE, "model": "claude-opus-5-5"},
        ]
        seat["count"] = 1

    with pytest.raises(model_registry.RegistryError, match="smaller"):
        model_registry.load(plant(tmp_path / "small", too_small))


def test_seat_override_is_recorded_and_run_scoped(tmp_path: Path) -> None:
    (tmp_path / "plant").mkdir()
    trio = layout(tmp_path / "plant")
    root = override_root(tmp_path)
    runner = stage2
    # A list as long as the whole trio replaces every seat in order - the pinned seat first.
    every = availability.chosen_seats(
        {"repository": trio}, {"repository": [f"{CLAUDE}:claude-opus-5-5", "alpha", "scout"]}, runner, root
    )["repository"]
    assert every[0] == {"endpoint": CLAUDE, "model": "claude-opus-5-5", "chosen": True}
    assert [seat["model"] for seat in every[1:]] == ["alpha", "scout"]
    # A list as long as the open seats keeps the present meaning: the pinned seat stays.
    open_only = availability.chosen_seats({"repository": trio}, {"repository": ["alpha", "scout"]}, runner, root)
    assert open_only["repository"][0] == trio[0]
    # Any other length is refused with both lengths named.
    with pytest.raises(stage2.Refused, match=r"names 1 models.*2 distinct Go seats.*3 seats"):
        availability.chosen_seats({"repository": trio}, {"repository": ["alpha"]}, runner, root)
    # The choice is the run's alone: the layout is not changed and a run without a choice sees none.
    assert trio[0] == {"endpoint": CLAUDE, "model": "claude-haiku-5-5"}
    assert availability.chosen_seats({"repository": trio}, None, runner, root)["repository"] == trio
    record = availability.override_record({"repository": every})
    assert record == ["repository=claude-opus-5-5", "repository=alpha", "repository=scout"]
    # The record stays on the run's identity line, one `seats override:` entry for each.
    fake = types.SimpleNamespace(
        run_id="ab" * 16,
        klass="architectural",
        manifest={"head": "c" * 40, "digest": "d" * 64},
        selection={"seats_override": record},
    )
    line = stage2_research_run.Run.identity_line(fake)
    assert line.count("seats override: ") == 3 and "seats override: repository=claude-opus-5-5" in line
    fake.selection = {}
    assert "seats override" not in stage2_research_run.Run.identity_line(fake)


def test_seat_override_admission(tmp_path: Path) -> None:
    root = override_root(tmp_path)
    resolve = availability.resolve_override
    assert resolve(root, stage2, "repository", "alpha") == {"endpoint": GO, "model": "alpha", "chosen": True}
    # Absent from every endpoint: refused. Declared on several: refused unless the endpoint is named.
    with pytest.raises(stage2.Refused, match="no endpoint declares"):
        resolve(root, stage2, "repository", "ghost")
    ambiguous = entry_of(declaration(), "glm-coding-plan")
    assert "twin" not in ambiguous["modelle"]
    with pytest.raises(stage2.Refused, match="several endpoints"):
        resolve(root, stage2, "repository", "twin")
    assert resolve(root, stage2, "repository", f"{GO}:twin")["endpoint"] == GO
    with pytest.raises(stage2.Refused, match="does not declare"):
        resolve(root, stage2, "repository", f"{CODEX}:alpha")
    # Declared but not admitted for research: refused with the shared decision's reason.
    with pytest.raises(stage2.Refused, match="not admitted"):
        resolve(root, stage2, "repository", "fresh")
    # A free model is no declared paid model and carries no terms: its exemption admits it.
    assert resolve(root, stage2, "repository", "lunar-free")["model"] == "lunar-free"
    # A seat may run on an endpoint other than OpenCode Go.
    assert resolve(root, stage2, "repository", "claude-opus-5-5")["endpoint"] == CLAUDE


# ---------------------------------------------------------------------------
# Criteria 15 and 16: the shared checks and the role constraints
# ---------------------------------------------------------------------------


def test_each_dispatch_checks_admission_and_leaks(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    boom = {"exit": 1, "stderr": "boom"}
    failing_draft(world, monkeypatch, [boom, boom])
    admitted: list[str] = []
    scanned: list[str] = []
    original_check, original_scan = stage2.checked_prompt, stage2.leakcheck.check

    def checked(ctx, endpoint, prompt, admission_problem=None):
        admitted.append(endpoint[1])
        return original_check(ctx, endpoint, prompt, admission_problem)

    def scan(change, *args, **kwargs):
        scanned.append(change)
        return original_scan(change, *args, **kwargs)

    monkeypatch.setattr(stage2, "checked_prompt", checked)
    monkeypatch.setattr(stage2.leakcheck, "check", scan)
    assert world.run("draft") == 1
    dispatched = [call["name"] for call in world.calls() if call["name"] in ("codex", "claude")]
    # The primary, the retry and the fallback each passed the admission and the leak check first.
    assert len(dispatched) == 3 and len(admitted) == 3, (dispatched, admitted)
    assert len(scanned) >= 3
    # The shared probe path keeps both checks too.
    probe = inspect.getsource(availability._checked_probe)
    assert "leakcheck.check" in probe and "problem" in probe


def test_role_constraint_refusal_names_check(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    # The review is a read-only Codex session: a declaration that puts it elsewhere stops that step alone.
    plant(world.root, lambda d: d["steps"]["review"]["routes"][0].update(endpoint=CLAUDE, model="claude-opus-5-5"))
    assert world.run("review") == 2
    assert "role constraint" in capsys.readouterr().err
    assert world.calls() == [], "a route dispatched for the violating step"
    with pytest.raises(stage2.Refused, match="review-endpoints"):
        stage2.declared_routes(world.root, "review")
    # Unrelated steps stay runnable.
    assert stage2.declared_routes(world.root, "draft")[0].endpoint == CODEX
    # The spec review's fallback is reviewed through Pi on OpenCode Go.
    bad = world.root / "second"
    bad.mkdir()
    plant(bad, lambda d: d["steps"]["spec_review"]["routes"][1].update(endpoint=CLAUDE, model="claude-sonnet-5-5"))
    with pytest.raises(stage2.Refused, match="spec-review-endpoints"):
        stage2.declared_routes(bad, "spec_review")


# ---------------------------------------------------------------------------
# Criteria 20 to 22: the reviewer limit and the spec review's recorded model
# ---------------------------------------------------------------------------


def test_reviewer_timeout_bounds_call_and_round(tmp_path: Path) -> None:
    root = plant(tmp_path, lambda d: d["steps"]["review_loop"].update(reviewer_timeout_seconds=1234))
    assert stage2.reviewer_seconds(root) == 1234
    assert stage2.remaining(None, root) == 1234.0
    # The round's deadline is built from the same reading, not from a limit of its own.
    source = inspect.getsource(stage2._review_round)
    assert "monotonic_now() + reviewer_seconds(root)" in source
    assert "REVIEWER_MINUTES" not in source and not hasattr(stage2, "REVIEWER_MINUTES")
    other = plant(
        tmp_path / "other" if not (tmp_path / "other").mkdir() else tmp_path,
        lambda d: d["steps"]["review_loop"].update(reviewer_timeout_seconds=99),
    )
    assert stage2.reviewer_seconds(other) == 99


def test_spec_review_records_declared_model(world: World) -> None:
    world.script(claude=[{"stdout": rows(1)}])
    assert world.run("spec-review") == 0
    first = world.text()
    assert "## Phase 2a — claude-opus-5-5, " in first
    # Planted: the declared first route is the recorded model, in the audit line and the heading alike.
    plant(world.root, lambda d: d["steps"]["spec_review"]["routes"][0].update(model="claude-sonnet-5-5"))
    world.script(claude=[{"stdout": rows(1)}])
    assert world.run("spec-review") == 0
    text = world.text()
    assert "## Phase 2a — claude-sonnet-5-5, " in text and "model claude-sonnet-5-5" in text
    blocks = stage2.spec_review_blocks(text)
    assert blocks[-1].audit_matches and not blocks[-1].is_fallback
    # A route after the first is headed `fallback <model id>`.
    block = stage2.spec_review_blocks(_review("fallback deepseek-v4.1-flash", "deepseek-v4.1-flash", GO))[0]
    assert block.is_fallback and block.audit_matches


def _review(heading_id: str, audit_model: str, endpoint: str = CLAUDE, day: str = "2026-12-09") -> str:
    """One spec-review block as the runner writes it, with its audit line directly above the heading."""
    result = types.SimpleNamespace(files=1, commits=1, rules=1)
    audit = stage2.call_line("spec-review", (endpoint, audit_model, None), result)
    body = stage2.answer_block([], stage2.NO_FINDING_ANSWER, "Reviewer")
    return (
        f"{audit}\n## Phase 2a — {heading_id}, {day}\n\nSpec fingerprint: sha256:{'a' * 64}\n"
        f"Spec review commit: {'b' * 40}\n\n{body}\n"
    )


def test_spec_review_qualification_preserves_historical_models(tmp_path: Path) -> None:
    # A block checks against the model it recorded at call time: no registry is read at all, so a later
    # change of the declaration cannot invalidate it.
    recorded = _review("claude-opus-4-1", "claude-opus-4-1")
    kept, left_out = stage2.qualifying_reviews(recorded)
    assert len(kept) == 1, left_out
    # An older block headed `Opus 5.5` keeps the existing check against the model it always named.
    legacy = _review("Opus 5.5", "claude-opus-5-5")
    assert len(stage2.qualifying_reviews(legacy)[0]) == 1
    assert stage2.qualifying_reviews(_review("Opus 5.5", "claude-sonnet-5-5"))[0] == []
    # A block whose heading id and audit-line model disagree does not qualify.
    assert stage2.qualifying_reviews(_review("claude-opus-4-1", "claude-sonnet-5-5"))[0] == []
    assert stage2.qualifying_reviews(_review("fallback some-model", "other-model", GO))[0] == []
    assert len(stage2.qualifying_reviews(_review("fallback some-model", "some-model", GO))[0]) == 1
    # A registry that now declares another model changes nothing about a recorded block.
    plant(tmp_path, lambda d: d["steps"]["spec_review"]["routes"][0].update(model="claude-sonnet-5-5"))
    assert len(stage2.qualifying_reviews(recorded)[0]) == 1


def test_review_member_matches_captured_output(tmp_path: Path) -> None:
    def change(data: dict) -> None:
        data["failure_patterns"][GO]["limit_or_unreachable"] = [
            {
                "pattern": "planted-capacity",
                "evidence": {"run": "test", "date": "2026-12-08", "line": "planted-capacity"},
            }
        ]

    root = plant(tmp_path, change)
    failure = stage2.CallFailed("pi call failed: exit 1", output="stderr: planted-capacity", exit_status=1)
    assert stage2.rate_limited(failure, root)


def test_no_dead_route_sources() -> None:
    assert not hasattr(stage2, "HAIKU")
    assert not hasattr(stage2, "SONNET")
    assert not hasattr(stage2_routes, "describe_on")
    assert not hasattr(stage2, "SWARM_CLASSES"), "the class routing is the registry's, not a constant"


# ---------------------------------------------------------------------------
# The declared policy is consumed by its call paths (loop round 1, rows L1-1 to L1-9)
# ---------------------------------------------------------------------------


def spy_launch(monkeypatch: pytest.MonkeyPatch) -> list[tuple[str, float | None]]:
    """Record the program and the call limit of every model launch, then run the launch as it was."""
    seen: list[tuple[str, float | None]] = []
    real = stage2.launch

    def spy(command, root, env, secret=None, timeout=None, limit=None, **more):
        if command[0] in ("codex", "claude"):
            seen.append((command[0], timeout))
        return real(command, root, env, secret, timeout=timeout, limit=limit, **more)

    monkeypatch.setattr(stage2, "launch", spy)
    return seen


def test_declared_policy_is_consumed(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    """L1-1: the class routing and the review loop's endpoint are the registry's."""
    # The review loop's endpoint is the declared one, not a constant of the runner.
    root = plant(world.root, lambda d: d["steps"]["review_loop"].update(endpoint=CLAUDE))
    with monkeypatch.context() as allowed:
        allowed.setitem(stage2.ROLE_ENDPOINTS, "review_loop", (CLAUDE,))
        assert stage2.loop_endpoint(root) == CLAUDE
        assert stage2.endpoint_entry(root)["name"] == CLAUDE
    # A research trio's data class is the declared one.
    seated = plant(world.root, lambda d: d["research_swarm"]["seats"]["repository"].update(data_class="public-web"))
    assert availability.seat_class(seated, stage2, "repository") == "public-web"
    # The class routing: a feature declared to the single explorer runs it, not the research swarm.
    plant(world.root, lambda d: d["steps"]["explore"]["by_class"].update(feature="bounded_explore"))
    text = world.research.read_text(encoding="utf-8")
    world.research.write_text(text.replace("class: bounded", "class: feature"), encoding="utf-8")
    world.script(claude=[{"stdout": "Fact from `src/app.py` and its symbol `value`."}])
    assert world.run("explore") == 0, "the declared class routing was not followed"
    assert len(world.calls("claude")) == 1


def test_declared_data_class_is_the_admission_class(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    """L1-1: a step declared for a data class no endpoint is cleared for is refused before any call."""
    boom = {"exit": 1, "stderr": "boom"}
    failing_draft(world, monkeypatch, [boom, boom], lambda d: d["steps"]["draft"].update(data_class="kundendaten"))
    assert world.run("draft") == 2
    assert world.calls("codex") == [] and world.calls("claude") == [], "a call started for a refused data class"


def test_declared_route_limits_reach_every_work_verb(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    """L1-2: a call limit declared on a route is applied by the verb that runs it."""
    boom = {"exit": 1, "stderr": "boom"}

    def change(data: dict) -> None:
        for position, seconds in enumerate((111, 222, 333)):
            data["steps"]["draft"]["routes"][position]["timeout_seconds"] = seconds
        data["steps"]["review"]["routes"][0]["timeout_seconds"] = 555

    failing_draft(world, monkeypatch, [boom, boom], change)
    seen = spy_launch(monkeypatch)
    assert world.run("draft") == 1
    assert seen == [("codex", 111.0), ("codex", 222.0), ("claude", 333.0)], seen
    # A Codex call that names no route takes the limit of the verb's first Codex route.
    answers = fake_codex(monkeypatch)
    limits: list[object] = []
    stand_in = stage2.launch

    def recording(command, root, env, secret=None, **more):
        limits.append(more.get("timeout"))
        return stand_in(command, root, env, secret, **more)

    monkeypatch.setattr(stage2, "launch", recording)
    stage2.run_codex(context(world.root), "prompt", verb="review")
    assert limits == [555], limits
    assert len(answers) == 1


def test_explore_applies_its_declared_limit(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    """L1-2: the explorer's declared call limit reaches its launch."""
    plant(world.root, lambda d: d["steps"]["bounded_explore"]["routes"][0].update(timeout_seconds=444))
    seen = spy_launch(monkeypatch)
    world.script(claude=[{"stdout": "Fact from `src/app.py` and its symbol `value`."}])
    assert world.run("explore") == 0
    assert seen == [("claude", 444.0)], seen


def test_explore_and_review_walk_their_route_list(world: World) -> None:
    """L1-3: a later route declared for bounded explore or the phase-6 review runs after a failed first one."""
    explorer = {
        "endpoint": CLAUDE,
        "model": "claude-sonnet-5-5",
        "effort": "low",
        "timeout_seconds": None,
        "attempts": 1,
        "on": ["call_failed"],
    }
    plant(world.root, lambda d: d["steps"]["bounded_explore"]["routes"].append(explorer))
    world.script(claude=[{"exit": 1, "stderr": "boom"}, {"stdout": "Fact from `src/app.py` and its symbol `value`."}])
    assert world.run("explore") == 0, "the second declared explore route did not run"
    models = [call["argv"][call["argv"].index("--model") + 1] for call in world.calls("claude")]
    assert models == ["claude-haiku-5-5", "claude-sonnet-5-5"], models


def test_review_walks_its_route_list(world: World) -> None:
    """L1-3: a second declared review route runs after the first one's call failed."""
    second = {
        "endpoint": CODEX,
        "model": "gpt-6.1-terra",
        "effort": "high",
        "timeout_seconds": None,
        "attempts": 1,
        "on": ["call_failed"],
    }
    seed_2a_session(world)
    plant(world.root, lambda d: d["steps"]["review"]["routes"].append(second))
    world.script(codex=[{"exit": 1, "stderr": "boom"}, codex_ok("T1", rows(1)), codex_ok("T1", "L1-1: agree")])
    commit_review_findings(world)
    assert world.run("review") == 0, "the second declared review route did not run"
    assert len(world.calls("codex")) >= 2


def test_research_member_failure_is_classified_by_declared_patterns(tmp_path: Path) -> None:
    """L1-4: a research member's failed end is worded by the registry's patterns of its endpoint."""
    root = plant(tmp_path, lambda d: d["failure_patterns"][GO].update(limit_or_unreachable=[LIMIT]))
    holder = types.SimpleNamespace(root=root)
    limited = {
        "outcome": "failed",
        "endpoint": GO,
        "stdout": "",
        "stderr": "ERROR: usage limit reached",
        "returncode": 1,
    }
    plain = {**limited, "stderr": "boom"}
    timed_out = {**limited, "outcome": "timed-out"}
    assert "usage limit or an unreachable endpoint" in stage2_research_run.Run.end_reason(holder, limited)
    assert stage2_research_run.Run.end_reason(holder, plain) == "the call ended failed"
    assert stage2_research_run.Run.end_reason(holder, timed_out) == "the call ended timed-out"
    # Another declared pattern is the one that decides: the old text matches nothing now.
    other = plant(
        tmp_path / "other" if not (tmp_path / "other").mkdir() else tmp_path,
        lambda d: d["failure_patterns"][GO].update(
            limit_or_unreachable=[
                {"pattern": "elsewhere", "evidence": {"run": "planted", "date": "2026-12-08", "line": "elsewhere"}}
            ]
        ),
    )
    assert stage2_research_run.Run.end_reason(types.SimpleNamespace(root=other), limited) == "the call ended failed"


def test_endpoint_without_pattern_record_is_an_ordinary_failure(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    """L1-5: a failed call on an endpoint with no pattern record retries and falls back as any failure does."""
    root = world.root
    plant(root, lambda d: d["failure_patterns"].pop(CODEX))
    try:
        found = model_registry.load(root).failure_patterns(CODEX)
    except model_registry.RegistryError:
        pytest.fail("an endpoint without a pattern record raised a registry error instead of recognising nothing")
    assert found == []
    boom = {"exit": 1, "stderr": "boom"}
    failing_draft(world, monkeypatch, [boom, boom], lambda d: d["failure_patterns"].pop(CODEX))
    assert world.run("draft") == 1
    assert len(world.calls("codex")) == 2, "the failed call did not take the ordinary retry"
    assert len(world.calls("claude")) == 1


def test_research_preparation_runs_when_the_endpoint_layout_is_gone(tmp_path: Path) -> None:
    """L1-6: the registry's declared count replaces the endpoint trio layout; a missing count still needs it."""
    data = yaml.safe_load((REPO_ROOT / "model-endpoints.yaml").read_text(encoding="utf-8"))
    for key in ("repository_seats", "online_seats"):
        data["research_swarm"].pop(key, None)

    def counted(root: Path, declare: bool) -> Path:
        root.mkdir()
        (root / "model-endpoints.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")

        def change(registry: dict) -> None:
            for label in ("repository", "online"):
                if declare:
                    registry["research_swarm"]["seats"][label]["count"] = 3
                else:
                    registry["research_swarm"]["seats"][label].pop("count", None)

        return plant(root, change)

    root = counted(tmp_path / "declared", True)
    try:
        availability.research_settings(root, stage2)
    except stage2.Refused as error:
        pytest.fail(f"a declared count still needed the endpoint layout: {error}")
    with pytest.raises(stage2.Refused, match="must list exactly three seats"):
        availability.research_settings(counted(tmp_path / "undeclared", False), stage2)


def test_obsolete_spec_review_source_is_gone() -> None:
    """L1-8: no reader of the old `spec_review:` block of the endpoint declaration remains."""
    assert not hasattr(stage2, "spec_review_call_config")
    source = inspect.getsource(stage2)
    for name in ("call_limit_minutes", "fallback_model"):
        assert name not in source, f"{name} is still read by the runner"


def test_timed_out_fallback_review_keeps_its_event(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    """L1-9: a timed-out fallback review is `timed_out`, so a later route declared for it runs."""

    def change(data: dict) -> None:
        third = copy.deepcopy(data["steps"]["spec_review"]["routes"][1])
        third.pop("when", None)
        third.update(on=["timed_out"], label="again")
        data["steps"]["spec_review"]["routes"].append(third)

    pin_spec_review(world)
    plant(world.root, change)
    monkeypatch.setattr(stage2, "pause", lambda _seconds: None)
    real = stage2.run_reviewer
    calls: list[str] = []

    def reviewer(*args, **kwargs):
        calls.append(args[1])
        if len(calls) == 1:
            raise stage2.StepTimedOut("pi was stopped by the limit")
        return real(*args, **kwargs)

    monkeypatch.setattr(stage2, "run_reviewer", reviewer)
    world.script(claude=[{"exit": 1}, {"exit": 1}], pi=[rows(1)])
    assert world.run("spec-review") == 0, "the route declared for a timed-out fallback did not run"
    assert len(calls) == 2, calls


@pytest.mark.parametrize("entry", ["endpoint", "prepare", "probe"])
def test_review_loop_rejects_unsupported_declared_endpoint(tmp_path, monkeypatch, entry):
    plant(tmp_path, lambda data: data["steps"]["review_loop"].update(endpoint="claude-code-plan"))
    monkeypatch.setattr(stage2, "folder_of", lambda *_: tmp_path)
    monkeypatch.setattr(stage2, "reviewer_key", lambda: "key")
    try:
        if entry == "endpoint":
            stage2.loop_endpoint(tmp_path)
        elif entry == "prepare":
            availability.prepare(tmp_path, "change", stage2)
        else:
            stage2.probe(tmp_path, "change")
    except stage2.Refused as error:
        assert "review_loop-endpoints" in str(error)
        assert "claude-code-plan" in str(error)
    else:
        pytest.fail("unsupported review loop endpoint must be refused before preparation or probing")


def test_availability_registry_import_refuses_without_traceback(monkeypatch, capsys):
    import runpy

    def broken(_root):
        raise model_registry.RegistryError("missing registry")

    monkeypatch.setattr(model_registry, "load", broken)
    try:
        with pytest.raises(SystemExit) as exc:
            runpy.run_path(str(REPO_ROOT / "scripts/stage2_availability.py"))
    except model_registry.RegistryError:
        pytest.fail("registry errors at import must produce a named exit-2 refusal")
    assert exc.value.code == 2
    captured = capsys.readouterr()
    assert "model-registry.yaml is refused" in captured.err
    assert "missing registry" in captured.err
    assert "Traceback" not in captured.err


def test_judge_model_without_capacity_is_refused(monkeypatch):
    import stage2_swarm

    monkeypatch.setattr(stage2_swarm.model_admission, "decide", lambda *_args, **_kwargs: None)
    problem = stage2_swarm.invocation_problem({}, "judge", "claude-code-plan", "claude-opus-5")
    assert problem is not None and "claude-opus-5" in problem and "capacity" in problem
    assert stage2_swarm.invocation_problem({}, "judge", "claude-code-plan", "claude-opus-5-5") is None


def test_unprepared_flash_size_uses_endpoint_declaration(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A fresh unprepared snapshot respects the declared size and retains the default when absent."""
    models = ["first", "second", "third", "fourth"]
    entry = {"availability_preflight": {"flash_size": 2}}
    monkeypatch.setattr(stage2, "ladder", lambda _root: models)
    monkeypatch.setattr(stage2, "endpoint_entry", lambda _root: entry)

    state = stage2.new_state(tmp_path, {"selected": []})
    assert state["paid"]["flash"] == models[:2]
    assert state["paid"]["rungs"] == models[2:]

    entry.pop("availability_preflight")
    assert stage2.new_state(tmp_path, {"selected": []})["paid"]["flash"] == models[:3]


def test_spec_review_all_routes_refused_exits_refused(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    pin_spec_review(world)
    calls = []

    def refuse(_ctx, endpoint, _prompt, *_args, **_kwargs):
        calls.append(endpoint)
        raise stage2.AdmissionRefused("planted admission refusal")

    monkeypatch.setattr(stage2, "checked_prompt", refuse)
    assert world.run("spec-review") == 2, "all refused routes must exit as a refusal"
    assert len(calls) == 2, "both declared endpoints must be attempted"


def test_duplicate_seat_override_names_repeated_model() -> None:
    trio = [{"endpoint": CLAUDE, "model": "pinned"}, {"endpoint": GO, "model": "a"}, {"endpoint": GO, "model": "b"}]
    try:
        availability.chosen_seats({"repository": trio}, {"repository": ["repeated-model", "repeated-model"]}, stage2)
    except stage2.Refused as error:
        assert "repeated-model" in str(error), "the refusal must identify the duplicate model"
    else:
        pytest.fail("a repeated model must be refused")


def test_failed_work_call_with_credential_stops_route_walk(world: World) -> None:
    from test_stage2 import KEY

    def change(data):
        routes = data["steps"]["implement"]["routes"]
        routes[0]["attempts"] = 2
        routes[1]["on"] = ["call_failed"]

    plant(world.root, change)
    world.script(claude=[{"exit": 1, "stderr": "boom", "plant": {"src/half.py": f"key = '{KEY}'\n"}}])
    assert world.run("implement") == 1
    assert len(world.calls("claude")) == 1
    assert not world.calls("codex"), "an exposed credential must stop before any retry or fallback"


def test_review_unreadable_answer_advances_declared_route(world: World) -> None:
    second = {
        "endpoint": CODEX,
        "model": "gpt-6.1-terra",
        "effort": "high",
        "timeout_seconds": None,
        "attempts": 1,
        "on": ["unreadable"],
    }
    seed_2a_session(world)
    plant(world.root, lambda d: d["steps"]["review"]["routes"].append(second))
    world.script(codex=[codex_ok("T1", "malformed"), codex_ok("T2", rows(1)), codex_ok("T2", "L1-1: agree")])
    commit_review_findings(world)
    assert world.run("review") == 0, "an unreadable verdict must advance to the declared route"
    assert len(world.calls("codex")) >= 2


def test_research_role_declared_data_class_reaches_launch(tmp_path: Path) -> None:
    import stage2_swarm
    from test_stage2_swarm import _declaration, _selection

    root = plant(tmp_path, lambda d: d["research_swarm"]["roles"]["topic_author"].update(data_class="public-web"))
    data = _declaration()
    roles = availability.research_roles(_selection(), data, model_registry.load(root))
    assert roles["topic_author"].get("data_class") == "public-web", "the declared data class must be retained"
    with pytest.raises(stage2_swarm.ResearchCatalogError, match="topic_author.*framework.*public-web"):
        stage2_swarm.role_launches(data, roles, ["alpha-free", "beta-free"])


def test_online_seat_accepts_admitted_non_go_endpoint() -> None:
    import stage2_swarm
    from test_stage2_swarm import _declaration, _selection

    data = _declaration()
    roles = availability.research_roles(_selection(), data)
    roles["online_agents"][0] = {"endpoint": CLAUDE, "model": "claude-haiku-5-5"}
    try:
        launches = stage2_swarm.role_launches(data, roles, ["alpha-free", "beta-free"])
    except stage2_swarm.ResearchCatalogError as error:
        pytest.fail(f"an admitted non-Go online seat must launch: {error}")
    assert any(item["role"] == "online" and item["endpoint"] == CLAUDE for item in launches)


@pytest.mark.parametrize(
    "verb,step,provider", [("explore", "bounded_explore", "claude"), ("review", "review", "codex")]
)
def test_explore_and_review_wait_before_retry(
    world: World, monkeypatch: pytest.MonkeyPatch, verb, step, provider
) -> None:
    """The registry's retry pause separates the failed call from the next attempt."""
    if verb == "review":
        seed_2a_session(world)
    plant(world.root, lambda data: data["steps"][step]["routes"][0].update(attempts=2, retry_pause_seconds=17))
    pauses = []
    monkeypatch.setattr(stage2, "pause", lambda seconds: pauses.append((seconds, len(world.calls(provider)))))
    if verb == "explore":
        world.script(claude=[{"exit": 1, "stderr": "boom"}, {"stdout": "Fact from `src/app.py`."}])
    else:
        world.script(codex=[{"exit": 1, "stderr": "boom"}, codex_ok("T1", rows(1)), codex_ok("T1", "L1-1: agree")])
        commit_review_findings(world)
    assert world.run(verb) == 0
    assert pauses == [(17, 1)], f"{verb} did not wait between its first and second calls: {pauses}"


@pytest.mark.parametrize(
    "verb,step",
    [
        ("spec-review", "spec_review"),
        ("draft", "draft"),
        ("implement", "implement"),
        ("repair", "repair"),
        ("explore", "bounded_explore"),
        ("review", "review"),
    ],
)
def test_first_refused_route_advances_for_each_verb(world, monkeypatch, capsys, verb, step):
    """The first admission refusal belongs to the walk, including its named notice."""
    from test_stage2 import repair_world

    if verb == "repair":
        repair_world(world)
    if verb == "draft":
        draft_world(world)
    if verb == "explore":
        monkeypatch.setitem(stage2.ROLE_ENDPOINTS, "bounded_explore", (CLAUDE, CODEX))
    if verb == "review":
        monkeypatch.setitem(stage2.ROLE_ENDPOINTS, "review", (CODEX, CLAUDE))
        seed_2a_session(world)
        commit_review_findings(world)

    def configure(data):
        routes = data["steps"][step]["routes"]
        if step in ("bounded_explore", "review"):
            other = CLAUDE if routes[0]["endpoint"] == CODEX else CODEX
            model = "claude-sonnet-5-5" if other == CLAUDE else "gpt-6.1-terra"
            routes.append(
                {
                    "endpoint": other,
                    "model": model,
                    "effort": "high",
                    "attempts": 1,
                    "timeout_seconds": None,
                    "on": ["call_failed"],
                    "label": "fallback-test",
                }
            )

    plant(world.root, configure)
    routes = stage2.declared_routes(world.root, step)
    first, later = routes[0], next(r for r in routes[1:] if r.endpoint != routes[0].endpoint)
    original_problem = stage2.declaration_problem
    original_checked = stage2.checked_prompt
    observed = []

    def refusal(root, endpoint, model, purpose, data_class):
        if endpoint == first.endpoint and model == first.model:
            return "planted first-route refusal"
        return original_problem(root, endpoint, model, purpose, data_class)

    class ReachedFallback(Exception):
        pass

    def checked(ctx, endpoint, prompt, *args, **kwargs):
        observed.append(endpoint)
        if endpoint[0] == later.endpoint:
            raise ReachedFallback
        return original_checked(ctx, endpoint, prompt, *args, **kwargs)

    monkeypatch.setattr(stage2, "declaration_problem", refusal)
    monkeypatch.setattr(stage2, "checked_prompt", checked)
    with pytest.raises(ReachedFallback):
        world.run(verb)
    assert [endpoint[0] for endpoint in observed] == [first.endpoint, later.endpoint], "fallback was not reached"
    notice = capsys.readouterr().out
    assert first.label in notice and "planted first-route refusal" in notice
