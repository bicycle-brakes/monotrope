---
title: "Plan — affected-tests-only"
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
tags: [plan, verification]
---

# Plan — affected-tests-only

```text
For you:     The targeted check includes tests seen by coverage as well as static links.
Done when:   Safe fallback, snapshot isolation, delivery and slip reporting are verified and make verify is green.
Appetite:    Eight hours of phase 4 including repairs; stop at the limit.
Not now:     Coverage-only selection, a new gate, hosted collection or splitting the runner.
Pre-mortem:  suppose it failed: most likely because a partial coverage map was treated as complete.
Starts unless you say stop.
```

## Prerequisite and sequence

Start phase 4 only after the first runner module cut (bead `coding-harness-vg9`) is merged; reconcile the names below against that cut before editing. The union cannot reduce the existing whole-file selection, so report actual timings without claiming an inherent speedup.

1. In `pyproject.toml` add coverage.py to the development dependencies; regenerate `requirements-ci.txt` with the repository lock command. In `scripts/verify_run.py` collect full-run test contexts and publish coverage.py native data under the shared state root, scoped by checkout and the stable `tree_snapshot`; write and validate an atomic completeness record only after full success. Preserve parallel worker contexts, subprocess coverage and complete collection; discard an interrupted, incompatible or unmeasurable run.
2. In `scripts/stage2.py` extend `targeted_selection` at its existing seam: look up the baseline snapshot's valid map and union its surviving whole test files for changed production paths with both existing static closures. Never fabricate links between snapshots. A missing, stale or corrupt map contributes nothing; preserve all fallbacks, gate ordering and new-code refusal. Keep targeted-red and full-check admissions unchanged.
3. In `scripts/verify_duration.py` and `scripts/stage2.py` extend existing run evidence as needed so implement and repair targeted results can be paired with later full results without counting unknown or incompatible identities as zero. In `scripts/kit/manifest.yaml`, `scripts/kit/probe.py` and `tests/test_kit.py` arrange and verify delivery of the runner and dependency: the current manifest treats project dependencies as repository-specific and the probe says the runner stays home. Update the precise kit export mechanism and its lock/input files identified after the module cut, without shipping this repository's unrelated project settings.
4. Add the tests in the ledger to `tests/test_affected_tests_only.py`; use real small Git checkouts and actual coverage.py collection as well as controlled failure cases. Add delivery checks to `tests/test_kit.py`. The orchestrator, after the accepted attempt, amends the held `docs/adr/0025-targeted-check-after-repair.md` with the agreed change, preserving its existing doctrine. No model attempt edits held paths.
5. Report the targeted duration, both dated baselines and `python3 -m scripts.verify_duration slips --since <implementation-start-UTC>` output in the pull request; disclose uncountable observations. Treat each slip as a correctness finding. Compare against the dated baseline, without claiming matching hardware or workload where not measured.

Verification: `python3 scripts/jobs.py start -- make verify`

## Criterion ledger

- 1: not yet written tests/test_affected_tests_only.py::test_selection_unions_static_and_coverage — either source's test is omitted
- 2: not yet written tests/test_affected_tests_only.py::test_unusable_map_keeps_existing_selection — bad state narrows or refuses selection
- 3: not yet written tests/test_affected_tests_only.py::test_full_run_publishes_complete_map — successful stable run produces no valid map
- 4: not yet written tests/test_affected_tests_only.py::test_incomplete_run_never_publishes — partial or mixed data becomes valid
- 5: not yet written tests/test_affected_tests_only.py::test_map_is_bound_to_checkout_and_snapshot — another checkout or snapshot is reused
- 6: not yet written tests/test_affected_tests_only.py::test_existing_refusals_survive_coverage — a previously unsafe case passes
- 7: not yet written tests/test_affected_tests_only.py::test_targeted_failure_is_not_overridden — full green overrides targeted red
- 8: not yet written tests/test_affected_tests_only.py::test_targeted_green_does_not_replace_full — full admission accepts targeted green
- 9: not yet written tests/test_affected_tests_only.py::test_native_local_coverage — collection is not local native coverage.py data
- 10: not yet written tests/test_kit.py::test_runner_coverage_dependency_travels — a receiver cannot use the delivered selector
- 11: not a test — phase 6 checks the pull request's dated duration comparison, slip count and incomplete evidence
- 12: not a test — phase 6 checks that every observed slip is treated as a correctness finding
- 13: not a test — orchestrator checks the first module-cut merge before starting phase 4

## Untouched

`decisions/gates.yaml`, full-check admission, gate ordering and the runner module cut remain outside scope. The orchestrator handles the held ADR.

## Time used

2026-12-08 21:05:20–21:09:18 UTC, 238 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
