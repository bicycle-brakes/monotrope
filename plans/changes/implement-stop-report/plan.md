---
title: "Plan — implement-stop-report"
status: draft
implementation_status: none
date: 2026-12-09
last_reviewed: 2026-12-09
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-b46l
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, stage-2]
---

# Plan — implement-stop-report

```text
For you:     A stopped implement attempt shows its reason and ends without trying another model.
Done when:   Tests show saved evidence, a protected report and a distinct stop, including failure boundaries.
Appetite:    Three hours of phase 4 including repairs; stop at the limit.
Not now:     Judging the reason, automatic resumption or changing model routing.
Pre-mortem:  suppose it failed: most likely because a failed call is mistaken for a deliberate stop.
Starts unless you say stop.
```

## Changes

- `scripts/stage2.py`: retain implement answers through the existing protected evidence writer; detect the four ordered nonempty report fields only after a completed call and a measured no-work result. Print the evidence location, quote the protected report in findings, and end with a dedicated exit code distinct from 0, 1 and 2. Preserve existing recovery, safety refusals, time accounting and failure behavior; never retry or checkpoint a recorded stop.
- `tests/test_stage2.py`: exercise both implement routes and the stop, failed-call, incomplete-answer, work-present and evidence-failure boundaries through the runner, including secret protection and the caller's exit code.
- `plans/changes/implement-stop-report/spec.md` and `plans/changes/implement-stop-report/plan.md`: carry the accepted requirements and execution record; the runner writes the phase-4 time entry.
- `plans/changes/implement-stop-report/findings.md`: the runner records the attempt and protected report; the implementation attempt must not edit findings itself.

No held path is needed; leave `prompts/04-implement.md`, model routing, repair outcomes and the model registry untouched. The bounded class has no design phase or ADR.

Explore route recorded in research: Claude Haiku 5.5 (`claude-code-plan`); the record does not state a Stage-2-off reason.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_implement_no_work_saves_protected_answer — missing, truncated or unprotected evidence fails.
- 2: not yet written tests/test_stage2.py::test_implement_no_work_prints_evidence_location — no usable printed location fails.
- 3: not yet written tests/test_stage2.py::test_implement_stop_quotes_protected_report — missing fields or exposed secrets fail.
- 4: not yet written tests/test_stage2.py::test_implement_stop_has_distinct_exit_code — failure, success or refusal code fails.
- 5: not yet written tests/test_stage2.py::test_implement_stop_neither_retries_nor_checkpoints — another call or checkpoint fails.
- 6: not yet written tests/test_stage2.py::test_implement_failed_call_with_stop_text_is_failure — stopped result from partial output fails.
- 7: not yet written tests/test_stage2.py::test_implement_incomplete_stop_retries_as_no_work — a stopped result fails.
- 8: not yet written tests/test_stage2.py::test_implement_stop_text_with_work_does_not_stop — report overriding work fails.
- 9: not yet written tests/test_stage2.py::test_implement_evidence_failure_stops_without_checkpoint — retry or checkpoint fails.

## Verification

`python3 scripts/jobs.py start -- make verify`

Inspect the detached job's result with `python3 scripts/jobs.py list`; phase 6 reviews the finished change. Run the focused stage-2 tests after implementation and each repair.

## Time used

2026-12-09 16:03:40–16:05:19 UTC, 99 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
