---
title: "Plan — model-registry-admission"
category: plan
created: 2026-12-08
updated: 2026-12-10
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: glm-5.4, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, model-routing]
---

# Plan — model-registry-admission

```text
For you:     Every model call uses one fail-closed admission check and one central endpoint purpose list, backed by a validated registry reader.
Done when:   Planted-fault tests cover all 20 acceptance criteria and make verify passes.
Appetite:    16 hours of phase 4 including repair; stop at the limit.
Not now:     Switching runner routes/limits to the registry, failure skipping, --seats override, drift gates, kit skeleton and flash_swarm removal.
Pre-mortem:  suppose it failed: most likely because an existing admission caller or test fixture still depends on a legacy membership list.
Starts unless you say stop.
```

## Files and steps

1. `scripts/model_registry.py` (new): load and validate all sections of `model-registry.yaml` (`schema_version`, `steps` including optional `spec_review.first_round`, `stage1`, `availability_probes`, `research_swarm`, `manual` without timeouts or attempts, `agents`, and `failure_patterns` requiring `{pattern, exit_status?, evidence: {run OR change/round/model, date, line, time?}}`, case-insensitive matches and refusing `exit_status` without a regex), enforcing the closed record shapes, data-class references, probe bounds, class targets and evidence alternatives in criterion 2, resolving Go declarations by `modelle_terms` keys regardless of expiry or skip, refusing malformed entries by name and resolving records without dispatch.
2. `scripts/model_admission.py` (new): implement the one fail-closed admission decision and central `model-endpoints.yaml` reader (`opencode-go.modelle_terms` purpose subgroups `research`, `review_ladder`, `flash`, `spec_review_fallback` and `any`; `uebersprungen` retained for reporting and refusal but excluded from selection; `flash`/`review_ladder` tag equality; `anfragen_5h` cost order; unified `opencode-go.free_stage` with adding `include`, shared `exclude` and all `opencode-go.modelle_terms` keys vetoed as paid; non-`opencode-go` endpoints via their `modelle` list; UTC terms expiry and subscription expiry; endpoint, free-class and public-web exemptions).
3. `scripts/stage2.py` (change): delegate `endpoint_problem`, `declaration_problem`, `public_declaration_problem`, `free_admission_problem`, `model_admission_problem`, `dispatch_go`, `run_fallback_review` (`spec_review_fallback` purpose), `ladder`, `skipped_models`, `new_state` (unprepared Flash from first `flash_size` admitted ladder models, removing every read of `flash_swarm`), `free_selection` and `unread_catalog_ids` to `scripts/model_admission.py`, preserving single-fault refusal texts, `terms_today()`, leak checks and active route constants.
4. `scripts/stage2_availability.py` (change): delegate `research_declaration_problem`, `research_terms_problem`, `research_probe_problem`, `research_settings`, `_Selection`, `prepare_explore` and `prepare_loop` admission, purpose-set and free-policy reads to `scripts/model_admission.py`, reading `opencode-go.free_stage` instead of `research_swarm.online_free` and `opencode-go.modelle_terms` instead of `opencode-go.modelle`.
5. `scripts/stage2_swarm.py` (change): delegate `invocation_problem`, `seat_problems`, `role_launches` and `select_research_catalog` admission and free-policy validation/selection to `scripts/model_admission.py`, removing all reads of `research_swarm.online_free` and `opencode-go.modelle`.
6. `scripts/stage2_free.py` (change): keep `Policy`, `model_veto` and `select` aligned with the shared adding `include` rule and central-list paid veto supplied by `scripts/model_admission.py`.
7. `scripts/stage2_session.py` (change): delegate `read_declaration` and `resolve_endpoint` to `scripts/model_admission.py`, checking `opencode-go` models by membership in any declared purpose of `modelle_terms` (never `opencode-go.modelle`) and `openai-codex` models by its declared `modelle`.
8. `scripts/stage2_research_run.py` and `scripts/stage2_runs.py` (change): delegate admission to `scripts/model_admission.py`; `scripts/research_capture.py` (change): derive paid and free membership from shared purpose and free-policy readers; none reads the retired membership lists or changes routes.
9. `tests/test_model_registry_admission.py` (new): implement all 20 criterion-ledger tests with isolated fixtures, dispatch spies and planted faults, including agent frontmatter parity, failure-pattern evidence verification and registry-vs-runner equality (explicitly recording the deferred Sonnet draft fallback).
10. `tests/test_model_endpoints.py`, `tests/test_stage2.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_runs.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_stage2_zai_terms.py` and `tests/test_terms_fixtures.py` (change as needed): update test fixtures that previously constructed `opencode-go.modelle`, `flash_swarm` or `research_swarm.online_free` to use central `modelle_terms` with `purposes` and shared `free_stage`.
11. Orchestrator-only held steps (never edited by implement or repair attempts): pre-attempt held inputs are on this branch; the orchestrator has converted the `opencode-go` failure pattern in `model-registry.yaml` to structured evidence with change, round, model, date, time and line before the attempt; after the accepted implement attempt, the orchestrator removes obsolete `opencode-go.modelle` and `research_swarm.online_free` from `model-endpoints.yaml` while keeping `flash_swarm` until part 2 and `spec_review`/`research_swarm` route blocks until `model-registry-routes`.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_model_registry_admission.py tests/test_model_endpoints.py tests/test_stage2_declaration.py tests/test_stage2_terms_expiry.py tests/test_stage2_zai_terms.py tests/test_stage2_free.py tests/test_stage2_availability.py tests/test_stage2_swarm.py tests/test_stage2_session.py tests/test_stage2_research_availability.py tests/test_stage2_research_catalog.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached job exit with `python3 scripts/jobs.py list` before phase 6; measure added plus deleted lines in `scripts/` and report any excess above 800 in the pull request without splitting again (`decisions.md`, slice detail S-1).

## Criterion ledger

- 1: tests/test_model_registry_admission.py::test_registry_provenance_is_human_decided — `model-registry.yaml` is missing from `provenance.yaml` or permits an agent-editable class.
- 2: tests/test_model_registry_admission.py::test_registry_validation_refuses_missing_and_malformed_records — a missing section, unknown field or data class, invalid role, probe, class target, manual entry or evidence context loads; a declared Go model is refused solely for skip or expiry; or opaque `first_round` handles its type incorrectly.
- 3: tests/test_model_registry_admission.py::test_registry_resolution_returns_declared_records_without_dispatch — a changed registry value is not returned, an unknown key silently defaults or resolution dispatches a call.
- 4: tests/test_model_registry_admission.py::test_all_existing_admission_paths_delegate_to_shared_admission — any primary, retry, fallback, probe, review-loop, research-swarm, session or runs admission path bypasses `scripts/model_admission.py` or alters an active route; caller-kept constraints run after the shared decision or single-fault refusal wording changes.
- 5: tests/test_model_registry_admission.py::test_shared_admission_enforces_endpoint_purpose_exclusion_and_data_class — an undeclared endpoint, disallowed private data class, missing residency, excluded model or wrong purpose is admitted.
- 6: tests/test_model_registry_admission.py::test_shared_admission_fails_closed_on_missing_skipped_or_expired_terms — a call dispatches with missing, malformed, skipped or expired applicable terms, or `claude-haiku-5-5` on `opencode-go` skips Go terms.
- 7: tests/test_model_registry_admission.py::test_codex_and_claude_require_no_model_terms_reading — a declared `openai-codex` or `claude-code-plan` call is refused solely for missing `modelle_terms`.
- 8: tests/test_model_registry_admission.py::test_free_review_and_free_research_keep_terms_exemption — an eligible free review or free research model is refused solely for missing `modelle_terms`.
- 9: tests/test_model_registry_admission.py::test_online_public_research_keeps_allowlist_exemption — an eligible online public-data research call is refused solely for lacking `framework` in `darf_sehen` or bypasses a `public-web` exclusion.
- 10: tests/test_model_registry_admission.py::test_existing_leak_check_runs_before_dispatch — a primary, retry, fallback, probe, swarm or session call dispatches without its leak check.
- 11: tests/test_model_registry_admission.py::test_paid_review_and_research_candidates_stay_cost_ordered — declaration order or a fixed list overrides `anfragen_5h` descending order.
- 12: tests/test_model_registry_admission.py::test_agent_frontmatter_models_match_registry — an unlisted `.claude/agents/*.md` file, an extra registry entry or a mutated frontmatter `model:` passes.
- 13: tests/test_model_registry_admission.py::test_purpose_subgroups_derive_from_central_list — an `opencode-go` reader still depends on `opencode-go.modelle`, selects a `uebersprungen` or wrong-purpose model, loses skipped reporting, omits an eligible model or breaks non-`opencode-go` endpoints.
- 14: tests/test_model_registry_admission.py::test_free_selection_uses_shared_rule_and_central_paid_veto — `research_swarm.online_free` is still read, shared `include`/`exclude` is ignored by either caller, or a central-list key such as `beam-free` is selected as free.
- 15: tests/test_model_registry_admission.py::test_flash_membership_derives_from_ladder_and_refuses_tag_mismatch — mismatched `flash` and `review_ladder` tags load without refusal or an admitted ladder model is dropped from Flash eligibility.
- 16: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — prepared or unprepared Flash selection uses a fixed legacy list or violates reachability or `anfragen_5h` cost order.
- 17: tests/test_model_registry_admission.py::test_legacy_flash_swarm_block_is_never_read — deleting or mutating `flash_swarm` changes `new_state`, `skipped_models` or any runner behavior.
- 18: tests/test_model_registry_admission.py::test_session_accepts_any_active_endpoint_purpose — an admitted `opencode-go` model carrying a purpose in `modelle_terms` is refused for absence from `opencode-go.modelle`, or a skipped/expired model is admitted.
- 19: tests/test_model_registry_admission.py::test_failure_pattern_evidence_and_empty_endpoint_lists — a declared pattern lacks structured run context, date or matching log line in `model-registry.yaml`, or an endpoint without observed failure has a non-empty list. The test reads no change folder: the excerpt in `research.md` and the report of the empty endpoints there are checked once, at phase 6 (spec, S-30).
- 20: tests/test_model_registry_admission.py::test_registry_values_match_active_runner_with_declared_exceptions — an undeclared divergence in any counterpart including attempts, data class, stage1, class routing or seat policies passes, or case-insensitive sample verdicts differ.

## What stays untouched

Runner route selection, fallback order, retry pauses, limit/unreachable endpoint skipping, `--seats` override, `prompts/`, `docs/WORKFLOW.md`, `AGENTS.md`, `scripts/kit/`, `flash_swarm` deletion, historical ADRs 0007/0011/0016/0017/0020/0021, `hermes-runner`, and all held paths during implement/repair attempts.

## Runner route — 2026-12-09

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-09

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-09

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-09

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-08 14:42:56–14:45:34 UTC, 158 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 15:30:20–15:32:34 UTC, 133 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 18:20:33–18:41:06 UTC, 1233 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08 18:41:26–18:41:48 UTC, 22 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 23:20:48–23:27:50 UTC, 422 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 23:30:23–23:35:22 UTC, 298 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 23:36:05–23:39:23 UTC, 198 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 00:56:06–00:57:15 UTC, 68 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 00:57:42–00:58:47 UTC, 65 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 00:59:15–01:46:13 UTC, 2819 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 01:55:29–02:35:55 UTC, 2425 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 02:36:27–03:08:43 UTC, 1936 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 03:09:16–03:56:29 UTC, 2834 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 10:07:11–10:11:07 UTC, 237 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 11:36:38–12:09:03 UTC, 1944 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`, `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 13:18:06–14:23:54 UTC, 3949 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`, `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 15:35:14–15:47:41 UTC, 747 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 15:48:31–16:12:03 UTC, 1412 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`, `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 19:19:12–19:59:35 UTC, 2424 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`, `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 21:56:44–21:59:42 UTC, 178 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 22:00:20–22:06:49 UTC, 389 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 22:07:37–22:13:58 UTC, 381 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 23:09:59–2026-12-10 00:02:56 UTC, 3177 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`, `tests/test_model_registry_failure_parity.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-10 01:19:24–01:28:24 UTC, 539 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`, `tests/test_model_registry_failure_parity.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-10 02:08:53–02:11:56 UTC, 183 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`, `tests/test_model_registry_failure_parity.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
