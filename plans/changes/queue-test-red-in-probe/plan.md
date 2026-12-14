---
title: "Plan — queue-test-red-in-probe"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-wy5q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, kit]
---

# Plan — queue-test-red-in-probe

```text
For you:     The kit probe shows why an unexpected test case failed in the CI log.
Done when:   Tests prove the failure detail, its limit and unchanged probe decisions, and make verify is green.
Appetite:    2 hours of phase 4 including repairs; stop at the limit.
Not now:     Diagnosing the original queue failure or changing the queue test and admission.
Pre-mortem:  suppose it failed: most likely because the probe loses the failure text before its temporary tree is removed.
Starts unless you say stop.
```

## Files and steps

1. In `scripts/kit/probe.py`, call pytest with `--tb=short` so the report names file and line, and carry JUnit failure and error messages and bodies alongside case states before the temporary tree is removed; associate each unexpected red case with its own detail in the blocking verdict, cut each element's text to its first 500 and last 1,500 characters with a line naming the count left out, print the details before the unchanged name block, and state when detail is unavailable. Preserve existing verdict policy, counts, exit codes and measurement mapping; adapt the existing case-map callers without creating a separate probe route.
2. In `tests/test_kit_probe.py`, exercise parsing through verdict rendering with synthetic JUnit reports: failed tests, collection errors, multiple cases, missing text, truncation, declared reds, and measurement output; compare outcomes and counts with and without detail. Adjust existing probe fixtures and callers in `tests/test_kit.py` if the case representation changes.
3. In `plans/changes/queue-test-red-in-probe/plan.md`, update ledger entries as tests are written and record phase-4 time. No held path needs an implementation edit.

Explore fallback: route `haiku`, model `claude-haiku-5-5`; the research record does not state the reason for the route.

Do not change `tests/test_jobs.py`, `scripts/jobs.py`, `scripts/verify_lock.py`, declared reasons or CI configuration.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_kit_probe.py tests/test_kit.py
python3 scripts/jobs.py start -- make verify
```

The runner owns full verification and the commit.

## Criterion ledger

- 1: tests/test_kit_probe.py::test_unexpected_failures_show_their_own_junit_details — a failure or error detail is lost or assigned to another case.
- 2: tests/test_kit_probe.py::test_missing_failure_detail_is_reported — an empty failure has no explicit unavailable message.
- 3: tests/test_kit_probe.py::test_failure_detail_is_bounded_and_marked — an overlong detail is unbounded or lacks a marker.
- 4: tests/test_kit_probe.py::test_declared_failure_detail_is_not_printed — a declared red's detail leaks into output.
- 5: tests/test_kit_probe.py::test_failure_details_do_not_change_probe_decisions — detail changes counts, blocking or exit status.
- 6: tests/test_kit_probe.py::test_measurement_output_omits_failure_details — measurement emits details or changes its mapping.

## Time used

2026-12-14 16:30:41–16:33:13 UTC, 152 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-14 17:09:50–17:17:26 UTC, 456 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_research_currency.py`, `tests/test_this_repository_adoption.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
