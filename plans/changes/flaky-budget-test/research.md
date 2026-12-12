---
title: "Research — flaky-budget-test"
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
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# flaky budget test — Research

## Topic (bead coding-harness-q0l5)

> Merge-queue run 48974889392 (PR #548, 2026-12-12 13:15 UTC, gates 3.12) failed only in tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free: AssertionError [0.0014889200000425262], 'assert (1 == 1 and 0.0014889200000425262 > 0.8)'. One occurrence; not reproduced, not tried. The PR changes only the model registry and documents, so the failure is taken to be timing, not the change (not proven). The markdownlint errors in the same log belong to an advisory step (continue-on-error).

Stage-2 call, 2026-12-12: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1628 files, 7863 commits, 12 rules.

## Runner exploration — 2026-12-12

## Research: flaky-budget-test (bead coding-harness-q0l5)

Phase 1 explorer output, to be appended to `plans/changes/flaky-budget-test/research.md`. Read-only: nothing was edited, and no runner command was run.

### What exists today

- **The failing test.** `tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free` (criterion 10 of the cheap-before-admission change) runs a real `/bin/sleep 1.5` gate, a real queue holder (`_real_holder`, 30 s default), and real polling (`time.monotonic`, `time.sleep(0.02)`) to wait for a queue entry. It then sleeps 1.0 s in `release_when_queued` before terminating the holder.
- **Its timing assertions.** The test asserts `len(waits) == 1 and waits[0] > 0.8` and `abs((deadlines[2] - deadlines[1]) - waits[0]) < 0.5`. These are wall-clock margins. The failing run recorded `waits[0] = 0.00149`, which is well under the 0.8 s bound. Under the test's own design the holder is held about 1 s after queue entry, so a near-zero measured wait is not what that design predicts. The cause is not established (see unclear).
- **Recorded failures before this one.** The same test id appears as a `FAILED` line in archived findings: `archive/2026-11-26-verify-cheap-before-admission/findings.md` (two entries), `archive/2026-11-26-verify-two-slots/findings.md` (three), `archive/2026-12-07-runner-preflight-gates/findings.md`, and `supervisor-skeleton/findings.md`. I did not read the context of those entries to confirm they share this cause.
- **The repository's timing rule.** `archive/2026-11-16-runner-clock/spec.md`, criterion 4, refutes "a real sleep to expire a budget" and "a test still requiring a child to finish within a small real-time margin" in any runner timing test, and requires an injected clock with controlled wait outcomes. Its Q-1 decision names this test, and `[DETAIL]` in the same spec records that the name was absent from that worktree at `9140bfb6` (2026-11-14). The test is present now.
- **The archived note on the same test.** `archive/2026-11-26-close-budget-clock/research.md` states that this test "uses real sleeps, a real holder and wall-clock tolerances, the exact shape runner-clock criterion 4 refutes", that no exemption or acceptance note for it exists in the tree, and that whether its margins cause the flake is unmeasured.
- **Sibling budget tests.** `tests/test_close_merged_beads.py` and `tests/test_beads_start.py` use a controlled clock (`_monotonic` seam, `CLOCK_WRAPPER`, `_budget_module`) for startup-budget tests. `test_close_merged_beads.py::test_subsecond_startup_remainder_refuses_closures` monkeypatches `time.monotonic` with scripted ticks. These follow the clock-seam pattern that the target test does not.
- **Earlier flaky-test change.** `archive/2026-11-26-flaky-swarm-leak-test/` (spec, research, plan, findings, decisions) is the nearest prior change of the same kind: a flaky test handled as its own change.
- **Handover history.** Several handovers (for example `2026-11-14-night-ten-lanes-parked.md`, `2026-11-12-night-ten-lanes.md`) record flaky tests on main's push runs. The 2026-11-18 handover reportedly says the budget-test flake was "not investigated"; that quote comes from the archived close-budget-clock note, and I did not open the handover itself.
- **Bead report (the only evidence of today's failure).** Merge-queue run 48974889392 (PR #548, 2026-12-12 13:15 UTC, gates 3.12) failed only this test, once; the markdownlint errors in the same log are from an advisory step. This comes from the bead text in `research.md`; I did not open the CI log.
- **The current change folder.** `plans/changes/flaky-budget-test/` holds only `research.md`, which is a skeleton with the bead note above. There is no spec, decisions, design, plan or findings file. `plans/INDEX.md` lists it as `draft`.

### Where it lives

- `tests/test_stage2.py`: the test function (the admission-budget block around its `world`, `_real_holder`, `_holder_acquired`, `_real_gate_shell` helpers) and `test_verification_admission_is_outside_execution_timeout`, the other real-holder test named in the archived runner-clock research.
- `tests/test_close_merged_beads.py` and `tests/test_beads_start.py`: clock-seam budget tests (for comparison).
- `plans/changes/archive/2026-11-16-runner-clock/` and `plans/changes/archive/2026-11-26-close-budget-clock/`: the timing criterion and the note about this test.
- `plans/changes/archive/2026-11-26-verify-cheap-before-admission/plan.md`: names the test as criterion 10.

### What is unclear

- **The cause of the 0.00149 s wait.** Not established. I did not read `scripts/stage2.py`, the `verify_lock` module, or the holder helpers. Whether the holder released early, the admission lock was not held at entry, or `hold_admission` was entered on a different path is open.
- **Whether earlier FAILED entries share this cause.** Their surrounding text was not read.
- **Whether the failure is timing at all.** The bead says the PR changed only the model registry and docs; that is taken as a premise, not verified.
- **Reproduction.** Not attempted (none is claimed in the bead).
- **The CI log** of run 48974889392: not read.
- **The `[DETAIL]` mismatch.** The archived runner-clock note says the test name was absent at `9140bfb6`; the reason it was later added is not recorded in what I read.

### Which files a change would have to touch

Not a design; these are the files the test and its timing rule point at: `tests/test_stage2.py` (the test and its helpers), possibly `scripts/stage2.py` and `scripts/verify_lock.py` (the admission and clock seams, not read), and the timing rule in `plans/changes/archive/2026-11-16-runner-clock/spec.md` criterion 4.

### Neighbours (for the `research.md` header)

Known specs and research that touch this area, as paths:

- `plans/changes/archive/2026-11-16-runner-clock/spec.md`
- `plans/changes/archive/2026-11-26-close-budget-clock/research.md`
- `plans/changes/archive/2026-11-26-verify-cheap-before-admission/plan.md`
- `plans/changes/archive/2026-11-26-flaky-swarm-leak-test/spec.md`
- `plans/changes/swarm-test-speed/research.md` (active)

The `research.md` header still has `provenance: human-written`. The banner in that file says whoever fills it with a model sets `ai-drafted-reviewed` with `produced_by:` and `review:`; that step belongs to the runner, not to this output.
