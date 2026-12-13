---
title: "Plan — flaky-budget-test"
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
tags: [plan, tests, timing]
---

# Plan — flaky-budget-test

```text
For you:     The admission-budget test checks the same budget rules without depending on machine timing.
Done when:   The controlled test detects budget resets and charged waits, and make verify passes.
Appetite:    2 hours of phase 4, repairs included; a stop, not an estimate.
Not now:     Production changes, other timing tests, or finding the CI failure's cause.
Pre-mortem:  suppose it failed: most likely because the simulated path bypasses the scheduler.
Starts unless you say stop.
```

## Files and steps

1. In `tests/test_stage2.py`, rewrite `test_before_admission_execution_budget_is_shared_and_wait_free` in place. Drive `_scheduled_verify` in-process using the world's selected gates, `FakeClock`, a scripted `stage2.launch` and a test-local admission context. Assert each selected gate's own command, order, exact deadline and remaining allowance, and one admission. Use distinct positive cheap execution and admission durations. The launch double compares a protected gate's scripted duration, greater than the correct remaining allowance but less than a fresh one, against the scheduler-supplied allowance and raises `StepTimedOut` as the real launch does; assert the timeout propagates. Guard real `time.sleep`, gate and holder process starts, and entry to the real admission lock during the exercise, while allowing scheduler git and tool processes; set up the world before installing guards. Do not edit any other existing test.
2. In the same file, add persistent `test_budget_check_rejects_reset_allowance` and `test_budget_check_rejects_charged_admission_wait`. Factor the entire budget exercise into test-local code shared with the target test; each fault double separately changes the allowance the real scheduler hands to the launch double and expects the corresponding allowance assertion's message, without rewriting the launch double's recorded values. An unrelated failure must fail the fault check. Scheduler-module functions may be substituted locally. Do not modify production files, even temporarily. If these checks cannot be made meaningful through test-local doubles, stop under the spec's constraint.
3. `plans/changes/flaky-budget-test/spec.md` and `plans/changes/flaky-budget-test/plan.md` carry the specification and this plan; `plans/changes/flaky-budget-test/findings.md` records the review. The orchestrator inspects the final diff for edits to other existing tests. No design or ADR is due for a bounded change.

Stage-1 route: explore · endpoint claude-code-plan · model claude-haiku-5-5 · reason for fallback: not recorded in `research.md`.

## Criterion ledger

- 1: tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free — a fresh allowance after cheap execution passes unnoticed.
- 2: tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free — the admission wait reduces the protected allowance.
- 3: tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free — a real sleep, gate or holder process, or real admission lock entry succeeds during the exercise.
- 4: tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free — a selected command or the admission order is wrong.
- 5: tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free — an over-budget protected gate succeeds.
- 6: tests/test_stage2.py::test_budget_check_rejects_reset_allowance — the budget check accepts a reset allowance.
- 6: tests/test_stage2.py::test_budget_check_rejects_charged_admission_wait — the budget check accepts a charged wait.

## Verification

```sh
python3 -m pytest -q tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free tests/test_stage2.py::test_budget_check_rejects_reset_allowance tests/test_stage2.py::test_budget_check_rejects_charged_admission_wait
python3 scripts/jobs.py start -- make verify
```

Inspect the detached verification job's exit and record the targeted run alongside it. The runner owns the final full verification and commit.

## Time used

2026-12-12 18:31:30–18:34:11 UTC, 162 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 18:49:48–18:52:02 UTC, 134 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 19:03:40–19:05:56 UTC, 136 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 21:43:20–21:45:21 UTC, 121 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 21:59:11–22:30:08 UTC, 1857 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
2026-12-13 05:04:03–05:51:27 UTC, 2845 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
2026-12-13 06:34:16–07:18:24 UTC, 2648 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
