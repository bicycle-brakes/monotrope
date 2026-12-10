---
title: "Plan — model-registry-routes"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-10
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
Not now:     Other registry reader work, shared admission, document drift checks, the kit skeleton and routing ADR amendments.
Pre-mortem:  suppose it failed: most likely because a call path still selects its own route.
Starts unless you say stop.
```

## Files and steps

1. `scripts/stage2_routes.py` (new): define the closed event vocabulary and a pure decision function over ordered routes and latest event, including retries, cross-endpoint refusal/limit advancement and generated descriptions; table-test all steps and events. `scripts/model_registry.py`: validate `on` and trio `count` (a positive integer at least as large as the preferred-seat list), reject unknown events, first-route `on`, empty `on`, declared `limit`, `refused` or `stop`, missing fallback triggers, and `when` with `on`; validate optional step-unique lowercase alphanumeric and hyphen labels, defaulting to `route-<position>`; temporarily map `when` alone to the four ordinary failure events with a route notice. Check role constraints for the affected step before dispatch. `scripts/stage2.py`: resolve explore, draft, spec-review, implement, repair, review-loop and review routes and `--stage2-off` through `model_registry`; preserve post-run checks, event-driven fallbacks, admission and leak checks. Apply declared failure patterns to combined output and optional exit status, cancel a recognized route's retries and skip its endpoint's later routes; announce admission refusals.
2. `scripts/stage2_go.py`, `scripts/stage2_availability.py`, `scripts/stage2_swarm.py` and `scripts/stage2_free.py`: consume registry route, reviewer and probe settings; retain cost order and member replacement in cost-filled stages. Do not retain route-selection constants or independent purpose lists.
3. `scripts/stage2_research_dispatch.py`, `scripts/stage2_research_run.py`, `scripts/stage2_research_judge.py` and `scripts/stage2_session.py`: resolve declared roles and seats, use shared purpose admission and preserve research limits, run records, role constraints and leak checks; validate `--seats` for only the prepared run and record overrides on the run identity line in the slim swarm envelope; derive trio count and pinned seats from the registry; when count is absent during transition, use the existing endpoint layout with a notice, and always prefer a declared count.
4. `tests/test_model_registry_routes.py` (new): exercise all declared verbs, roles, settings and stage-off paths with changed registry values, route triggers, refused admission, failure patterns and override isolation. `tests/test_stage2.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_research_dispatch.py` and `tests/test_stage2_research_judge.py`: adapt route fixtures and retain existing dispatch, admission and leak-check coverage.
5. `plans/changes/model-registry-routes/spec.md`, `design.md`, `plan.md` and `findings.md`: the orchestrator maintains review dispositions and evidence. Count added plus deleted implementation lines under `scripts/` alone and name any excess over 800 in the pull request. Measured 2026-12-10 at d42490b54 with `git diff --shortstat origin/main...HEAD -- scripts/` (the local `origin/main`, not fetched for the measurement): 13 files, 2220 added plus 728 deleted, 2948 lines, 2148 over the border; the count includes whatever of the first slice is not yet on `origin/main`, and it is measured again for the pull request.

After the accepted attempt the orchestrator converts held `model-registry.yaml` from `when` to `on` and adds `count: 3` for each trio, supplies the current runner labels for every route, adds a test asserting those labels are present and a test that the shipped registry has no `when`, removes the obsolete endpoint trio layout and updates `prompts/02-spec.md`, `prompts/02b-design.md`, and `prompts/03-plan.md` to name Sonnet medium as the final draft fallback. Record the declared model in each new spec-review block and qualify it against that recorded value; retain the legacy check for earlier blocks. Derive the round deadline from the reviewer timeout and share registry failure patterns with cost-filled stages.

The first slice supplies `scripts/model_registry.py`, `scripts/model_admission.py` and the declarations. The compatibility reader allows the attempt to run against the existing held declarations; after the accepted attempt the orchestrator removes obsolete endpoint declaration entries except `flash_swarm` if still present. An implement or repair attempt never edits a held path. Preserve the existing fallback predicates and the cost-filled stages' per-member replacement; research call limits stay in `research-swarm-limits.yaml`.

The event vocabulary is `call_failed`, `check_failed`, `timed_out`, `unreadable`, `limit`, `refused`, `stop`. Draft routes two and three declare `[call_failed, check_failed, timed_out, unreadable]`; spec-review fallback declares `[call_failed, timed_out, unreadable]`; implement's Codex route and repair's second and third routes declare `[check_failed]`. The shared decision function repeats a route with attempts left on the four ordinary events; `limit` and `refused` always advance to another endpoint. `stop` ends the step, including moved HEAD, rolled-back checkpoints, exposed credentials and other existing terminal outcomes. With attempts exhausted, scan forward for the first route declaring the latest event. Match patterns only on non-zero call exits; timeouts, failed checks and unreadable answers retain their own events. The verb applies the pause.

Phase 6 reviews the shipped registry against the fixed values in criteria 3–5 and 10–12; planted-registry tests prove dispatch follows declared values without making a permanent drift gate. Allow overrides for any seat, including pinned seats; preserve pinned seats without an override. Resolve each named model to its declaring endpoint before admission and refuse models with no declaring endpoint or multiple declaring endpoints unless the endpoint is named (decisions.md Q-50). Remove the first slice's parity test alongside the removed constants; test planted registry values instead, and check that each shipped step resolves at least one route without asserting a fixed model. Record each seat override as `seats override: <role>=<model>` on the run identity line in the slim swarm envelope. A new review block records the model of the route that ran and uses that id in its heading, with `fallback` for routes after the first; retain that route-position marker for re-check and detail handling, and preserve the legacy `Opus 5.5` check. Reject a mismatch of recorded model, heading and audit line.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_model_registry_routes.py tests/test_stage2.py tests/test_stage2_availability.py tests/test_stage2_swarm.py tests/test_stage2_research_dispatch.py tests/test_stage2_research_judge.py
python3 scripts/jobs.py start -- make verify
```

Check the detached verification job's exit with `python3 scripts/jobs.py list`; starting it does not prove it passed.

## Criterion ledger

- 1: tests/test_model_registry_routes.py::test_all_call_paths_use_declared_settings — an independent value wins over a changed registry value.
- 2: tests/test_model_registry_routes.py::test_fallback_order_and_trigger — a later route runs without its declared reason.
- 3: tests/test_model_registry_routes.py::test_work_route_order — implement or repair selects a different sequence.
- 3: not a test — phase 6 checks the shipped registry against criterion 3; an incorrect fixed value refutes it.
- 4: tests/test_model_registry_routes.py::test_codex_draft_and_review_effort — a call uses an effort other than high.
- 4: not a test — phase 6 checks the shipped registry against criterion 4; an incorrect fixed value refutes it.
- 5: tests/test_model_registry_routes.py::test_codex_repair_effort — repair uses an effort other than medium.
- 5: not a test — phase 6 checks the shipped registry against criterion 5; an incorrect fixed value refutes it.
- 6: tests/test_model_registry_routes.py::test_refused_route_notice_and_fallback — refusal is silent or stops the eligible next route.
- 7: tests/test_model_registry_routes.py::test_matching_failure_skips_endpoint — a matching failure retries or calls the same endpoint again.
- 8: tests/test_model_registry_routes.py::test_unmatched_failure_retains_retry — an unmatched failure skips an eligible retry.
- 9: tests/test_model_registry_routes.py::test_cost_filled_member_failure_replacement — one failed member discards its endpoint.
- 10: tests/test_model_registry_routes.py::test_bounded_and_spike_explore_use_haiku — another model is selected.
- 10: not a test — phase 6 checks the shipped registry against criterion 10; an incorrect fixed value refutes it.
- 11: tests/test_model_registry_routes.py::test_draft_final_fallback — the fallback uses another model or effort.
- 11: not a test — phase 6 checks the shipped registry against criterion 11; an incorrect fixed value refutes it.
- 12: tests/test_model_registry_routes.py::test_codex_implement_effort — implement uses an effort other than medium.
- 12: not a test — phase 6 checks the shipped registry against criterion 12; an incorrect fixed value refutes it.
- 13: tests/test_model_registry_routes.py::test_seat_override_is_recorded_and_run_scoped — a pinned seat cannot be replaced, the override persists or is missing from the record.
- 14: tests/test_model_registry_routes.py::test_seat_override_admission — an absent or ambiguous model is accepted, an ineligible model is accepted, or an exempt free model is refused.
- 15: tests/test_model_registry_routes.py::test_each_dispatch_checks_admission_and_leaks — a call reaches a provider without a required check.
- 16: tests/test_model_registry_routes.py::test_role_constraint_refusal_names_check — an invalid role model dispatches or the refusal omits its constraint.

- 17: tests/test_model_registry_routes.py::test_unknown_fallback_event_is_rejected — an unknown event is accepted.
- 18: tests/test_model_registry_routes.py::test_fallback_notice_uses_event_description — independently maintained prose is used.
- 19: tests/test_model_registry_routes.py::test_research_trio_layout_uses_registry — a declared count is ignored or an absent count does not use the endpoint layout with a notice.
- 20: tests/test_model_registry_routes.py::test_reviewer_timeout_bounds_call_and_round — only one deadline changes.
- 21: tests/test_model_registry_routes.py::test_spec_review_records_declared_model — the call-time model is absent.
- 22: tests/test_model_registry_routes.py::test_spec_review_qualification_preserves_historical_models — a valid prior review is rejected after a model change.
- 23: not a test — phase 6 reads the three held draft prompts against criterion 23.

## Not touched

The first slice's registry reader beyond `on` and `count`, shared admission and purpose-set readers, provider terms, the first-round spec-review roles, customer instances, Hermes, the kit, documentation drift gates, historical ADRs and legacy `flash_swarm` removal are outside this slice.

## Time used

2026-12-08 20:49:07–20:52:31 UTC, 204 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 21:32:11–21:36:52 UTC, 281 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 21:52:36–21:54:52 UTC, 136 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 00:54:33–00:57:21 UTC, 168 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 10:41:37–10:44:18 UTC, 161 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 11:19:58–11:24:03 UTC, 245 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 11:48:54–12:07:34 UTC, 1120 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 12:08:07–12:08:39 UTC, 32 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 12:21:54–12:26:17 UTC, 263 s — implement · attempt 1 · route route-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 12:27:11–12:29:59 UTC, 168 s — implement · attempt 2 · route route-2 · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 13:16:11–13:19:29 UTC, 198 s — implement · attempt 1 · route route-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 13:21:44–13:28:16 UTC, 392 s — implement · attempt 2 · route route-2 · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 14:48:05–15:16:12 UTC, 1687 s — repair · attempt 1 · route route-1 · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 15:16:39–15:18:21 UTC, 103 s — repair · attempt 2 · route route-2 · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 15:18:48–15:28:19 UTC, 571 s — repair · attempt 3 · route route-3 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 15:36:17–15:43:04 UTC, 408 s — repair · attempt 1 · route route-1 · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 15:45:43–15:49:08 UTC, 206 s — repair · attempt 2 · route route-2 · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 15:50:03–16:35:49 UTC, 2746 s — repair · attempt 3 · route route-3 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 21:54:55–21:56:45 UTC, 110 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 21:57:14–21:58:38 UTC, 85 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 21:59:06–22:01:16 UTC, 130 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 00:19:13–00:22:37 UTC, 204 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 00:23:04–00:24:58 UTC, 114 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 00:25:27–00:27:08 UTC, 101 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 02:18:19–02:28:50 UTC, 632 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 02:29:17–02:32:10 UTC, 172 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 02:32:50–02:34:21 UTC, 91 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 03:09:47–04:00:43 UTC, 3056 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 04:38:21–04:46:52 UTC, 511 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`, `tests/test_model_registry_failure_parity.py`, `tests/test_model_registry_routes.py`, `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-10 05:15:03–05:44:04 UTC, 1741 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 06:02:42–06:24:46 UTC, 1323 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 06:25:07–06:53:31 UTC, 1704 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 07:37:52–08:08:22 UTC, 1829 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 08:38:03–09:00:19 UTC, 1336 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 09:00:40–09:29:23 UTC, 1723 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
