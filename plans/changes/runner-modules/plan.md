---
title: "Plan — runner-modules"
category: plan
status: draft
implementation_status: done
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-14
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

Phase 4 runs once per pull request. **The current implementation run covers step 2 only**: steps 3 and 4 are not part of it and are not started, because step 2's pull request merges first.

This is not a fault of the plan and no reason to stop: no module is cut yet, so every ledger test marked `not yet written` is written to hold for the tree as it is now (the map lists modules that do not exist yet) and to fail on a fault the test plants itself, in a small tree it builds for that; the facade forwarding it checks arrives with the first cut. An edit of a runner-held path is the orchestrator's: build the rest and name the held edit, do not stop for it.

1. Keep the confirmed boundaries and the map in `design.md` current with the accepted rows of round 5: add the clock module and the module of the atomic write and append (with the path and Pi constants, `decisions.md#Q-47`), and assign the definitions that pass `sys.modules[__name__]` to the facade.
2. First decision pull request: the runner ADR, `scripts/stage2_module_map.yaml`, `tests/test_runner_modules_contract.py` (facade compatibility, acyclic imports with reported levels, unlisted `scripts/stage2_*.py`, size warning, the rules for `*_core.py`), the widening of the guards that scan only `scripts/stage2.py` to every module of the map, the rename script and the whole-file syntax-tree comparison under `scripts/` with their `OHNE_AUFRUFER` entries, and the caller check that counts a script another script imports (`decisions.md#Q-48`). The same pull request makes the tests that read the runner's source accept `name` and `<module>.name` in every module of the map, each shown to fail on a planted fault, teaches `scripts/pr_sync.py` to find `RUNNER_HELD` in the facade or a module of the map, and has the architecture test compare the map with the tree (`decisions.md#Q-53`); it also proves the rename and comparison scripts on planted faults and delivers the compatibility test (`decisions.md#Q-55`). Recheck the ADR number when opening it.
3. Second decision pull request: targeted selection for a change to moved modules (stop at the facade, run the module's test file and every test, in any test file that imports `stage2`, that names one of its definitions, also through a helper or fixture, with the full check where that is more than half of `tests/test_stage2.py`; effect modules, the errors module and the map keep the full check), with the amendment of `docs/adr/0025-targeted-check-after-repair.md` and `docs/WORKFLOW.md`.
4. First move, `stage2_findings`: run the rename script, move the assigned definitions, write every read of a moved name as `<module>.<name>`, add the facade's `__getattr__` and the module class that refuses an assignment to a moved name, add `tests/test_stage2_findings.py`, add the module's own kit manifest entry with the facade's role (orchestrator, held file), record the open pull requests and branches at the base commit, and record the three pieces of evidence of criterion 15 at both commits.
5. Hand every further cut, the first core, the timing and corpus work and the Rust assessment to child beads of `coding-harness-vg9`.

## Files

- `scripts/stage2.py`: stays the entry point and keeps the externally read names; loses the definitions of one module per cut.
- `scripts/stage2_findings.py`: the first moved module.
- `scripts/stage2_module_map.yaml`: the module map; every cut edits it.
- `tests/test_runner_modules_contract.py`: architecture and compatibility checks.
- `tests/test_stage2_findings.py`: the module's own test file.
- `tests/test_stage2.py`: changes only at patch sites (rename script, or listed hand rewrites) and at listed text pins.
- A rename script and a comparison script under `scripts/`, in the first decision pull request.
- `tests/test_ci.py`: the caller check counts a script another script imports.
- `scripts/pr_sync.py`: the reader of `RUNNER_HELD` looks in the facade and in every module of the map, in the first decision pull request; no cut changes it.
- `scripts/kit/manifest.yaml`: created script modules get the facade's role.
- `docs/adr/0031-runner-module-boundaries.md`: proposed decision.
- `docs/adr/0025-targeted-check-after-repair.md`, `docs/WORKFLOW.md`: the relaxed check rule, in the second decision pull request.
- `plans/changes/runner-modules/design.md`, `spec.md`, `plan.md`, `findings.md`, `decisions.md`: map, decisions and review evidence.

## Verification

```sh
python3 scripts/jobs.py start -- make verify
```

Run targeted module and safety tests after each repair and record their commands and results; run the full check before phase 6 for each slice.

## Criterion ledger

- 1: tests/test_runner_modules_contract.py::test_facade_compatibility — a name read from the facade no longer resolves.
- 1: tests/test_runner_modules_contract.py::test_facade_forwards_moved_names — a patch on a home module is invisible through the facade, or the facade accepts an assignment to a moved name.
- 2: tests/test_stage2.py::test_malformed_exclusions_refuse_both_admission_paths — forbidden admission succeeds.
- 2: tests/test_stage2.py::test_each_call_runs_its_own_leak_check — a call skips its leak check.
- 2: tests/test_stage2_research_snapshot.py::test_snapshot_copies_stay_frozen_and_are_deleted_on_exit — a frozen snapshot changes.
- 2: tests/test_stage2_attempts.py::test_checkpoint_has_assistant_trailer — the checkpoint loses its trailer.
- 2: tests/test_stage2.py::test_repair_lifecycle_checkpoint_rollback_reports_restoration — rollback fails to restore state.
- 3: not a test — passes to the child bead that builds the first core; this change's phase 6 does not check it.
- 4: tests/test_runner_modules_contract.py::test_module_graph_is_acyclic — a module imports the facade or closes a cycle.
- 5: not a test — passes to the child bead that builds the first core; this change's phase 6 does not check it.
- 6: not a test — passes to the child bead that builds the first core; this change's phase 6 does not check it.
- 7: not a test — passes to the child bead that builds the first core; this change's phase 6 does not check it.
- 8: not a test — review checks the confirmation, the open points and the open branches at the cut's base commit.
- 9: not a test — passes to the child bead that builds the first core; this change's phase 6 does not check it.
- 10: not a test — passes to the child bead that builds the first core; this change's phase 6 does not check it.
- 11: tests/test_runner_modules_contract.py::test_kit_role_matches_facade — a module's kit role differs from the facade's.
- 12: not a test — the second decision pull request (step 3) writes `test_targeted_selection_of_a_moved_module` with the selection rule and turns this entry back into a test entry; the current run does not build criterion 12.
- 13: not a test — review checks both decision pull requests precede the first move and carry their parts.
- 14: not a test — review checks the diff moves one module's definitions and changes tests only by the rename script, listed text pins and listed hand rewrites.
- 15: not a test — review checks the whole-file syntax-tree comparison, the unchanged tests and a green full check.
- 16: tests/test_runner_modules_contract.py::test_stage1_runner_changes_require_full_check — a runner change bypasses the full check.
- 17: not a test — review checks the diagram and every boundary row for responsibility, lines, language assessment and order.
- 18: not a test — passes to its own child bead; this change's phase 6 does not check it.
- 19: tests/test_runner_modules_contract.py::test_module_size_is_reported — a module above 2,000 lines goes unreported.
- 20: not a test — passes to the child bead that cuts `stage2_errors`; this change's phase 6 does not check it.

## What stays untouched

Shared-secrets design, unrelated model policy and other changes' specifications remain outside these slices. Existing modules that receive the runner are unchanged until their own slice.

## Runner route — 2026-12-14

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-14

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-14

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-08 21:56:09–21:58:13 UTC, 123 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 23:26:49–23:33:15 UTC, 386 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 00:29:05–00:31:27 UTC, 142 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-11 10:49:37–10:52:31 UTC, 174 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 23:25:27–23:26:46 UTC, 79 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-12 23:27:23–23:28:04 UTC, 41 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-12 23:38:45–2026-12-13 00:31:06 UTC, 3140 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/ci_gates.py` is shared execution infrastructure · measured by the runner
2026-12-14 11:23:30–11:30:32 UTC, 422 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-14 11:31:09–11:36:31 UTC, 322 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_runner_modules_contract.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-14 12:14:24–12:18:31 UTC, 247 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_runner_modules_contract.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-14 17:41:22–18:08:49 UTC, 1647 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-14 18:09:17–18:41:01 UTC, 1904 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-14 18:41:32–19:07:17 UTC, 1545 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2_module_map.yaml` is an input kind the targeted selector does not cover · measured by the runner
2026-12-14 21:49:38–21:51:31 UTC, 112 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-14 21:51:59–21:58:52 UTC, 413 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-14 21:59:20–22:06:21 UTC, 421 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_runner_modules_contract.py`, `tests/test_runner_modules_self_cycle.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-14 22:38:23–22:41:01 UTC, 157 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-14 22:41:35–22:49:15 UTC, 460 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-14 22:49:54–22:56:38 UTC, 405 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_runner_modules_contract.py`, `tests/test_runner_modules_moved_parameter.py`, `tests/test_runner_modules_self_cycle.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
