---
title: "Spec — setup-timeout-test-clock"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-bxxt.25
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-16", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, tests]
class: bounded
appetite: 1
adr_files: []
---

# Spec — setup-timeout-test-clock

The test that a setup step over its time limit is stopped and reported keeps proving that on a slow machine, and no longer fails there while the hook works (bead `coding-harness-bxxt.25`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- On 2026-12-15 the full `make verify` of job 20261215T220149Z-5f742a failed one test, `test_setup_timeout_stops_and_reports_step_and_limit`, with `assert elapsed < 6` at 9.1 s while another lane loaded the machine; the bead records 2 of 7 red runs at a load of about 4.7, one of them "make venv never started" (research, "The failing run").
- The test bounds the whole `git worktree add` at 6 s of wall time, of which the hook spends about 3 s by design (2 s limit, 1 s grace in the Perl wrapper); everything else — Git's checkout, the trust check, the `bd` call, process starts — took 0.2 s on 2026-12-16 and about 6 s in the failing run (research, "Measured margin", at `28bcc4735`).
- The test also requires the `make` stub to write its start record within the 2 s alarm, which a slow process start can miss while the hook still stops and reports the step correctly (research, "Three wall-clock dependencies", point 2).
- Its stop check sleeps to 7.5 s and looks for the stub's end marker; a stub that started late could write the marker after the check, so the check can miss a real fault under load (research, same section, point 3).

## Terms

**Simulated slow machine** — a run of the timeout case in which the `make` stub stalls 60 s before its first record, so it writes nothing before the limit runs out, and the `bd` stub sleeps 4 s, so that `git worktree add` lasts at least 7 s (2 s limit, 1 s grace, 4 s) whatever the machine's speed.

**Test pipe** — a pipe whose write end the test hands to `git worktree add` alone and then closes on its own side, so that every process started under the hook inherits it. The pipe has a writer while some process still holds that inherited write end, and its read end sees end of file once the last holder has ended or closed it; data written into the pipe counts for nothing. The reading is one-way: a step process that closed the descriptor and runs on leaves no writer, and the positive control shows that the write end does reach a live child under the hook.

**Writer wait** — after `git worktree add` returns, the test reads the test pipe until end of file; the wait ends as soon as the last writer is gone and has an emergency limit of 30 s, at which it ends as a red result naming the limit, never as a pass.

**Positive control** — `test_test_pipe_reports_a_running_child`: a `make` stub child left running on purpose under the hook, with no setup limit, must leave a writer on the test pipe when `git worktree add` returns; it belongs to this change as the control that criterion 2's pipe proof needs.

## Acceptance criteria

1. When a setup step outlasts `HARNESS_LANE_SETUP_TIMEOUT`, `git worktree add` returns before the step reaches its end.
   *Refuted by:* the stub's end marker (`make-woke`) exists when `git worktree add` has returned.
2. When a setup step outlasts the limit, every process started for the step that holds the test pipe has ended soon after `git worktree add` returns, however far the step got.
   *Refuted by:* the writer wait reaching its emergency limit (a hook that leaves the step, or a process the step started, running).
3. When a setup step outlasts the limit, `git worktree add` exits 0, the one failure line names the step (`make venv timed out`), the limit (`2s`) and the log, no later setup step runs, and one summary line follows.
   *Refuted by:* a non-zero exit, no or more than one failure line, a line without the step, the limit or the log, a "not started" report, a record of `install`, `python` or `pi`, or no or more than one summary line.
4. If the machine is slow, every check of criteria 1 to 3 gives the same verdict as on a fast machine, and no check of either timeout test requires a record the stub writes.
   *Refuted by:* the slow-machine test fails while carrying every check of criteria 1 to 3, or passes without showing that the simulation took effect (a start record from the stub, or `git worktree add` lasting under 6 s), or a check requires the stub's start record.
5. When either timeout test runs, it bounds the elapsed time of `git worktree add` from above nowhere and sleeps for no fixed time; its only wait is the writer wait, which ends as soon as the last writer is gone.
   *Refuted by:* an upper bound on the elapsed time of `git worktree add`, a `time.sleep`, or a writer wait that ends as a pass when its emergency limit runs out, in either test.

## Non-goals

- Changing the hook (`.beads/hooks/post-checkout`), its Perl wrapper or its 1 s grace.
- The other wall-clock checks in the same file (`test_without_perl_a_hanging_step_still_stops` and the two no-Perl child checks); if one of them fails under load, it gets a bead of its own.
- A guard against a hook that never returns: no test of this file has one today, and the targeted and full test runs keep their own limits.
- Finding where the 6 s of overhead in the failing run were spent.

## Protected areas

`.beads/hooks/post-checkout`: the fault is in the test's assertions, not in the hook.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond this change's artifacts.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list and, for `tests/test_worktree_setup_hook.py`, by its diff: no test other than the two timeout tests and the positive control changes.
- Bead: the pull request closes `coding-harness-bxxt.25`, and its last commit carries the trailer `Closes-Bead: coding-harness-bxxt.25`.
- Special runs: none.

## Open decisions

[DETAIL] The two timeout tests are the rewritten `test_setup_timeout_stops_and_reports_step_and_limit` (fast case) and one new slow-machine test, both run by `make verify`; only their and the positive control's assertion messages carry the hook's stderr.
[DETAIL] Criterion 2 is held by the test pipe rather than by process ids the stub writes, because a record needs the stub to make progress within the limit and the pipe does not; `Lane` passes the write end through `pass_fds`; test layout, reversible.
[DETAIL] The slow machine is simulated by the stubs (a 60 s stall, `bd` sleep 4 s), since real load did not reproduce the failure on 2026-12-16; its at-least-7 s rests on fixed sleeps, not on a measured baseline; test values, reversible.
[DETAIL] An overdue stub sleeps 60 s in both tests, so a hook that never stops it costs one minute and fails; a shorter sleep would race the Perl parent's alarm again, and the alarm's value is held by `test_trust_check_does_not_consume_setup_budget`; reversible.
[DETAIL] S-9: reading B — the slow-machine test keeps `STUB_MAKE_SLEEP="60"` after its 60 s stall, so a hook that never stops the stub makes it write `make-woke` there too, at a cost of about two minutes in that test.
[DETAIL] S-10: reversed by the maintainer on 2026-12-18 (decisions Q-3): the writer check is the writer wait, not one read without blocking, because a step process killed by the hook may not have finished its exit at the instant of the return; the 30 s limit is half the stub's 60 s sleep, so a hook that leaves the step running still turns the test red, after 30 s instead of at once; the positive control keeps the single read, since its child is meant to stay.
[DETAIL] S-12: reading B — the stub's end marker `make-woke` is read after the writer wait, so a step that reached its end at any time before the last writer was gone turns the test red; criterion 1's check reads the marker then.
[DETAIL] S-13: reading A — no `time.sleep` anywhere on the test's path; the writer wait blocks on the read end with `select` for what is left of its limit and reads until end of file.
[DETAIL] S-15: reading A — "writes nothing" means no record a check reads; the stub's `make-pid` line, written only for the cleanup, may come before the stall.
