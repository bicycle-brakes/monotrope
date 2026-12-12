---
title: "Plan — flaky-budget-test"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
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

1. Change `tests/test_stage2.py`: replace the real sleep, holder, release thread and polling in `test_before_admission_execution_budget_is_shared_and_wait_free` with `FakeClock`, scripted gate execution and a test-local admission context that advances the same clock on entry. Exercise the actual scheduler through `_scheduled_verify` or its existing verification caller with the world's gate selection; record gate order, deadlines and remaining allowances. Use distinct positive cheap execution and admission durations, and assert one admission, cheap gates before it, and a protected gate after it. Assert the cheap gates retain the same deadline, the protected deadline advances exactly by the controlled wait, and remaining time reflects cheap execution but excludes that wait. Keep a check that a protected gate exceeding the remaining shared allowance fails; ensure doubles run the intended gate commands rather than silently bypassing them.
2. Check the test's sensitivity by temporarily introducing each fault with test-local patches separately: reset the deadline between gates; omit the admission-wait extension. Each fault must make the targeted test fail; restore both before completing the change. If this cannot be done without a production edit in the delivered change, stop as specified.
3. `plans/changes/flaky-budget-test/spec.md` and `plans/changes/flaky-budget-test/plan.md` define and record this test-only change; update them only to reflect accepted review outcomes. Do not edit other tests or production files.

Stage-1 route: explore · model claude-haiku-5-5 · reason: not recorded in `research.md`.

## Criterion ledger

- 1: tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free — resetting the deadline after a cheap gate makes the test fail.
- 2: tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free — charging the admission wait makes the test fail.
- 3: not a test — phase-6 review inspects the target test for real delays, a holder, polling and timing tolerances.
- 4: tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free — a cheap gate, the single admission or the protected gate is skipped.

## Verification

```sh
python3 -m pytest -q tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free
python3 scripts/jobs.py start -- make verify
```

Inspect the detached verification job's exit and record the targeted run and fault checks alongside it. The runner owns the final full verification and commit.

## Time used

2026-12-12 18:31:30–18:34:11 UTC, 162 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
