---
title: "Plan — runner-modules"
category: plan
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-11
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
For you: The runner is divided in safe, reviewable steps with a map of boundaries and potential Rust candidates.
Done when: The map is confirmed, the architecture guard precedes moves, and each stage meets its compatibility and verification criteria.
Appetite: 40 hours for phase 4 including repairs; stop at the limit.
Not now: Rust code, its toolchain and delivery path, model policy, and shared secrets.
Pre-mortem: suppose it failed: most likely because a move changes a safety path.
Starts unless you say stop.
```

## Steps

1. Prepare in `design.md` the boundary diagram and table with responsibilities, line counts at the measured head, dependency order, and evidence-based language assessment; inventory every script under `scripts/`, assess process reliability and supervisor overlap, and compare schema-checked JSON programs with Python extensions for each Rust candidate. Present the map for maintainer confirmation; check open lanes and choose a first untouched responsibility. Do not start a move before confirmation.
2. The orchestrator prepares the decision pull request with the proposed runner ADR and `tests/test_runner_modules_contract.py`: guard applicable stage-2 cores and shells against runner dependencies and cycles, and report new modules over 2,000 lines; stage 1 retains existing runner parameters and effects. This decision and test ship together before any module move. Recheck ADR numbering on opening the pull request.
3. Stage 1 moves one responsibility per pull request from `scripts/stage2.py` into `scripts/stage2_<responsibility>.py`, preserves facade names, and changes no existing tests. Create `tests/test_stage2_<responsibility>.py` to name and check the new module. Compare every moved function body before and after with a small comparison script, run the full check, and record unchanged existing tests and evidence at both commits. Keep full fallback for runner changes. The orchestrator updates the held kit manifest after the accepted attempt; move to the kit location is a separate later step.
4. Stage 2 measures the three candidates with `time.perf_counter` around pure parts in one six-worker run of `tests/test_stage2.py`, without committing timers. Record date, head, functions or line ranges, cumulative times excluding I/O and the highest-cost candidate inside the runner in `design.md`; break ties lexically. Record the external-reader inventory at the new head. Draw a JSON boundary in the runner, capture and recount all distinct full-suite inputs and outputs, then move it in a second commit into `scripts/stage2_<selected>_core.py` with direct tests and a sibling shell if needed. Adapt only direct calls or patches to changed signatures in the boundary commit and list them in the pull request. Preserve end-to-end cases and safety checks. Shared effects and the runner refusal family live in `scripts/stage2_effects.py` and `scripts/stage2_exceptions.py`, without unifying the four existing refusal classes; facade forwarders and shells call effects at runtime through the shared module. No new runner module imports or receives the runner. Extend the clock guard when its helper moves.
5. In the stage-2 slice that relaxes fallback, keep the facade, original test file, effect module and exception module on the full fallback; stop traversal at the facade only for created modules with `tests/test_<module stem>.py`. Existing modules retain selection. The orchestrator amends `docs/adr/0025-targeted-check-after-repair.md`, `docs/WORKFLOW.md`, and `scripts/kit/manifest.yaml` after the accepted attempt, in that same decision pull request. Record before and after full verification durations and commits on the same machine, with the verify lock showing no concurrent check; over 5% slowdown is MINOR and over 15% MAJOR and holds the slice.

## Files

- `scripts/stage2.py`: retain the entry point and compatibility names while moving one responsibility per stage-1 slice and later drawing the core boundary.
- `scripts/stage2_<responsibility>.py`: stage-1 module, named after the confirmed boundary.
- `scripts/stage2_<selected>_core.py` and, if needed, `scripts/stage2_<selected>_shell.py`: stage-2 data core and effectful adapter, named after measurement.
- `scripts/stage2_effects.py`, `scripts/stage2_exceptions.py`: stage-2 shared effects and runner refusal vocabulary; other refusal classes stay separate.
- `tests/test_stage2.py`: unchanged in stage 1; stage 2 moves direct core cases and preserves end-to-end and safety cases.
- `tests/test_stage2_<responsibility>.py`, `tests/test_stage2_<selected>_core.py`, `tests/test_runner_modules_contract.py`: module, core, architecture and compatibility checks.
- `tests/runner_clock_guard.py`: extend the clock guard when the clock helper moves.
- `tests/fixtures/runner_modules_<selected>.json`: stage-2 captured input/output corpus.
- `scripts/kit/manifest.yaml`: orchestrator records created script modules as `mechanismus`.
- `docs/adr/0031-runner-module-boundaries.md`: proposed decision; orchestrator checks its number on opening the decision pull request.
- `docs/adr/0025-targeted-check-after-repair.md`, `docs/WORKFLOW.md`: orchestrator records stage-2 fallback relaxation.
- `plans/changes/runner-modules/design.md`, `spec.md`, `plan.md`, `findings.md`: map, measurements, selected names and review evidence.
- A comparison script under `scripts/`, named for its confirmed boundary before implementation: compare moved function bodies for stage 1.

## Verification

```sh
python3 scripts/jobs.py start -- make verify
```

Run targeted module and safety tests after each repair and record their commands and results; run the full check before phase 6 for each slice.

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
- 6: not yet written tests/test_runner_modules_contract.py::test_core_corpus_parity — a captured input returns a different JSON result or a recount finds a missing distinct input.
- 7: not a test — phase-6 review checks both dated measurements and any finding above 5%; absence or mismatch fails review.
- 8: not a test — phase-6 review checks merge commits precede the first extraction; absence or mismatch fails review.
- 9: not a test — phase-6 review compares the recorded candidate profile and highest-cost result; missing costs or an inconsistent result fail review.
- 10: not a test — phase-6 review checks each core has one implementation; a second maintained implementation fails review.
- 11: not yet written tests/test_runner_modules_contract.py::test_kit_delivery — a receiving instance lacks a required extracted module.
- 12: not yet written tests/test_runner_modules_contract.py::test_targeted_fallback_boundary — an extracted slice forces full verification or a remaining monolith edit skips it.

- 13: not a test — review checks the decision pull request contains the ADR and architecture test and precedes every module move.
- 14: not a test — review checks each stage-1 diff moves one responsibility under scripts and leaves existing test files unchanged.
- 15: not a test — review checks unchanged tests, a green full check and function-body comparison evidence; a changed body or missing evidence fails.
- 16: not yet written tests/test_runner_modules_contract.py::test_stage1_runner_changes_require_full_check — a runner change bypasses the full fallback.
- 17: not a test — review checks the diagram and every boundary row for responsibility, lines, language assessment and order.
- 18: not a test — review checks the inventory against every script and checks reliability, supervisor overlap and both interfaces for every Rust candidate.
- 19: not yet written tests/test_runner_modules_contract.py::test_new_module_size_limit — a new module above 2,000 lines goes unreported.

## What stays untouched

Shared-secrets design, unrelated model policy and other changes' specifications remain outside these slices. Existing modules that receive the runner are unchanged until their own slice.

## Time used

2026-12-08 21:56:09–21:58:13 UTC, 123 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 23:26:49–23:33:15 UTC, 386 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 00:29:05–00:31:27 UTC, 142 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-11 10:49:37–10:52:31 UTC, 174 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
