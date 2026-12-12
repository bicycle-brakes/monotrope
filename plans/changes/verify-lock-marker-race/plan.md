---
title: "Plan — verify-lock-marker-race"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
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

- `tests/test_verify_lock.py`: make `RECORD_BODY` write the complete PID to a unique temporary file in the marker's directory and atomically replace the destination; retain the existing marker path and all consumers and behavioral assertions. Add a deterministic regression that pauses the actual probe at publication, checks that the destination is absent before replacement, releases it, and checks that the published PID equals the probe child's PID. Ensure child cleanup on failure. The regression must fail against the current direct `write_text` publication rather than rely on scheduler timing.
- Pull request body (orchestrator): state that the twenty load runs were not made in this change.
- Do not touch `scripts/verify_lock.py`, lock semantics, other timing dependencies, or the interval output format.

Explore used the Stage-1 route `haiku` (`claude-haiku-5-5`); the interview skip records that the measured marker cause and maintainer's instruction supersede further exploration. The research record does not state why this route was used.

## Criterion ledger

- 1: not yet written tests/test_verify_lock.py::test_start_marker_is_published_complete — direct publication exposes the destination before the complete PID is available.
- 2: tests/test_verify_lock.py::test_exit_interrupt_and_dead_waiter_release_admission — an unreadable or wrong PID, or broken admission or signal behavior, fails the existing assertions; review the diff for preserved assertions and other consumers.
- 3: not a test — phase-6 review checks the pull request body states that the twenty load runs were not made.

## Verification

Run the focused tests first:

```sh
python3 -m pytest -q tests/test_verify_lock.py
```

Run the full gate through the detached job entry point:

```sh
python3 scripts/jobs.py start -- make verify
```

Inspect the job's exit and output before phase 6. The orchestrator checks the pull request body against criterion 3.

## Time used

2026-12-12 13:45:01–13:47:29 UTC, 149 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
