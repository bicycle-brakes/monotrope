---
title: "Plan — one-model-registry"
status: draft
implementation_status: none
date: 2026-12-03
last_reviewed: 2026-12-03
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-03"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, model-routing]
---

# Plan — one-model-registry

```text
For you:     Workflow models have one maintainer-held registry and every call is checked against provider terms.
Done when:   Route, drift, fallback and admission fault tests pass and make verify is green.
Appetite:    16 hours of phase 4 including repair; stop at the limit.
Not now:     Hermes configuration, a graphical editor and automatic model selection.
Pre-mortem:  suppose it failed: most likely because one call path bypassed the shared admission check.
Starts unless you say stop.
```

## Files and steps

1. `model-registry.yaml` (held; orchestrator): declare versioned step and swarm-role routes with endpoint, model, transport, effort, data class, timeout, attempts and ordered fallbacks, adopting pull request #504 routes unchanged; manual phases have no timeout or attempt count, and research roles including topic author, finders, finder merge and judge retain `research-swarm-limits.yaml`; preserve current reviewer, availability-probe and spec-review limits and retry intervals, and represent existing unlimited work calls explicitly. Declare endpoint-specific exit-status and output patterns for limits and unreachable failures; cost-filled seats draw candidates from the declared endpoint’s admitted models; include every `.claude/agents/` model and the Sonnet draft fallback at medium effort. `provenance.yaml` (held; orchestrator): reserve the registry as `human-decided`.
2. `scripts/model_registry.py` (new): validate and resolve the complete registry, rejecting missing or malformed route records. `scripts/model_admission.py` (new): consolidate endpoint, allowlist, exclusion, reading and expiry checks into one fail-closed call boundary; preserve the terms and public-data exceptions in spec criterion 3 and the documented interactive-session limitation. Announce a refused route and advance; advance on usage limits or an unreachable provider, and retain existing retry and fallback triggers for unmatched failures.
3. `model-endpoints.yaml` (held; orchestrator): remove the legacy `flash_swarm` list after consumers use the registry policy. `scripts/stage2.py`, `scripts/stage2_go.py`, `scripts/stage2_availability.py`, `scripts/stage2_swarm.py`, `scripts/stage2_free.py`, `scripts/stage2_research_dispatch.py`, `scripts/stage2_research_run.py`, and `scripts/stage2_research_judge.py`: replace independent choices and admission paths with registry resolution and shared admission; preserve call retries, leak checks, snapshots and cost ordering. Enumerate every dispatch in these files before editing; pass every primary, retry, fallback, probe and swarm call through the same boundary. A route unavailable or refused must not become an unchecked call. `scripts/stage2_availability.py` and `scripts/stage2_research_run.py` validate the one-run `--seats` override against registry membership and read, valid terms, and record it in the run record.
4. `scripts/kit/probe.py` and `scripts/kit/manifest.yaml`: ship a registry skeleton for each receiving repository to fill and include its local declarations in empty-repository probing, without hard-coded model names or home paths. `tests/test_kit.py` and `tests/test_kit_probe.py`: verify both. The catalog-sync implementation (not present at this branch head) must update model-bearing `REIST_NICHT` keys and `DECKEL` in the same catalog pull request; integrate and test that behavior once its owning change provides the entry point, rather than inventing a second writer.
5. `tests/test_model_registry.py` (new): compare all agent frontmatter models with their registry entries and exercise schema, every verb and role, routing, cost order, drift and planted faults. `tests/test_model_endpoints.py`, `tests/test_stage2.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_stage2_zai_terms.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_research_dispatch.py`, and `tests/test_stage2_research_judge.py`: adapt existing fixtures and add cross-route admission, fallback and leak-check regressions.
6. `prompts/01-explore.md`, `prompts/01a-interview.md`, `prompts/07-commit.md`, `prompts/02-spec.md`, `prompts/02a-spec-review.md`, `prompts/02b-design.md`, `prompts/03-plan.md`, `prompts/04-implement.md`, `prompts/04b-review-loop.md`, `prompts/06-review.md`, `docs/WORKFLOW.md`, and `AGENTS.md` (held paths to orchestrator): align current model statements; a blocking check compares prompt Model lines, routing tables and current effort clauses to the registry and rejects a planted mismatch. Preserve historical statements.
7. `docs/adr/0027-one-model-registry.md`, `docs/adr/0007-stage-2-reviews-by-codex-and-glm.md`, `docs/adr/0011-stage-2-reviews-through-opencode-go.md`, `docs/adr/0016-codex-drafts-and-opus-reviews-the-spec.md`, `docs/adr/0017-codex-repairs-taken-findings.md`, `docs/adr/0020-phase-1-research-swarm.md`, and `docs/adr/0021-review-swarms-until-clean.md` (human-decided; orchestrator): retain history and add short amendments pointing to the proposed decision, including decision 4 of ADR 0016. `docs/architecture/2026-09-17-omnigent-first-target.md` and `scripts/check_decision_continuity.py`: orchestrator updates the amendment table and mapping if the amended decisions require them. `plans/INDEX.md`: regenerate through its writer if headers require it.
8. `plans/changes/one-model-registry/spec.md`, `plans/changes/one-model-registry/design.md`, `plans/changes/one-model-registry/plan.md`, and `plans/changes/one-model-registry/findings.md`: maintain review dispositions and evidence. Count added plus deleted implementation lines excluding tests and generated files: above 800 requires two independently reviewable pull requests with a verified boundary; the final one closes the bead.

Held files are orchestrator bootstrap edits after the accepted implementation attempt, never assigned to the Stage-2 implement or repair attempt. The orchestrator supplies the registry and provenance edits as input before dependent integration verification, without making the attempt commit held paths. This change depends on the independently delivered Z.ai replacement (bead `coding-harness-364q`); verify its actual merged behavior before integration. This change builds the Sonnet draft fallback at medium effort; before it merges, two failed Codex drafts stop with a named reason instead of dispatching GLM. The OpenCode Go write route is deferred until a confined write-capable route exists. If split, put a working registry and shared admission in the first pull request and the remaining consumers and documentation in the second, retaining verified behavior at each boundary.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_model_registry.py tests/test_model_endpoints.py tests/test_stage2_terms_expiry.py tests/test_stage2_go_access.py tests/test_stage2_research_dispatch.py tests/test_kit.py tests/test_kit_probe.py
python3 scripts/jobs.py start -- make verify
```

Check the detached job's exit using `python3 scripts/jobs.py list`; starting it is not evidence that it passed.

## Criterion ledger

- 1: not yet written tests/test_model_registry.py::test_all_step_and_swarm_routes_resolve_from_registry — a route still uses an independent value.
- 2: not yet written tests/test_model_registry.py::test_registry_is_human_decided — an agent-editable registry is accepted.
- 3: not yet written tests/test_model_registry.py::test_all_call_paths_use_shared_admission — a call bypasses admission or an explicit exception is lost.
- 4: not yet written tests/test_model_registry.py::test_missing_invalid_and_expired_terms_refuse_all_routes — an invalid record dispatches.
- 5: not yet written tests/test_model_registry.py::test_every_attempt_runs_leak_check — a retry or fallback dispatches without a scan.
- 6: not yet written tests/test_model_registry.py::test_implement_and_repair_fallback_order — implement differs from Sonnet then Codex, repair differs from Codex twice then Sonnet, or an unconfined Go write route is tried.
- 7: not yet written tests/test_model_registry.py::test_codex_draft_and_review_effort — either dispatch uses another effort.
- 8: not yet written tests/test_model_registry.py::test_codex_repair_effort — repair uses another effort.
- 9: not yet written tests/test_model_registry.py::test_review_ladder_uses_declared_cost — list order overrides cost.
- 10: not yet written tests/test_model_registry.py::test_planted_runner_drift_blocks — a registry-declared model-id literal planted under scripts outside the reader or an ignored registry change passes.
- 11: not yet written tests/test_model_registry.py::test_planted_documentation_drift_blocks — a changed current model line passes.
- 12: not a test — phase-6 review inspects the fixed registry and dispatch architecture; a new routing service or selection outside the declared cost policy refutes it.
- 13: not a test — phase-6 review compares the seven ADRs with the spec; a missing amendment or rewritten historical model name refutes it.
- 14: not a test — pull request review measures the implementation diff and verifies the split when it exceeds 800 added plus deleted lines excluding tests and generated files; one larger pull request refutes it.

- 15: not yet written tests/test_model_registry.py::test_refusal_notifies_and_advances — a refused route dispatches or the next route is skipped without notice.
- 16: not yet written tests/test_model_registry.py::test_limit_and_unreachable_failures_advance_preserving_retries — a recognized limit stops or an unmatched failure bypasses existing retries.
- 17: not yet written tests/test_model_registry.py::test_bounded_and_spike_explore_use_haiku — any model other than Haiku is selected.
- 18: not yet written tests/test_model_registry.py::test_last_draft_fallback_is_sonnet — a model other than Sonnet or an effort other than medium is selected last.
- 19: not yet written tests/test_model_registry.py::test_codex_implement_effort — implement uses a value other than medium.
- 20: not yet written tests/test_kit_probe.py::test_empty_repository_registry_uses_local_declarations — the registry is omitted or a fixed home or model is required.

- 21: not yet written tests/test_model_registry.py::test_agent_frontmatter_matches_registry — an omitted agent or changed model passes.
- 22: not yet written tests/test_model_registry.py::test_seat_override_is_recorded_and_admitted — an unregistered or terms-invalid model is accepted, a selection persists, or the run record omits it.
- 23: not yet written tests/test_kit_probe.py::test_catalog_sync_updates_model_keys_and_cap — a changed model leaves a stale exemption key or cap.
- 24: not yet written tests/test_model_registry.py::test_cost_filled_candidates_match_admitted_endpoint_models — the candidate set differs from admitted endpoint models.
- 25: not yet written tests/test_model_registry.py::test_legacy_flash_swarm_block_removed — the block remains in endpoint declarations.

## Not touched

Hermes configuration, customer instances, provider data restrictions, leak-check policy, historical model names, graphical interfaces and per-project selection stay outside this change.

## Time used

2026-12-03 22:18:47–22:22:28 UTC, 221 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 04:47:12–04:49:52 UTC, 160 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 03:46:10–03:49:35 UTC, 205 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 13:08:53–13:11:32 UTC, 159 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 14:12:57–14:13:47 UTC, 50 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-07 14:14:06–14:14:38 UTC, 32 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
