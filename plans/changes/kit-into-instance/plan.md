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
For you:     Install and update a pinned kit, and move this repository to the same layout while retaining project-owned files.
Done when:   Fresh and existing fixtures pass, and an open branch survives the repeatable home migration and merge.
Appetite:    40 hours for phase 4 including repairs; stop at the limit.
Not now:     The real-project proof, public release and building the model registry.
Pre-mortem:  suppose it failed: most likely because the runner still assumes the project root is the kit root.
Starts unless you say stop.
```

## Prerequisite and shape

The model registry's reader, shared admission and registry-based routes must land before the runner is classified as travelling (decisions Q-13). Stop if it is absent; do not ship hard-coded source models. One locally available source commit is the install and update input; no download occurs. `monotrope/kit/` is the kit root; `monotrope/config/` and `monotrope/work/` are project-owned. Project gates and model declarations are supplied by the target. Preserve existing project files and report conflicts with conflict markers for text and a pending lock entry, incoming companion, old base and digest for every unresolved case while advancing the pin; never commit the target. Resolve roots and validate all source and destination paths before writes, including symlinks. Preflight every exact-path mechanism rule and return 2 with no target writes if any is missing.

## Files and steps

1. Implementer: add `scripts/kit/install.py` for preflight, local pinned source, layout reporting, initial copying, lock writing, three-way update, conflict reporting and target verification. Extend `scripts/harness.py` with the `kit install` and `kit update` entry points. Add `tests/test_kit_install.py` for the criterion ledger's isolated fresh and existing repository fixtures, including failed verification and path escape cases. How a pending file is resolved, and the case of a locally edited file the new kit deletes, are fixed in decisions.md (spec review round 3, rows S-53 and S-54).
2. Implementer: adapt `scripts/kit/probe.py` to consume the unified manifest and exercise the isolated layout. Update `tests/test_kit.py` and `tests/test_kit_probe.py` for unified classifications and preservation of project ownership. Add `tests/test_kit_runner_start.py` as the travelling no-provider-call runner and model registry smoke test. The probe passes the working tree to install as an unreferenced commit object (decisions.md, spec review round 3, row S-50).
3. Implementer: adapt `scripts/stage2.py`, `scripts/stage2_runs.py`, `scripts/stage2_session.py`, `scripts/stage2_swarm.py`, `scripts/stage2_availability.py`, `scripts/stage2_research_run.py`, `scripts/ci_gates.py`, `scripts/jobs.py` and `scripts/verify_run.py` where their root assumptions affect installed operation; preserve the single gate-list verification interface. Update `tests/test_stage2.py`, `tests/test_stage2_runs.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_gate_machinery.py` and `tests/test_harness_time_log.py` for the corresponding root and command contracts. Inspect the remaining travelling runner dependencies before editing; any additional file needed is a plan revision, not an implicit change of scope.
4. Orchestrator after the accepted implement attempt: update held `scripts/kit/manifest.yaml` to unify classification and remove the unused export manifest, carry the runner and pinned Pi, classify templates and record the `monotrope/` layout; delete `scripts/export/manifest.yaml`; no export command exists or is built. Update held `docs/WORKFLOW.md`, `README.md` and the applicable files in `templates/` to document the reference layout, installation, update and ownership. Use target-rendered CI and hooks, generic workflow agents and a project-section AGENTS skeleton; name each actual template before editing it. The orchestrator owns all held paths, including any `prompts/`, `.github/`, `AGENTS.md` or other held integration templates; the implement attempt must not edit them. Keep project gate and ownership declarations untouched.
5. Implementer: add `scripts/kit/migrate.py` and `tests/test_kit_migrate.py` for an idempotent tracked move and path rewrite, including a representative open-branch migration and merge. The orchestrator performs held-path moves and rewrites after the accepted attempt; preserve all open worktrees and branches. The home move is last and has its own pull request; report mechanically moved files and rewrites separately from written lines.
6. The orchestrator maintains the proposed `docs/adr/0028-kit-instance-boundary.md` in the decision pull request; renumber at merge if needed. If a travelling test cannot run in a foreign project, name the reason and any cap adjustment visibly, as decision Q-14 permits.

The selected commit provides both manifest and content; preserve kit-relative keys across the home move. Update rejects ancestors and unrelated commits, skips gates on pending files, reports missing new templates and provides `kit install --missing` only for never-recorded files. Empty gates succeed with an unverified lock; local blocking gates run through the scheduler, while hosted and drift gates are reported skipped. Configuration skeletons and the home move follow the names and ownership in criteria 39 and 32. The probe builds through install. Parallel sessions follow the target’s own rules.

## Criterion ledger

- 1: not yet written tests/test_kit_install.py::test_install_places_kit_in_isolated_folder — the criterion’s refuting case occurs without a failure
- 2: not yet written tests/test_kit_install.py::test_existing_project_files_are_preserved — the criterion’s refuting case occurs without a failure
- 3: not yet written tests/test_kit_install.py::test_root_templates_are_created_once — the criterion’s refuting case occurs without a failure
- 4: not yet written tests/test_kit_install.py::test_missing_mechanism_refuses_without_writes — the criterion’s refuting case occurs without a failure
- 5: not yet written tests/test_kit_install.py::test_path_escape_is_refused — the criterion’s refuting case occurs without a failure
- 6: not yet written tests/test_kit_install.py::test_pinned_source_is_local — the criterion’s refuting case occurs without a failure
- 7: not yet written tests/test_kit_install.py::test_lock_records_commit_and_checksums — the criterion’s refuting case occurs without a failure
- 8: not yet written tests/test_kit_install.py::test_update_merges_three_versions — the criterion’s refuting case occurs without a failure
- 9: not yet written tests/test_kit_install.py::test_conflict_retains_old_base — the criterion’s refuting case occurs without a failure
- 10: not yet written tests/test_kit_install.py::test_binary_conflict_preserves_target — the criterion’s refuting case occurs without a failure
- 11: not yet written tests/test_kit_install.py::test_edited_deleted_file_is_preserved — the criterion’s refuting case occurs without a failure
- 12: not yet written tests/test_kit_install.py::test_untracked_addition_conflicts — the criterion’s refuting case occurs without a failure
- 13: not yet written tests/test_kit_install.py::test_rename_follows_delete_add_rules — the criterion’s refuting case occurs without a failure
- 14: not yet written tests/test_kit_install.py::test_missing_commit_refuses — the criterion’s refuting case occurs without a failure
- 15: not yet written tests/test_kit_install.py::test_existing_install_refuses — the criterion’s refuting case occurs without a failure
- 16: not yet written tests/test_kit_install.py::test_invalid_or_dirty_target_refuses — the criterion’s refuting case occurs without a failure
- 17: not yet written tests/test_kit_install.py::test_pending_conflicts_preserve_bases — the criterion’s refuting case occurs without a failure
- 18: not yet written tests/test_kit_install.py::test_changed_files_are_reported — the criterion’s refuting case occurs without a failure
- 19: not yet written tests/test_kit_install.py::test_target_gates_run — the criterion’s refuting case occurs without a failure
- 20: not yet written tests/test_kit_install.py::test_empty_gates_record_unverified — the criterion’s refuting case occurs without a failure
- 21: not yet written tests/test_kit_install.py::test_failed_target_gate_fails_command — the criterion’s refuting case occurs without a failure
- 22: not yet written tests/test_kit_install.py::test_skeleton_excludes_probe — the criterion’s refuting case occurs without a failure
- 23: not yet written tests/test_kit_install.py::test_install_and_update_do_not_commit — the criterion’s refuting case occurs without a failure
- 24: not yet written tests/test_kit_install.py::test_one_manifest_classifies_kit — the criterion’s refuting case occurs without a failure
- 25: not yet written tests/test_kit_install.py::test_runner_and_pi_travel_after_registry — the criterion’s refuting case occurs without a failure
- 26: not yet written tests/test_kit_install.py::test_pi_setup_is_reported_without_download — the criterion’s refuting case occurs without a failure
- 27: not yet written tests/test_kit_runner_start.py::test_runner_resolves_target_models_without_calls — the criterion’s refuting case occurs without a failure
- 28: not yet written tests/test_kit_runner_start.py::test_missing_pi_or_models_is_actionable — the criterion’s refuting case occurs without a failure
- 29: not yet written tests/test_kit_install.py::test_fresh_layout_is_created — the criterion’s refuting case occurs without a failure
- 30: not yet written tests/test_kit_install.py::test_existing_layout_differences_are_reported — the criterion’s refuting case occurs without a failure
- 31: not yet written tests/test_kit_runner_start.py::test_kit_and_project_roots_are_separate — the criterion’s refuting case occurs without a failure
- 32: not yet written tests/test_kit_migrate.py::test_home_migration_preserves_paths — the criterion’s refuting case occurs without a failure
- 33: not yet written tests/test_kit_migrate.py::test_open_branch_migration_preserves_changes — the criterion’s refuting case occurs without a failure

- 34: not yet written tests/test_kit_install.py::test_reference_work_directories — a listed work directory is missing
- 35: not yet written tests/test_kit_install.py::test_root_integrations_are_templates — a root integration has the wrong role
- 36: not yet written tests/test_kit_install.py::test_probe_builds_installed_layout — probe bypasses install

- 37: not yet written tests/test_kit_install.py::test_templates_render_for_target — source-specific hooks or probe leak into target templates
- 38: not yet written tests/test_kit_install.py::test_missing_templates_require_explicit_install — update creates a template or restores a recorded deletion
- 39: not yet written tests/test_kit_install.py::test_config_skeletons — a required declaration or its contents are missing
- 40: not yet written tests/test_kit_install.py::test_update_revision_direction — a downgrade or unrelated revision is applied
- 41: not yet written tests/test_kit_install.py::test_resolved_incoming_companion_removed — obsolete companion remains
- 42: not yet written tests/test_kit_migrate.py::test_relative_keys_survive_home_move — an unchanged kit path becomes a rename

## Verification

Run the targeted fixture tests after each repair, then the full verification through the detached launcher:

```sh
python3 -m pytest tests/test_kit_install.py tests/test_kit_runner_start.py tests/test_kit_migrate.py tests/test_kit.py tests/test_kit_probe.py
python3 scripts/jobs.py start -- make verify
```

Inspect the job result with `python3 scripts/jobs.py list`; the pull request records the tested commit. The separate real-project proof follows in its own work item.

## Not touched

The target's existing gates, tracker, decisions, ownership records and root integration files stay owned by the target. The model registry and public release are separate changes.

## Time used

2026-12-08 12:16:47–12:19:25 UTC, 158 s — draft · attempt 3 · route glm · model glm-5.4 · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
