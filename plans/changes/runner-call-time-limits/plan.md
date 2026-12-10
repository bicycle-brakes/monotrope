---
title: "Plan — runner-call-time-limits"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, runner]
---

# Plan — runner-call-time-limits

```text
For you:     Runner model calls stop at configurable limits and their timeouts are identifiable.
Done when:   Tests cover limits, cleanup, timeout records and retries, and verification passes.
Appetite:    4 hours for phase 4, including repairs; stop at the limit.
Not now:     Supervisor limits, research-swarm limits and the unified limit configuration.
Pre-mortem:  suppose it failed: most likely because a retry or resumed review call escaped the limit.
Starts unless you say stop.
```

## Steps

1. In `scripts/stage2.py`, read a per-verb minutes block at call time with the defaults in the spec; reject malformed blocks and invalid values before model launch. Thread the verb and effective limit through every `run_codex` and `run_work_model` call in scope, including resumed review and loop-mark calls, without changing spec review. Use the existing `launch` group cleanup and explicit verb/minutes diagnostic. Keep any route limit taking precedence when the route-limit change lands; do not implement that separate change.
2. In `scripts/stage2.py`, distinguish `StepTimedOut` before generic `CallFailed` in each explore, draft, implement, repair and review path. Persist a runner-owned timeout diagnostic with verb, route and effective minutes in the phase artefact and its attempt record, surviving restoration; preserve existing safety stops, retries, rate-limit classification and prior records. A timeout is a failed attempt for recovery, not an accepted or ordinary failure record.
3. In `tests/test_stage2.py`, add the criterion-ledger tests with real call-site coverage, controlled timeouts, recovery and distinct records. Exercise fallback routes, resumed review and loop-mark, invalid values and unchanged spec review; use the existing process-group test facilities for cleanup.
4. After the accepted implementation attempt, the orchestrator edits held `model-endpoints.yaml` to declare the five default minute values in the block read by the runner. The implementation attempt does not edit this held path.
5. Run `python3 scripts/jobs.py start -- make verify` and inspect the completed job result; record its commit in the pull request.

Explore fallback: Stage 1, Claude Code plan endpoint, `claude-haiku-5-5`; Stage 2 was off for exploration (the recorded call names route `haiku`; a more specific reason was not recorded).

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_work_call_limits_default_by_verb — a covered call lacks its verb's default.
- 2: not yet written tests/test_stage2.py::test_work_call_limits_use_configured_values — a call ignores its configured value.
- 3: not yet written tests/test_stage2.py::test_work_call_limits_refuse_invalid_values_before_launch — an invalid value starts a model or is not named.
- 4: not yet written tests/test_stage2.py::test_work_call_timeout_kills_process_group — a child survives or cleanup exceeds the bound.
- 5: not yet written tests/test_stage2.py::test_work_call_timeout_phase_records — a phase record lacks the timeout, verb, route or minutes.
- 6: not yet written tests/test_stage2.py::test_work_call_timeout_attempt_records — an attempt record lacks its distinct timeout details.
- 7: not yet written tests/test_stage2.py::test_work_call_timeout_names_effective_limit — a diagnostic names the wrong verb or minutes.
- 8: not yet written tests/test_stage2.py::test_work_call_timeout_restores_and_retries — failed edits remain or a permitted retry is skipped.
- 9: not yet written tests/test_stage2.py::test_work_call_timeout_is_not_rate_limited — a timeout is classified as rate-limited.
- 10: not yet written tests/test_stage2.py::test_work_call_timeout_is_per_call — a later call inherits elapsed time.
- 11: not yet written tests/test_stage2.py::test_route_limit_precedes_verb_fallback — a declared route limit loses to the fallback when supported.
- 12: not yet written tests/test_stage2.py::test_spec_review_keeps_separate_limit — verb configuration alters spec review.

## Not touched

`scripts/time_records.py` and its accepted/rejected grammar, research-swarm and supervisor limits, and route-limit implementation remain outside this change.

## Time used

2026-12-10 11:29:46–11:32:10 UTC, 144 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
