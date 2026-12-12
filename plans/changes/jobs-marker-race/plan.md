---
title: "Plan — jobs-marker-race"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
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
For you:     The descendant stop test no longer reads a PID while it is being written.
Done when:   A controlled publication test, cleanup checks and the descendant stop test pass, as does verification.
Appetite:    1 hour for phase 4, including repairs; stop at the limit.
Not now:     Changes to the launcher, containment or other marker tests.
Pre-mortem:  suppose it failed: most likely because a partial PID became visible before publication completed.
Starts unless you say stop.
```

## Steps

1. In `tests/test_jobs.py`, have the grandchild write its PID to a temporary file in the marker directory and atomically replace the marker only after closing the complete write; retain the existing stop and liveness assertions. Guard cleanup against missing, unreadable, empty or malformed marker contents and preserve the original failure.
2. In `tests/test_jobs.py`, add deterministic coverage that pauses publication after a partial temporary write and proves the marker is absent until the complete PID is published; exercise cleanup with absent, empty and malformed markers and ensure no invalid signal or masking exception occurs. Keep the existing descendant test as the end-to-end stop check.
3. Run `python3 -m pytest tests/test_jobs.py -q` for the targeted check, then `python3 scripts/jobs.py start -- make verify` and inspect the completed job result.

Explore fallback: Stage 1, Claude Code plan endpoint, model `claude-haiku-5-5`, route `haiku`; the research record does not state why this route was used.

## Criterion ledger

- 1: not yet written tests/test_jobs.py::test_pid_marker_publication_is_atomic — marker appears empty, partial or with a different PID during controlled publication.
- 2: not yet written tests/test_jobs.py::test_descendant_cleanup_handles_incomplete_marker — absent, empty or malformed marker masks a planted failure or signals an invalid PID.
- 3: tests/test_jobs.py::test_stop_reparented_session_descendant — the descendant survives the stop yet the test passes.

## Not touched

`scripts/jobs.py`, `scripts/job_containment.py` and other marker tests remain unchanged.

## Time used

2026-12-12 00:10:17–00:12:23 UTC, 127 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
