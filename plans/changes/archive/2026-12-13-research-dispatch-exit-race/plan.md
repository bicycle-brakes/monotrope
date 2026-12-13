---
title: "Plan — research-dispatch-exit-race"
category: plan
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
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
For you:     A child that finishes before a stop keeps its actual outcome; the precedence test no longer relies on a fixed delay.
Done when:   Deterministic tests cover exited and running children, refusal precedence remains intact, and verification passes.
Appetite:    1 hour for phase 4, including repairs; stop at the limit.
Not now:     Measuring the failure rate under load or repairing other timing-dependent tests.
Pre-mortem:  suppose it failed: most likely because the test does not force the exit between the communication timeout and the stop check.
Starts unless you say stop.
```

## Steps

1. In `scripts/stage2_research_dispatch.py`, after a communication timeout and when a stop is observed, check whether the launched process has already exited; if so, try to collect its output for at most one further `TICK`. On success use the normal exit path without signalling, preserving return code and output. If it is still running at observation or that bounded collection times out, retain the existing stop-and-reap cancellation path, including its output-collection limits; leave the allowance timeout path unchanged.
2. In `tests/test_stage2_research_dispatch.py`, use controlled process doubles to force `communicate` to time out, then expose an already exited child at the stop check; cover zero and nonzero codes, output, and absence of termination signals. Cover a still-running child and an exited leader whose output remains open, both on the existing cancellation path, and preserve the existing refusal-precedence test. Its `on_terminal` event, bounded wait, first timeout assertion, shared provider and dispatch arguments are already present; keep them. Update its comment if it implies every child is cancelled on stop.
3. Run `python3 -m pytest tests/test_stage2_research_dispatch.py -q` and `python3 scripts/jobs.py start -- make verify`; inspect the detached job result. The pull request says the load failure rate was not measured. The orchestrator owns tracker and handover edits; the implementation attempt does not edit held paths.

The change artifacts `spec.md`, `plan.md` and `findings.md` record the specification, plan and review. A bounded change has no design phase.

## Criterion ledger

- 1: tests/test_stage2_research_dispatch.py::test_stop_preserves_already_exited_child_outcome — a zero or nonzero exit with closed output is cancelled, signalled, or loses output or return code.
- 2: tests/test_stage2_research_dispatch.py::test_stop_cancels_child_still_running_at_observation — a running child bypasses cleanup or is misclassified.
- 2: tests/test_stage2_research_dispatch.py::test_stop_cancels_exited_leader_with_open_output — an exited leader with output still open bypasses cleanup or is misclassified.
- 3: tests/test_stage2_research_dispatch.py::test_security_exit_overrides_incomplete_exit — a refusal plus a failed required slot returns a code other than 2.
- 4: not a test — review the callback and gate wait; a successful wait without the recorded-outcome signal refutes it.
- 5: not a test — review the 30-second bound, blocked verdict and first assertion; an unbounded or unasserted expiry refutes it.
- 6: not a test — review the diff for shared provider and unchanged dispatch arguments; a changed provider or argument refutes it.
- 7: not a test — review the diff for concurrent eligibility; serialization refutes it.
- 8: not a test — review the diff; retaining the fixed sleep refutes it.
- 9: tests/test_stage2_research_dispatch.py::test_security_exit_overrides_incomplete_exit — removing or weakening the failed-outcome assertion refutes it on review.
- 10: tests/test_stage2_research_dispatch.py::test_security_exit_overrides_incomplete_exit — removing or weakening the exit-code assertion refutes it on review.

- 11: tests/test_stage2_research_dispatch.py::test_stop_preserves_already_exited_child_outcome — the controlled first timeout with stop set is cancelled or loses its result.
- 11: tests/test_stage2_research_dispatch.py::test_stop_cancels_exited_leader_with_open_output — the bounded retry times out but the result is an ordinary exit.

## Not touched

Other tests, timeout classification without a stop, and load measurement are outside the implementation.

## Explore route

Stage 1: Claude Code plan endpoint, `claude-haiku-5-5` (2026-12-12); the reason for the route is not recorded in `research.md`.

## Time used

2026-12-12 01:11:11–01:13:10 UTC, 119 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 01:38:18–01:40:20 UTC, 122 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 10:25:38–10:26:58 UTC, 80 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_stage2_research_dispatch.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-12 12:50:10–12:52:27 UTC, 137 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 12:59:55–13:02:31 UTC, 157 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 13:17:03–13:18:06 UTC, 63 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-12 13:18:34–13:27:25 UTC, 531 s — implement · attempt 2 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_model_registry_admission.py`, `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_dispatch.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
