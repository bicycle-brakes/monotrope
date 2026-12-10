---
title: "Plan — one-verify-per-tree"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-8etv
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, verification]
---

# Plan — one-verify-per-tree

```text
For you:     A green full verification can be reused for the same checked inputs.
Done when:   The proof, CI reuse and re-check limits pass their checks.
Appetite:    8 hours for phase 4 including repairs; then stop.
Not now:     Changing the CI run after a merge on main.
Pre-mortem:  suppose it failed: most likely because different checked inputs shared a proof.
Starts unless you say stop.
```

This draft is blocked on the research handoff and the ADR draft conflict noted in the spec; the card does not authorize implementation while those gates are unresolved.

## Work

1. Resolve the research handoff through maintainer-answered records before finalizing the spec; reconcile the ADR draft conflict without inventing an answer.
2. In `scripts/stage2.py` route the three callers through shared proof lookup, enforce the phase-6 cap and progress condition, validate review results and record the selected proof. In `scripts/verify_run.py` capture stable checked inputs and publish only successful full-run evidence; preserve existing verification admission and dirty-tree safety.
3. Add `scripts/verify_proof.py` for one proof boundary and schema validation. Extend `tests/test_stage2.py` and `tests/test_verify_run.py` and add `tests/test_verify_proof.py` for the criterion ledger. The CI proof must establish all four matching inputs; unavailable evidence never matches.
4. The orchestrator edits held paths after an accepted implementation attempt: `docs/adr/0017-codex-repairs-taken-findings.md`, `docs/adr/0021-review-swarms-until-clean.md`, `docs/adr/0025-targeted-check-after-repair.md`, `docs/WORKFLOW.md`, `AGENTS.md`, `prompts/04b-review-loop.md` and `prompts/06-review.md` to reconcile the proof rule and cap; reconcile the neighbour `plans/changes/review-scoped-recheck/spec.md` after its merge. Reconcile any further held paths identified by the answered handoff before implementation.
5. The orchestrator updates `plans/changes/one-verify-per-tree/spec.md`, `design.md`, `plan.md` and `findings.md` as review and implementation require. Preserve the existing queue's other conditions and review confinement.

Verification: `python3 scripts/jobs.py start -- make verify`

## Criterion ledger

- 1: not yet written tests/test_verify_proof.py::test_proof_records_inputs — a violation of criterion 1 is accepted.
- 2: not yet written tests/test_verify_proof.py::test_proof_has_no_age_limit — a violation of criterion 2 is accepted.
- 3: not yet written tests/test_verify_proof.py::test_changed_or_unknown_input_misses — a violation of criterion 3 is accepted.
- 4: not yet written tests/test_verify_proof.py::test_failed_run_never_proves — a violation of criterion 4 is accepted.
- 5: not yet written tests/test_stage2.py::test_three_callers_reuse_proof — a violation of criterion 5 is accepted.
- 6: not yet written tests/test_stage2.py::test_missing_proof_runs_full_check — a violation of criterion 6 is accepted.
- 7: not yet written tests/test_stage2.py::test_ci_proves_matching_tree — a violation of criterion 7 is accepted.
- 8: not yet written tests/test_stage2.py::test_draft_pr_precedes_ci_review — a violation of criterion 8 is accepted.
- 9: not yet written tests/test_stage2.py::test_draft_pr_refused_by_queue — a violation of criterion 9 is accepted.
- 10: not yet written tests/test_stage2.py::test_review_records_proof — a violation of criterion 10 is accepted.
- 11: not yet written tests/test_stage2.py::test_fourth_recheck_stops — a violation of criterion 11 is accepted.
- 12: not yet written tests/test_stage2.py::test_progress_requires_fewer_open — a violation of criterion 12 is accepted.
- 13: not yet written tests/test_stage2.py::test_progress_rejects_new_repair_finding — a violation of criterion 13 is accepted.
- 14: not yet written tests/test_stage2.py::test_review_result_schema_rejects_invalid — a violation of criterion 14 is accepted.

## What stays untouched

CI's post-merge run on main, review-loop limits and model routing remain as they are.

## Time used
