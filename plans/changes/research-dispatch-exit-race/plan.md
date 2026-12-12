---
title: "Plan — research-dispatch-exit-race"
category: plan
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-9yjt
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, research-dispatch]
---

# Plan — research-dispatch-exit-race

```text
For you:     The security-refusal test no longer assumes a child finishes within 0.2 seconds.
Done when:   The test waits for the terminal outcome, checks failure and refusal precedence, and verification passes.
Appetite:    1 hour for phase 4, including repairs; stop at the limit.
Not now:     Production dispatch changes and a failure-rate measurement under load.
Pre-mortem:  suppose it failed: most likely because the synchronization wait can hang or hide a timeout.
Starts unless you say stop.
```

## Steps

1. In `tests/test_stage2_research_dispatch.py`, change `test_security_exit_overrides_incomplete_exit`: create a `threading.Event`; signal it in `on_terminal(slot, result)` only for `fails`, whose outcome the dispatcher has already recorded. In the `bad` gate, record the result of waiting at most 30 seconds for the event and return the existing blocked verdict whether the wait succeeds or expires. Immediately after `dispatch()` returns, assert the recorded wait result with a timeout message, before the existing assertions. Remove the fixed sleep; keep both slots on the same provider, their concurrent eligibility, the existing dispatch arguments and both outcome and exit assertions.
2. Run `python3 -m pytest tests/test_stage2_research_dispatch.py -q` and `python3 scripts/jobs.py start -- make verify`; inspect the detached job's result. The pull request states that the failure rate under load was not measured. The orchestrator carries the question about a child already exited at stop to the bead and handover.

The change artifacts `spec.md`, `plan.md` and `findings.md` record the specification, plan and review; no design is due for a bounded change. The orchestrator owns any later handover or tracker edits; the implementation attempt does not edit held paths.

## Criterion ledger

- 1: not a test — review the diff for the callback signal and gate wait; a signal before recording or another release path refutes the criterion.
- 2: not a test — review the diff for the 30-second bound, blocked verdict and first assertion; an unbounded wait or unasserted expiry refutes it.
- 3: not a test — review the diff for the same provider and unchanged dispatch arguments; a changed provider or argument refutes it.
- 4: not a test — review the diff for concurrent eligibility; serialization refutes it.
- 5: not a test — review the diff; retaining the fixed sleep refutes it.
- 6: not a test — review the diff; removing or weakening the failed-outcome assertion refutes it.
- 7: not a test — review the diff; removing or weakening the exit-code assertion refutes it.

## Not touched

`scripts/stage2_research_dispatch.py`, other tests, production outcome classification and load measurement remain outside the implementation.

## Explore route

Stage 1: Claude Code plan endpoint, `claude-haiku-5-5` (2026-12-12); the reason for the route is not recorded in `research.md`.

## Time used

2026-12-12 01:11:11–01:13:10 UTC, 119 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 01:38:18–01:40:20 UTC, 122 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 10:25:38–10:26:58 UTC, 80 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_stage2_research_dispatch.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
