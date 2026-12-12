---
title: "Decisions — flaky-budget-test"
category: decisions
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-q0l5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — flaky-budget-test

## SKIP · interview

status: skipped
reason: bounded test bug with one measured failure (merge-queue run 48974889392, 2026-12-12) and a standing rule that says what such a test must use: a controlled clock and controlled wait outcomes instead of real sleeps and small real-time margins (`plans/changes/archive/2026-11-16-runner-clock/spec.md`, criterion 4). The maintainer made the timing-dependent tests part of night run 2026-12-11-a ("Wackelige Tests reparieren"). The change stays in `tests/`: `scripts/stage2.py` is not edited while the runner split is open (the run's plan); if the test cannot be made deterministic without a change there, the draft says so and the change waits.

## Flash spec round — settled by the orchestrator (2026-12-12)

23 rows, all taken; nothing here was run. They name four choices.

- **FS-1 · what is rewritten (the small rows together):** only `tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free`, in place and under its name; no other test changes. It drives the real scheduler in the test process with a controlled clock and a scripted double for the launched programs, so no gate runs as a real child; a gate counts as executed when the scheduler hands that gate's own command to the double, and the test asserts the commands and the exact allowance each one received. Replacing the launch and clock functions inside the test is no production change.
- **FS-2 · the third criterion can go red (F1-4, F2-4, F3-4, F5-2, MAJOR):** the test itself makes a real sleep, a real lock holder and a real child start raise while it runs, so putting one back fails it.
- **FS-3 · the fault checks stay in the tree:** the two faults, a reset allowance and a charged admission wait, are planted by test-local doubles in tests that expect the budget check to fail; no production switch is added.
- **FS-4 · the reading that failed (F4-2, MAJOR):** why a real admission returned after 0.0015 s stays outside this change and moves to bead coding-harness-fcnc, which the pull request names; `test_verification_admission_is_outside_execution_timeout` stays unchanged. Correction of 2026-12-13, after lens row L1-1: an earlier wording said that test keeps a real holder; it does not, it simulates its queue on the controlled clock. After this change no test in that file starts a real admission holder for this path, so bead coding-harness-fcnc starts from none.

## Opus round 1 — settled by the orchestrator (2026-12-12)

Four rows, all taken in the stricter reading; nothing here was run.

- **FS-5 (O-1 to O-4 together):** the test's guard refuses gate and holder processes and real sleeps, while the scheduler's own git and tool calls run; the real admission lock is not entered. A fault check changes what the real scheduler hands to the launch double, not the values the check reads, and the whole budget exercise goes red under it; the test may substitute further functions of the scheduler's module inside the test where that needs it. The launch double decides an overrun by comparing the gate's scripted duration with the allowance the scheduler handed it and fails the way the real launch does. The orchestrator reads the diff to see that no other existing test changed, because the file list cannot show it.

## Spec-review round 2 (fallback model) — settled by the orchestrator (2026-12-12)

The Opus call failed twice and `deepseek-v4.1-flash` reviewed in its place. Three rows, all taken; nothing here was run.

- **FS-6 · the exercise and where a timeout is seen (O2-1, O2-2):** the test drives the verification scheduler's own entry, not the implement route, so the starting-tree preflight and the model stand-ins are no part of it; a timeout is observed as the scheduler's own timeout exception.
- **FS-7 · a fault check must fail for its reason (O2-3, MAJOR):** each of the two fault checks expects exactly the failure of the allowance comparison it plants, recognised by that assertion's message; any other failure, the guard's included, fails the check.

