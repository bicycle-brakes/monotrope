---
title: "Spec — setup-timeout-test-clock"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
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

**Test pipe** — a pipe whose write end the test hands to `git worktree add` alone and then closes on its own side, so that every process started under the hook inherits it and a writer is left exactly while such a process runs.

## Acceptance criteria

1. When a setup step outlasts `HARNESS_LANE_SETUP_TIMEOUT`, `git worktree add` returns before the step reaches its end.
   *Refuted by:* the stub's end marker (`make-woke`) exists when `git worktree add` has returned.
2. When a setup step outlasts the limit, no process started for the step still runs once `git worktree add` has returned, however far the step got.
   *Refuted by:* the test pipe still has a writer after the return (a hook that leaves the step, or a process the step started, running).
3. When a setup step outlasts the limit, `git worktree add` exits 0, the one failure line names the step (`make venv timed out`), the limit (`2s`) and the log, no later setup step runs, and one summary line follows.
   *Refuted by:* a non-zero exit, no or more than one failure line, a line without the step, the limit or the log, a "not started" report, a record of `install`, `python` or `pi`, or no or more than one summary line.
4. If the machine is slow, every check of criteria 1 to 3 gives the same verdict as on a fast machine, and no check of either timeout test requires a record the stub writes.
   *Refuted by:* the slow-machine test fails while carrying every check of criteria 1 to 3, or passes without showing that the simulation took effect (a start record from the stub, or `git worktree add` lasting under 6 s), or a check requires the stub's start record.
5. When either timeout test runs, it bounds the elapsed time of `git worktree add` from above nowhere and waits for no fixed time.
   *Refuted by:* an upper bound on elapsed time, or a `time.sleep`, in either test.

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
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list and, for `tests/test_worktree_setup_hook.py`, by its diff: no test other than the two timeout tests changes.
- Bead: the pull request closes `coding-harness-bxxt.25`, and its last commit carries the trailer `Closes-Bead: coding-harness-bxxt.25`.
- Special runs: none.

## Open decisions

[DETAIL] The two timeout tests are the rewritten `test_setup_timeout_stops_and_reports_step_and_limit` (fast case) and one new slow-machine test, both run by `make verify`; only their assertion messages carry the hook's stderr.
[DETAIL] Criterion 2 is held by the test pipe rather than by process ids the stub writes, because a record needs the stub to make progress within the limit and the pipe does not; `Lane` passes the write end through `pass_fds`; test layout, reversible.
[DETAIL] The slow machine is simulated by the stubs (a 60 s stall, `bd` sleep 4 s), since real load did not reproduce the failure on 2026-12-16; its at-least-7 s rests on fixed sleeps, not on a measured baseline; test values, reversible.
[DETAIL] An overdue stub sleeps 60 s in both tests, so a hook that never stops it costs one minute and fails; a shorter sleep would race the Perl parent's alarm again, and the alarm's value is held by `test_trust_check_does_not_consume_setup_budget`; reversible.
[DETAIL] S-9: reading B — the slow-machine test keeps `STUB_MAKE_SLEEP="60"` after its 60 s stall, so a hook that never stops the stub makes it write `make-woke` there too, at a cost of about two minutes in that test.
[DETAIL] S-10: reading A — the writer check reads the test pipe without blocking right after the return, so a writer that is left turns the test red at once instead of being waited out.
