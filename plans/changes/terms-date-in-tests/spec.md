---
title: "Spec — terms-date-in-tests"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-r5nb
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, tests]
class: bounded
appetite: 2
adr_files: []
---

# Spec — terms-date-in-tests

Tests that need model admission do not age into failure when real data terms expire (bead coding-harness-r5nb). Research: `research.md`. Decisions: `decisions.md`.

## Problem

The research records a measurement on 2026-12-14: three swarm tests failed with the terms date set to 2026-12-15 after a real model's terms expired; the explorer did not reproduce it. The swarm fixture replaces terms for its usual seats, but three tests select another model after that replacement, leaving its real expiry in use. The research did not establish whether other tests share this dependency.

## Acceptance criteria

1. When a test needs a model admitted, its result does not depend on a real expiry date in `model-endpoints.yaml`.
   *Refuted by:* Moving a real expiry earlier changes that test's admission result while its controlled test date and other inputs stay fixed.
2. When a swarm test selects a model whose terms still come from the real declaration, a guard test fails.
   *Refuted by:* Restoring the real terms of a selected model in the test fixture leaves the guard green.
3. When the tests that read the real declaration run with the terms date after every real expiry, they pass without weakening tests that deliberately check expiry boundaries.
   *Refuted by:* An applicable test fails because real terms expired, or an expiry-boundary test loses its before, on, or after expiry assertion.
4. When a test checks the real declaration itself, its checks remain independent of today's date.
   *Refuted by:* Advancing only today's date changes the result of a declaration-content check.

## Non-goals

- Renew real model terms, alter admission or change production clocks.
- Remove or weaken expiry-boundary coverage, or replace checks of the real declaration with synthetic data.
- Change test purposes unrelated to terms expiry.

## Protected areas

Production scripts, `model-endpoints.yaml`, and the admission rule in `docs/adr/0022-paid-model-terms-expire.md` remain untouched: the fault is in test dependencies, not the rule.

## Definition of Done

- `make verify` green, and the controlled future-date run in `plan.md` passes.
- This spec, `plan.md` and the changed tests move in the same pull request; no ADR.
- The pull request's file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes bead `coding-harness-r5nb` and its last commit carries `Closes-Bead: coding-harness-r5nb`.
- Special run: record the future-date run and its commit in the pull request.

## Open decisions

[DETAIL] The phase 4 appetite is two hours including repairs: this bounded test-only investigation needs time to check the unclosed set of readers, and the limit is reversible.

[DETAIL] Use a controlled terms date after the latest real expiry but before the synthetic baseline expires, computed from the declaration at verification time: this exposes real-date dependencies without aging the synthetic fixture.

[DETAIL] F1-1, F2-5: criterion 1 means reading A: a test that needs a model admitted takes that model's terms from `admissible_terms` (or another synthetic record); pinning the terms date while still admitting a real record does not satisfy it, because the real `valid_until` can still move.

[DETAIL] F1-3, F2-2, F3-4, F4-4, F5-1: "the tests that read the real declaration" are every test module that opens `model-endpoints.yaml` itself or through a fixture that copies it; the plan lists them by a grep of `tests/` for `model-endpoints.yaml` and for the fixtures that copy it, and the pull request names the list; a module left out names its reason in the plan.

[DETAIL] F1-2, F2-1, F2-4, F3-1, F3-3, F4-1, F5-2: the guard is a fixture-wide check, not a selection hook: every fixture that copies the real declaration for admission replaces the terms of every model record in its copy, not only of the seat constants, and one guard test per such fixture asserts that no model in the copy keeps a `valid_until` earlier than the `admissible_terms` default `2099-01-01`; a test that later plants a real record on purpose (an expiry-refusal test) is not a selection and is not judged by the guard.

[DETAIL] F4-3, F1-5, F2-6, F3-2, F4-2: the future-date run is a measurement of this change, not a new permanent run: a small pytest plugin under `tests/` loaded with `-p` sets `stage2.terms_today` at session start to the day after the latest parseable real `valid_until` in the declaration (2027-01-11 as read today), so a model is expired on that date; a test that patches `terms_today` itself keeps its own date, because its patch replaces the session's; a missing or unparseable `valid_until` makes the plugin fail with the model's name; the plan records the command and its result.

[DETAIL] F1-6: criterion 3 is also refuted when a touched test module collects fewer test cases after the change than before, parametrized cases counted one by one, unless the plan names the removed case and why it was a duplicate.

[DETAIL] F1-4, F2-3, F4-5, F5-3: "today's date" in criterion 4 is any clock, `stage2.terms_today` and the wall clock alike; a check of static fields of the real declaration reads no clock; a test that judges admission or the seven-day warning against the real declaration keeps doing so only with a pinned terms date, as `tests/test_stage2_declaration.py` does today, and is not changed by this criterion.

[DETAIL] O1-1: the future-date run also reaches the wall-clock default of `model_admission.decide` (`scripts/model_admission.py:432`): the test-side plugin replaces the `dt` name inside the imported `model_admission` module for the session with a stand-in whose `datetime.now` returns the controlled date, so `stage2_swarm.role_launches` and `invocation_problem` called without `today` are judged on that date too; production code is not edited; the plan names `tests/test_stage2_swarm.py:3475` and `:3503` as known readers of this path (3475 is the test #586 moves off `longcat-2.0`).

[DETAIL] O1-2, O1-3, O1-4: one rule for every way a test feeds the real declaration into admission (a fixture copy such as `sworld` or `world`, a helper such as `_declaration()` or `registry_root`, or an inline load): the test keeps the real file's identities, purposes, skip marks, retention and permissions and replaces only the dated fields of each model's terms (`valid_until`, and `gelesen` where a check reads it) with the `admissible_terms` defaults; the existing seat loop of `sworld` stays as it is; criterion 1 is met because no real `valid_until` decides admission, and the non-goal holds because the real declaration's non-dated content is still what the test checks; the guard of criterion 2 covers each of these entry points.

[DETAIL] O2-1: the plugin replaces `stage2.terms_today` with a function that returns the controlled date only while `stage2.clock_now` is still the original function, and otherwise returns `stage2.clock_now().utc.date()` as production does; so a test that sets its date through `clock_now` (the `FakeClock` of `tests/test_stage2.py`) or patches `terms_today` itself keeps its own date, and `test_runner_clock_preserves_time_domains` stays green; the same applies to the `dt` stand-in of `[DETAIL] O1-1`, which matters only where no `today` is passed.

[DETAIL] O2-2: reading B: the rule of `[DETAIL] O1-2, O1-3, O1-4` covers only records a test still takes from the real file; records a fixture already replaces with synthetic ones (`pin_the_ladder` and the Z.ai blocks of `tests/test_stage2.py`, the seat loop of `sworld`) stay as they are.

[DETAIL] O2-3: where `plan.md` and a `[DETAIL]` line of this spec differ, the `[DETAIL]` line decides; the implement attempt rewrites plan steps 1 and 4 and ledger row 2 to the details (plugin under `tests/` loaded with `-p`, pinned tests kept in the run with their own date, the `dt` stand-in, the guards of `[DETAIL] O2-4`) in the same commit as the code, and the Definition of Done's run is that rewritten one.

[DETAIL] O2-4: the guard has two parts: (a) every test that feeds the real declaration into admission loads it through one shared helper in `tests/terms_fixtures.py` that replaces the dated fields as `[DETAIL] O1-2, O1-3, O1-4` says, and a guard test asserts that helper's result holds no real `valid_until`; (b) one static guard test scans `tests/` for reads of `model-endpoints.yaml` and fails on any read outside that helper and an allow list kept in the guard test itself, each entry with its reason (a fixture that already replaces the terms, or a check of static fields that reads no clock); the refutation for an inline load is a new direct read of the file in a test outside the allow list, which turns (b) red.

[DETAIL] O3-1: a fourth entry point is a production reader given the repository root (`stage2.ladder(REPO_ROOT)`, `stage2.endpoint_entry(REPO_ROOT)`, `policy.load_policy(root)`, `model_registry.load(REPO_ROOT)`); a test that reaches admission that way either gets a temporary root whose declaration comes from the shared helper (the other files it needs copied or linked beside it) or asserts on declared members without the terms filter, and the plan names which per test; in addition every test that loops over admitted or selected models asserts that the loop checked at least one model, so a real expiry that empties the set turns the test red instead of green; `test_real_opencode_provider_contracts` (`tests/test_pi_contract.py:1554`) is the first such case.

[DETAIL] O3-2: reading A, widened by a fixed list: guard (b) flags (1) a path expression that joins `model-endpoints.yaml` to the repository root (`REPO_ROOT`, `Path(__file__)` parents), (2) a call of one of the production readers listed in the guard test itself (at least those of `[DETAIL] O3-1`) with the repository root, and (3) an import of a module-level constant built from such a read (such as `ENDPUNKTE` of `tests/test_model_endpoints.py`); reads of temporary copies (`world.root`, `tmp_path` and other fixture roots) are not flagged, because the fixtures that make them are covered by guard (a); a reader the list misses is a known limit, named in the guard test.

[DETAIL] O3-3: the allow list of guard (b) has a third reason: the future-date plugin, which reads the real `valid_until` values only to set the controlled date and admits no model.

[DETAIL] O1-1 conditions (discussed with the watch session at 04:30 UTC on 2026-12-15, decided without the maintainer): the future-date plugin and its `dt` stand-in live under `tests/` and are loaded by no production path (no entry in `scripts/`, no gate command outside the test run, no environment variable that `model_admission` reads); they are active only in the one-off measurement run, switched on explicitly with `-p`, never in an ordinary test run, so the normal suite keeps judging the real clock; the existing `today` parameter of `model_admission.decide` is not enough for the measurement, because the run must find the tests that do not pass it (`stage2_swarm.role_launches` and `invocation_problem` default to `today=None`, called so at `tests/test_stage2_swarm.py:3475` and `:3503`), while a test fixed by this change passes a date or synthetic terms itself; if the fix ever needs `scripts/model_admission.py` itself changed, the lane stops and asks the maintainer.
