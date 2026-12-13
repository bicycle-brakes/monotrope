---
title: "Plan — verify-lock-marker-race"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-tw6g
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, verification]
---

# Plan — verify-lock-marker-race

```text
For you:     The verification tests no longer expose an empty child start marker.
Done when:   A deterministic publication regression and the existing admission tests pass, and the pull request records the omitted load runs.
Appetite:    1 hour for phase 4, including repairs; then stop.
Not now:     The older failure's cause and twenty runs under load.
Pre-mortem:  suppose it failed: most likely because the regression never observes the publication window.
Starts unless you say stop.
```

## Implementation

- `tests/test_verify_lock.py`: change only the shared `RECORD_BODY` publication to write exactly `str(os.getpid())` to a probe-unique staging file beside `PROBE_STARTED`, then atomically replace the destination. Leave every existing test function, wait, assertion and inline flag writer unchanged.
- In the same file add `test_start_marker_is_published_complete`: execute the real `RECORD_BODY` in a child with instrumentation prepended by the test. Instrument the file-open/write and replacement boundaries to inspect the destination at each step, including immediately after opening a write target and before and after replacement; assert it is absent or exactly the child's PID, assert that the step creating the destination was observed, and assert the final destination is exactly that PID; fail if that step was not observed. Identify the child PID independently of the marker, ensure instrumentation also observes the existing direct `Path.write_text` route, and clean up the child on failure. First run the test against the unchanged body and confirm it fails on the empty destination; then apply the fix and confirm it passes. Use separate staging names for concurrent probes in one directory.
- Pull request body (orchestrator): state that the twenty load runs were not made in this change and that the 2026-10-31 failure's cause is not established; name follow-up bead `coding-harness-0n19` for the omitted load measurement and unexplained older failure, and check all three before review.
- Do not touch `scripts/verify_lock.py`, existing tests and waits, inline flag writers, lock semantics, or the interval output format.

Explore used the Stage-1 route `haiku` (`claude-haiku-5-5`); the research record does not state why this route was used.

## Criterion ledger

- 1: tests/test_verify_lock.py::test_start_marker_is_published_complete — direct writing exposes an empty destination or publishes the wrong PID; also exercise concurrent probes sharing a directory and verify distinct staging paths.
- 2: not a test — phase-6 diff review rejects any edit to an existing test function, wait or assertion.
- 3: tests/test_verify_lock.py::test_start_marker_is_published_complete — the planted direct write exposes an empty destination at the instrumented open boundary.
- 4: not a test — the orchestrator checks both limitations and the follow-up bead in the pull request body.

## Verification

Run the focused tests:

```sh
python3 -m pytest -q tests/test_verify_lock.py
```

Run the full gate through the detached job entry point:

```sh
python3 scripts/jobs.py start -- make verify
```

Inspect the job's exit and output before phase 6.

## Time used

2026-12-12 13:45:01–13:47:29 UTC, 149 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 13:58:14–14:00:22 UTC, 128 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 14:13:09–14:15:02 UTC, 114 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 16:51:23–16:53:24 UTC, 120 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_verify_lock.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
