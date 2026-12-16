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

**Slow machine** — a run in which the `make` stub does not write its start record before the limit runs out, and the work around the setup step makes `git worktree add` last 6 s or longer.

## Acceptance criteria

1. When a setup step outlasts `HARNESS_LANE_SETUP_TIMEOUT`, `git worktree add` returns before the step reaches its end.
   *Refuted by:* the stub's end marker (`make-woke`) exists when `git worktree add` has returned.
2. When a setup step outlasts the limit, the step's process is gone once `git worktree add` has returned.
   *Refuted by:* the process id the stub recorded for itself still exists after the return.
3. When a setup step outlasts the limit, the one failure line names the step (`make venv timed out`), the limit (`2s`) and the log, and no later setup step runs.
   *Refuted by:* no or more than one failure line, a line without the step, the limit or the log, a "not started" report, or a record of `install`, `python` or `pi`.
4. If the machine is slow, the checks of criteria 1 to 3 give the same verdict as on a fast machine.
   *Refuted by:* a test that runs the timeout case on a simulated slow machine fails, for example on a start record the stub never wrote or on the elapsed time.

## Non-goals

- Changing the hook (`.beads/hooks/post-checkout`), its Perl wrapper or its 1 s grace.
- The other wall-clock checks in the same file (`test_without_perl_a_hanging_step_still_stops` and the two no-Perl child checks); if one of them fails under load, it gets a bead of its own.
- Finding where the 6 s of overhead in the failing run were spent.

## Protected areas

`.beads/hooks/post-checkout`: the fault is in the test's assertions, not in the hook.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond this change's artifacts.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- Bead: the pull request closes `coding-harness-bxxt.25`, and its last commit carries the trailer `Closes-Bead: coding-harness-bxxt.25`.
- Special runs: none.

## Open decisions

[DETAIL] A slow machine is simulated by the stubs (a start delay longer than the limit before the `make` stub's start record, a 3 s sleep in the `bd` stub), since real load did not reproduce the failure on 2026-12-16; test values, reversible.
[DETAIL] An overdue stub sleeps 60 s, so a hook that never stops it costs one minute and fails, while a correct run never waits for it; a test value, reversible.
[DETAIL] Every assertion message of the timeout tests carries the hook's stderr, so a future failure shows which path the hook took; reversible.
