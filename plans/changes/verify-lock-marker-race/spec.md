---
title: "Spec — verify-lock-marker-race"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-tw6g
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, verification]
class: bounded
appetite: 1
adr_files: []
---

# Spec — verify-lock-marker-race

The shared test probe publishes a complete child process ID when its start marker appears (bead `coding-harness-tw6g`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-12 a continuous integration run failed when a test read an empty start marker after waiting only for its existence (`decisions.md`, interview skip). The shared probe writes the marker directly, so the file can exist before its process ID is written (`tests/test_verify_lock.py`, commit `798dbe884`). The assertion behind the 2026-10-31 failure is unknown; the same cause is not established (`research.md`).

## Acceptance criteria

1. When the shared probe publishes its start marker, every observation of the marker at its destination contains the complete decimal process ID of that probe.
   *Refuted by:* An observer sees an empty, partial, malformed, or different process ID at the destination.
2. When a probe has published its start marker, the existing admission and signal tests can use that process ID and retain their existing behavioral assertions.
   *Refuted by:* A marker consumer cannot identify its child or an existing assertion is removed or weakened.
3. When the pull request describes this change, it states that the twenty runs under load requested in the original work item were not made in this change.
   *Refuted by:* The pull request omits that limitation or claims those runs were performed as part of this change.

## Non-goals

- Establishing the cause of the 2026-10-31 failure or measuring the failure rate before and after under load; the interview skip explicitly excludes the twenty-run measurement from this change.
- Changing production admission, lock ownership, signal behavior, timeouts, or the probe's output-interval format.

## Protected areas

Production verification code remains untouched: the measured defect is in the shared test probe's publication of its start marker.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with code: none beyond the change artifacts.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes `coding-harness-tw6g`; its last commit carries `Closes-Bead: coding-harness-tw6g`.
- Special runs: none.

## Open decisions

[DETAIL] Use one hour as the phase-4 appetite: this is a bounded change to one shared test probe and its regression test; the limit is a stop, not an estimate.
