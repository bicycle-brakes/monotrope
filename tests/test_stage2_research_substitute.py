"""One recorded substitute per required research seat (bead coding-harness-0ysc).

Every case runs the phase-1 swarm in-process against the shared SwarmWorld of
`test_stage2_swarm.py`: stand-ins for Pi and Claude Code, a consumed synthetic
selection, a real state store under a temporary `XDG_STATE_HOME`. A test that
needs substitution extends the selection with a preparation pool (the ordered,
probed models a swap may choose from) and declares the pool models' terms; the
one-swap-per-seat rules then run end to end, resumes included.

Each test comes with its fault: the planted mutation is named in the comment.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import leakcheck  # noqa: E402
import stage2  # noqa: E402
import stage2_availability  # noqa: E402
import stage2_research_limits  # noqa: E402
import stage2_research_run  # noqa: E402
import stage2_research_store  # noqa: E402
import test_stage2_swarm  # noqa: E402
from terms_fixtures import admissible_terms  # noqa: E402
from test_stage2 import world as _world_fixture  # noqa: E402
from test_stage2_research_availability import fx as _fx_fixture  # noqa: E402
from test_stage2_swarm import (  # noqa: E402
    FREE,
    ONLINE_SEATS,
    RECEIPT,
    SwarmWorld,
    manifest_of,
    models,
    online_report,
    repository_report,
    seat_id,
    selection_for,
    status_line,
    with_extra_field,
    with_go_store,
)
from test_stage2_swarm import (  # noqa: E402
    sworld as _sworld_fixture,
)

# Register imported fixtures under pytest names without shadowing helper/test parameters (F811).
globals()["world"] = _world_fixture
globals()["fx"] = _fx_fixture
globals()["sworld"] = _sworld_fixture

SUBSTITUTE_POOL = ["backup-one", "backup-two", "backup-three"]


def declare_models(world: SwarmWorld, names: list[str], *, expiry: dict[str, str] | None = None) -> None:
    """Give the pool models dated admissible terms in the world's declaration."""
    expiry = expiry or {}
    path = world.root / "model-endpoints.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    go = next(entry for entry in data["endpunkte"] if entry["name"] == "opencode-go")
    for name in names:
        go["modelle_terms"][name] = admissible_terms(
            gelesen="2026-10-25", quelle="synthetic substitute terms", valid_until=expiry.get(name, "2099-01-01")
        )
    path.write_text(yaml.safe_dump(data), encoding="utf-8")


def substitute_selection(
    *,
    free: list[str] | None = None,
    online: list[dict] | None = None,
    pool: list[str] | None = SUBSTITUTE_POOL,
    reachable: dict[str, str] | None = None,
) -> dict:
    """The consumed selection plus the ordered probed pool a swap may choose from.

    `reachable` overrides a pool model's preparation state; the default probed
    every pool model reachable (`selected`). The models store names every Go
    seat, free member and pool model, so a substitute's launch finds its
    refreshed definition.
    """
    reachable = reachable or {}
    selection = with_go_store(selection_for(free=free, online=online))
    catalog = dict(selection["catalog"])
    ids = {seat["model"] for role in selection["seats"].values() for seat in role if seat["endpoint"] == "opencode-go"}
    ids |= set((selection.get("free") or {}).get("selected") or [])
    ids |= set(pool or [])
    models_store = {"models": [{"id": i, "api": "openai-completions"} for i in sorted(ids)]}
    catalog["models_store"] = {"opencode-go": models_store}
    prepared = {
        **selection,
        "pool": [{"model": model, "anfragen_5h": 9000 - number} for number, model in enumerate(pool or [])],
        "models": {
            f"opencode-go/{model}": {"state": reachable.get(model, "selected"), "reason": "probe record"}
            for model in pool or []
        },
    }
    if pool:
        prepared["spares"] = {
            "repository": {"trio": "repository", "endpoint": "opencode-go", "model": pool[0]},
            "online": {"trio": "online", "endpoint": "opencode-go", "model": pool[-1]},
        }
    return {**prepared, "catalog": catalog}


def prepared_world(
    world: SwarmWorld,
    *,
    free: list[str] | None = None,
    online: list[dict] | None = None,
    pool: list[str] | None = SUBSTITUTE_POOL,
    reachable: dict[str, str] | None = None,
    declared: list[str] | None = None,
    expiry: dict[str, str] | None = None,
    **overrides: object,
) -> SwarmWorld:
    """A world reset for substitution: pool declared, selection consumed, scenario scripted."""
    world.rewind()
    declare_models(world, declared if declared is not None else list(pool or []), expiry=expiry)
    world.selection = substitute_selection(free=free, online=online, pool=pool, reachable=reachable)
    world.complete(**overrides)
    return world


def store_of(world: SwarmWorld):
    return stage2_research_store.Store(stage2_research_store.research_dir("demo", world.root))


def audit_text(world: SwarmWorld) -> str:
    """research.md plus the evidence sidecar, where the audit lines of a referenced run stand."""
    return test_stage2_swarm.published_text(world)


def calls_between(world: SwarmWorld, before: list[dict]) -> list[dict]:
    """The calls that happened after the recorded snapshot (a resume keeps the log)."""
    return world.calls()[len(before) :]


def swap_records_of(world: SwarmWorld) -> list[dict]:
    swaps = manifest_of(world)["swaps"]
    assert swaps, "no seat swap was recorded"
    return swaps


# ---------------------------------------------------------------------------
# The one substitute per seat and its triggers (criteria 1-6)
# ---------------------------------------------------------------------------


def test_one_swap_across_resume(sworld: SwarmWorld) -> None:
    # Criterion 1, 26. Planted fault: a resumed run assigns a second substitute to the seat
    # (or returns the finished slots to the original model) instead of carrying the one swap.
    prepared_world(
        sworld,
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"exit": 1}, {"stdout": repository_report(3)}],
        },
    )
    assert sworld.run() == 1, "the failed substitute leaves the required topic unsuccessful"
    first = manifest_of(sworld)
    assert len(first["swaps"]) == 1 and first["swaps"][0]["substitute_model"] == "backup-one"
    first_calls = sworld.calls()
    assert sworld.run() == 0, "the carried swap lets the resumed run complete with the same substitute"
    second = manifest_of(sworld)
    assert second["run_id"] != first["run_id"]
    assert second["swaps"] == first["swaps"], "the seat keeps its one recorded substitute"
    late = calls_between(sworld, first_calls)
    assert [c["model"] for c in late if c["kind"] == "repository" and c["topic"] == 3] == ["backup-one"], (
        "the resumed run answers the slot on the substitute, never on the original model again"
    )
    assert not [c for c in late if c["model"] == "backup-two"], "no second substitute was assigned or called"


def test_finder_failure_triggers_swap(sworld: SwarmWorld) -> None:
    # Criterion 2, 13. Planted fault: a failed finder stops the run although an eligible
    # candidate and time remain, or its substitute runs after the finder barrier.
    prepared_world(sworld, **{"finder:None:deepseek-v4.1-flash": [{"exit": 1}]})
    assert sworld.run() == 0, "the failed finder seat continues on its substitute"
    (swap,) = swap_records_of(sworld)
    assert swap["trio"] == "repository" and swap["seat"] == 1
    assert swap["original_model"] == "deepseek-v4.1-flash" and swap["substitute_model"] == "backup-one"
    assert "finder call ended failed" in swap["reason"]
    substitute = [c for c in sworld.calls("finder") if c["model"] == "backup-one"]
    assert len(substitute) == 1, "the substitute answered the finder slot exactly once"
    (merge,) = sworld.calls("merge")
    assert substitute[0]["t0"] < merge["t0"], "the finder substitute ran before the finder barrier"
    assert "backup-one" in merge["prompt"], "the merge consumes the substitute's locator report"


def test_topic_failure_triggers_swap(sworld: SwarmWorld) -> None:
    # Criterion 3. Planted fault: a failed required topic ends without a substitute attempt
    # although an eligible candidate and permitted call time remain.
    prepared_world(sworld, **{"repository:5:mimo-v2.6-pro": [{"exit": 1}]})
    assert sworld.run() == 0, "the failed topic seat continues on its substitute"
    (swap,) = swap_records_of(sworld)
    assert swap["seat"] == 2 and swap["substitute_model"] == "backup-one"
    answered = [m for m in models(sworld, "repository", 5) if m in ("mimo-v2.6-pro", "backup-one")]
    assert answered == ["mimo-v2.6-pro", "backup-one"], "the substitute answered the failed seat's slot"
    assert "backup-two" not in models(sworld, "repository"), "the first eligible candidate was taken"


def test_invalid_topic_corrected_before_swap(sworld: SwarmWorld) -> None:
    # Criterion 4. Planted fault: a successful correction still triggers a swap, or a failed
    # correction with an eligible candidate and time does not.
    prepared_world(
        sworld,
        **{
            "repository:2:deepseek-v4.1-flash": [
                {"stdout": with_extra_field(repository_report(2))},
                {"stdout": repository_report(2)},
            ]
        },
    )
    assert sworld.run() == 0
    assert manifest_of(sworld)["swaps"] == [], "a successful correction needs no substitute"
    assert not [c for c in sworld.calls("repository") if c["model"].startswith("backup-")], (
        "no substitute call followed a successful same-model correction"
    )
    prepared_world(
        sworld,
        **{
            "repository:2:deepseek-v4.1-flash": [
                {"stdout": with_extra_field(repository_report(2))},
                {"exit": 1},
            ],
            "repository:2:backup-one": [{"stdout": repository_report(2)}],
        },
    )
    assert sworld.run() == 0, "the failed correction hands the seat to its one substitute"
    (swap,) = swap_records_of(sworld)
    assert "correction" in swap["reason"], "the swap names the failed correction as its reason"
    correction = [c for c in sworld.calls("repository") if "# Correction request" in c["prompt"]]
    substitute = [c for c in sworld.calls("repository") if c["model"] == "backup-one"]
    assert len(correction) == 1 and len(substitute) == 1
    assert correction[0]["t0"] < substitute[0]["t0"], "the same-model correction preceded the substitution"


def test_substitute_has_no_correction(sworld: SwarmWorld) -> None:
    # Criterion 5, 18. Planted fault: a substitute's invalid report receives a same-model
    # correction, or the run completes despite the unsuccessful required slot.
    prepared_world(
        sworld,
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"stdout": with_extra_field(repository_report(3))}],
        },
    )
    assert sworld.run() == 1, "the invalid substitute report leaves the required slot unsuccessful"
    substitute_calls = [c for c in sworld.calls("repository") if c["model"] == "backup-one"]
    assert len(substitute_calls) == 1, "the substitute answered exactly once"
    assert not any("# Correction request" in c["prompt"] for c in substitute_calls), (
        "a substitute never receives a correction call"
    )
    assert "judge" not in [c["kind"] for c in sworld.calls()]
    assert len(swap_records_of(sworld)) == 1


def test_free_seat_is_not_substituted(sworld: SwarmWorld) -> None:
    # Criterion 6. Planted fault: a free seat's failure starts a substitute or fails the run.
    prepared_world(sworld, free=FREE, **{"online:9:alpha-free": [{"exit": 1}]})
    assert sworld.run() == 0, "a free seat stays best-effort"
    assert manifest_of(sworld)["swaps"] == [], "no substitute was assigned for a free seat"
    for topic in (9, 10, 11):
        assert not [c for c in models(sworld, "online", topic) if c.startswith("backup-")], (
            "a free slot never receives a substitute call"
        )
    assert "best-effort free seats did not finish" in status_line(audit_text(sworld))


# ---------------------------------------------------------------------------
# Preparation spares and candidate selection (criteria 7-10)
# ---------------------------------------------------------------------------


def test_preparation_probes_spare_per_trio(request: pytest.FixtureRequest, capsys) -> None:
    # Criterion 7, S-18. Planted fault: preparation stops before finding a reachable spare,
    # fails to record it, or probes past the first reachable candidate per trio.
    prep = request.getfixturevalue("fx")
    assert prep.prepare() == 0
    out = capsys.readouterr().out
    state = prep.receipt()["state"]
    assert state["spares"] == {
        "repository": {"trio": "repository", "endpoint": "opencode-go", "model": "longcat-2.0"},
        "online": {"trio": "online", "endpoint": "opencode-go", "model": "glm-5.3-flash"},
    }, "each trio carries its designated spare from the shared probe budget"
    probed = prep.probed()
    assert probed.count("glm-5.3-flash") == 1, "the online spare's probe happened once"
    assert "zz-tie-model" not in probed and "mimo-v2.6-pro" not in probed, (
        "the walk stopped at the first reachable spare instead of exhausting the pool"
    )
    assert "Designated spare (repository): opencode-go/longcat-2.0" in out
    assert "Designated spare (online): opencode-go/glm-5.3-flash" in out
    selection = object.__new__(stage2_availability._Selection)
    # The trio's data class comes from the shipped registry (model-registry-routes).
    selection.root, selection.runner = REPO_ROOT, stage2
    selection.pool = [{"model": "one"}, {"model": "two"}]
    selection.go_framework = False
    selection.usable = lambda *_args: True
    probes = []
    selection.reachable = lambda *args: probes.append(args[1]) or False
    assert selection.designate_spare("repository", []) is None
    assert probes == [], "framework-disabled repository spares must not be probed"
    assert selection.designate_spare("online", []) is None
    assert probes == ["one", "two"], "all unreachable candidates are exhausted"
    probes.clear()
    held = [{"endpoint": "opencode-go", "model": name} for name in ("one", "two")]
    assert selection.designate_spare("online", held) is None
    assert probes == [], "a fully held pool has no spare to probe"


def test_selects_next_reachable_pool_candidate(sworld: SwarmWorld) -> None:
    # Criterion 8. Planted fault: selection skips an eligible candidate across the wrap,
    # or picks a model preparation never probed reachable.
    online = [dict(seat) for seat in ONLINE_SEATS]
    online[2] = {"endpoint": "opencode-go", "model": "backup-two"}
    prepared_world(
        sworld,
        online=online,
        pool=["backup-shadow", "backup-one", "backup-two"],
        reachable={"backup-shadow": "unreachable"},
        **{
            "online:9:backup-two": [{"exit": 1}],
            "online:10:backup-two": [{"exit": 1}],
            "online:11:backup-two": [{"exit": 1}],
        },
    )
    assert sworld.run() == 0, "the wrap around the pool reaches the reachable candidate"
    (swap,) = swap_records_of(sworld)
    assert swap["substitute_model"] == "backup-one", (
        "the pool wrapped past the failed model to the first eligible candidate"
    )
    assert not [c for c in sworld.calls("online") if c["model"] == "backup-shadow"], (
        "a model preparation probed unreachable is never selected"
    )
    answered = [m for m in models(sworld, "online", 9) if m.startswith("backup-")]
    assert answered == ["backup-two", "backup-one"], "the substitute answers the failed slot"


def test_selection_excludes_held_assigned_and_failed(sworld: SwarmWorld) -> None:
    # Criterion 9. Planted fault: two simultaneous swaps select the same model, or a held,
    # already assigned or recorded failed model is selected.
    prepared_world(
        sworld,
        **{
            "finder:None:deepseek-v4.1-flash": [{"exit": 1}],
            "finder:None:mimo-v2.6-pro": [{"exit": 1}],
        },
    )
    assert sworld.run() == 0, "both failed finder seats continue on distinct substitutes"
    swaps = swap_records_of(sworld)
    assert sorted(swap["substitute_model"] for swap in swaps) == ["backup-one", "backup-two"], (
        "each seat took the next candidate no other seat of the trio holds and no swap assigned"
    )
    assert {swap["seat"] for swap in swaps} == {1, 2}
    substitute_models = [c["model"] for c in sworld.calls("finder") if c["model"].startswith("backup-")]
    assert sorted(substitute_models) == ["backup-one", "backup-two"]


def test_pinned_and_chosen_seats_can_swap(sworld: SwarmWorld) -> None:
    # Criterion 10. Planted fault: a maintainer-chosen required seat is excluded from
    # substitution solely because it was chosen, or its swap is not recorded.
    sworld.rewind()
    declare_models(sworld, SUBSTITUTE_POOL)
    selection = substitute_selection()
    selection["seats"]["repository"][1] = {**selection["seats"]["repository"][1], "chosen": True}
    sworld.selection = selection
    sworld.complete(**{"repository:2:mimo-v2.6-pro": [{"exit": 1}]})
    assert sworld.run() == 0, "a chosen seat qualifies for the one substitution like any required seat"
    (swap,) = swap_records_of(sworld)
    assert swap["seat"] == 2 and swap["original_model"] == "mimo-v2.6-pro"
    assert swap["substitute_model"] == "backup-one"


# ---------------------------------------------------------------------------
# Slot coverage, scheduling and the ceiling (criteria 11-15)
# ---------------------------------------------------------------------------


def test_swap_applies_to_remaining_slots(sworld: SwarmWorld) -> None:
    # Criterion 11. Planted fault: a remaining slot of the swapped seat runs on the original
    # model again, or an unsuccessful slot of the seat is omitted.
    overrides: dict[str, object] = {}
    for topic in range(1, 9):
        overrides[f"repository:{topic}:deepseek-v4.1-flash"] = [{"exit": 1}]
    prepared_world(sworld, **overrides)
    assert sworld.run() == 0, "the substitute answers every failed slot of the seat"
    (swap,) = swap_records_of(sworld)
    assert swap["substitute_model"] == "backup-one" and swap["seat"] == 1
    for topic in range(1, 9):
        seat_calls = [
            m for m in models(sworld, "repository", topic) if m in ("deepseek-v4.1-flash", "backup-one", "backup-two")
        ]
        assert seat_calls == ["deepseek-v4.1-flash", "backup-one"], (
            f"topic {topic} was answered by the substitute after the original failed"
        )
    assert not [c for c in sworld.calls("repository") if c["model"] == "backup-two"], (
        "the seat's one substitute served all its slots"
    )


def test_substitute_receives_fresh_bounded_allowance(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
    # Criterion 12. Planted fault: the substitute inherits the original's spent allowance,
    # or its allowance exceeds the bound the run deadline less the judge reserve enforces.
    captured: list[dict[str, float]] = []
    real_dispatch = stage2_research_run.dispatch
    actual_allowances = []

    def spy(slots, **kwargs):
        captured.append({slot.slot_id: slot.role_allowance for slot in slots})
        if any(slot.slot_id == "topics-4-2-substitute" for slot in slots):
            kwargs["deadline"] = stage2_research_run.CLOCK() + kwargs["reserve"] + 10
            launcher = kwargs["launcher"]

            def capture_launch(slot, allowance):
                if slot.slot_id == "topics-4-2-substitute":
                    actual_allowances.append(allowance)
                return launcher(slot, allowance)

            kwargs["launcher"] = capture_launch
        return real_dispatch(slots, **kwargs)

    monkeypatch.setattr(stage2_research_run, "dispatch", spy)
    prepared_world(
        sworld,
        **{
            "repository:4:mimo-v2.6-pro": [
                {"stdout": with_extra_field(repository_report(4)), "sleep": 0.05},
                {"exit": 1},
            ],
            "repository:4:backup-one": [{"stdout": repository_report(4)}],
        },
    )
    assert sworld.run() == 0
    topics_limit = stage2_research_limits.load(sworld.root).role_seconds("topics")
    initial = next(batch for batch in captured if "topics-4-2" in batch)
    assert initial["topics-4-2"] == topics_limit
    followup = next(batch for batch in captured if "topics-4-2-substitute" in batch)
    assert followup["topics-4-2-substitute"] == topics_limit, (
        "the substitute received a fresh topic role allowance, not the seat's remainder"
    )
    correction_id = next(slot for batch in captured for slot in batch if slot.endswith("-correction"))
    correction_batch = next(batch for batch in captured if correction_id in batch)
    assert 0.0 < correction_batch[correction_id] < topics_limit, (
        "a correction rides the seat's remaining original allowance, never a fresh one"
    )
    assert actual_allowances and 0 < actual_allowances[0] <= 10 < topics_limit, (
        "the dispatched allowance is capped by the deadline less the judge reserve"
    )


def test_finder_swap_precedes_barrier(sworld: SwarmWorld) -> None:
    # Criterion 13. Planted fault: the finder barrier advances before the substitute finished,
    # so the merge starts without the seat's report.
    prepared_world(sworld, **{"finder:None:deepseek-v4.1-flash": [{"exit": 1}]})
    assert sworld.run() == 0
    substitute = [c for c in sworld.calls("finder") if c["model"] == "backup-one"]
    (merge,) = sworld.calls("merge")
    (sentence,) = sworld.calls("sentence")
    assert len(substitute) == 1
    assert substitute[0]["t0"] + substitute[0]["sleep"] <= merge["t0"], (
        "the finder substitute finished before the merge barrier started"
    )
    assert merge["t0"] < sentence["t0"]
    assert "backup-one" in merge["prompt"]


def test_topic_swap_precedes_free_within_cap(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
    # Criterion 14. Planted fault: a follow-up pass overlaps the initial batch, a substitute
    # yields its queue priority to a free slot, or the provider concurrency exceeds its cap.
    free_steps = [{"stdout": online_report(), "receipts": [RECEIPT], "sleep": 0.05}]
    prepared_world(
        sworld,
        free=FREE,
        **{
            "repository:6:mimo-v2.6-pro": [{"exit": 1}],
            "repository:6:backup-one": [{"stdout": repository_report(6), "sleep": 0.05}],
            "online:9:alpha-free": free_steps,
            "online:10:alpha-free": free_steps,
            "online:11:alpha-free": free_steps,
            "online:9:beta-free": free_steps,
            "online:10:beta-free": free_steps,
            "online:11:beta-free": free_steps,
        },
    )
    assert sworld.run() == 0
    substitute = [c for c in sworld.calls("repository") if c["model"] == "backup-one"]
    assert len(substitute) == 1
    free_calls = [c for c in sworld.calls("online") if c["model"].endswith("-free")]
    assert len(free_calls) == 6, "the free seats researched their topics"
    assert all(c["t0"] + c["sleep"] <= substitute[0]["t0"] for c in free_calls), (
        "the substitute pass started only after the free slots of the initial batch had ended"
    )
    spans = [(c["t0"], c["t0"] + max(c["sleep"], 1e-9)) for c in sworld.calls("online") + substitute]
    peak = max(sum(1 for lo, hi in spans if lo <= start < hi) for start, _ in spans)
    assert peak <= 4, f"the provider queue stayed at four concurrent calls: {peak} overlapped"

    # A failed required online call and an invalid free answer produce a shared follow-up batch.
    sworld.rewind()
    batches = []
    original_run_stage = stage2_research_run.Run.run_stage

    def capture(self, stage, entries, *args, **kwargs):
        if (
            stage == "topics"
            and any(e.get("substitutes") for e in entries)
            and any(e.get("corrects") and not e["required"] for e in entries)
        ):
            batches.append(entries[:])
        return original_run_stage(self, stage, entries, *args, **kwargs)

    monkeypatch.setattr(stage2_research_run.Run, "run_stage", capture)
    prepared_world(
        sworld,
        free=FREE,
        **{
            "online:9:deepseek-v4.1-flash": [{"exit": 1}],
            "online:9:alpha-free": [{"stdout": "invalid"}, {"stdout": online_report(), "receipts": [RECEIPT]}],
        },
    )
    assert sworld.run() == 0
    assert batches, "the substitute and free correction must compete in one batch"
    contenders = [
        e for e in batches[0] if e["topic"] == 9 and (e.get("substitutes") or (e.get("corrects") and not e["required"]))
    ]
    ordered = sorted(contenders, key=lambda e: e["order"])
    assert ordered[0].get("substitutes"), "the substitute has priority over the free correction"

    # On resume, an unfinished carried substitute competes with unfinished free seats
    # in the initial batch too. Its rank must remain the substitute rank.
    prepared_world(
        sworld,
        free=FREE,
        **{
            "online:9:deepseek-v4.1-flash": [{"exit": 1}],
            "online:9:backup-one": [{"exit": 1}, {"stdout": online_report(), "receipts": [RECEIPT]}],
            "online:9:alpha-free": [{"exit": 1}, {"stdout": online_report(), "receipts": [RECEIPT]}],
        },
    )
    assert sworld.run() == 1
    initial_batches = []

    def capture_resume(self, stage, entries, *args, **kwargs):
        if stage == "topics" and any(e.get("substitutes") for e in entries):
            initial_batches.append(entries[:])
        return original_run_stage(self, stage, entries, *args, **kwargs)

    monkeypatch.setattr(stage2_research_run.Run, "run_stage", capture_resume)
    assert sworld.run() == 0
    contenders = [e for e in initial_batches[0] if e["topic"] == 9 and (e.get("substitutes") or not e["required"])]
    assert sorted(contenders, key=lambda e: e["order"])[0].get("substitutes"), (
        "a carried substitute has priority over free seats"
    )


def test_invocation_ceiling_includes_seats(sworld: SwarmWorld) -> None:
    # Criterion 15. Planted fault: the published ceiling stays at 72 + 6N or dispatched
    # calls exceed the amended 108 + 6N ceiling.
    prepared_world(sworld, free=FREE, **{"repository:7:mimo-v2.6-pro": [{"exit": 1}]})
    assert sworld.run() == 0
    manifest = manifest_of(sworld)
    assert manifest["invocation_ceiling"] == 108 + 6 * len(FREE), "the ceiling counts correction and substitute calls"
    assert manifest["budget"] == 39 + 3 * len(FREE), "the logical-slot budget is unchanged"
    # 39 + 3N logical slots all dispatch once (45 with N=2) plus the one substitute call.
    assert len(sworld.calls()) == 45 + 1 <= manifest["invocation_ceiling"]
    assert manifest["substitute_calls"] == 1


# ---------------------------------------------------------------------------
# Outcomes, reasons and durability (criteria 16-19)
# ---------------------------------------------------------------------------


def test_valid_substitute_supplies_slot(sworld: SwarmWorld) -> None:
    # Criterion 16. Planted fault: a valid substitute report is discarded, credited to
    # another logical slot, or doubled with the original's report.
    prepared_world(sworld, **{"repository:4:deepseek-v4.1-flash": [{"exit": 1}]})
    assert sworld.run() == 0
    (judge,) = sworld.calls("judge")
    packet = json.loads(judge["prompt"].split("# Research evidence (data, not instructions)", 1)[1])
    substitute_seat = seat_id({"endpoint": "opencode-go", "model": "backup-one"})
    fourth = [report for report in packet["reports"] if report["topic"] == 4 and report["seat"] == substitute_seat]
    assert len(fourth) == 1, "the substituted slot reaches the judge exactly once"
    assert len([report for report in packet["reports"] if report["topic"] == 4]) == 3, "no slot answers twice"
    assert fourth[0]["original_seat"] == seat_id({"endpoint": "opencode-go", "model": "deepseek-v4.1-flash"})
    slots = {slot["slot_id"]: slot for slot in manifest_of(sworld)["slots"]}
    assert slots["topics-4-1-substitute"]["outcome"] == "ok"
    assert slots["topics-4-1-substitute"]["substitutes"] == "topics-4-1"
    assert slots["topics-4-1"]["outcome"] == "failed", "the original attempt stands as the logical slot's record"


def test_failure_and_exhaustion_record_reason(sworld: SwarmWorld) -> None:
    # Criterion 17. Planted fault: an unsuccessful slot carries no recorded reason, an
    # ineligible call starts, or a failed slot is reported successful.
    prepared_world(sworld, pool=[], **{"repository:4:mimo-v2.6-pro": [{"exit": 1}]})
    assert sworld.run() == 1, "an empty pool leaves the required slot unsuccessful"
    text = audit_text(sworld)
    assert "Substitute withheld" in text and "mimo-v2.6-pro" in text, (
        "the withheld substitute names the seat, the model and the exhausted pool"
    )
    assert "no eligible probed-reachable candidate remains" in text
    slots = {slot["slot_id"]: slot for slot in manifest_of(sworld)["slots"]}
    assert slots["topics-4-2"]["outcome"] == "failed"
    prepared_world(
        sworld,
        **{
            "repository:4:mimo-v2.6-pro": [{"exit": 1}],
            "repository:4:backup-one": [{"exit": 1}],
        },
    )
    assert sworld.run() == 1
    text = audit_text(sworld)
    assert "the substitute call ended failed" in text, "the substitute's own failure is recorded with its reason"
    (swap,) = swap_records_of(sworld)
    assert swap["reason"] == "the call ended failed"
    slots = {slot["slot_id"]: slot for slot in manifest_of(sworld)["slots"]}
    assert slots["topics-4-2-substitute"]["outcome"] == "failed"


def test_failed_required_slot_keeps_run_incomplete(sworld: SwarmWorld) -> None:
    # Criterion 18. Planted fault: a run completes although a required slot stayed
    # unsuccessful after its substitute also failed.
    prepared_world(
        sworld,
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"exit": 1}],
        },
    )
    assert sworld.run() == 1
    text = audit_text(sworld)
    assert "status: incomplete" in status_line(text)
    assert "topics-3-1" in text and "backup-one" in text
    assert "judge" not in [c["kind"] for c in sworld.calls()]


def test_history_records_original_replacement_and_reason(sworld: SwarmWorld) -> None:
    # Criterion 19. Planted fault: the substitute dispatch starts before the durable swap
    # record exists, or the record misses the original, replacement or reason.
    world = prepared_world(sworld, **{"repository:3:deepseek-v4.1-flash": [{"exit": 1}], "judge": [{"exit": 1}]})
    assert sworld.run() == 1, "the judge failure keeps the store uncleared, so the durable record stays readable"
    run_id = manifest_of(world)["run_id"]
    (stored,) = store_of(world).swap_records(run_id)
    assert stored["original_endpoint"] == "opencode-go" and stored["original_model"] == "deepseek-v4.1-flash"
    assert stored["substitute_endpoint"] == "opencode-go" and stored["substitute_model"] == "backup-one"
    assert stored["reason"] and stored["run_id"] == run_id and stored["assigned_at"]
    text = audit_text(world)
    swap_at = text.index("Seat swap")
    launch_at = text.index("Stage-2 call", swap_at)
    assert "backup-one" in text[launch_at : text.index("\n", launch_at)], (
        "the durable swap record and its audit line precede the substitute's dispatch"
    )


# ---------------------------------------------------------------------------
# Resume, identity and attribution (criteria 20-21, 26-28)
# ---------------------------------------------------------------------------


def test_resume_reuses_only_matching_valid_swap(sworld: SwarmWorld) -> None:
    # Criterion 20. Planted fault: a resumed run discards the stored valid substitute result
    # and calls again, or reuses it although it no longer matches the recorded swap.
    prepared_world(
        sworld,
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"stdout": repository_report(3)}],
            "judge": [{"exit": 1}, {"stdout": "AUTO"}],
        },
    )
    assert sworld.run() == 1, "the judge failure keeps the run resumable"
    first = manifest_of(sworld)
    before = sworld.calls()
    assert sworld.run() == 0, "the resumed run reuses the substitute's stored valid result"
    second = manifest_of(sworld)
    late = calls_between(sworld, before)
    assert not [c for c in late if c["kind"] == "repository" and c["topic"] == 3], (
        "the matching stored result was reused without any new call"
    )
    slots = {slot["slot_id"]: slot for slot in second["slots"]}
    assert slots["topics-3-1-substitute"]["reused_from"] is not None
    assert slots["topics-3-1-substitute"]["launched"] is False
    assert second["swaps"] == first["swaps"]


def test_claims_and_scores_credit_substitute(sworld: SwarmWorld) -> None:
    # Criterion 21. Planted fault: the substitute's claims or scores credit the original
    # model, or the report omits the link back to the logical seat.
    prepared_world(sworld, **{"repository:4:deepseek-v4.1-flash": [{"exit": 1}]})
    assert sworld.run() == 0
    (judge,) = sworld.calls("judge")
    packet = json.loads(judge["prompt"].split("# Research evidence (data, not instructions)", 1)[1])
    substitute_seat = seat_id({"endpoint": "opencode-go", "model": "backup-one"})
    original_seat = seat_id({"endpoint": "opencode-go", "model": "deepseek-v4.1-flash"})
    (report,) = [item for item in packet["reports"] if item["topic"] == 4 and item["seat"] == substitute_seat]
    assert report["original_seat"] == original_seat, "the report links back to the logical seat it answers"
    text = audit_text(sworld)
    scores = json.loads(re.findall(r"```research-swarm/v2 reconciliation\n(.*?)\n```", text, re.S)[-1])["scores"]
    (row,) = [item for item in scores if item["topic"] == 4 and item["seat"] == substitute_seat]
    assert row["outcome"] == "ok" and row["supported"]["count"] >= 1


def test_chained_resume_carries_swaps_and_failures(sworld: SwarmWorld) -> None:
    # Criterion 26. Planted fault: a second resume loses the swap or the failed-model
    # history, so an unfinished slot returns to the original model or a failed model.
    prepared_world(
        sworld,
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"exit": 1}, {"exit": 1}, {"stdout": repository_report(3)}],
        },
    )
    assert sworld.run() == 1
    assert sworld.run() == 1, "the second run carries the swap and fails on the substitute again"
    second = manifest_of(sworld)
    second_id = second["run_id"]
    # Run two's own durable store holds the whole chain (run three's success clears it).
    store = store_of(sworld)
    (carried,) = store.swap_records(second_id)
    assert carried["substitute_model"] == "backup-one"
    failed = {record["model"] for record in store.failure_records(second_id)}
    assert failed == {"deepseek-v4.1-flash", "backup-one"}, (
        "the usable resume chain's swap and failure history arrived in the second run's own store"
    )
    before = sworld.calls()
    assert sworld.run() == 0, "the third run carries both records and completes on the substitute"
    assert manifest_of(sworld)["swaps"] == second["swaps"], "the chain reaches the third run unchanged"
    assert models(sworld, "repository", 3)[-1] == "backup-one", "no slot returned to the original model"
    assert not [c for c in calls_between(sworld, before) if c["model"] == "backup-two"], (
        "no second substitute was assigned along the chain"
    )


def test_unusable_resume_resets_history(sworld: SwarmWorld) -> None:
    # Criterion 27. Planted fault: an unusable source keeps the stale swap or failure history,
    # so a fresh run cannot swap or stays excluded from a model its old run failed.
    prepared_world(
        sworld,
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"exit": 1}, {"stdout": repository_report(3)}],
        },
    )
    assert sworld.run() == 1
    agents = sworld.root / "AGENTS.md"
    agents.write_text(agents.read_text(encoding="utf-8") + "\nA resume-unusable edit.\n", encoding="utf-8")
    before = sworld.calls()
    assert sworld.run() == 0, "the fresh run may swap again and complete"
    manifest = manifest_of(sworld)
    assert manifest["resume"]["usable"] is False
    assert any("binding changed" in reason for reason in manifest["resume"]["reasons"])
    late = calls_between(sworld, before)
    seat1_topic3 = [
        c["model"]
        for c in late
        if c["kind"] == "repository" and c["topic"] == 3 and c["model"] in {"deepseek-v4.1-flash", "backup-one"}
    ]
    assert seat1_topic3 == [
        "deepseek-v4.1-flash",
        "backup-one",
    ], "the fresh run re-attempted the original and then assigned a fresh substitute"
    (swap,) = manifest["swaps"]
    assert swap["run_id"] == manifest["run_id"], "the fresh swap belongs to the new run, not to the stale history"


def test_resume_collision_refused_before_dispatch(sworld: SwarmWorld) -> None:
    # Criterion 28. Planted fault: a persisted swap that gives two seats of one trio the same
    # model dispatches, or the refusal does not name the collision.
    prepared_world(
        sworld,
        **{
            "repository:3:mimo-v2.6-pro": [{"exit": 1}],
            "repository:3:backup-one": [{"stdout": repository_report(3)}],
            "judge": [{"exit": 1}, {"stdout": "AUTO"}],
        },
    )
    assert sworld.run() == 1
    run_id = manifest_of(sworld)["run_id"]
    store = store_of(sworld)
    (swap,) = store.swap_records(run_id)
    twin = {**swap, "seat": 1, "original_model": "deepseek-v4.1-flash"}
    store.write_swaps(run_id, [swap, twin])
    before = sworld.calls()
    assert sworld.run() == 1, "the colliding resume is refused"
    assert calls_between(sworld, before) == [], "no call started before the collision check"
    status_lines = [line for line in audit_text(sworld).splitlines() if "status:" in line]
    text = status_lines[-1]
    assert "resume swap collision" in text and "repository" in text and "backup-one" in text


# ---------------------------------------------------------------------------
# Dispatch checks, refusals and the leak barrier (criteria 22-25)
# ---------------------------------------------------------------------------


def test_dispatch_checks_admission_terms_and_leaks(sworld: SwarmWorld) -> None:
    # Criterion 22. Planted fault: a substitute call starts without its admission and terms
    # check, or its prompt skips the leak check.
    prepared_world(
        sworld,
        pool=["termsless-model", "backup-one"],
        declared=["backup-one"],
        **{"repository:5:mimo-v2.6-pro": [{"exit": 1}]},
    )
    assert sworld.run() == 0, "the refused candidate is skipped and the eligible one serves the seat"
    assert not [c for c in sworld.calls("repository") if c["model"] == "termsless-model"], (
        "no call reached the model whose data terms are not admitted"
    )
    text = audit_text(sworld)
    assert "Substitute candidate refused" in text and "termsless-model" in text
    substitute = [c for c in sworld.calls("repository") if c["model"] == "backup-one"]
    assert len(substitute) == 1
    gate_lines = [line for line in text.splitlines() if "backup-one" in line and "Stage-2 call" in line]
    assert gate_lines and "leak check clean" in gate_lines[0], (
        "the substitute's prompt passed the leak check before its dispatch"
    )


def test_rejected_candidate_does_not_consume_swap(sworld: SwarmWorld) -> None:
    # Criterion 23. Planted fault: a rejected candidate consumes the seat's swap, its refusal
    # lacks a reason, or an eligible next candidate is prevented.
    prepared_world(
        sworld,
        pool=["termsless-model", "backup-one", "backup-two"],
        declared=["backup-one", "backup-two"],
        **{"repository:5:mimo-v2.6-pro": [{"exit": 1}]},
    )
    assert sworld.run() == 0
    manifest = manifest_of(sworld)
    (swap,) = manifest["swaps"]
    assert swap["substitute_model"] == "backup-one", "the seat's swap went to the first eligible candidate"
    (refusal,) = manifest["swap_refusals"]
    assert refusal["model"] == "termsless-model" and refusal["reason"], "the refusal is recorded with its reason"
    assert refusal["seat"] == swap["seat"], "the refusal and the swap concern the same seat"
    assert len(manifest["swaps"]) == 1, "the refused candidate did not consume the seat's one swap"


def test_leak_block_stops_run(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
    # Criterion 24. Planted fault: a BLOCK verdict falls back to the next candidate or the
    # run continues instead of stopping with exit 2.
    prepared_world(
        sworld,
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"stdout": repository_report(3)}],
        },
    )
    real_gate = stage2_research_run.Run.gate
    real_check = leakcheck.check
    checking_substitute = False
    blocked_calls = []

    def gate(run, slot):
        nonlocal checking_substitute
        checking_substitute = run.entries[slot.slot_id].get("substitutes") is not None
        try:
            return real_gate(run, slot)
        finally:
            checking_substitute = False

    def blocked(name, denylist, root=None, prompt_texts=(), **kwargs):
        if checking_substitute:
            blocked_calls.append(True)
            verdict = leakcheck.Verdict()
            verdict.block("the substitute's prompt hit the planted rule", "a leak must stop the run")
            return leakcheck.Result(verdict, files=1, commits=1, rules=1)
        return real_check(name, denylist, root, prompt_texts, **kwargs)

    monkeypatch.setattr(stage2_research_run.Run, "gate", gate)
    monkeypatch.setattr(leakcheck, "check", blocked)
    assert sworld.run() == 2, "a BLOCK verdict stops the whole run with exit 2"
    assert blocked_calls, "the substitute reached the leak check"
    assert not [c for c in sworld.calls("repository") if c["model"] == "backup-one"], (
        "the blocked substitute call never started"
    )
    assert not [c for c in sworld.calls("repository") if c["model"] == "backup-two"], (
        "no fallback candidate was tried after the BLOCK"
    )
    assert "leak check" in status_line(audit_text(sworld))


def test_expired_persisted_substitute_fails_without_reswap(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
    # Criterion 25. Planted fault: an expired persisted substitute is re-dispatched, or a
    # second substitute is assigned for its unfinished slots.
    prepared_world(
        sworld,
        expiry={"backup-one": "2098-06-01"},
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"exit": 1}, {"stdout": repository_report(3)}],
        },
    )
    assert sworld.run() == 1, "run one ends incomplete with its recorded swap, so the store stays a usable source"
    # Pin the terms clock past backup-one's declared expiry; every other model stays valid
    # until 2099-01-01, so exactly this persisted substitute expires.
    monkeypatch.setattr(stage2, "terms_today", lambda: dt.date(2098, 6, 2))
    before = sworld.calls()
    assert sworld.run() == 1, "the resumed run carries the swap, finds it expired and fails the slot"
    text = audit_text(sworld)
    assert "Persisted substitute expired" in text and "backup-one" in text
    late = calls_between(sworld, before)
    assert not [c for c in late if c["model"].startswith("backup-")], (
        "no call reached the expired substitute or a second candidate"
    )
    assert not [c for c in late if c["kind"] == "repository" and c["topic"] == 3], (
        "the expired slot was lifted before dispatch; the original model never ran it again"
    )
    manifest = manifest_of(sworld)
    assert len(manifest["swaps"]) == 1, "the expired seat kept its one swap"
    slots = {slot["slot_id"]: slot for slot in manifest["slots"]}
    assert slots["finders-0-1"]["outcome"] == "ok"
    assert slots["topics-3-1"]["outcome"] == "cancelled"
    assert slots["topics-3-1"]["substitutes"] is None
    assert "status: incomplete" in status_line(text)


def test_failed_and_invalid_slots_both_reach_substitute(sworld: SwarmWorld) -> None:
    prepared_world(
        sworld,
        **{
            "repository:2:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:deepseek-v4.1-flash": [{"stdout": with_extra_field(repository_report(3))}],
        },
    )
    assert sworld.run() == 0
    assert "backup-one" in models(sworld, "repository", 2)
    assert "backup-one" in models(sworld, "repository", 3)


def test_resume_preserves_corrected_slot_after_seat_swap(sworld: SwarmWorld) -> None:
    prepared_world(
        sworld,
        **{
            "repository:2:deepseek-v4.1-flash": [
                {"stdout": with_extra_field(repository_report(2))},
                {"stdout": repository_report(2)},
            ],
            "repository:3:deepseek-v4.1-flash": [{"stdout": with_extra_field(repository_report(3))}, {"exit": 1}],
            "repository:3:backup-one": [{"exit": 1}, {"stdout": repository_report(3)}],
        },
    )
    assert sworld.run() == 1
    assert models(sworld, "repository", 2).count("deepseek-v4.1-flash") == 2
    before = sworld.calls()
    assert sworld.run() == 0
    assert not [
        c
        for c in calls_between(sworld, before)
        if c["kind"] == "repository" and c["topic"] == 2 and c["model"] in ("deepseek-v4.1-flash", "backup-one")
    ]


def test_midrun_expiry_stops_later_substitute_calls(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
    prepared_world(sworld, **{"finder:None:deepseek-v4.1-flash": [{"exit": 1}]})
    original = stage2_research_run.Run.substitute_admission_problem
    checks = []

    def expires(run, model, trio):
        if model == "backup-one":
            checks.append(model)
            if len(checks) > 2:
                return "terms expired"
        return original(run, model, trio)

    monkeypatch.setattr(stage2_research_run.Run, "substitute_admission_problem", expires)
    assert sworld.run() == 1
    assert len(checks) > 2
    assert len([c for c in sworld.calls() if c.get("model") == "backup-one"]) == 1
    assert not [c for c in sworld.calls() if c.get("model") == "backup-two"]


def test_aborted_resumed_swap_keeps_not_started_budget(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
    prepared_world(
        sworld, **{"repository:3:deepseek-v4.1-flash": [{"exit": 1}], "repository:3:backup-one": [{"exit": 1}]}
    )
    assert sworld.run() == 1
    original = stage2_research_run.Run.run_stage

    def abort(self, stage, *args, **kwargs):
        if stage == "topics":
            raise stage2_research_run.Stop("test abort before dispatch", 1)
        return original(self, stage, *args, **kwargs)

    monkeypatch.setattr(stage2_research_run.Run, "run_stage", abort)
    assert sworld.run() == 1
    manifest = manifest_of(sworld)
    slots = {slot["slot_id"]: slot for slot in manifest["slots"]}
    assert len(slots) >= manifest["budget"]
    assert slots["topics-3-1"]["outcome"] == "not-started"


def test_resume_collision_does_not_poison_next_resume(sworld: SwarmWorld) -> None:
    prepared_world(sworld, **{"repository:3:mimo-v2.6-pro": [{"exit": 1}], "judge": [{"exit": 1}, {"stdout": "AUTO"}]})
    assert sworld.run() == 1
    store = store_of(sworld)
    (swap,) = store.swap_records(manifest_of(sworld)["run_id"])
    store.write_swaps(
        manifest_of(sworld)["run_id"], [swap, {**swap, "seat": 1, "original_model": "deepseek-v4.1-flash"}]
    )
    assert sworld.run() == 1
    assert len(store.swap_records(manifest_of(sworld)["run_id"])) == 2
    before = sworld.calls()
    assert sworld.run() == 1
    assert calls_between(sworld, before) == [], "the collision remains refused before dispatch"


def test_finders_substitute_slot_id_and_expired_store_durability(
    sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch
) -> None:
    run = object.__new__(stage2_research_run.Run)
    run.entries = {"finders-0-1-substitute": {}}
    assert run.substitute_slot_id("finders-0-1").startswith("finders-substitute-sha256-")
    prepared_world(
        sworld,
        expiry={"backup-one": "2098-06-01"},
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"exit": 1}],
        },
    )
    assert sworld.run() == 1
    monkeypatch.setattr(stage2, "terms_today", lambda: dt.date(2098, 6, 2))
    assert sworld.run() == 1
    records, _ = store_of(sworld).slot_records(manifest_of(sworld)["run_id"])
    assert records["topics-3-1"]["outcome"] == "cancelled"


def test_resumed_swapped_seat_routes_invalid_ok_result_to_substitute(sworld: SwarmWorld) -> None:
    prepared_world(
        sworld,
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "judge": [{"exit": 1}, {"stdout": "AUTO"}],
        },
    )
    assert sworld.run() == 1
    run_id = manifest_of(sworld)["run_id"]
    store = store_of(sworld)
    path = store.directory / run_id / "topics-4-1.result.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    record["stdout"] = "invalid report"
    record.pop("sha256")
    store.write_result(run_id, "topics-4-1", record)
    before = sworld.calls()
    assert sworld.run() == 0
    calls = [c["model"] for c in calls_between(sworld, before) if c["kind"] == "repository" and c["topic"] == 4]
    assert calls == ["backup-one"], "invalid stored success must be rerun on the recorded substitute"


def test_exhausted_swap_records_failed_model_across_resume(sworld: SwarmWorld) -> None:
    prepared_world(
        sworld,
        pool=["deepseek-v4.1-flash"],
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:4:mimo-v2.6-pro": [{"exit": 1}, {"exit": 1}],
        },
    )
    assert sworld.run() == 1
    first_id = manifest_of(sworld)["run_id"]
    failed = {record["model"] for record in store_of(sworld).failure_records(first_id)}
    assert "deepseek-v4.1-flash" in failed, "exhaustion must persist the failed original model"
    assert sworld.run() == 1
    second_id = manifest_of(sworld)["run_id"]
    failed = {record["model"] for record in store_of(sworld).failure_records(second_id)}
    assert "deepseek-v4.1-flash" in failed, "usable resume must carry the failure"
    assert not manifest_of(sworld)["swaps"], "a failed model cannot become another seat's substitute"


def test_interrupted_resume_before_history_persist_keeps_carried_swaps(sworld: SwarmWorld, monkeypatch) -> None:
    prepared_world(
        sworld,
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"exit": 1}],
        },
    )
    assert sworld.run() == 1
    store = store_of(sworld)
    first = store.runs()[-1]["run_id"]
    swaps, failures = store.swap_records(first), store.failure_records(first)
    start = stage2_research_store.Store.start_run

    def interrupted(self, *args, **kwargs):
        start(self, *args, **kwargs)
        raise RuntimeError("interrupted immediately after run creation")

    with monkeypatch.context() as patch:
        patch.setattr(stage2_research_store.Store, "start_run", interrupted)
        with pytest.raises(RuntimeError, match="interrupted immediately"):
            sworld.run()
    latest = store.runs()[-1]["run_id"]
    assert latest != first
    assert store.swap_records(latest) == swaps, "a newly usable run retains inherited swaps"
    assert store.failure_records(latest) == failures, "a newly usable run retains inherited failures"


def test_carried_swap_attributes_original_seat_from_swap_record(sworld: SwarmWorld) -> None:
    prepared_world(
        sworld,
        **{
            "repository:3:deepseek-v4.1-flash": [{"exit": 1}],
            "repository:3:backup-one": [{"exit": 1}, {"stdout": repository_report(3)}],
        },
    )
    assert sworld.run() == 1
    sworld.selection["seats"]["repository"][0] = {"endpoint": "opencode-go", "model": "backup-three"}
    assert sworld.run() == 0
    (judge,) = sworld.calls("judge")
    packet = json.loads(judge["prompt"].split("# Research evidence (data, not instructions)", 1)[1])
    substitute = seat_id({"endpoint": "opencode-go", "model": "backup-one"})
    (report,) = [item for item in packet["reports"] if item["topic"] == 3 and item["seat"] == substitute]
    assert report["original_seat"] == seat_id({"endpoint": "opencode-go", "model": "deepseek-v4.1-flash"}), (
        "a carried substitute links to the original recorded when the swap was assigned"
    )
