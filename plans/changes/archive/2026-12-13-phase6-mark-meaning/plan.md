---
title: "Plan — phase6-mark-meaning"
status: accepted
implementation_status: done
date: 2026-12-09
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-h9a7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, phase6]
---

# Plan — phase6-mark-meaning

```text
For you:     Review marks state whether each recorded fix or rejection stands, and the queue applies that meaning.
Done when:   Both reviewer instructions and the workflow agree with the queue, the specified cases pass tests, and make verify is green.
Appetite:    2 hours for phase 4, including repairs; stop at the limit.
Not now:     Correcting old marks automatically, adding a third mark, or changing the review verdict.
Pre-mortem:  suppose it failed: most likely because the reviewer did not receive the recorded status.
Starts unless you say stop.
```

## Files and sequence

1. In `scripts/stage2.py`, define both marks as judgments of the status alone in `MARK_FORMAT`, excluding the recorded reason and named test, including the recorded repair of a released `taken` row with a filled `Broke a test` cell, and ensure the mark request carries each released row's complete status and reason; retain verdict-first ordering and the existing parser and mark values.
2. In `scripts/enqueue_pr.py`, make the disagreement diagnostic identify the recorded status and mark, retaining the existing fail-closed checks and latest-row selection.
3. In `tests/test_stage2.py`, test the actual mark request for both meanings, fixed and rejected statuses with reasons, and the released `taken` repair case; in `tests/test_enqueue_pr.py`, exercise both settled statuses with `agree`, disagreement, absent and unknown marks, unsettled rows and the historical example, including the diagnostic.
4. After the accepted implementation attempt, the orchestrator edits held `prompts/06-review.md` to define the status-only marks, including the released `taken` repair case, and require a disagreement reason. Update `docs/WORKFLOW.md` to give the same meaning and queue consequence. No files are deleted. This bounded change has no design or ADR.

Do not alter historical findings, existing mark values or the review verdict; no automatic migration or third mark is included.

Explore fallback: Stage 1 route `haiku`, endpoint `claude-code-plan`, model `claude-haiku-5-5` on 2026-12-09; the reason for this route is not recorded in `research.md`.

## Verification

```sh
python3 -m pytest tests/test_stage2.py tests/test_enqueue_pr.py -q
python3 scripts/jobs.py start -- make verify
```

Inspect the detached job's completed exit status and record the verification commit in the pull request.

## Criterion ledger

- 1: tests/test_stage2.py::test_mark_request_explains_disposition — the actual request omits or reverses either meaning, includes a reason or named test in the judgment, or omits the released `taken` repair case.
- 2: tests/test_stage2.py::test_mark_request_includes_recorded_dispositions — a fixed, rejected or taken row lacks its complete Status cell.
- 3: tests/test_stage2.py::test_claude_review_prompt_explains_disposition — the prompt omits a meaning, the released `taken` repair case or disagreement reason, or includes a reason or named test in the judgment.
- 4: tests/test_enqueue_pr.py::test_workflow_explains_disposition_and_queue_consequence — the workflow omits or contradicts either meaning or says nothing about the refusal.
- 5: tests/test_enqueue_pr.py::test_settled_dispositions_with_agree_pass — a fixed or rejected row is refused.
- 6: tests/test_enqueue_pr.py::test_disagreement_refuses_the_disposition — a disagreement passes, or its diagnostic names no status or names the original finding.
- 7: tests/test_enqueue_pr.py::test_released_loop_rows_and_disagreements_refuse — an unsettled or missing mark passes.
- 7: tests/test_enqueue_pr.py::test_unrecognised_released_mark_refuses — an unknown mark passes.
- 8: tests/test_enqueue_pr.py::test_historical_disagreement_is_not_reinterpreted — a fixed row marked `disagree — the fault is fixed` passes or is rewritten.

## Runner route — 2026-12-10

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-09 11:48:16–11:51:20 UTC, 184 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 12:22:53–12:25:54 UTC, 181 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 12:51:07–12:53:02 UTC, 115 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 14:16:00–14:17:14 UTC, 75 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 14:17:49–14:18:44 UTC, 55 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 15:35:51–16:10:48 UTC, 2097 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_enqueue_pr.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 17:55:09–17:56:55 UTC, 107 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_enqueue_pr.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 19:17:02–19:18:01 UTC, 59 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 19:18:45–20:03:25 UTC, 2681 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
2026-12-09 23:14:17–2026-12-10 00:07:54 UTC, 3217 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 00:08:23–00:34:04 UTC, 1541 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 00:34:24–01:03:18 UTC, 1733 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
