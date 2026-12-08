---
title: "Spec — affected-tests-only"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-s3kf
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, verification]
class: architectural
adr_files: [docs/adr/0025-targeted-check-after-repair.md, docs/adr/0027-coverage-union-draft.md]
neighbours:
  - plans/changes/archive/2026-11-06-verify-duration/spec.md
  - plans/changes/archive/2026-11-26-slip-counter/spec.md
  - plans/changes/archive/2026-11-16-repair-targeted-check/spec.md
  - plans/changes/archive/2026-11-16-targeted-check-more-verbs/spec.md
---

# Spec — affected-tests-only

Add measured test coverage to the existing targeted check (bead `coding-harness-s3kf`). Research: `research.md`; decisions: `decisions.md`.

## Problem

- At research baseline `b6c962452dde` on 2026-12-07, the targeted check selected whole linked test files, and shared infrastructure changes required the full check (`research.md`, synthesis, topic 1). The maintainer's 2026-12-07 measurements were 1,340 seconds for `tests/test_stage2.py` with six workers and 2,274 seconds for `make verify` (decision Q-5).
- The selector has no persisted coverage input; its static links can miss runtime relationships (`research.md`, synthesis and H-78). The gain from the proposed union has not been measured.

## Terms

**Coverage map**: local per-test observations of executed production files from a complete full test run. **Snapshot**: the exact checkout identity from `verify_run.tree_snapshot`. **Slip**: an observed green targeted run followed by a red full run on the same measurable tree, configuration and repository.

## Acceptance criteria

1. When a targeted check selects tests, it includes every surviving whole test file selected by the existing static closure or named by a valid coverage map for a changed production file.
   *Refuted by:* either input names a surviving test file that is omitted.
   *Basis:* `decisions.md#Q-2`
2. When coverage data is missing, stale, incomplete, incompatible or unreadable, selection behaves as it did without coverage data.
   *Refuted by:* a broken map causes a narrower selection, failure to select, or a new refusal.
   *Basis:* `decisions.md#Q-2`
3. When a full test run completes successfully on a stable measurable snapshot, its local coverage map is published for that checkout and snapshot.
   *Refuted by:* a successful complete run leaves no usable map for its snapshot.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-4`
4. If a full run fails, is interrupted, changes its snapshot, or cannot measure coverage completely, it does not publish that run as a valid map.
   *Refuted by:* a partial or mixed map is accepted as complete.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-4`
5. While a map is used, it is scoped to the checkout and keyed by the exact `verify_run.tree_snapshot` identity of the measured baseline.
   *Refuted by:* data from another checkout or snapshot is treated as valid.
   *Basis:* `decisions.md#Q-2`
6. While the targeted route runs, every existing fallback and refusal, including the implement-only new-code-without-test refusal, remains effective.
   *Refuted by:* a previously unsafe input or untested new production file passes because coverage exists.
   *Basis:* `decisions.md#Q-2`
7. If a targeted check fails, times out or cannot launch, the attempt fails without replacing that result with a full check.
   *Refuted by:* a succeeding full check overrides a targeted failure.
   *Basis:* `decisions.md#Q-3`
8. While the change is in use, a green targeted check does not replace the full check before phase 6 or merge.
   *Refuted by:* either admission accepts targeted green as full green.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-3`
9. When coverage is collected, the locked coverage.py dependency writes its native data locally without a hosted service.
   *Refuted by:* another tracer, an unlocked dependency, a different data format or remote collection is used.
   *Basis:* `decisions.md#Q-4`
10. When the runner is delivered by the kit, the selector and its coverage.py dependency are available in the receiving repository.
    *Refuted by:* the delivered runner cannot collect or read coverage because either is absent.
    *Basis:* `decisions.md#Q-6`
11. When the pull request reports results, it compares measured targeted-check duration with the 2026-12-07 baselines and reports the slip count since this change with uncountable observations identified.
    *Refuted by:* the comparison, count, date or incomplete-evidence disclosure is missing.
    *Basis:* `decisions.md#Q-5`, `decisions.md#Q-7`
12. When a slip is observed, it is treated as a selector correctness finding rather than an accepted minor limit.
    *Refuted by:* the pull request accepts a recorded miss as a minor limit.
    *Basis:* `decisions.md#Q-5`
13. When implementation starts, the first module cut of the runner change (bead `coding-harness-vg9`) has merged.
    *Refuted by:* phase 4 starts before that merge.
    *Basis:* `decisions.md#Q-1`

## Non-goals

No coverage-only replacement of static links, new verification gate, hosted collection, dashboard, altered gate ordering, or runner module cut. A faster targeted check is an aim, not a promised threshold; a union of whole-file selections cannot by itself select fewer files than the existing closure.

## Protected areas

`decisions/gates.yaml` stays unchanged; existing full-verification and refusal doctrine remains in force.

## Definition of Done

- `make verify` green, and the pull request reports the measurements in criterion 11.
- The pull request carries the amendment to `docs/adr/0025-targeted-check-after-repair.md`; the maintainer decides it by merge.
- Protected areas and non-goals are checked against the pull request's file list.
- The last commit carries `Closes-Bead: coding-harness-s3kf`.

## Open decisions

[DETAIL] Reuse whole test files as the selection unit: this preserves the existing closure contract and avoids inventing test-level narrowing. Consequently any speed gain is unmeasured and cannot come from unioning those selections alone.
