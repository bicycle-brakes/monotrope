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

1. The orchestrator adds `call_limits` with explore: 30, draft: 30, review: 30, implement: 60 and repair: 60 to the held `model-endpoints.yaml` before the implementation attempt, as a separate bootstrap commit.
2. In `scripts/stage2.py`, validate the complete mapping at each covered call, apply defaults and require the verb in `run_work_model`; thread limits through all covered Codex and work-model calls while retaining spec review's separate limit. Use `launch`'s existing process-group cleanup and a verb/minutes timeout error.
3. In `scripts/stage2.py`, append a separate timeout line as the runner’s next record after each existing call line, including on aborted explore and all review paths; preserve it across restoration. For draft additionally mark its attempt block timed out with the same details; implement and repair stop with their existing restart advice. Extend `review_audit_only` to accept timeout lines and preserve existing failure paths and call-line and elapsed-time grammars.
4. In `tests/test_stage2.py`, add the ledger tests using planted configuration and real covered call paths, including fallback, resumed review and loop-mark calls; test group cleanup, restoration and independent records. The implementation attempt does not edit the held configuration.
5. Run `python3 scripts/jobs.py start -- make verify` and inspect the completed job result; record its commit in the pull request.

Explore fallback: Stage 1, Claude Code plan endpoint, `claude-haiku-5-5`; Stage 2 was off for exploration (the recorded call names route `haiku`; a more specific reason was not recorded).

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_work_call_limits_default_by_verb — a covered call lacks its verb's default.
- 2: not yet written tests/test_stage2.py::test_work_call_limits_use_configured_values — a call ignores its configured value.
- 3: not yet written tests/test_stage2.py::test_work_call_limits_missing_configuration — an absent or null block or key does not use its default.
- 4: not yet written tests/test_stage2.py::test_work_call_limits_refuse_invalid_values_before_launch — a malformed block, unknown key or invalid value writes a call line, starts any covered model or fails to name the setting.
- 5: not yet written tests/test_stage2.py::test_work_call_timeout_kills_process_group — an in-group child survives or the drain exceeds its bound.
- 6: not yet written tests/test_stage2.py::test_work_call_timeout_phase_records — a call line lacks its separate, complete timeout line or is changed.
- 7: not yet written tests/test_stage2.py::test_work_call_timeout_attempt_records — a draft attempt lacks its distinct timeout details.
- 8: not yet written tests/test_stage2.py::test_work_call_timeout_names_effective_limit — the error text names the wrong verb or minutes.
- 9: not yet written tests/test_stage2.py::test_work_call_timeout_restores_and_retries — eligible edits remain, draft skips a permitted retry, or implement or repair starts another route.
- 10: not yet written tests/test_stage2.py::test_work_call_timeout_is_per_call — a later call inherits elapsed time.
- 11: not yet written tests/test_stage2.py::test_spec_review_keeps_separate_limit — verb configuration alters or blocks spec review.
- 12: not yet written tests/test_stage2.py::test_review_timeout_audit_allows_rerun — the timeout record alone prevents a subsequent review.

## Not touched

`scripts/time_records.py` and its accepted/rejected grammar, research-swarm and supervisor limits, and route-limit implementation remain outside this change.

## Time used

2026-12-10 11:29:46–11:32:10 UTC, 144 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 11:47:14–11:49:21 UTC, 127 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 12:28:48–12:32:19 UTC, 212 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
