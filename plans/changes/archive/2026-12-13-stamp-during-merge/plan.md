---
title: "Plan — stamp-during-merge"
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-y6h0
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, frontmatter]
---

# Plan — stamp-during-merge

```text
For you:     A merge in progress no longer adds date stamps to inherited documents.
Done when:   Merge-parent, changed-content, failure and ordinary-operation checks pass, and the full verification is green.
Appetite:    3 hours for phase 4, including repairs; then stop.
Not now:     The original incident's caller, the commit hook and the date convention.
Pre-mortem:  suppose it failed: most likely because the check dates staged content instead of the working document.
Starts unless you say stop.
```

## Implementation

- `scripts/check_frontmatter_current.py`: detect an unfinished merge through the worktree's Git directory, read all parents in order, and compare actual working content with each parent's file using literal paths; batch history from the matching parents and reuse the existing non-merge history walk. Preserve the existing clean/dirty and stated-day rules outside a merge and for content differing from every parent. Decide the full measurement before stamping; propagate unreadable parents, failed comparisons and history failures as `CannotMeasure`. Retain findings for inherited content but exclude those paths from stamping and report any unrepaired findings with a nonzero exit. Do not treat the index alone as the working file; handle untracked files, unresolved conflicts, absent parent paths and multiple parents without guessing.
- `tests/test_frontmatter_current.py`: add real temporary-repository merges with distinct dated histories and working, staged and unstaged content, including an octopus-parent case, matching multiple parents, stale inherited headers, new content and failed Git reads; exercise both check and `--stamp` and prove failures occur before writes. Keep existing ordinary-operation and batched-history regressions.
- Orchestrator: regenerate `plans/INDEX.md` using the repository's registry entry point after adding the change headers; this held path is not assigned to the implement attempt.
- Do not edit `scripts/hooks/stamp_staged.py`, `scripts/harness.py`, `scripts/pr_sync.py`, `provenance.yaml`, `scripts/kit/manifest.yaml`, or the UTC/local date policy.

Explore used the Stage-1 route `haiku` (`claude-haiku-5-5`); the research record does not state why this route was used.

## Criterion ledger

- 1: tests/test_frontmatter_current.py::test_unfinished_merge_dates_matching_working_content_from_first_parent — today or the wrong parent's history is used, including for multiple parents.
- 2: tests/test_frontmatter_current.py::test_unfinished_merge_does_not_stamp_parent_content — inherited content changes.
- 3: tests/test_frontmatter_current.py::test_unfinished_merge_does_not_stamp_parent_content — an unrepaired inherited finding is hidden, exits 0 or is advised `--stamp`.
- 4: tests/test_frontmatter_current.py::test_unfinished_merge_dates_changed_working_content_as_uncommitted — staged, unstaged, resolved or untracked content receives a parent date or loses its stated day.
- 4: tests/test_frontmatter_current.py::test_unfinished_merge_stamps_only_changed_content — changed stale content is left unstamped.
- 5: tests/test_frontmatter_current.py::test_unfinished_merge_stamps_only_changed_content — an unmerged or linked document is written or gets the wrong advice.
- 6: tests/test_frontmatter_current.py::test_unfinished_merge_measurement_failure_writes_nothing — failed parent, comparison or history reads return a verdict or leave a partial stamp.
- 7: tests/test_frontmatter_current.py::test_batch_preserves_check_and_stamp_output — ordinary check or stamp output changes.
- 7: tests/test_frontmatter_current.py::test_a_stated_stamp_day_does_not_excuse_a_document_the_runner_did_not_stamp — ordinary dirty content is incorrectly excused.

## Verification

```sh
python3 -m pytest -q tests/test_frontmatter_current.py
```

```sh
python3 scripts/jobs.py start -- make verify
```

Inspect the detached job's exit and output before phase 6.

## Time used

2026-12-13 09:20:52–09:23:23 UTC, 151 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-13 09:50:20–09:55:20 UTC, 300 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_check_adr_answers.py`, `tests/test_commit_hook_stamp.py`, `tests/test_frontmatter_current.py`, `tests/test_harness_decide_adr.py`, `tests/test_harness_time_log.py`, `tests/test_run_report.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_templates.py`, `tests/test_venv_guard.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-13 12:41:41–12:44:12 UTC, 150 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_check_adr_answers.py`, `tests/test_commit_hook_stamp.py`, `tests/test_frontmatter_current.py`, `tests/test_harness_decide_adr.py`, `tests/test_harness_time_log.py`, `tests/test_run_report.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_templates.py`, `tests/test_venv_guard.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
