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

1. Confirm and record in `research.md` the provider-specific results of the two 2026-12-05 prepare-loop jobs for `glm-5.3`, `grok-4.7`, `qwen3.8-max` and `kimi-k3`; measure `deepseek-v4-pro`, `gpt-6-luna` and `gpt-5.6-luna` once before 2026-12-15, including skipped models, using the existing checked stage-2 model-call path. Record exact outcomes and dates; a missing or inconclusive result keeps the model, and a missed deadline stops the lane for the maintainer. Record the 2026-12-05 live catalog spellings and sources; if evidence cannot be obtained, stop rather than invent it.
2. Re-read the source terms for retained `glm-5.3-flash`, `qwen3.8-flash`, `gpt-6-luna`, `claude-haiku-5-5` and `minimax-m3` on OpenCode Go, recording source and reading date; a removed model needs no renewal. If retention is longer, training is used or a model is absent, keep its old record and stop for the maintainer. Do not renew the undeclared `longcat-2.0` or other models here.
3. After the accepted implementation attempt, the orchestrator edits held `model-endpoints.yaml`: remove only the models confirmed by a 403 containing `Model access is disabled`, with their terms and selection entries; retain marked `glm-5.2`, `mimo-v2.5` and `mimo-v2.5-pro`, updating their marks only if evidence warrants it. Add both known and all other 2026-12-05 live `longcat-2.5` spellings to both free exclusion rules; record the re-read terms with an end after 2026-12-14, and update present-tense availability prose only. This file requires a decision pull request for the maintainer to merge.
4. In `scripts/stage2.py`, correct the probe docstring to describe findings records. In `tests/test_pi_contract.py`, adjust model-list expectations if needed; in `tests/test_model_endpoints.py`, test removal, preservation and re-read dates; in `tests/test_stage2_research_catalog.py`, test both free rules against catalog spelling fixtures. Preserve dated history and quoted sources. Record source and measurement evidence in the pull request.
5. Run `python3 scripts/jobs.py start -- make verify` and inspect the completed job result; record its commit and any special runs in the pull request. The orchestrator owns the held YAML edit, never the implementation attempt.

Explore fallback: Stage 1, Claude Code plan endpoint, `claude-haiku-5-5`; Z.ai returned `unrecognized_model` for `glm-5.3-flash` on 2026-12-05.

## Criterion ledger

- 1: not a test — review dated provider-specific measurement evidence for each named model and the deadline; missing evidence fails review.
- 2: not yet written tests/test_model_endpoints.py::test_confirmed_disabled_models_removed_with_terms — a confirmed disabled model remains in either declaration.
- 3: not yet written tests/test_model_endpoints.py::test_inconclusive_results_do_not_authorize_removal — an inconclusive result removes a model.
- 4: not yet written tests/test_model_endpoints.py::test_marked_models_remain_declared — a marked model or its mark is missing.
- 5: not yet written tests/test_model_endpoints.py::test_removed_models_absent_from_selection_declarations — a removed model remains selectable; review present-tense prose as well.
- 6: not yet written tests/test_stage2_research_catalog.py::test_longcat_exclusions_match_catalog_ids — either rule admits a matching catalog spelling; review the dated catalog evidence for omissions.
- 7: not yet written tests/test_model_endpoints.py::test_retained_models_have_reread_terms — a retained model lacks a reading date or a validity end after 2026-12-14; review sources.
- 8: not a test — review the source comparison and lane outcome; changed terms accepted or a model dropped without a decision fails review.
- 9: not a test — review the terms evidence and completion requirements; mandatory renewal for a removed model fails review.
- 10: not a test — review the probe docstring against its recording paths; a claim that no record is written fails review.

## Not touched

Z.ai and other provider declarations, provider console settings, dated evidence, quoted sources and the probe's recording behaviour remain unchanged. The held `model-endpoints.yaml` edit belongs to the orchestrator.

## Time used

2026-12-05 07:15:59–07:17:26 UTC, 87 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 09:56:14–09:58:19 UTC, 125 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
