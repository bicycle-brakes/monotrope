---
title: "Plan — kit-probe-truncated-report"
status: draft
implementation_status: partial
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-lny3
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, kit]
---

# Plan — kit-probe-truncated-report

```text
For you:     The kit probe explains why a pytest report is missing or unreadable.
Done when:   Tests show the blocking diagnostic, measurement failure and unchanged readable-report behavior; make verify is green.
Appetite:    2 hours of phase 4 including repairs; stop at the limit.
Not now:     Changing case policy, declared reasons or individual failure-detail truncation.
Pre-mortem:  suppose it failed: most likely because the diagnostic is lost before the temporary report is removed.
Starts unless you say stop.
```

## Files and steps

1. In `scripts/kit/probe.py`, retain the pytest result, distinguish a missing or malformed report from a readable empty report, and carry one bounded diagnostic with exit code, signal number for negative codes, and separately labelled 1,500-character output tails with omission markers. Convert that failure to a blocking verdict in `pruefe` and the same diagnostic to stderr and a non-zero return in `--messen`; preserve readable-report case processing and plain case-map callers.
2. In `tests/test_kit_probe.py`, simulate missing, empty, malformed and readable reports and pytest results, exercise normal and measurement paths, output limits, signals and existing case decisions; update subprocess fakes to supply the captured result where needed.
3. In `plans/changes/kit-probe-truncated-report/plan.md`, update the ledger as tests are written and record phase-4 time. No held path needs an implementation edit.

Explore route: `haiku`, model `claude-haiku-5-5`; the research record states no reason for this route.

Do not change the declared reasons, individual case-detail truncation, test selection or CI configuration.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_kit_probe.py tests/test_kit.py
python3 scripts/jobs.py start -- make verify
```

The runner owns full verification and the commit.

## Criterion ledger

- 1: tests/test_kit_probe.py::test_missing_report_blocks_with_diagnostic — missing report passes, gives the empty-case finding (alone or beside the new one) or emits a traceback.
- 2: tests/test_kit_probe.py::test_unreadable_report_blocks_with_diagnostic — empty or malformed XML passes, gives the empty-case finding (alone or beside the new one), leaves out the error text or emits a traceback.
- 3: tests/test_kit_probe.py::test_report_failure_identifies_exit_and_signal — the exit code or signal number is wrong or missing.
- 4: tests/test_kit_probe.py::test_report_failure_bounds_both_output_tails — a label is missing, a tail is wrong, unbounded, filtered or cut without a marker, an empty stream goes unmentioned, or an undecodable byte raises.
- 5: tests/test_kit_probe.py::test_measurement_reports_unreadable_or_missing_report — measurement exits zero, prints anything on standard output, differs in title or detail text, or a traceback escapes.
- 6: tests/test_kit_probe.py::test_readable_empty_report_keeps_empty_case_finding — a readable empty report is mistaken for a report failure or changes its finding.
- 7: tests/test_kit_probe.py::test_readable_report_ignores_pytest_exit_for_verdict — a non-zero exit changes the verdict for identical cases.

## Runner route — 2026-12-15

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-14 21:29:58–21:32:11 UTC, 133 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-14 21:54:33–22:01:48 UTC, 435 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_research_currency.py`, `tests/test_this_repository_adoption.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-15 00:27:13–00:29:17 UTC, 124 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-15 00:29:44–00:30:48 UTC, 65 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-15 00:31:15–00:39:11 UTC, 476 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-15 01:03:18–01:12:59 UTC, 581 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_research_currency.py`, `tests/test_this_repository_adoption.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-15 08:17:22–08:24:14 UTC, 412 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_research_currency.py`, `tests/test_this_repository_adoption.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
