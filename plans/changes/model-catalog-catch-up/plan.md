---
title: "Plan — model-catalog-catch-up"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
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

1. Use the existing checked stage-2 availability path to re-measure the eight specified OpenCode Go IDs individually; capture date, provider and exact outcome, including inconclusive failures. Check the forced live free catalog and the two longcat exclusion spellings; record the IDs and selection outcome. Check the six specified terms against their recorded validity dates and re-read expired terms at their sources. If measurements or sources cannot be obtained, report the gap; do not infer a removal or invent a terms reading.
2. Orchestrator, after the accepted implement attempt: update held `model-endpoints.yaml` only for confirmed disabled or deprecated OpenCode Go IDs, their terms and related selection lists and prose; preserve models with other results and record sourced terms readings where needed. This is a decision pull request for the maintainer to merge.
3. Update `scripts/stage2.py` so the `probe` docstring describes call records in findings. Update `tests/test_pi_contract.py` if model-list expectations change; add focused coverage in `tests/test_model_endpoints.py` for declaration consistency and in `tests/test_stage2_research_catalog.py` for the live-ID exclusion matching, using fixtures rather than live calls. Adjust exact expectations only after measurement, without encoding a temporary network result as a permanent assumption.
4. Record the dated measurements, catalog and terms sources and verification commit in the pull request body. Run `python3 scripts/jobs.py start -- make verify` and inspect the job's final result. Run the existing compatibility probe as a special run only through `python3 scripts/jobs.py start -- python3 scripts/stage2.py probe model-catalog-catch-up`; record failures, not just successes.

Explore fallback: Stage 1, Claude Code plan endpoint, `claude-haiku-5-5`; Z.ai returned `unrecognized_model` for `glm-5.3-flash` on 2026-12-05.

## Criterion ledger

- 1: not a test — review dated provider-specific measurement evidence for all six IDs; a missing result fails review.
- 2: not yet written tests/test_model_endpoints.py::test_confirmed_disabled_models_removed_with_terms — a confirmed disabled model remains in either declaration.
- 3: not yet written tests/test_model_endpoints.py::test_inconclusive_results_do_not_authorize_removal — a timeout causes removal.
- 4: not yet written tests/test_model_endpoints.py::test_confirmed_deprecated_models_removed_with_terms — a confirmed deprecated model remains declared.
- 5: not yet written tests/test_model_endpoints.py::test_removed_models_absent_from_selection_declarations — a removed model remains selectable; review associated prose for the same fault.
- 6: not yet written tests/test_stage2_research_catalog.py::test_longcat_exclusions_match_catalog_ids — an excluded live ID is selected; review the dated catalog evidence for omissions.
- 7: not a test — inspect recorded source and validity dates at verification; an expired retained model without a fresh reading fails review.
- 8: not a test — review the `probe` docstring against its call-recording paths; a claim that no record is written fails review.

## Not touched

Z.ai and other provider declarations, provider console settings, and the probe's recording behaviour remain unchanged. The held `model-endpoints.yaml` edit belongs to the orchestrator, never the implement attempt.

## Time used

2026-12-05 07:15:59–07:17:26 UTC, 87 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
