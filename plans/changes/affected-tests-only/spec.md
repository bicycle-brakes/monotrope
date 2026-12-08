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
adr_files: [docs/adr/0025-targeted-check-after-repair.md]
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

**Coverage map**: local per-test observations of executed production files from a complete full test run. **Code snapshot**: a hash of the tracked Python file contents at one commit. A map is matched against the targeted check’s `against` commit. **Slip**: an observed green targeted run followed by a red full run on the same measurable tree, configuration and repository.

## Acceptance criteria

Criteria 3 and 5 retain conflicting snapshot identities pending the decision below; the merge-relative slip count in criterion 11 cannot be measured before merge.

1. When a targeted check selects tests, it includes every surviving whole test file selected by the existing static closure or named by a valid coverage map for a changed production file.
   *Refuted by:* either input names a surviving test file that is omitted.
   *Basis:* `decisions.md#Q-2`
2. When coverage data is missing, stale, incomplete, incompatible or unreadable, selection behaves as it did without coverage data.
   *Refuted by:* a broken map causes a narrower selection, failure to select, or a new refusal.
   *Basis:* `decisions.md#Q-2`
3. When a coverage-enabled full verification succeeds with all tracked Python files equal to HEAD and complete data from every worker and Python child process, its local coverage map is published for that checkout and HEAD code snapshot.
   *Refuted by:* a successful complete run leaves no usable map for its snapshot.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-4`
4. If a coverage-enabled full verification fails, is interrupted, changes its snapshot, or cannot combine complete worker and Python child-process data, it does not publish that run as a valid map.
   *Refuted by:* a partial or mixed map is accepted as complete.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-4`
5. While a map is used, it is scoped to the checkout and keyed by the exact `verify_run.tree_snapshot` identity of the measured baseline (decision Q-2).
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
9. When coverage is collected, coverage.py locked in the development dependencies writes native data under `${XDG_STATE_HOME:-~/.local/state}/coding-harness/coverage/<checkout>/` without a hosted service.
   *Refuted by:* another tracer, an unlocked dependency, a different data format or remote collection is used.
   *Basis:* `decisions.md#Q-4`
10. When the kit is built, every new coverage map module and test plugin is listed as a mechanism and its empty-repository probe passes without coverage.py installed.
    *Refuted by:* a new module or plugin lacks a mechanism entry, or the probe fails without coverage.py.
    *Basis:* `decisions.md#Q-6`
11. When the pull request reports results, it reports three repetitions at six workers for each of three named deltas (a script, a test file and shared infrastructure), their selection and duration against the 1,340-second test-file baseline of 2026-12-07, alongside the 2,274-second full-check baseline and the slip count since this change’s merge, identifying uncountable observations and excluding implement-route checks.
    *Refuted by:* the comparison, count, date or incomplete-evidence disclosure is missing.
    *Basis:* `decisions.md#Q-5`, `decisions.md#Q-7`
12. While this pull request and its edited documents describe a slip, they treat it as a selector correctness finding rather than an accepted minor limit.
    *Refuted by:* the pull request accepts a recorded miss as a minor limit.
    *Basis:* `decisions.md#Q-5`
13. When implementation starts, a module cut of the runner change (bead `coding-harness-vg9`) that moves code out of `scripts/stage2.py` or splits `tests/test_stage2.py` has merged.
    *Refuted by:* phase 4 starts before that merge.
    *Basis:* `decisions.md#Q-1`

## Non-goals

No new ADR file or ADR number, coverage-only replacement of static links, new verification gate, hosted collection, dashboard, altered gate ordering, or runner module cut. A faster targeted check is an aim, not a promised threshold; a union of whole-file selections cannot by itself select fewer files than the existing closure.

## Protected areas

`decisions/gates.yaml` stays unchanged; existing full-verification and refusal doctrine remains in force.

## Definition of Done

- `make verify` green, and the pull request reports the measurements in criterion 11.
- The pull request adds no file under `docs/adr/` and carries the amendment to `docs/adr/0025-targeted-check-after-repair.md`; the maintainer decides it by merge.
- Protected areas and non-goals are checked against the pull request's file list.
- The last commit carries `Closes-Bead: coding-harness-s3kf`.

## Open decisions

[DETAIL] Reuse whole test files as the selection unit: this preserves the existing closure contract and avoids inventing test-level narrowing. Consequently any speed gain is unmeasured and cannot come from unioning those selections alone.

[DETAIL] Coverage collection is enabled with `HARNESS_COVERAGE_MAP=1`; runner-started full checks set it, while manual and CI runs do not unless explicitly enabled. Report traced and untraced full-check times at equal worker counts; overhead above ten percent is a finding. Keep the last five code snapshots per checkout. A receiving repository declares coverage.py itself; when it is absent, selection retains the static closure and prints one notice per run. Whoever observes a slip files a selector finding. These choices make collection and its limits observable (review rows S-3–S-10; `decisions.md#Q-7`).

[DECISION] Snapshot identity (review row S-2)

Topic: Which baseline identifies a reusable coverage map?
Intention: The selector needs a map from before the attempted edits while preserving the agreed isolation.
Today: Decision Q-2 names the exact `verify_run.tree_snapshot`; the round-one detail instead proposes a hash of tracked Python files at the `against` commit. The two identities are different, and findings or other non-Python edits change the former.
Repository change: The chosen identity determines which full-run measurements may be reused by an attempt.
Architecture change: Both options retain local checkout-scoped storage; they differ in what makes a stored map valid.

Goal in one sentence: Make map reuse possible without silently replacing the agreed identity.
Options: Use the `against` commit's Python-content identity: reuse survives non-Python changes, but those changes do not invalidate coverage. Keep the exact full-tree identity: all measured changes invalidate reuse, but a matching pre-attempt snapshot may be unavailable.
Recommendation: Use the Python-content identity, because the selector can compare it with the attempt's baseline while findings change.
If you say "yes" (Ja, ok): The map is keyed and validated by the tracked Python contents of the `against` commit, accepting that other files do not invalidate it.
What is lost: Python-content identity loses full-tree sensitivity; exact full-tree identity loses reuse when unrelated tracked or untracked content differs.
Downside you accept: Python-content identity can reuse a map after a non-Python input changes; exact full-tree identity can force the static fallback more often.

Which downside do you accept?
