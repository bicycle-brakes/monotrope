---
title: "Spec — research-dispatch-exit-race"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-9yjt
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, research-dispatch]
class: bounded
adr_files: []
neighbours: []
---

# Spec — research-dispatch-exit-race

The security-refusal precedence test waits for the failing slot's terminal outcome before refusing its sibling (bead `coding-harness-9yjt`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-11-25 the test failed once during a loaded `make verify` and passed three direct reruns. Research on 2026-12-12 identifies its fixed 0.2-second wait as a likely ordering assumption: a slow child can be cancelled before it is recorded as failed. This cause and its failure rate under load were not measured (`research.md`).

## Acceptance criteria

1. When the test's `bad` gate returns a blocked verdict after a successful wait, the dispatcher has already recorded the outcome of `fails`.
   *Refuted by:* The diff shows a successful wait can finish without the dispatcher's terminal callback for `fails` signaling it.
2. If the terminal signal has not arrived within 30 seconds, the gate returns its blocked verdict and the first assertion after dispatch fails with a timeout message.
   *Refuted by:* The diff shows an unbounded wait, a different verdict on expiry, or a missing or later wait-result assertion.
3. The test keeps both slots on the same provider and keeps the existing dispatch arguments, adding only the terminal callback.
   *Refuted by:* The diff changes either provider or an existing dispatch argument.
4. The `bad` gate remains eligible to run while `fails` is in flight.
   *Refuted by:* The diff serializes the slots or otherwise prevents the gate from running concurrently with `fails`.
5. The test removes the fixed 0.2-second sleep from the `bad` gate.
   *Refuted by:* The diff retains that sleep.
6. The test keeps its assertion that the outcome of `fails` is `failed`.
   *Refuted by:* The diff removes or weakens that assertion.
7. The test keeps its assertion that the dispatch exit code is 2.
   *Refuted by:* The diff removes or weakens that assertion.

## Non-goals

Changing production dispatch or its classification of a child that exits near a stop, measuring the failure rate under load, and repairing other timing-dependent tests are outside this change. The classification of a child already exited when the stop is observed remains a question for the maintainer, carried by the orchestrator to the bead and handover. ADR 0020, decision 9, covers stopping and reaping active children as cancelled and security exit 2 taking precedence (`docs/adr/0020-phase-1-research-swarm.md`, read 2026-12-12).

## Protected areas

`scripts/stage2_research_dispatch.py` remains unchanged: the settled scope is the test alone.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond the change artifacts.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes `coding-harness-9yjt` and its last commit carries `Closes-Bead: coding-harness-9yjt`.
- The pull request states that the failure rate under load was not measured; no special runs are required.

## Open decisions

[DETAIL] Use a 30-second bounded wait: it allows substantial startup delay while making a missing signal fail rather than hang. The callback reports the recorded outcome, which closes the window left by observing child exit alone. The ordering and timeout branches are checked in the diff; this change adds no separate expiry test.
