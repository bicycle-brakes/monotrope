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

1. In `tests/test_stage2_research_dispatch.py`, change `test_security_exit_overrides_incomplete_exit`: signal a threading event from `on_terminal` for `fails`; have the `bad` gate wait for that event with a bounded timeout before returning the refusal. Record the wait result and assert it after dispatch returns, since a gate exception is converted into a refusal. Retain the `failed` outcome and exit-code-2 assertions; remove the fixed sleep. Ensure a missing signal fails without hanging.
2. Run `python3 -m pytest tests/test_stage2_research_dispatch.py -q` and `python3 scripts/jobs.py start -- make verify`; inspect the detached job's result. The pull request must state that the failure rate under load was not measured and carry the unresolved production-classification question to the orchestrator for the bead and handover.

The change artifacts `spec.md`, `plan.md` and `findings.md` record the specification, plan and review; no design is due for a bounded change. The orchestrator owns any later handover or tracker edits; the implementation attempt does not edit held paths.

## Criterion ledger

- 1: tests/test_stage2_research_dispatch.py::test_security_exit_overrides_incomplete_exit — the refusal precedes the terminal signal or the bounded wait expires.
- 2: tests/test_stage2_research_dispatch.py::test_security_exit_overrides_incomplete_exit — the failing slot has an outcome other than `failed`.
- 3: tests/test_stage2_research_dispatch.py::test_security_exit_overrides_incomplete_exit — the dispatch exit code differs from 2.
- 4: tests/test_stage2_research_dispatch.py::test_security_exit_overrides_incomplete_exit — a missing signal leaves the wait unbounded or its timeout is not asserted.

## Not touched

`scripts/stage2_research_dispatch.py`, other tests, production outcome classification and load measurement remain outside the implementation.

## Explore route

Stage 1: Claude Code plan endpoint, `claude-haiku-5-5` (2026-12-12); the reason for the route is not recorded in `research.md`.

## Time used

2026-12-12 01:11:11–01:13:10 UTC, 119 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
