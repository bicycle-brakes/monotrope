---
title: "Spec — test-suite-speed"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-dca4
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, tests, speed]
class: bounded
appetite: 4
adr_files: []
neighbours: []
---

# Spec — test-suite-speed

Reduce the cost of the measured slow repair tests while preserving their coverage (bead `coding-harness-dca4`, test suite speed). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- On 2026-12-07 at branch base `122dfd932`, a six-worker run took 1,890 seconds and had four failures; 49 of its 50 slowest calls were in `tests/test_stage2.py`, including repair and guard-proof tests (`research.md`, measurement). The failures mean this run is timing evidence, not a green baseline.
- The three slowest named calls took 102.12, 77.77 and 57.22 seconds respectively in that run; their tests exercise multiple repair attempts and real proof checks (`research.md`, measurement; `tests/test_stage2.py`).

## Acceptance criteria

1. When the three measured slowest test functions run, they preserve their existing scenarios and assertions, including real repair and proof execution where those scenarios exercise it.
   *Refuted by:* a missing scenario or assertion, or a stand-in replacing a proof whose real execution the test checks.
2. When one test changes its temporary repository or stand-in state, another test's starting state remains independent.
   *Refuted by:* a mutation in one test visible in another test's starting state.
3. When the three named functions are measured before and after the change, the sum of their median call durations is lower after the change on the same machine and with the same serial command.
   *Refuted by:* missing or unmatched measurements, or an after sum greater than or equal to the before sum.
4. When the change is reviewed, all existing tests, gates and acceptance criteria remain present.
   *Refuted by:* a deleted test or parameter case, gate or acceptance criterion.

## Non-goals

- A duplicate-test audit; it requires a separate decision.
- Production code, dependencies, gate commands, CI configuration and other test files.
- A promise that a full parallel verification run will improve by a particular amount; its workload and contention vary.

## Protected areas

`tests/test_stage2_swarm.py` and the tests assigned to `slow-test-fixes` are outside this change, avoiding overlap with those changes.

## Definition of Done

- `make verify` green; the pull request records the matched timing evidence and revisions.
- Documents, models and ADRs moved with the code: none beyond this change's artefacts.
- Protected areas and non-goals remain untouched, shown by the pull request's file list.
- The pull request closes `coding-harness-dca4` and its last commit carries `Closes-Bead: coding-harness-dca4`.
- Special runs: the matched before and after measurements, with their revisions in the pull request.

## Open decisions

[DETAIL] Compare the three slowest named functions using three serial runs per revision and the sum of their median call times: this limits noise without inventing a percentage target unsupported by a matched baseline.

[DETAIL] Limit this slice to the three slowest measured functions; this makes the first improvement reviewable while retaining the wider measurement for later work.

None open.
