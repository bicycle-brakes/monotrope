---
title: "Plan — model-catalog-catch-up"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-xzjs
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, model-catalog]
---

# Plan — model-catalog-catch-up

```text
For you:     Model declarations reflect fresh availability, and the probe describes its records correctly.
Done when:   Dated provider-specific measurements, current terms and catalog evidence support the declarations, and verification passes.
Appetite:    3 hours for phase 4, including repairs; stop at the limit.
Not now:     Enabling access, changing provider architecture or probe recording behaviour.
Pre-mortem:  suppose it failed: most likely because a temporary provider failure was mistaken for a disabled model.
Starts unless you say stop.
```

## Steps

1. Use the dated 2026-12-05 OpenCode Go results already quoted in `research.md`; remove declarations for the seven models with the specified disabled-access response and `kimi-k2.7-code` with the provider's not-included response; `hy4-flash-free` has no paid declaration and is handled by both free exclusions. Name the latter extension of Q-1 in the decision pull request. Keep `gpt-6-luna` and `gpt-5.6-luna` skips and the three marked models unchanged.
2. Read the live catalog on implementation day and record every ID beginning `longcat-2.5` and the date in `research.md`. If unavailable, retain both known exclusions in both rules and name the missing read as a limit.
3. Re-read the source terms for retained `glm-5.3-flash`, `qwen3.8-flash`, `gpt-6-luna`, `claude-haiku-5-5` and `minimax-m3` on OpenCode Go, recording source and reading date; a removed model needs no renewal. If retention is longer, training is used or a model is absent, keep its old record and stop for the maintainer. Leave other terms outside this change.
4. After the accepted implementation attempt, the orchestrator edits held `model-endpoints.yaml`: remove the confirmed models and their terms and selection entries, add the catalog IDs, both known spellings regardless of catalog contents, and `hy4-flash-free` to both free exclusion rules, record re-read terms with an end after 2026-12-14, and update only undated present-tense availability prose. This file requires a decision pull request for the maintainer to merge.
5. In `scripts/stage2.py`, correct the probe docstring to describe findings records. In `tests/test_pi_contract.py`, adjust model-list expectations if needed; in `tests/test_model_endpoints.py`, test removal, preservation and re-read dates; in `tests/test_stage2_research_catalog.py`, test both free rules against catalog spelling fixtures. Preserve dated history and quoted sources. Record source and measurement evidence in the pull request.
6. Run `python3 scripts/jobs.py start -- make verify` and inspect the completed job result; record the verification commit in the pull request; no special probe run is required. The orchestrator owns the held YAML edit, never the implementation attempt.

Explore fallback: Stage 1, Claude Code plan endpoint, `claude-haiku-5-5`; Z.ai returned `unrecognized_model` for `glm-5.3-flash` on 2026-12-05.

## Criterion ledger

- 1: not a test — review the dated results and the prepare-loop code-path evidence in research; a missing result or unestablished OpenCode Go attribution fails review.
- 2: tests/test_model_endpoints.py::test_unavailable_models_removed_with_terms — a confirmed unavailable model remains declared.
- 3: tests/test_model_endpoints.py::test_inconclusive_results_do_not_authorize_removal — an inconclusive result changes a retained record.
- 4: tests/test_model_endpoints.py::test_marked_models_remain_declared — a marked model or its mark changes.
- 5: tests/test_model_endpoints.py::test_removed_models_absent_from_selection_declarations — a removed model remains selectable; review undated prose as well.
- 6: tests/test_stage2_research_catalog.py::test_longcat_exclusions_match_catalog_ids — either rule admits a catalog ID with the prefix; review the dated catalog record for omissions.
- 7: tests/test_stage2_research_catalog.py::test_known_longcat_exclusions — either rule admits a known spelling, even if absent from the catalog.
- 8: tests/test_model_endpoints.py::test_retained_models_have_reread_terms — a retained model lacks a reading date or a validity end after 2026-12-14; review sources.
- 9: not a test — review the source comparison and lane outcome; changed terms accepted or a model dropped without a decision fails review.
- 10: not a test — review the probe docstring against its recording paths; a claim that no record is written fails review.

- 11: tests/test_stage2_research_catalog.py::test_hy4_flash_free_excluded — either free rule admits the ID from a fresh catalog.
- 12: not a test — review the pull request for a named limit when the live catalog read failed.

## Not touched

Z.ai and other provider declarations, provider console settings, dated evidence, quoted sources and the probe's recording behaviour remain unchanged. The held `model-endpoints.yaml` edit belongs to the orchestrator.

## Runner route — 2026-12-06

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Runner route — 2026-12-07

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-05 07:15:59–07:17:26 UTC, 87 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 09:56:14–09:58:19 UTC, 125 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 10:09:19–10:11:27 UTC, 127 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-06 15:56:56–15:59:28 UTC, 152 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-06 21:26:39–21:47:36 UTC, 1257 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-06 21:48:03–21:55:37 UTC, 454 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-12-06 21:56:21–21:56:56 UTC, 35 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-07 02:11:35–02:32:55 UTC, 1281 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 02:33:16–02:34:08 UTC, 53 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 02:34:29–03:03:26 UTC, 1736 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-07 03:45:06–03:53:21 UTC, 496 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 03:53:43–03:59:30 UTC, 348 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
