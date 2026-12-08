---
title: "Plan — model-registry-routes"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-psfl
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, model-routing]
---

# Plan — model registry routes

```text
For you:     Runner and research model routes come from the maintainer-held registry.
Done when:   Route, fallback, failure and seat-override tests pass and make verify is green.
Appetite:    16 hours of phase 4 including repair; stop at the limit.
Not now:     Registry admission, document drift checks, the kit skeleton and routing ADR amendments.
Pre-mortem:  suppose it failed: most likely because a call path still selects its own route.
Starts unless you say stop.
```

## Files and steps

1. `scripts/stage2.py`: resolve explore, draft, spec-review, implement, repair, review-loop and review routes and `--stage2-off` through `model_registry`; preserve post-run checks, reason-specific fallbacks, admission and leak checks. Apply declared failure patterns to combined output and optional exit status, cancel a recognized route's retries and skip its endpoint's later routes; announce admission refusals.
2. `scripts/stage2_go.py`, `scripts/stage2_availability.py`, `scripts/stage2_swarm.py` and `scripts/stage2_free.py`: consume registry route, reviewer and probe settings; retain cost order and member replacement in cost-filled stages. Do not retain route-selection constants or independent purpose lists.
3. `scripts/stage2_research_dispatch.py`, `scripts/stage2_research_run.py`, `scripts/stage2_research_judge.py` and `scripts/stage2_session.py`: resolve declared roles and seats, use shared purpose admission and preserve research limits, run records, role constraints and leak checks; validate and record `--seats` for only the prepared run.
4. `tests/test_model_registry_routes.py` (new): exercise all declared verbs, roles, settings and stage-off paths with changed registry values, route triggers, refused admission, failure patterns and override isolation. `tests/test_stage2.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_research_dispatch.py` and `tests/test_stage2_research_judge.py`: adapt route fixtures and retain existing dispatch, admission and leak-check coverage.
5. `plans/changes/model-registry-routes/spec.md`, `design.md`, `plan.md` and `findings.md`: the orchestrator maintains review dispositions and evidence. Count added plus deleted implementation lines under `scripts/` alone and name any excess over 800 in the pull request.

The first slice supplies `scripts/model_registry.py`, `scripts/model_admission.py` and the declarations. If held `model-registry.yaml` or `model-endpoints.yaml` needs an adjustment, the orchestrator makes it before the attempt; after the accepted attempt the orchestrator removes obsolete endpoint declaration entries except `flash_swarm` if still present. An implement or repair attempt never edits a held path. Preserve the existing fallback predicates and the cost-filled stages' per-member replacement; research call limits stay in `research-swarm-limits.yaml`.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_model_registry_routes.py tests/test_stage2.py tests/test_stage2_availability.py tests/test_stage2_swarm.py tests/test_stage2_research_dispatch.py tests/test_stage2_research_judge.py
python3 scripts/jobs.py start -- make verify
```

Check the detached verification job's exit with `python3 scripts/jobs.py list`; starting it does not prove it passed.

## Criterion ledger

- 1: not yet written tests/test_model_registry_routes.py::test_all_call_paths_use_declared_settings — an independent value wins over a changed registry value.
- 2: not yet written tests/test_model_registry_routes.py::test_fallback_order_and_trigger — a later route runs without its declared reason.
- 3: not yet written tests/test_model_registry_routes.py::test_work_route_order — implement or repair selects a different sequence.
- 4: not yet written tests/test_model_registry_routes.py::test_codex_draft_and_review_effort — a call uses an effort other than high.
- 5: not yet written tests/test_model_registry_routes.py::test_codex_repair_effort — repair uses an effort other than medium.
- 6: not yet written tests/test_model_registry_routes.py::test_refused_route_notice_and_fallback — refusal is silent or stops the eligible next route.
- 7: not yet written tests/test_model_registry_routes.py::test_matching_failure_skips_endpoint — a matching failure retries or calls the same endpoint again.
- 8: not yet written tests/test_model_registry_routes.py::test_unmatched_failure_retains_retry — an unmatched failure skips an eligible retry.
- 9: not yet written tests/test_model_registry_routes.py::test_cost_filled_member_failure_replacement — one failed member discards its endpoint.
- 10: not yet written tests/test_model_registry_routes.py::test_bounded_and_spike_explore_use_haiku — another model is selected.
- 11: not yet written tests/test_model_registry_routes.py::test_draft_final_fallback — the fallback uses another model or effort.
- 12: not yet written tests/test_model_registry_routes.py::test_codex_implement_effort — implement uses an effort other than medium.
- 13: not yet written tests/test_model_registry_routes.py::test_seat_override_is_recorded_and_run_scoped — the override persists or is missing from the record.
- 14: not yet written tests/test_model_registry_routes.py::test_seat_override_admission — an ineligible model is accepted or an exempt free model is refused.
- 15: not yet written tests/test_model_registry_routes.py::test_each_dispatch_checks_admission_and_leaks — a call reaches a provider without a required check.
- 16: not yet written tests/test_model_registry_routes.py::test_role_constraint_refusal_names_check — an invalid role model dispatches or the refusal omits its constraint.

## Not touched

The first slice's registry reader, shared admission and purpose-set readers, provider terms, the first-round spec-review roles, customer instances, Hermes, the kit, documentation drift gates, historical ADRs and legacy `flash_swarm` removal are outside this slice.

## Time used

2026-12-08 20:49:07–20:52:31 UTC, 204 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
