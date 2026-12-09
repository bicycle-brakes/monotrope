---
title: "Plan — commit-hook-stamp"
status: accepted
implementation_status: done
date: 2026-11-23
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.2
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, commit-hook]
---

# Plan — commit-hook-stamp

```text
For you:     Normal commits stamp staged documents that require a current date.
Done when:   Temporary-repository commit tests prove the stamp and staging boundaries, and make verify is green.
Appetite:    3 hours of phase 4, repairs included — stop at the limit.
Not now:     Changing CI policy, other stamp writers or commits that bypass hooks.
Pre-mortem:  suppose it failed: most likely because a partially staged file brought unstaged edits into a commit.
Starts unless you say stop.
```

## Files and sequence

1. Create `scripts/hooks/stamp_staged.py`: read the staged root `provenance.yaml`; classify staged blobs using the currency gate and its stampable set excluding unreadable dates; disable rename detection, count type changes, and for merges select blobs differing from both parents. Prepare and validate all results before publishing, preserve modes and unrelated staged and unstaged content, synchronize the real index for `-a`, `-i` and `--only`, and update matching working files only. Measurement failures warn and pass unchanged; subsequent failures refuse and restore both indexes and working files. Later unrelated aborts retain the stamped real index.
2. Create `scripts/hooks/install_stamp_hook.py`: idempotently restore the call in the tracked hook outside the Beads managed section. Update `tools/bd` to run it after bootstrap and hook installation, including regeneration.
3. Create `tests/test_commit_hook_stamp.py`: use temporary repositories and real commits to exercise the ledger, all three alternate index modes and their aborts, merges, moves, copies, type changes, staged map, failures, installation and the kit. Its tracked-hook check must fail in `make verify` if the invocation is absent.
4. After the accepted implementation attempt, the orchestrator edits held `.beads/hooks/pre-commit` to call stamping before Beads, `.beads/hooks/post-checkout` to call the installer from LANE SETUP, and `scripts/kit/manifest.yaml` to carry both scripts and state that instances wire their own hook. The orchestrator owns each of these held-path edits.
5. Update `Makefile` to include the blocking tracked-hook test in verification and `docs/WORKFLOW.md` to document installation, partial staging, amend, timezone and bypass limits. No files are deleted; a bounded change has no design or ADR.

Do not change the Beads managed section, tracker data, CI currency policy, other stamp writers or custom hook configurations.

## Verification

```sh
python3 -m pytest tests/test_commit_hook_stamp.py tests/test_frontmatter_current.py -q
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: tests/test_commit_hook_stamp.py::test_commit_stamps_staged_held_documents — stale, future or missing dates remain in commits, including moved, copied and type-changed paths, or merge-parent-only changes are stamped.
- 2: tests/test_commit_hook_stamp.py::test_partial_staging_preserves_index_content — unstaged edits enter the commit or staged content is lost in ordinary or alternate-index commit modes.
- 3: tests/test_commit_hook_stamp.py::test_worktree_stamp_respects_partial_staging — a matching file is not updated, or a different file is changed or not reported.
- 4: tests/test_commit_hook_stamp.py::test_unsafe_header_blocks_commit_with_diagnostic — unsafe input commits or lacks a path and reason.
- 5: tests/test_commit_hook_stamp.py::test_beads_hook_still_runs_and_propagates_failure — tracker execution after stamp admission is skipped, failure ignored, or tracker runs after stamp refusal.
- 6: tests/test_commit_hook_stamp.py::test_deleted_and_nonheld_paths_are_untouched — deletion or non-held content changes.
- 7: tests/test_commit_hook_stamp.py::test_measurement_refusal_warns_and_preserves_index — a measurement refusal, including missing runtime, map, HEAD or script, blocks, silently passes, or changes content.
- 8: tests/test_commit_hook_stamp.py::test_later_failure_preserves_entire_index — a post-measurement failure allows a commit or changes either index or a working file.
- 9: tests/test_commit_hook_stamp.py::test_installed_and_regenerated_hook_stamps — bootstrap or lane setup after simulated regeneration loses the tracked invocation.
- 10: tests/test_commit_hook_stamp.py::test_future_threshold_matches_currency_gate — the threshold differs from tomorrow UTC.
- 11: tests/test_commit_hook_stamp.py::test_kit_contains_staged_stamp_script — the assembled kit lacks the stamping script or installer.
- 12: tests/test_commit_hook_stamp.py::test_post_stamp_validation_blocks_invalid_result — invalid staged output commits, an unstaged or untouched path is measured, or the working map overrides the staged map.
- 13: tests/test_commit_hook_stamp.py::test_later_commit_abort_keeps_stamp — a later abort rolls the real index back, including in alternate-index commit modes.
- 14: tests/test_commit_hook_stamp.py::test_installation_check_reports_missing_invocation — the blocking verify test passes or omits the tracked hook path when the invocation is missing.
- 15: tests/test_commit_hook_stamp.py::test_current_checkpoint_stamp_is_unchanged — a current staged document changes.

## Runner route — 2026-12-01

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Time used

2026-11-23 17:16:42–17:19:01 UTC, 139 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-23 17:30:30–17:33:13 UTC, 163 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-23 17:38:02–17:40:19 UTC, 137 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 21:30:05–21:32:25 UTC, 141 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 21:46:48–21:49:32 UTC, 164 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 23:46:28–2026-12-01 00:14:20 UTC, 1673 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-01 00:14:48–00:21:31 UTC, 402 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-12-01 00:21:52–00:47:44 UTC, 1552 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-01 06:41:03–06:50:48 UTC, 585 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 06:51:08–06:59:35 UTC, 507 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_check_adr_answers.py`, `tests/test_commit_hook_stamp.py`, `tests/test_frontmatter_current.py`, `tests/test_harness_decide_adr.py`, `tests/test_harness_time_log.py`, `tests/test_run_report.py`, `tests/test_templates.py`, `tests/test_venv_guard.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-01 07:11:54–07:54:08 UTC, 2533 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `tools/bd` is an input kind the targeted selector does not cover · measured by the runner
2026-12-01 08:54:10–08:58:47 UTC, 276 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_commit_hook_stamp.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
