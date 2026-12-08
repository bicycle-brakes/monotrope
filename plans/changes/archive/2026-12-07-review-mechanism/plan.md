---
title: "Plan — review-mechanism"
status: accepted
implementation_status: done
date: 2026-12-01
last_reviewed: 2026-12-07
updated: 2026-12-07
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
For you:     Review findings group related places, and repairs provide proof for each listed place.
Done when:   Review-format, multi-place proof and compatibility regressions and make verify pass.
Appetite:    6 hours of phase 4 including repairs; stop at the limit.
Not now:     Redesigning spec reviews or discovering places outside a reviewer's view.
Pre-mortem:  suppose it failed: most likely because counted proof cases do not cover the intended places.
Starts unless you say stop.
```

Phase 4 is blocked until the open decisions in `spec.md` are answered and the spec review is current. The card does not override that gate.

## Build sequence

1. In `scripts/stage2.py`, retain the six-cell table and historical reader. Assemble grouping and choke-point instructions for free and paid loop reviews and phase 6, without adding them to phase 2a. Validate and normalize the final mechanism suffix as specified; preserve the existing release identity.
2. In the existing repair proof path, count distinct tracked Where places including line ranges, excluding tests and the change folder. Accept comma-separated anchors and sum distinct failing case IDs across unique anchors: at least N must fail on the baseline or planted-fault run and all selected cases must pass on the repaired or clean tree. Count an added choke-point file and do not infer coverage from its description. Execute each applicable red-first or guard proof and refuse insufficient or failed proof. Do not use runtime line tracing. Preserve status, test marks and guard evidence for all anchors. Count is not proof of semantic coverage; phase 6 reviews that the tests address the listed places.
3. Compare normalized names from the current change's earlier loop, released and phase-6 findings and report the first match. Apply the maintainer's answers to the two pending questions before implementing the contested validation, normalization, reporting and exemptions.
4. Add provider-free regressions in `tests/test_stage2.py`, and update `docs/WORKFLOW.md`. After the accepted implementation attempt, the orchestrator updates the held `prompts/04b-review-loop.md` and `prompts/06-review.md` and runs the prompt consistency checks; the attempt must not edit those prompts.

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

- 1: tests/test_stage2.py::test_mechanism_review_prompts_cover_sibling_places — a route omits grouping or locations.
- 2: tests/test_stage2.py::test_mechanism_choke_point_scope — an external choke point is not included in Where.
- 3: tests/test_stage2.py::test_mechanism_answer_validation — an invalid name passes or a valid suffix fails.
- 4: tests/test_stage2.py::test_mechanism_name_normalization — equivalent spellings differ.
- 5: tests/test_stage2.py::test_repair_proof_counts_where_places — insufficient anchors or cases pass.
- 6: tests/test_stage2.py::test_repair_proves_every_anchor — a failed anchor passes or evidence omits an anchor.
- 7: tests/test_stage2.py::test_mechanism_contract_preserves_legacy_and_spec_review — historical or spec-review rows are refused or the spec-review prompt changes.
- 8: tests/test_stage2.py::test_returning_mechanism_notice — a match in any of the three sources is ignored or a later ID is reported.
- 9: tests/test_stage2.py::test_mechanism_review_prompts_describe_suffix — a review route omits the suffix grammar.

## Time used

2026-12-01 21:12:44–21:14:45 UTC, 121 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 21:50:38–21:51:42 UTC, 64 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 22:10:16–22:12:55 UTC, 159 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 22:28:34–22:30:55 UTC, 141 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-02 15:05:05–15:06:57 UTC, 112 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-03 20:54:24–21:31:33 UTC, 2229 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-03 21:31:50–22:14:07 UTC, 2537 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-03 22:54:48–23:32:25 UTC, 2257 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-03 23:32:41–2026-12-04 00:19:42 UTC, 2821 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-04 00:42:56–00:45:13 UTC, 137 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-04 01:26:23–02:16:15 UTC, 2991 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-04 02:55:06–03:25:58 UTC, 1852 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-05 01:01:12–01:33:49 UTC, 1958 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
