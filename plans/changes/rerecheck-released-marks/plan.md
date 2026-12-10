---
title: "Plan — rerecheck-released-marks"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-s37r
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, phase-6]
---

# Plan — rerecheck-released-marks

```text
For you:     A whole-change review can renew unresolved old marks without erasing their history.
Done when:   Tests show the right rows are re-marked, history remains intact and verification passes.
Appetite:    3 hours for phase 4 including repairs; stop at the limit.
Not now:     Changing review scope, queue policy or the meaning of marks.
Pre-mortem:  suppose it failed: most likely because row selection differs from the queue's latest-row rule.
Starts unless you say stop.
```

## Steps

1. Change `scripts/stage2.py`: preserve the normal release/mark flow, including on a repair-scoped review, but filter already-agreed latest IDs from its request even on the already-released path; capture old latest rows before release, exclude IDs handled by the current normal mark call, and after it select only unresolved old latest marks using the queue reader's agreement and released-block rules. Avoid returning early when no rows release. On whole-change scope issue one separately audited call on the verdict thread, with the existing mark format and row details, then append a dated released block with unchanged non-mark cells and `no answer` for omitted IDs. On call failure report to stderr without altering marks or invalidating the verdict; no qualifying rows means no call, block or extra output. Count only requested IDs in the success report.
2. Change `tests/test_stage2.py` to exercise the review path with multiple released blocks, all mark classes, already-released and newly released records, scoped and whole-change reviews, empty selections, omitted answers, escaped cells, audit/thread/prompt content and call failure. Change `tests/test_enqueue_pr.py` to check latest-row admission against a historical disagreement followed by agreement and the reverse. Keep the queue implementation unchanged.
3. Run `python3 -m pytest tests/test_stage2.py tests/test_enqueue_pr.py -q`, then `python3 scripts/jobs.py start -- make verify` and inspect the detached job result.

Explore fallback: Stage 1 used the Claude Code plan endpoint with `claude-haiku-5-5`; the research records the route but does not state the reason for the fallback.

## Criterion ledger

- 1: tests/test_stage2.py::test_remark_selects_unresolved_old_latest_rows — an eligible row is omitted or latest selection is wrong.
- 2: tests/test_stage2.py::test_remark_excludes_agreed_rows_on_all_release_paths — an agreed row is requested.
- 3: tests/test_stage2.py::test_newly_released_rows_are_not_remarked — a newly released ID appears twice.
- 4: tests/test_stage2.py::test_scoped_review_does_not_remark_old_rows — scoped review requests an old row.
- 5: tests/test_stage2.py::test_remark_call_uses_verdict_thread_and_audited_prompt — the thread, audit, prompt or call count differs.
- 6: tests/test_stage2.py::test_remark_appends_exact_rows_and_preserves_history — history or non-mark cells change, or an omitted ID lacks `no answer`.
- 7: tests/test_stage2.py::test_remark_retries_no_answer_on_later_review — an omitted row is not requested later.
- 8: tests/test_stage2.py::test_remark_empty_selection_does_nothing — a call, block or message appears.
- 9: tests/test_stage2.py::test_remark_failure_preserves_verdict_and_marks — failure changes marks, fails review or is silent.
- 10: tests/test_stage2.py::test_remark_reports_requested_and_returned_counts — the report or counts differ.
- 11: tests/test_enqueue_pr.py::test_released_remark_latest_row_controls_admission — an earlier mark controls admission over the latest.

## Do not touch

Do not change queue policy, review scope selection, historical released blocks, model configuration or held paths. This bounded change has no design phase or ADR.

## Time used

2026-12-10 16:44:55–16:47:31 UTC, 156 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 22:17:02–22:24:37 UTC, 455 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 22:25:29–23:07:18 UTC, 2508 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
