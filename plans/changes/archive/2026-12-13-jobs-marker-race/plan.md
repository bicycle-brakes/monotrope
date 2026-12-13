---
title: "Plan — jobs-marker-race"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-iqe7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, jobs]
---

# Plan — jobs-marker-race

```text
For you:     The descendant stop test waits for a complete PID and handles an unavailable marker safely.
Done when:   Planted marker and cleanup checks pass, the writer and retained assertions are reviewed, and verification passes.
Appetite:    1 hour for phase 4, including repairs; stop at the limit.
Not now:     Changes to the launcher, containment, process identity checks or other marker tests.
Pre-mortem:  suppose it failed: most likely because a partial PID became visible before publication completed.
Starts unless you say stop.
```

## Steps

1. Change `tests/test_jobs.py`: publish the grandchild PID by writing and closing a temporary file in the marker directory before renaming it to the marker. Add one shared reader returning an integer only for stripped ASCII digits greater than 1, and no PID for missing, unreadable, undecodable or invalid content; handle conversion failures as unavailable. Poll that reader and retain the returned PID for the existing liveness and stop assertions.
2. In `tests/test_jobs.py`, add a module-level cleanup helper that uses that reader; call it from the descendant test’s `finally` block, skip signalling without a PID and otherwise send `SIGKILL`, suppressing `ProcessLookupError` and `PermissionError`. Keep the detached fixture’s cleanup.
3. In `tests/test_jobs.py`, add deterministic tests for absent, unreadable, empty, `abc`, `0`, `1`, `-1`, signed and non-ASCII digits, and valid `4321` with and without a newline; call the same cleanup helper with `os.kill` replaced by a recorder that returns normally or raises each expected exception, checking the signal and the no-PID path without sending real signals. Review the wait for use of the reader, the writer diff for rename after close, and the retained assertions: atomic publication itself has no on-demand failure input in this change.
4. Run `python3 -m pytest tests/test_jobs.py -q`, then `python3 scripts/jobs.py start -- make verify` and inspect the completed job result.

Explore fallback: Stage 1, Claude Code plan endpoint, model `claude-haiku-5-5`, route `haiku`; the research record does not state why this route was used.

## Criterion ledger

- 1: not a test — review the grandchild writer diff for a same-directory rename after the complete write and close; early publication refutes it.
- 2: tests/test_jobs.py::test_pid_marker_reader_rejects_invalid_content — an invalid or unreadable marker yields a PID or raises.
- 3: tests/test_jobs.py::test_pid_marker_reader_accepts_valid_content — a valid planted PID is not returned as an integer.
- 4: not a test — review the descendant test’s wait for use of the marker reader; a wait on marker existence refutes it.
- 5: tests/test_jobs.py::test_pid_marker_cleanup_skips_invalid_content — cleanup signals when the reader returns no PID.
- 6: tests/test_jobs.py::test_pid_marker_cleanup_handles_signal_errors — cleanup skips the signal or lets either expected exception escape.
- 7: not a test — review the diff for unchanged before-stop and after-stop liveness assertions; removal or weakening refutes it.

## Not touched

`scripts/jobs.py`, `scripts/job_containment.py` and other marker tests remain unchanged. A reused PID is not identified before cleanup signals it, as today; atomic publication is evidenced by diff review rather than a deterministic publication test.

## Runner route — 2026-12-12

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-12 00:10:17–00:12:23 UTC, 127 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 00:30:07–00:32:06 UTC, 120 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 00:57:51–00:59:44 UTC, 113 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 01:24:55–01:26:14 UTC, 79 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_jobs.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-12 11:36:13–11:38:02 UTC, 109 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-12 11:38:43–11:40:23 UTC, 101 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-12 11:41:01–11:42:35 UTC, 95 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-12 12:05:38–12:08:08 UTC, 150 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-12 12:08:46–12:11:50 UTC, 184 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_jobs.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-12 12:52:38–12:54:48 UTC, 130 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_jobs.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
