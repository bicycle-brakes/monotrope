---
title: "Spec — flaky-budget-test"
status: draft
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-q0l5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, tests, timing]
class: bounded
appetite: 2
adr_files: []
---

# Spec — flaky-budget-test

The admission-budget test checks the shared execution allowance without depending on machine timing (bead coding-harness-q0l5 — flaky budget test). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-12 the reported merge-queue failure recorded an admission wait of approximately 0.00149 seconds against the test's greater-than-0.8-second assertion. The CI log was not read and the cause was not established. The test uses a real sleeping gate, holder, polling and timing margins; the standing runner-clock criterion instead calls for a controlled clock and wait outcomes (`research.md`, 2026-12-12).

## Acceptance criteria

The budget test means `tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free`, rewritten in place. The budget exercise drives the verification scheduler's own `_scheduled_verify` entry in the test process, outside the implement route, starting-tree preflight and model stand-ins. A gate is dispatched when its own selected command is handed to the scripted launch double, not when a child process runs.

1. When cheap gates consume controlled execution time, the budget test checks the exact remaining allowance for each dispatched gate.
   *Refuted by:* a reset to a fresh allowance after cheap work passes the check.
2. When admission consumes controlled waiting time, the budget test checks that the protected gate's exact allowance excludes that wait.
   *Refuted by:* an allowance reduced by the simulated wait passes the check.
3. While the budget exercise runs, attempts to sleep for real, start a gate or holder process, or enter the real admission lock raise an error; the scheduler's own git and tool processes may run.
   *Refuted by:* any forbidden operation succeeds during the exercise.
4. When the budget test runs, it checks the selected cheap and protected commands in order with exactly one admission between them.
   *Refuted by:* a wrong, omitted, repeated or reordered command, or an omitted or repeated admission, passes the check.
5. When a protected gate's scripted duration exceeds its correct remaining allowance but fits a fresh allowance, the launch double compares that duration with the allowance handed to it and the budget test checks that the scheduler raises its `StepTimedOut` exception.
   *Refuted by:* the gate succeeds with the correct remaining allowance, or a fixed timeout outcome hides a reset allowance.
6. When test-local doubles separately plant a reset allowance and a charged admission wait before the real scheduler hands the allowance to the launch double, persistent fault checks each expect the whole budget exercise to fail specifically at the corresponding allowance comparison, identified by its assertion message.
   *Refuted by:* either fault passes the exercise, an unrelated failure satisfies a fault check, the fault only changes recorded values after dispatch, or its fault check is absent from the delivered suite.

## Non-goals

Establishing the cause or frequency of the reported CI failure is separate follow-up work (bead `coding-harness-fcnc` — investigate the near-zero admission wait); the pull request names it. Real admission behavior is not covered by the rewritten test. `test_verification_admission_is_outside_execution_timeout` and other existing tests stay unchanged. If a deterministic test requires a production-file edit, stop and return the constraint for a separate decision.

## Protected areas

Production files, including `scripts/stage2.py` and `scripts/verify_run.py`, stay untouched, even temporarily: the recorded interview skip confines the fix to tests while the runner split is open. Test-local substitutions of scheduler-module functions, including clock, launch and admission, are allowed at run time.

## Definition of Done

- `make verify` and the targeted budget and persistent fault checks are green.
- Documents changed with the test: this spec and `plan.md`; no ADR.
- The orchestrator inspects the diff to confirm that other existing tests are unchanged, and the file list to check protected paths; the temporary-edit constraint also applies during implementation.
- The pull request closes bead `coding-harness-q0l5` — flaky budget test — and its last commit carries `Closes-Bead: coding-harness-q0l5`.
- Special runs: targeted budget and fault checks, with the tested commit named in the pull request body.

## Open decisions

[DETAIL] The implementation appetite is two hours, including repairs: this bounds a test-only fix and is reversible.

[DETAIL] O3-1: the protected gate's allowance is compared in two one-sided assertions with their own messages, not more than the allowance left after the cheap work and not less than it, so a reset fails only the first and a charged admission wait only the second.

[DETAIL] O3-2: the holder helpers that only the old form of this test called are removed with the rewrite.
