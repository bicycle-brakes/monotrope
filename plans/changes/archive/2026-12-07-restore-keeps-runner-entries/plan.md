---
title: "Plan — restore-keeps-runner-entries"
status: accepted
implementation_status: done
date: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-7awf
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, runner]
---

# Plan — restore-keeps-runner-entries

```text
For you:     Runner records remain in findings when an attempt's edits are restored.
Done when:   Restoration, attribution and safety regressions pass for implement and repair, and make verify is green.
Appetite:    2 hours for phase 4 including repairs; stop at the limit.
Not now:     Changes to scan policy, attempt acceptance or record formats.
Pre-mortem:  suppose it failed: most likely because a forged record is mistaken for a runner write.
Starts unless you say stop.
```

## Build sequence

1. Change `scripts/stage2.py`: trace all `run_attempts` restoration branches for implement and repair, including the parent-gone batch, checkpoint rollback, hand-off exception, refusal and repeated recovery, and preserve the actual runner-origin writes made after the snapshot across restoration without copying attempt-origin bytes. Keep recovery preflight and refusals ahead of preservation writes, suppress duplicate records only within an implement or repair attempt, and preserve distinct rollback reports without repeating identical ones; do not rely on a later scan to recreate a record.
2. Change `tests/test_stage2_fail_fast.py`: exercise both verbs with a genuine record written once between call and restore, an attempt edit including a forged scan line, and repeated restoration; verify the genuine record survives exactly once, forged content disappears, and runner-only writes do not count as edits. Exercise the parent-gone batch, hand-off listing removal, rollback status removal and identical lifecycle reports, accepted attempts, earlier attempts, and refusal without a subsequent findings write; draft keeps its existing scan recording. Keep existing scan and attribution regressions.
3. Update the ledger in `plans/changes/restore-keeps-runner-entries/plan.md` when new tests exist. The runner records evidence in `plans/changes/restore-keeps-runner-entries/findings.md`; no file is deleted and no held path needs an implementation edit.

Explore used Stage 1 via `claude-code-plan`, model `claude-haiku-5-5`, because GLM through Z.ai had reached its weekly limit until 2026-11-29 (`research.md`, 2026-11-28).

## Criterion ledger

- 1: tests/test_stage2_fail_fast.py::test_runner_records_survive_restore_without_a_second_scan — restoring loses or duplicates the sole genuine record.
- 2: tests/test_stage2_fail_fast.py::test_a_forged_scan_record_is_restored_away — a forged scan line survives.
- 3: tests/test_stage2_fail_fast.py::test_the_runners_scan_record_is_not_an_attempt_edit — a runner-only record triggers an edit notice.
- 4: tests/test_stage2_fail_fast.py::test_record_preservation_respects_restoration_refusal — findings are written after a safety refusal.
- 5: tests/test_stage2_fail_fast.py::test_implement_and_repair_preserve_only_runner_records — either verb loses the genuine record or keeps an attempt edit.
- 1: tests/test_stage2_fail_fast.py::test_runner_records_survive_restore_of_an_untouched_findings_file — a scan record written before a put_findings_back exit is gone although the attempt never edited findings.md.
- 6: tests/test_stage2_fail_fast.py::test_runner_record_is_not_duplicated_within_one_attempt — one attempt's record appears twice, or an earlier attempt's identical text suppresses it.

- 1: tests/test_stage2_fail_fast.py::test_parent_gone_batch_preserves_runner_records — the batch restore loses a scan record.
- 1: tests/test_stage2_fail_fast.py::test_restore_exceptions_remove_rolled_back_status_and_handoff_listing — either excluded change survives.
- 6: tests/test_stage2_fail_fast.py::test_rollback_deduplicates_identical_lifecycle_reports — identical restoration lines appear twice.
- 6: tests/test_stage2_fail_fast.py::test_draft_keeps_existing_scan_recording — draft scan records are deduplicated.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_stage2_fail_fast.py
python3 scripts/jobs.py start -- make verify
```

Check the detached verification job's exit with `python3 scripts/jobs.py list` before phase 6.

## Do not touch

Leave scan policy, record format, attempt acceptance and held paths unchanged.

## Runner route — 2026-11-30

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Runner route — 2026-12-01

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-11-28 04:08:04–04:09:50 UTC, 105 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 21:12:26–21:14:20 UTC, 114 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 21:15:05–21:45:13 UTC, 1807 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-11-30 21:45:32–22:44:08 UTC, 3516 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-11-30 22:44:26–22:46:29 UTC, 123 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-01 00:35:06–00:36:02 UTC, 55 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 00:36:37–01:16:30 UTC, 2393 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 01:16:56–02:19:27 UTC, 3751 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-01 05:30:35–05:51:32 UTC, 1257 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_stage2_fail_fast.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
