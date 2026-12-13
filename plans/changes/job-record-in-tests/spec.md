---
title: "Spec — job-record-in-tests"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1cza
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, tests]
class: bounded
appetite: 1
adr_files: []
---

# Spec — job-record-in-tests

Tests do not accidentally register their subprocesses in the detached job that runs the suite (bead `coding-harness-1cza`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-13, the three affected test cases failed under a detached job and passed directly: the inherited job-record environment variable caused a process lookup to reach test doubles with an incompatible `communicate` signature. The same inheritance also grew the outer job record with short-lived test processes; one record reached 2.5 MB (`decisions.md`, measured cause). The earlier full-run failure is recorded in `research.md`.

## Acceptance criteria

1. When a test starts with `HARNESS_JOB_RECORD` inherited from the suite's environment, the variable is absent in that test unless the test explicitly sets it.
   *Refuted by:* A test sees the inherited value without setting it.
2. When a test explicitly sets `HARNESS_JOB_RECORD`, code invoked by that test can read the value it set.
   *Refuted by:* The value is absent or replaced after the test sets it.
3. When the isolation is removed, an automated regression fails even when its parent suite was not launched as a detached job.
   *Refuted by:* The regression passes without isolation in an ordinary direct run.
4. When the affected timeout test cases run under a detached job, they pass without writing their process groups into that job's record.
   *Refuted by:* Any affected case fails because of the inherited record or adds its test process group to the outer record.

## Non-goals

- Fixing the separately parked signal-during-process-creation failure without a detached job (bead `coding-harness-oag7`).
- Changing production process launch, job containment, or the timeout test doubles.
- Registering test-created separate sessions in the outer job record: if the job is stopped, those processes end by their own limits (`decisions.md`, FX-2).

## Protected areas

Production code remains untouched because the measured cause is inherited test environment state.

## Definition of Done

- The regression demonstrates the missing-isolation failure, and `make verify` passes under a detached job.
- Documents, models and ADRs moved with code: none beyond the change artifacts.
- The pull request file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes `coding-harness-1cza` and its last commit carries `Closes-Bead: coding-harness-1cza`.
- Special runs: the affected timeout cases under a detached job, with its commit recorded in the pull request.

## Open decisions

[DETAIL] Use one hour as the phase-4 appetite: the change is limited to a shared fixture and its regression; the limit is a stop, not an estimate.
