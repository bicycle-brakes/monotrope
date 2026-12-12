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

1. When the security-refusal precedence test runs, the refusal occurs only after the failing slot reaches a terminal outcome.
   *Refuted by:* The refusal occurs before the failing slot reaches a terminal outcome.
2. When the failing slot exits unsuccessfully before the sibling is refused, the test checks that its outcome is `failed`.
   *Refuted by:* The test passes with a different outcome for that slot.
3. When the sibling is refused for security after the failure, the test checks that the dispatch exit code is 2.
   *Refuted by:* The test passes with a different exit code.
4. If the failing slot does not reach a terminal outcome, the test fails within a bounded wait.
   *Refuted by:* The test hangs indefinitely or passes after the wait expires.

## Non-goals

Changing production dispatch or its classification of a child that exits near a stop, measuring the failure rate under load, and repairing other timing-dependent tests are outside this change. The production classification is an unsettled question for the maintainer, carried by the orchestrator to the bead and handover.

## Protected areas

`scripts/stage2_research_dispatch.py` remains unchanged: the settled scope is the test alone.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond the change artifacts.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes `coding-harness-9yjt` and its last commit carries `Closes-Bead: coding-harness-9yjt`.
- The pull request states that the failure rate under load was not measured; no special runs are required.

## Open decisions

[DETAIL] Use a bounded synchronization wait in the test so a broken ordering fails instead of hanging; the precise timeout is revisable and is not the ordering mechanism.
