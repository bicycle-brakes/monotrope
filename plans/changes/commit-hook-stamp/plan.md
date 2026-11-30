---
title: "Plan — commit-hook-stamp"
status: draft
implementation_status: none
date: 2026-11-23
last_reviewed: 2026-11-23
updated: 2026-11-30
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

1. Create `scripts/hooks/stamp_staged.py`: select staged added or modified held blobs, use the currency gate's classification and stamp writer (derive stampable findings from its set excluding unreadable dates), prepare and validate every result before publishing any index or matching working-file changes, preserve modes and all other bytes, and emit path-naming notices on standard error. Measurement refusal, including missing runtime or PyYAML, passes unchanged; unsafe input or stamping failure refuses without partial changes. A later unrelated abort keeps successful stamps.
2. Create `tests/test_commit_hook_stamp.py`: use temporary Git repositories and real commits to exercise the criteria, including a controlled Beads stand-in, simulated regenerated hook, installer, kit and installation check. Replace ledger markers when tests exist.
3. Update `tools/bd` as the repository hook installation entry point to invoke new `scripts/hooks/install.sh` after successful bootstrap or hook installation; the installer re-adds the stamping invocation idempotently after regeneration and supplies a check mode reporting a missing invocation. Update `Makefile` to run that check in verification without treating an uninstalled hook as installed. Exercise fresh and regenerated installation without assuming Beads preserves foreign lines.
4. After the accepted implementation attempt, the orchestrator edits held path `.beads/hooks/pre-commit` to invoke the script outside the managed section and `scripts/kit/manifest.yaml` to carry the script and installer with their dependencies. The orchestrator owns all edits to these held paths.
5. Update `docs/WORKFLOW.md` for installed-hook stamping, partial staging, timezone and bypass limits, and the installation/check commands. No files are deleted; a bounded change has no design or ADR.

Do not change the Beads managed section, tracker data, CI currency policy, other stamp writers or custom hook configurations.

## Verification

```sh
python3 -m pytest tests/test_commit_hook_stamp.py tests/test_frontmatter_current.py -q
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: not yet written tests/test_commit_hook_stamp.py::test_commit_stamps_staged_held_documents — stale, future or missing dates remain in the commit.
- 2: not yet written tests/test_commit_hook_stamp.py::test_partial_staging_preserves_index_content — unstaged edits enter the commit or staged content is lost.
- 3: not yet written tests/test_commit_hook_stamp.py::test_worktree_stamp_respects_partial_staging — a matching file is not updated, or a different file is changed or not reported.
- 4: not yet written tests/test_commit_hook_stamp.py::test_unsafe_header_blocks_commit_with_diagnostic — unsafe input commits or lacks a path and reason.
- 5: not yet written tests/test_commit_hook_stamp.py::test_beads_hook_still_runs_and_propagates_failure — tracker execution is skipped or failure ignored.
- 6: not yet written tests/test_commit_hook_stamp.py::test_deleted_and_nonheld_paths_are_untouched — deletion or non-held content changes.
- 7: not yet written tests/test_commit_hook_stamp.py::test_measurement_refusal_warns_and_preserves_index — shallow history, empty held set, missing Python or PyYAML blocks, silently passes, or changes content.
- 8: not yet written tests/test_commit_hook_stamp.py::test_later_failure_preserves_entire_index — an earlier index entry or working file changes after a later failure.
- 9: not yet written tests/test_commit_hook_stamp.py::test_installed_and_regenerated_hook_stamps — fresh installation or the installer after simulated regeneration loses the invocation.
- 10: not yet written tests/test_commit_hook_stamp.py::test_future_threshold_matches_currency_gate — the threshold differs from tomorrow UTC.
- 11: not yet written tests/test_commit_hook_stamp.py::test_kit_contains_staged_stamp_script — the assembled kit lacks the script.
- 12: not yet written tests/test_commit_hook_stamp.py::test_post_stamp_validation_blocks_invalid_result — a failed validation permits a commit, or an unstaged or untouched path is measured.
- 13: not yet written tests/test_commit_hook_stamp.py::test_later_commit_abort_keeps_stamp — an abort after successful stamping rolls the index back.
- 14: not yet written tests/test_commit_hook_stamp.py::test_installation_check_reports_missing_invocation — a hook without the invocation passes silently.
- 15: not yet written tests/test_commit_hook_stamp.py::test_current_checkpoint_stamp_is_unchanged — a current staged document changes.

## Time used

2026-11-23 17:16:42–17:19:01 UTC, 139 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-23 17:30:30–17:33:13 UTC, 163 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-23 17:38:02–17:40:19 UTC, 137 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 21:30:05–21:32:25 UTC, 141 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
