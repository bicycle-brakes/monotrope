---
title: "Spec — affected-tests-only"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-09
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

**Coverage map**: local per-test observations of executed production files from a complete full test run. **Snapshot**: the exact `verify_run.tree_snapshot` identity recorded in decision Q-2; its practical reuse is under decision below. **Slip**: an observed green targeted run followed by a red full run on the same measurable tree, configuration and repository.

## Acceptance criteria

Criteria 3 and 5 retain the maintainer’s recorded identity pending clarification below; the proposed ancestor rule cannot be silently substituted for it.

1. When a targeted check selects tests, it includes every surviving whole test file selected by the existing static closure or named by a valid coverage map for a changed production file.
   *Refuted by:* either input names a surviving test file that is omitted.
   *Basis:* `decisions.md#Q-2`
2. When coverage data is missing, stale, incomplete, incompatible or unreadable, selection behaves as it did without coverage data.
   *Refuted by:* a broken map causes a narrower selection, failure to select, or a new refusal.
   *Basis:* `decisions.md#Q-2`
3. When a coverage-enabled full verification succeeds on the exact measured baseline with complete data from every worker and every Python child process that left data, its local coverage map is published only after the entire verification succeeds for that checkout and measured baseline.
   *Refuted by:* a successful complete run leaves no usable map for its snapshot.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-4`
4. If a coverage-enabled full verification fails, is interrupted, changes its snapshot, or cannot combine complete worker data and the data left by Python child processes, it does not publish that run as a valid map.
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
9. When coverage is collected, coverage.py locked in the development dependencies writes native data under `${XDG_STATE_HOME:-~/.local/state}/coding-harness/coverage/<checkout>/` without a hosted service; the format of the map read by the selector remains subject to the decision below.
   *Refuted by:* another tracer, an unlocked dependency, a non-native collection format or remote collection is used.
   *Basis:* `decisions.md#Q-4`
10. When the kit is built, every new coverage map module and test plugin is listed as a mechanism and the empty-repository probe passes.
    *Refuted by:* a new module or plugin lacks a mechanism entry or the probe fails.
    *Basis:* `decisions.md#Q-6`
18. When coverage.py imports are blocked, the plugin and map module load and the selector falls back with a notice.
    *Refuted by:* a blocked import prevents loading or selection, or the notice is absent.
    *Basis:* `decisions.md#Q-6`
11. When the pull request reports results, it reports three repetitions at six workers for each of three named deltas (a script, a test file and shared infrastructure), their selection and duration against the 1,340-second test-file baseline of 2026-12-07, alongside the 2,274-second full-check baseline, stating that no post-merge runs have yet been counted, identifying incomplete evidence and excluding implement-route checks.
    *Refuted by:* the comparison, date, zero-runs disclosure or incomplete-evidence disclosure is missing, fewer than three deltas or repetitions are reported, a worker count other than six is used, or implement-route checks are included.
    *Basis:* `decisions.md#Q-5`, `decisions.md#Q-7`
12. While this pull request and its edited documents describe a slip, they treat it as a selector correctness finding rather than an accepted minor limit.
    *Refuted by:* the pull request accepts a recorded miss as a minor limit.
    *Basis:* `decisions.md#Q-5`
14. When the slip report is run, it counts runs that read a valid map and their slips separately, with incomplete or uncountable evidence disclosed.
    *Refuted by:* either count is missing, runs that merely read a valid map are excluded, or incomplete evidence is omitted.
    *Basis:* `decisions.md#Q-5`, `decisions.md#Q-7`
15. When a coverage-enabled verification finishes, only the full test suite contributes coverage and the map is published after all verification gates pass, including for an explicitly enabled manual run.
    *Refuted by:* a later failed gate leaves a published map, the ruleset test session contaminates it, or a successful enabled manual verification does not publish.
    *Basis:* `decisions.md#Q-4`, `decisions.md#Q-7`
16. When the runner starts phase-6 full verification on a committed tree, it enables collection; attempt verification and targeted fallbacks do not enable it.
    *Refuted by:* a phase-6 run omits collection or an attempt run enables it.
    *Basis:* `decisions.md#Q-4`, `decisions.md#Q-7`
17. When a receiving repository enables coverage collection, it can load the delivered plugin and is told to declare coverage.py and load that plugin in its own test configuration.
    *Refuted by:* the delivered plugin is missing or the documented setup cannot activate it.
    *Basis:* `decisions.md#Q-6`, `decisions.md#Q-7`
19. When a measured test starts a Python child that executes a production file, the map associates that file with the starting test file.
    *Refuted by:* a fixture map associates the file with no test file or with every test file.
    *Basis:* `decisions.md#Q-4`, `decisions.md#Q-7`
13. When implementation starts, a module cut of the runner change (bead `coding-harness-vg9`) that moves code out of `scripts/stage2.py` or splits `tests/test_stage2.py` has merged.
    *Refuted by:* phase 4 starts before that merge.
    *Basis:* `decisions.md#Q-1`

Children killed before writing data are likewise not observable; their missing relationships remain a selector correctness risk.

## Non-goals

No new ADR file or ADR number, coverage-only replacement of static links, new verification gate, hosted collection, dashboard, altered gate ordering, or runner module cut. A faster targeted check is an aim, not a promised threshold; a union of whole-file selections cannot by itself select fewer files than the existing closure.

## Protected areas

`decisions/gates.yaml` stays unchanged; existing full-verification and refusal doctrine remains in force.

## Definition of Done

- `make verify` green, and the pull request reports the measurements in criterion 11.
- The pull request adds no file under `docs/adr/` and carries the amendment to `docs/adr/0025-targeted-check-after-repair.md`; the maintainer decides it by merge.
- Protected areas and non-goals are checked against the pull request's file list.
- The pull request compares one traced and one untraced full run at the same worker count, reports both durations and treats overhead above ten percent as a finding.
- No earlier than fourteen days after merge, the orchestrator reports the count of runs that read a valid map and their slips on the bead and closes it with those counts. The closing commit trailer is used when that closure is due.

## Open decisions

[DETAIL] Reuse whole test files as the selection unit: this preserves the existing closure contract and avoids inventing test-level narrowing. Consequently any speed gain is unmeasured and cannot come from unioning those selections alone.

[DETAIL] Enable collection with `HARNESS_COVERAGE_MAP=1`; retain five maps, use a separate delivered plugin and show one notice per run when collection is unavailable. The static closure remains in the union because children with reduced environments cannot be observed reliably. Record a slip as a selector finding. The overhead comparison uses one run per mode; this makes the minimum requested comparison reproducible (review rows S-3–S-15 and S-17–S-21; `decisions.md#Q-7`).

[DECISION] Coverage map identity (review rows S-15 and S-16)

Topic: When may a recorded coverage map be reused?
Intention: The targeted check needs coverage measured before an attempt.
Today: The maintainer's Q-2 names the exact `verify_run.tree_snapshot` and a store per checkout. The later orchestrator detail proposes a shared store and an ancestor commit instead; the review shows that the exact identity does not match the normal runner routes.
Repository change: The choice controls which earlier measurements contribute tests and when the existing static selection is used alone.
Architecture change: Both options retain local storage and the static selection; the proposed shared store permits reuse across worktrees and commits.

Goal in one sentence: Choose when old measurements are allowed to add tests.
Options: Use a shared ancestor map and all Python changes since it; this permits reuse but can use older measurements. Keep the recorded exact checkout and snapshot identity; this preserves isolation but normal runner routes will not find a matching map.
Recommendation: Use a shared ancestor map and all Python changes since it, because normal runner routes can then use measurements.
If you say "yes" (Ja, ok): The selector may reuse a map shared across worktrees for an ancestor commit, accepting that its measurements can be older than the current commit.
What is lost: The ancestor option loses exact snapshot isolation; the exact option loses normal runner reuse.
Downside you accept: The ancestor option can miss runtime relationships introduced since measurement; the exact option falls back on normal runner routes.

Which downside do you accept?

[DECISION] Selector map format (review row S-20)

Topic: What stored format should the selector read?
Intention: The selector must read measured relationships and recover safely when data is unavailable.
Today: The maintainer's Q-4 states coverage.py's own data file is the format. A later orchestrator detail proposes a separate versioned derived map readable without coverage.py.
Repository change: The choice determines whether the selector reads native coverage data or a derived map.
Architecture change: A derived map adds a local representation; native data keeps one representation but requires the library at selection time.

Goal in one sentence: Choose how coverage observations reach the selector.
Options: Read a versioned derived map without coverage.py, accepting an additional format; read coverage.py's native data, accepting a dependency at selection time.
Recommendation: Read the native data, because it preserves the recorded decision and avoids a second format.
If you say "yes" (Ja, ok): The selector reads coverage.py's native data and falls back when the dependency is unavailable, accepting that dependency at selection time.
What is lost: Native data loses independent reading; the derived map loses a single data representation.
Downside you accept: Native data needs coverage.py during selection; a derived map adds a format and conversion.

Which downside do you accept?

[DECISION] Coverage and the existing no-link fallback (review row S-23)

Topic: Whether measured coverage can prevent the full-check fallback for a changed file with no static test link.
Intention: Clarify whether coverage may shorten a check when static links find no test.
Today: The recorded answer keeps every existing fallback; a later detail proposes treating a coverage observation as a link.
Repository change: The choice determines whether this case runs the full check or only selected tests.
Architecture change: Both options retain the static selection and local coverage input; allowing coverage to satisfy the fallback changes its admission rule.

Goal in one sentence: Choose the check for a changed file without a static test link.
Options: Keep the full-check fallback, accepting more work; allow a coverage link to select a targeted check, accepting reliance on a past observation.
Recommendation: Keep the full-check fallback because it preserves the recorded safeguard.
If you say "yes" (Ja, ok): The full check remains mandatory for that case, accepting its longer runtime.
What is lost: Keeping the fallback loses potential speed; allowing coverage loses the existing safeguard.
Downside you accept: The full check takes longer; coverage-based admission can miss a relationship absent from the map.

Which downside do you accept?
