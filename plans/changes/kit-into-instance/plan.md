---
title: "Plan — kit-into-instance"
category: plan
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-2uk
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, kit]
---

# Plan — kit-into-instance

```text
For you:     Install and update a pinned Monotrope kit while retaining your project's own files.
Done when:   Fresh and existing project fixtures pass installation, update, conflict and verification checks.
Appetite:    40 hours for phase 4 including repairs; stop at the limit.
Not now:     The real-project proof, public release and the model registry itself.
Pre-mortem:  suppose it failed: most likely because the runner still assumes the project root is the kit root.
Starts unless you say stop.
```

## Prerequisite and shape

The model registry's reader, shared admission and registry-based routes must land before the runner is classified as travelling (decisions Q-13). Stop if it is absent; do not ship hard-coded source models. One locally available source commit is the install and update input; no download occurs. `monotrope/` is the kit root and the surrounding repository is the project root. Project gates and model declarations are supplied by the target. Preserve existing project files and report conflicts without replacing the affected target file or advancing its recorded base; never commit the target. Resolve roots and validate all source and destination paths before writes, including symlinks. Preflight every declared mechanism file and return 2 with no target writes if any is missing.

## Files and steps

1. Implementer: add `scripts/kit/install.py` for preflight, local pinned source, layout reporting, initial copying, lock writing, three-way update, conflict reporting and target verification. Extend `scripts/harness.py` with the `kit install` and `kit update` entry points. Add `tests/test_kit_install.py` for the criterion ledger's isolated fresh and existing repository fixtures, including failed verification and path escape cases.
2. Implementer: adapt `scripts/kit/probe.py` to consume the unified manifest and exercise the isolated layout. Update `tests/test_kit.py` and `tests/test_kit_probe.py` for unified classifications and preservation of project ownership. Add `tests/test_kit_runner_start.py` as the travelling no-provider-call runner and model registry smoke test.
3. Implementer: adapt `scripts/stage2.py`, `scripts/stage2_runs.py`, `scripts/stage2_session.py`, `scripts/stage2_swarm.py`, `scripts/stage2_availability.py`, `scripts/stage2_research_run.py`, `scripts/ci_gates.py`, `scripts/jobs.py` and `scripts/verify_run.py` where their root assumptions affect installed operation; preserve the single gate-list verification interface. Update `tests/test_stage2.py`, `tests/test_stage2_runs.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_gate_machinery.py` and `tests/test_harness_time_log.py` for the corresponding root and command contracts. Inspect the remaining travelling runner dependencies before editing; any additional file needed is a plan revision, not an implicit change of scope.
4. Orchestrator after the accepted implement attempt: update held `scripts/kit/manifest.yaml` to unify export verdicts, carry the runner and pinned Pi, classify templates and record the `monotrope/` layout; delete `scripts/export/manifest.yaml`. Update held `docs/WORKFLOW.md`, `README.md` and the applicable files in `templates/` to document the reference layout, installation, update and ownership. Name each actual template before editing it. The orchestrator owns all held paths, including any `prompts/`, `.github/`, `AGENTS.md` or other held integration templates; the implement attempt must not edit them. Keep project gate and ownership declarations untouched.
5. The orchestrator maintains the proposed `docs/adr/0027-kit-instance-boundary.md` in the decision pull request; renumber at merge if needed. If a travelling test cannot run in a foreign project, name the reason and any cap adjustment visibly, as decision Q-14 permits.

## Criterion ledger

- 1: not yet written tests/test_kit_install.py::test_install_places_kit_in_isolated_folder — a kit file is omitted or placed outside its folder
- 2: not yet written tests/test_kit_install.py::test_existing_project_files_are_preserved — an existing project file changes
- 3: not yet written tests/test_kit_install.py::test_root_templates_are_created_once — a template is absent or replaced on update
- 4: not yet written tests/test_kit_install.py::test_missing_mechanism_refuses_without_writes — a missing source file permits writes or returns a different code
- 5: not yet written tests/test_kit_install.py::test_path_escape_is_refused — a path or symlink writes outside the target
- 6: not yet written tests/test_kit_install.py::test_pinned_source_is_local — content is downloaded or from another revision
- 7: not yet written tests/test_kit_install.py::test_lock_records_commit_and_checksums — a commit or copied checksum is missing
- 8: not yet written tests/test_kit_install.py::test_update_merges_three_versions — a local edit is discarded
- 9: not yet written tests/test_kit_install.py::test_conflict_preserves_target — a conflicting file is overwritten
- 10: not yet written tests/test_kit_install.py::test_reports_and_runs_target_gates — a changed file is unreported or a target gate is skipped
- 11: not yet written tests/test_kit_install.py::test_failed_target_gate_fails_command — a failing gate returns success
- 12: not yet written tests/test_kit_install.py::test_install_and_update_do_not_commit — the target gains a commit
- 13: not yet written tests/test_kit_install.py::test_one_manifest_drives_kit_and_export — a second manifest controls export
- 14: not yet written tests/test_kit_install.py::test_runner_and_pi_travel_after_registry — runner or Pi is absent or registry is bypassed
- 15: not yet written tests/test_kit_runner_start.py::test_runner_resolves_target_models_without_calls — source models are used or a provider is called
- 16: not yet written tests/test_kit_install.py::test_fresh_layout_is_created — a documented directory is missing
- 17: not yet written tests/test_kit_install.py::test_existing_layout_differences_are_reported — a difference is omitted or a file is moved

## Verification

Run the targeted fixture tests after each repair, then the full verification through the detached launcher:

```sh
python3 -m pytest tests/test_kit_install.py tests/test_kit_runner_start.py tests/test_kit.py tests/test_kit_probe.py
python3 scripts/jobs.py start -- make verify
```

Inspect the job result with `python3 scripts/jobs.py list`; the pull request records the tested commit. The separate real-project proof follows in its own work item.

## Not touched

The target's existing gates, tracker, decisions, ownership records and root integration files stay owned by the target. The model registry and public release are separate changes.

## Time used

2026-12-07 23:52:02–23:53:27 UTC, 85 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
