---
title: "Spec — jobs-marker-race"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-iqe7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, jobs]
class: bounded
appetite: 1
adr_files: []
---

# Spec — jobs-marker-race

The reparented descendant test reads its grandchild's complete PID without a marker publication race (bead `coding-harness-iqe7`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-09 one full verification failed when the test observed the PID marker before its contents were written; its frequency was not measured. On 2026-12-12, research found that `tests/test_jobs.py::test_stop_reparented_session_descendant` waits for existence before parsing, and its cleanup also parses any existing marker, so an empty marker can mask the original failure.

## Acceptance criteria

1. When the descendant test observes its PID marker, the marker contains the complete PID of that grandchild.
   *Refuted by:* An empty, partial or different PID is visible at the marker path.
2. If the descendant test fails before a complete PID is available, its cleanup preserves the original failure without attempting to signal an invalid PID.
   *Refuted by:* An absent, empty or malformed marker produces a cleanup exception or an invalid signal target.
3. When the descendant test obtains the PID, it still verifies that stopping the job terminates the reparented session descendant.
   *Refuted by:* The test passes while that descendant remains running after the stop.

## Non-goals

Changing job launcher or containment behavior, other marker tests, and measuring the frequency of the observed failure are outside this change.

## Protected areas

Production job launcher and containment code remain untouched because the observed race is in the test's marker protocol.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with code: none beyond this change's artifacts.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- Bead: the pull request closes `coding-harness-iqe7`, and its last commit carries `Closes-Bead: coding-harness-iqe7`.
- Special runs: none.

## Open decisions

[DETAIL] Publish the complete PID atomically at the marker path: checking for digits alone could accept a partially written PID, whereas publication after the write makes existence sufficient. Cleanup treats an unreadable or invalid marker as unavailable so it cannot hide the original failure.
