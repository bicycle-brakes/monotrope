---
title: "Plan — implement-stop-report"
status: accepted
implementation_status: done
date: 2026-12-09
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-b46l
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, stage-2]
---

# Plan — implement-stop-report

```text
For you:     A stopped implement attempt shows its reason and ends without trying another model.
Done when:   Tests show saved evidence, a protected report and a distinct stop, including failure boundaries.
Appetite:    Three hours of phase 4 including repairs; stop at the limit.
Not now:     Judging the reason, automatic resumption or changing model routing.
Pre-mortem:  suppose it failed: most likely because a failed call is mistaken for a deliberate stop.
Starts unless you say stop.
```

## Changes

- `scripts/stage2.py`: retain every implement answer through the repair evidence writer before post-call checks; print each absolute evidence path to standard error before retry or exit. Recognize the ordered line-start labels with nonblank multiline fields as specified, including preceding text and later labels in `proposal:`. For a completed call with measured no work or unmeasured work, quote the first four physical lines from `expected:` using the existing protected quote path; drop the measured no-work diagnosis but retain an unmeasured-work error. Before restoring the run baseline through the existing safe recovery boundary, save earlier attempts' edits, including new files, and save the stopped attempt's tree whenever its work could not be measured, with `save_attempt` under `refs/stage2/attempts/`; if saving fails, do not restore unsaved edits away. Name the ref and `git restore --source=<ref> --worktree -- <paths>` in both the stopped findings block and standard error, preserving runner records and evidence. Stop without retry or acceptance checkpoint and return exit 4 with `stopped:` on standard error. Existing terminal safety refusals and inability to start verification take precedence; failed calls and work-present attempts retain their existing outcomes. An evidence save or protection failure ends the run without retry or checkpoint.
- `tests/test_stage2.py`: exercise both implement routes and each criterion, including exact label boundaries, multiline and empty fields, failed calls, unmeasured work, safe recovery, secret protection, output streams and precedence of terminal conditions.
- `docs/WORKFLOW.md`: update the implement no-work and exit descriptions to include the stopped outcome and exit 4.
- `plans/changes/implement-stop-report/spec.md`, `plans/changes/implement-stop-report/plan.md` and `plans/changes/implement-stop-report/findings.md`: carry the requirements, execution record and runner-owned attempt records.

Leave `prompts/04-implement.md`, model routing, repair outcomes and the model registry untouched. The bounded class has no design phase or ADR.

Explore route recorded in research: Claude Haiku 5.5 (`claude-code-plan`); the record does not state a Stage-2-off reason.

## Criterion ledger

- 1: tests/test_stage2.py::test_implement_attempt_saves_protected_answer — an answer is absent or not protected before checks.
- 2: tests/test_stage2.py::test_implement_evidence_path_printed_before_next_attempt — the absolute path is missing or late.
- 3: tests/test_stage2.py::test_implement_stop_quotes_first_four_lines — the wrong lines are quoted or a secret is exposed.
- 4: tests/test_stage2.py::test_implement_stop_has_distinct_exit_code — a stop uses another outcome or exit code.
- 5: tests/test_stage2.py::test_implement_stop_neither_retries_nor_checkpoints — another attempt or acceptance checkpoint occurs.
- 6: tests/test_stage2.py::test_implement_failed_call_with_stop_text_is_failure — partial output causes a stopped outcome.
- 7: tests/test_stage2.py::test_implement_incomplete_stop_retries_as_no_work — an incomplete report ends as stopped.
- 8: tests/test_stage2.py::test_implement_stop_text_with_work_does_not_stop — a report overrides work.
- 9: tests/test_stage2.py::test_implement_evidence_failure_stops_without_checkpoint — a save failure retries or accepts.
- 10: tests/test_stage2.py::test_implement_terminal_failure_precedes_stop — a safety refusal or verification-start failure becomes stopped.
- 11: tests/test_stage2.py::test_implement_findings_identify_stopped_attempt — the findings call the stop a failure or show generic no-work text.
- 12: tests/test_stage2.py::test_implement_stop_restores_baseline_safely — recoverable edits remain or unsafe recovery proceeds.
- 13: tests/test_stage2.py::test_implement_stop_stderr_prefix — stderr omits the stopped prefix.
- 14: tests/test_stage2.py::test_implement_stop_saves_earlier_attempt_edits — the saved ref lacks a tracked edit or new file, or is written after restoration.
- 15: tests/test_stage2.py::test_implement_stop_stderr_names_recovery — stderr omits the ref or a working restore command.
- 16: tests/test_stage2.py::test_implement_stop_findings_name_recovery — findings omit the ref or a working restore command.
- 17: tests/test_stage2.py::test_implement_stop_snapshot_failure_preserves_edits — a failed snapshot loses edits or reports a completed stop.

- 18: tests/test_stage2.py::test_implement_stop_saves_unmeasured_attempt_tree — a raising work measurement loses tracked edits or new files, or the save follows restoration.
- 19: tests/test_stage2.py::test_implement_unmeasured_stop_stderr_names_recovery — stderr omits the saved ref or a working restore command.
- 20: tests/test_stage2.py::test_implement_unmeasured_stop_findings_name_recovery — findings omit the saved ref or a working restore command.
- 21: tests/test_stage2.py::test_implement_unmeasured_stop_snapshot_failure_preserves_edits — a failed snapshot loses edits or reports a completed stop.

## Verification

`python3 scripts/jobs.py start -- make verify`

Inspect the detached job's result with `python3 scripts/jobs.py list`; phase 6 reviews the finished change. Run the focused stage-2 tests after implementation and each repair.

## Runner route — 2026-12-10

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-10

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-09 16:03:40–16:05:19 UTC, 99 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 18:25:16–18:28:08 UTC, 172 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 20:07:58–20:10:29 UTC, 151 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 22:16:35–22:18:29 UTC, 114 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 23:09:34–23:44:16 UTC, 2082 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 23:44:50–2026-12-10 00:27:46 UTC, 2576 s — implement · attempt 2 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 02:10:22–02:39:16 UTC, 1734 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 02:40:45–03:32:57 UTC, 3132 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 03:33:18–04:03:50 UTC, 1832 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 04:17:03–04:47:02 UTC, 1799 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 06:35:21–07:01:33 UTC, 1572 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 07:37:42–08:06:56 UTC, 1755 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 08:27:22–08:52:42 UTC, 1520 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 09:08:00–09:36:09 UTC, 1688 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 10:17:11–10:43:06 UTC, 1555 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 10:43:26–11:07:49 UTC, 1463 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 11:46:41–12:10:49 UTC, 1448 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 12:47:02–12:48:24 UTC, 82 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 12:48:49–12:50:10 UTC, 82 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 12:50:35–13:23:20 UTC, 1966 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 15:34:49–16:32:01 UTC, 3432 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
2026-12-10 22:22:44–22:58:02 UTC, 2118 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
