---
title: "Plan — runner-modules"
category: plan
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-vg9
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, runner]
---

# Plan — runner-modules

```text
For you: The first runner core is independently tested, and candidate costs are measured for a later Rust replacement.
Done when: The first core preserves command behavior, passes its checks, records verify timings and profiling, and the kit carries its files.
Appetite: 40 hours for phase 4 including repairs; stop at the limit.
Not now: Other core slices, model policy, shared secrets, Rust code, its toolchain and delivery path.
Pre-mortem: suppose it failed: most likely because the extraction changes an admission or rollback path.
Starts unless you say stop.
```

## Steps

1. Wait for both `model-registry-admission` and `model-registry-routes` to merge before any phase-4 work. Record the resulting commit and runner size. Profile `tests/test_stage2.py` for leak checking, findings reading and test selection; identify each candidate's function list at that head and record cumulative wall time, date, commit and highest-cost candidate in `design.md`, breaking ties lexically. Select one eligible core for this slice and record its contract and concrete file names before editing; stop if none can be measured.
2. Inventory all non-test readers at the new head, including AST readers, against the list in the spec. Record a JSON corpus of the selected old functions' inputs and results from existing tests at the base commit. Commit the corpus with the slice. Add a structural test that fails before extraction; extract one `*_core.py`, its sibling shell when needed, and direct data tests, moving corresponding cases out of `tests/test_stage2.py`. Keep end-to-end coverage and translate refusal values into the shared exception family at the shell.
3. Guard every core's imports and calls against file, process, network, git, clock and facade access; guard core tests against git and processes; reject runner parameters and cycles in new modules. Compare the golden data corpus and run controlled commands exercising the moved logic before and after, capturing stdout, stderr and exits, with fixed fixtures and normalized timestamps, paths and run identifiers; compare affected records too. Keep admission, leak checks, snapshots, rollback and checkpoints covered by the existing tests in the ledger.
4. Change targeted selection so a touched module with its own tests stops reverse traversal at the facade; a module without its own tests follows the existing rule, and changes to the facade or its original test still force the full fallback. The orchestrator amends ADR 0025 and the kit manifest after the accepted implementation attempt. Each new file gets the manifest role `mechanismus`.
5. Measure one full `make verify` before and after on the same machine without another verify, record commits and durations in the pull request; report any slowdown as a finding, over 5% as MINOR and over 15% as MAJOR, holding the slice. Ship the first core, measurement, architecture test and proposed ADR together; the orchestrator checks numbering against merged main and renumbers the draft before the decision pull request. Later child beads carry other slices; the parent bead closes after the last.

## Files

- `scripts/stage2.py`: preserve the facade, move the selected logic and adjust targeted selection.
- `scripts/stage2_<selected>_core.py`, `scripts/stage2_<selected>_shell.py` if needed: the selected data core and effectful adapter; concrete names follow profiling before implementation.
- `scripts/stage2_exceptions.py`: one shared refusal family, re-exported by the facade.
- `tests/test_stage2.py`: move core cases and retain facade and safety coverage.
- `tests/test_stage2_<selected>_core.py`, `tests/test_runner_modules_contract.py`, `tests/fixtures/runner_modules_<selected>.json`: direct tests, structural and compatibility tests, and base-commit data corpus; select concrete names after profiling.
- `scripts/kit/manifest.yaml`: orchestrator records the new files as `mechanismus`.
- `docs/adr/0025-targeted-check-after-repair.md`: orchestrator records the first fallback relaxation.
- `docs/adr/0027-runner-module-boundaries.md`: proposed architecture decision, renumbered if occupied at the decision pull request.
- `plans/changes/runner-modules/design.md`, `spec.md`, `plan.md`, `findings.md`: record profiling, final names and review evidence.

## Verification

```sh
python3 scripts/jobs.py start -- make verify
```

Run the selected module test file, the five safety tests below and the corpus and command comparisons after extraction; record commands, fixtures, output, exits and commits in the pull request. CI also checks kit delivery.

## Criterion ledger

- 1: not yet written tests/test_runner_modules_contract.py::test_facade_compatibility — a violation of criterion 1 fails the check.
- 2: tests/test_stage2.py::test_malformed_exclusions_refuse_both_admission_paths — forbidden admission succeeds.
- 2: tests/test_stage2.py::test_each_call_runs_its_own_leak_check — a call skips its leak check.
- 2: tests/test_stage2_research_snapshot.py::test_snapshot_copies_stay_frozen_and_are_deleted_on_exit — a frozen snapshot changes.
- 2: tests/test_stage2_attempts.py::test_checkpoint_has_assistant_trailer — the checkpoint loses its trailer.
- 2: tests/test_stage2.py::test_repair_lifecycle_checkpoint_rollback_reports_restoration — rollback fails to restore state.
- 3: not yet written tests/test_runner_modules_contract.py::test_core_has_no_effects — a violation of criterion 3 fails the check.
- 4: not yet written tests/test_runner_modules_contract.py::test_module_graph_is_acyclic — a violation of criterion 4 fails the check.
- 5: not yet written tests/test_runner_modules_contract.py::test_module_tests_are_isolated — a violation of criterion 5 fails the check.
- 6: not yet written tests/test_runner_modules_contract.py::test_core_corpus_parity — a captured input returns a different JSON result.
- 7: not a test — phase-6 review checks both dated measurements and any slowdown finding; absence or mismatch fails review.
- 8: not a test — phase-6 review checks merge commits precede the first extraction; absence or mismatch fails review.
- 9: not a test — phase-6 review compares the recorded candidate profile and highest-cost result; missing costs or an inconsistent result fail review.
- 10: not a test — phase-6 review checks each core has one implementation; a second maintained implementation fails review.
- 11: not yet written tests/test_runner_modules_contract.py::test_kit_delivery — a receiving instance lacks a required extracted module.
- 12: not yet written tests/test_runner_modules_contract.py::test_targeted_fallback_boundary — an extracted slice forces full verification or a remaining monolith edit skips it.

- 13: not a test — phase-6 review checks the ADR, architecture test, measurement and first core and tests are in the same pull request.
- 14: not yet written tests/test_runner_modules_contract.py::test_command_differential — an exercised command changes output, exit code or affected records.

## What stays untouched

Shared-secrets design, unrelated model policy and other changes' specifications remain outside these slices. Existing modules that receive the runner are unchanged until their own slice.

## Time used

2026-12-08 21:56:09–21:58:13 UTC, 123 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
