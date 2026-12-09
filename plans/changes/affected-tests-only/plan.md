---
title: "Plan — affected-tests-only"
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

Start phase 4 only after a cut of the runner change (bead `coding-harness-vg9`) that moves code out of `scripts/stage2.py` or splits `tests/test_stage2.py` has merged. Resolve the map identity, map format and no-link fallback decisions in the spec before implementing; the following data-store and lookup details are provisional until then. A union cannot select fewer whole test files than the existing closure.

1. Add coverage.py to the development dependencies in `pyproject.toml` and regenerate `requirements-ci.txt` with `make lock`. Add `scripts/coverage_map.py` for snapshot matching, checkout-scoped storage, validated atomic publication and retention of five maps. Add `tests/coverage_plugin.py` and load it from `tests/conftest.py` for coverage activation behind `HARNESS_COVERAGE_MAP=1`; collect and combine worker data and data left by measured Python child processes outside the worktree. `scripts/verify_run.py` enables it for runner-started full checks and publishes only after stable successful complete collection.
2. Extend `scripts/stage2.py` at `targeted_selection` to union coverage and the existing static closures without changing fallbacks or the new-code refusal; missing or unusable data retains static behavior and missing coverage.py emits one notice. Reconcile this file name with the merged module cut before editing.
3. Add `scripts/coverage_map.py` and `tests/coverage_plugin.py` as mechanisms in `scripts/kit/manifest.yaml`. Update `tests/test_kit.py` to block the coverage import while loading the plugin and map module and invoking the selector; retain the kit probe and document in `docs/WORKFLOW.md` that a receiver declares the dependency. The orchestrator edits the held manifest and workflow after the accepted attempt; the attempt does not edit them.
4. Add the ledger tests in `tests/test_affected_tests_only.py`; use real small Git checkouts and coverage collection plus controlled failures. The orchestrator amends `docs/adr/0025-targeted-check-after-repair.md` after the accepted attempt, preserving existing full-check and targeted-red doctrine, and adds the slip-filing rule to `docs/WORKFLOW.md`.
5. Report three repetitions each of named script, test and shared-infrastructure deltas with six workers, selections and durations against the dated 1,340-second test baseline, alongside the 2,274-second full-check baseline. Compare traced and untraced full runs at equal worker counts; overhead over ten percent is a finding. Report that no post-merge runs have yet been counted and disclose incomplete observations, explicitly excluding implement checks. Extend `scripts/verify_duration.py` and its tests to count coverage-selected runs; no earlier than fourteen days after merge the orchestrator reports the count on the bead and closes it.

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
- 11: not a test — phase 6 checks the pull request measurements, repetitions, workers, exclusions and disclosures
- 12: not a test — phase 6 checks that every observed slip is treated as a correctness finding
- 13: not a test — orchestrator checks the first module-cut merge before starting phase 4
- 14: not yet written tests/test_affected_tests_only.py::test_slip_report_counts_coverage_selected_runs — the report omits either count or incomplete evidence
- 15: not yet written tests/test_affected_tests_only.py::test_publication_follows_all_gates — failed verification publishes or the ruleset session contaminates data
- 16: not yet written tests/test_affected_tests_only.py::test_only_phase_six_enables_collection — an attempt enables collection or phase 6 omits it
- 17: not yet written tests/test_kit.py::test_receiver_loads_coverage_plugin — the delivered plugin cannot be activated

- 18: not yet written tests/test_kit.py::test_coverage_import_blocked_falls_back — blocked imports break loading, selection or its notice
- 19: not yet written tests/test_affected_tests_only.py::test_child_coverage_attributed_to_starting_test — a child file is tied to no test or every test

## Untouched

`decisions/gates.yaml`, full-check admission, gate ordering and the runner module cut remain outside scope. The orchestrator handles the held ADR.

## Time used

2026-12-08 21:05:20–21:09:18 UTC, 238 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 21:40:19–21:43:18 UTC, 179 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 22:25:20–22:30:34 UTC, 315 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 00:54:40–00:57:03 UTC, 142 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
