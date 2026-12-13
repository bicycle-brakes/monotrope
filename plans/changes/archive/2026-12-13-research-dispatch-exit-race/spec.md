---
title: "Spec — research-dispatch-exit-race"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-9yjt
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, research-dispatch]
class: bounded
appetite: 1
adr_files: []
neighbours: []
---

# Spec — research-dispatch-exit-race

The dispatcher records a child that has already exited when a stop is observed according to its exit, and the security-refusal precedence test no longer relies on a fixed delay (beads `coding-harness-9yjt` and `coding-harness-xynp`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-11-25 the precedence test failed once during a loaded `make verify` and passed three direct reruns. Research on 2026-12-12 identifies its fixed 0.2-second wait as a likely ordering assumption; neither the cause nor the failure rate under load was measured. The same research identifies a production race: after a communication timeout the dispatcher can record a child that has already exited as cancelled when it observes a stop. The maintainer chose to correct that record on 2026-12-12 (`decisions.md`, Q-1).

## Acceptance criteria

1. When a stop is observed after the launched process has exited on its own and its output closes within one further dispatcher wait tick, the dispatcher records `ok` for exit code zero and `failed` for a nonzero exit code, retaining its return code and output without signalling it.
   *Refuted by:* Such a process is signalled or recorded as cancelled, or its exit code or output is lost.
2. When a stop is observed while the launched process is still running, or its output does not close within one further dispatcher wait tick after it has exited, the dispatcher uses the existing stop, reap and output collection path and records `cancelled`.
   *Refuted by:* Such a process or group bypasses that cleanup path or is recorded as an ordinary exit.
3. When a security refusal stops a stage, the dispatch exit code remains 2 even if another required slot failed.
   *Refuted by:* The stage returns another exit code for that combination.
4. When the precedence test's `bad` gate returns a blocked verdict after a successful wait, the dispatcher has already recorded the outcome of `fails`.
   *Refuted by:* A successful wait can finish without the terminal callback for `fails` signaling it.
5. If the terminal signal has not arrived within 30 seconds, the gate returns its blocked verdict and the first assertion after dispatch fails with a timeout message.
   *Refuted by:* The wait is unbounded, expiry changes the verdict, or the first assertion does not fail on expiry.
6. The precedence test keeps both slots on the same provider and its existing dispatch arguments, adding only the terminal callback.
   *Refuted by:* Either provider or an existing dispatch argument changes.
7. The `bad` gate remains eligible to run while `fails` is in flight.
   *Refuted by:* The slots are serialized or the gate cannot run concurrently with `fails`.
8. The precedence test removes the fixed 0.2-second sleep from the `bad` gate.
   *Refuted by:* That sleep remains in the gate.
9. The precedence test keeps its assertion that the outcome of `fails` is `failed`.
   *Refuted by:* The assertion is removed or weakened.
10. The precedence test keeps its assertion that the dispatch exit code is 2.
    *Refuted by:* The assertion is removed or weakened.

11. When a controlled process double times out on its first wait after exiting with a stop set, a test checks both exit outcomes, return codes and output, and a counterpart with output still open checks cancellation.
    *Refuted by:* The tests pass when the exited process is cancelled or when output still open is treated as an ordinary exit.

## Non-goals

Measuring the failure rate under load and repairing other timing-dependent tests are outside this change. Timeout classification without a stop and the security-refusal policy for active children remain as before (ADR 0020, decision 9, `docs/adr/0020-phase-1-research-swarm.md`).

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond the change artifacts.
- The non-goals remain unbuilt, shown by the pull request's file list.
- The pull request closes `coding-harness-9yjt` and `coding-harness-xynp`; its last commit carries the applicable `Closes-Bead` trailers.
- The pull request states that the failure rate under load was not measured; no special runs are required.

## Open decisions

[DETAIL] One further dispatcher wait tick bounds the output-close check; an open pipe remains on the existing cancellation path, including its existing output-collection limits (decisions.md, FS-6 and FS-7).

[DETAIL] The precedence test waits up to 30 seconds for the recorded-outcome callback: this preserves the settled bound and fails instead of hanging if the signal is missing. The wait and its expiry are reviewed in the diff.

[DETAIL] SR-4: the exit check belongs to the stop only; a process that exits on its own after its allowance is spent, with no stop set, stays `timed-out` as today.

[DETAIL] SR-5: whether the process has exited is checked before any further wait; one still running when the stop is observed stays `cancelled` even if it would exit a moment later, and the controlled-double test covers that case too.
