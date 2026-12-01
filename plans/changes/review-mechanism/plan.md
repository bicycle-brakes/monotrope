---
title: "Plan — review-mechanism"
status: draft
implementation_status: none
date: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-har2.1
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, review-loop]
---

# Plan — review-mechanism

```text
For you:     Review findings group related places, and repairs must prove every listed file.
Done when:   Review-format, multi-file proof and compatibility regressions and make verify pass.
Appetite:    6 hours of phase 4 including repairs; stop at the limit.
Not now:     Redesigning spec reviews or discovering places outside a reviewer's view.
Pre-mortem:  suppose it failed: most likely because a proof names a file without exercising its failure.
Starts unless you say stop.
```

## Build sequence

1. In `scripts/stage2.py`, keep the six-cell grammar and existing spec-review format; require and validate a nonempty structured mechanism suffix only on newly received phase-4b and phase-6 answers, through their shared answer-validation boundary and existing retry. Preserve historical row reading and release identity. Supply the same instructions to free and paid reviewers and phase 6, limiting free reviewers to their visible diff. Add one pure normalization/extraction helper for the orchestrator; absence is distinct from a name.
2. Extend the existing Fixed-line parser and repair proof path to accept one or comma-separated test anchors. Freeze distinct file paths from the selected Where cells using the existing shared path grammar. Run the existing appropriate red-first or guard proof for every anchor and require evidence that those tests exercise each listed file's affected behavior; mere file names or execution of unrelated lines do not prove the failure. Fail closed when this cannot be established; retain existing single-file and historical behavior. Exercise both proof legs and restoration/refusal paths in tests. Do not equate line coverage alone with proof of the reported failure; if reliable proof cannot be established, stop and surface the boundary rather than accept it.
3. Add provider-free behavioral regressions in `tests/test_stage2.py`, including prompt variants, retry, malformed and historical rows, normalized names, multi-anchor and parametrized proof, one omitted file, false coverage, failed anchors, and guard/red-first modes. Update `docs/WORKFLOW.md` with the contract and proof limit.
4. After the accepted implementation attempt, the orchestrator updates the held `prompts/04b-review-loop.md` and `prompts/06-review.md` to match the runner, and runs the prompt consistency checks. The attempt must not edit either held prompt. The runner records phase-4 time and review evidence in the change folder.

## Files and limits

- `scripts/stage2.py`: answer instructions and validation, mechanism extraction and multi-place proof acceptance.
- `tests/test_stage2.py`: behavioral regressions and prompt consistency.
- `docs/WORKFLOW.md`: review and repair contract.
- `prompts/04b-review-loop.md`, `prompts/06-review.md`: orchestrator-only held prompt edits after the accepted attempt.
- `plans/changes/review-mechanism/plan.md`: runner records time; `plans/changes/review-mechanism/findings.md`: runner records review evidence. No files are deleted.

Do not change phase-2a's contract, the findings reader's historical grammar, held-path protections, model routing, ADRs or the customer instance. This bounded change has no design phase or ADR.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_stage2.py
python3 scripts/jobs.py start -- make verify
```

Wait for the detached verification job to finish and inspect its exit before phase 6.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_mechanism_review_prompts_cover_sibling_places — a review route omits grouping or locations.
- 2: not yet written tests/test_stage2.py::test_mechanism_review_prompts_require_name_and_known_choke_point — a route omits either instruction or demands unseen information.
- 3: not yet written tests/test_stage2.py::test_mechanism_answer_validation_and_retry — malformed names pass or valid rows fail.
- 4: not yet written tests/test_stage2.py::test_mechanism_name_normalization_across_rounds — equivalent names differ or a missing name matches.
- 5: not yet written tests/test_stage2.py::test_repair_proof_covers_every_where_file — a missed or merely mentioned path is accepted.
- 6: not yet written tests/test_stage2.py::test_repair_proves_every_anchor — a failed anchor passes or one comprehensive test is rejected.
- 7: not yet written tests/test_stage2.py::test_mechanism_contract_preserves_legacy_and_spec_review — historical or spec-review rows are refused.

## Time used

2026-12-01 21:12:44–21:14:45 UTC, 121 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 21:50:38–21:51:42 UTC, 64 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
