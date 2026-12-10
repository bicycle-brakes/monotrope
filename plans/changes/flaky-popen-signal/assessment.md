---
title: "Assessment — flaky-popen-signal"
category: findings
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-oag7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-10", model: "claude-sonnet-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Assessment — flaky-popen-signal

This file carries the evidence that `findings.md` cannot hold during a repair (the runner owns that file and
restores any edit). The orchestrator moves it into the pull request body and, if it wishes, into `findings.md`.
Written 2026-12-10 from the code and the committed research; the CI run logs themselves were **not read**.

## Cause and production safety (criteria 1 and 10, rows L2-1, L2-2, L2-14)

- **Window.** A worker's `launch` runs `Popen` and registers the child's group inside one `_LIVE_LOCK` hold
  (`scripts/stage2.py`, `launch`). Python runs signal handlers on the main thread, so the main thread's handler
  reaches `kill_live`, which takes the same lock. `kill_live` therefore waits for a launch that is still creating
  its child and then sees it registered. Whichever of two things happens next stops the child: `kill_live`
  signals the registered group, or — if the released worker takes the lock first — the worker's own
  `_LAUNCH_STOPPED` recheck after registration raises `NotStarted`, whose cleanup signals the group and reaps the
  leader (`communicate`). Both orderings end with the leader reaped before `launch` returns or raises.
- **What the diff fixes in production.** `kill_live` used to snapshot the registry and signal the snapshot after
  releasing the lock, and `launch`'s cleanup signalled its group without looking at the registry. A launch that
  finished (reaped, unregistered) between the snapshot and the signal could have its group id signalled after the
  id was free. Now the groups are signalled while the lock is held and only while still registered
  (`verify_lock.signal_group(..., registered=...)`), and a `PermissionError` surfaces instead of being swallowed.
  `test_kill_live_does_not_signal_a_group_its_launch_unregistered_after_the_snapshot` is red on the pre-change
  `kill_live` (it signals the unregistered group) and green now.
- **Observed CI ordering.** The 2026-11-19 log says "1 running program group(s) killed" while a child survived
  (research.md, from the committed handovers; the log was not read). A kill that reports one registered group
  and still leaves the child alive is not explained by the registry race above; the committed evidence does not
  establish which child survived. The old test also recorded **every** fork during `world.run`, so a second,
  unrelated child could be judged as the launch's own child. The test now acts only on the launch under test
  (argv `/bin/sleep 30`), which removes that ambiguity. This is a test-side cause that is **plausible, not
  proven**; production cleanup and reaping are safe for both orderings above by the lock discipline and by
  `test_cancellation_during_timed_launch_stops_and_reaps_the_child` (four parametrizations: both signals, both
  threads).
- The class docstring of `SignalDuringCreation` states only the ordering the test forces: `kill_live` entered,
  the release of the worker not forced to win or lose against it.

## Verification runner (criterion 6, row L2-7)

`scripts/verify_run.py` registers a gate group in `gate_process` on the thread that runs the gate (the main
thread of the runner) and installs `interrupted` only on the main thread. The handler runs on the same thread
that registered, between bytecodes; there is no worker launching gates, so the window between `Popen` and
registration is closed by the deferred signal handlers (`_hold_launch_signals`), not by a lock. The only
remaining hazard is the same one as in `kill_live`: signalling a group the gate's own code already reaped.
`interrupted` now signals only registered groups and keeps raising `GateInterrupted` when a signal is denied
(the denial is chained as its cause). `test_an_interrupt_skips_a_gate_group_that_left_the_registry` is red on
the pre-change handler and green now.

## Sibling failures (criterion 5, row L2-12)

- `test_an_interrupt_on_the_main_thread_kills_the_launched_group[Terminated]` (PR #404, 2026-11-16) and
  `[KeyboardInterrupt]` (PR #419, 2026-11-20, test name from the bead's research, log not read). The two unnamed
  runs 44352084851 and 44697459207 were not read either.
- The sibling injects its interruption in `communicate`, after `Popen` returned and the group was registered, on
  the main thread. The creation window does not exist there, so **the established mechanism does not apply** and
  the test was not rewritten. No evidence exists in the change for a different cause either: the liveness poll is
  a 6 s watchdog (300 × 0.02 s) on a descendant that the test itself orphans, and the failure traces are not
  committed. The failure's cause is therefore **not established**.

## Follow-up for the orchestrator

- Cause: unknown for the sibling failures above (PR #404 Terminated, PR #419 KeyboardInterrupt).
- Evidence: only the handover lines in research.md; no CI trace is committed.
- Test IDs: `tests/test_stage2.py::test_an_interrupt_on_the_main_thread_kills_the_launched_group[Terminated]`
  and `[KeyboardInterrupt]`.
- Next step: read the CI logs of runs 44352084851 and 44697459207 and the PR #404 and #419 runs, then file a
  bead if the failing line is the liveness poll or the leader's `poll()`.
