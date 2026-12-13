---
title: "Plan — runner-call-time-limits"
status: accepted
implementation_status: done
date: 2026-12-10
last_reviewed: 2026-12-13
updated: 2026-12-13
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
2. In `scripts/stage2.py`, validate the complete mapping at each covered call before its call line, accept null as absent, reject values above 1440 minutes, apply defaults and require the verb in `run_work_model`; thread limits through all covered Codex and work-model calls while retaining spec review's separate limit. Use `launch`'s existing process-group cleanup and a verb/minutes timeout error.
3. In `scripts/stage2.py`, write `Stage-2 timeout, <date>: ` with call label, route and minutes as the runner’s next record after each call line, including on aborted explore and all review paths; for implement and repair write it through the attempt writer only after recovery preflight succeeds, preserving it across restoration; a refused preflight writes nothing. For draft additionally mark its attempt block timed out with the same details; implement and repair stop with their existing restart advice. Extend `review_audit_only` to accept timeout lines for the same review and reruns, retaining the first verdict and notice on a timed-out language retry, and preserve existing failure paths and call-line and elapsed-time grammars.
4. In `tests/test_stage2.py`, add the ledger tests using planted configuration and real covered call paths, including fallback, resumed review and loop-mark calls; test group cleanup, restoration and independent records. The implementation attempt does not edit the held configuration.
5. Run `python3 scripts/jobs.py start -- make verify` and inspect the completed job result; record its commit in the pull request.

Explore fallback: Stage 1, Claude Code plan endpoint, `claude-haiku-5-5`; Stage 2 was off for exploration (the recorded call names route `haiku`; a more specific reason was not recorded).

## Criterion ledger

- 1: tests/test_stage2.py::test_work_call_limits_default_by_verb — a covered call lacks its verb's default.
- 2: tests/test_stage2.py::test_work_call_limits_use_configured_values — a call ignores its configured value.
- 3: tests/test_stage2.py::test_work_call_limits_missing_configuration — an absent or null block or key does not use its default.
- 4: tests/test_stage2.py::test_work_call_limits_refuse_invalid_values_before_launch — a malformed block, unknown key or invalid value including one above 1440 writes a call line, starts any covered model or fails to name the setting.
- 5: tests/test_stage2.py::test_work_call_timeout_kills_process_group — an in-group child survives or the drain exceeds its bound.
- 6: tests/test_stage2.py::test_work_call_timeout_phase_records — a call line lacks its separate, complete timeout line, the record counts as another call, or refused recovery writes through a planted link.
- 7: tests/test_stage2.py::test_work_call_timeout_attempt_records — an ordinary-path draft attempt lacks its distinct timeout details or a safety stop changes its existing behavior.
- 8: tests/test_stage2.py::test_work_call_timeout_names_effective_limit — the error text omits or misstates the verb or minutes.
- 9: tests/test_stage2.py::test_work_call_timeout_restores_and_retries — eligible edits remain, draft skips a permitted retry, implement or repair starts another route, or a language retry loses the first verdict or notice.
- 10: tests/test_stage2.py::test_work_call_timeout_is_per_call — a later call inherits elapsed time.
- 11: tests/test_stage2.py::test_spec_review_keeps_separate_limit — verb configuration alters or blocks spec review.
- 12: tests/test_stage2.py::test_review_timeout_audit_allows_rerun — the timeout record alone prevents the same review or a subsequent review.

## Not touched

`scripts/time_records.py` and its accepted/rejected grammar, research-swarm and supervisor limits, and route-limit implementation remain outside this change.

## Runner route — 2026-12-11

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-10 11:29:46–11:32:10 UTC, 144 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 11:47:14–11:49:21 UTC, 127 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 12:28:48–12:32:19 UTC, 212 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 13:19:05–13:21:12 UTC, 128 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 15:42:37–15:55:08 UTC, 751 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 15:55:35–15:56:25 UTC, 50 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 16:01:20–16:31:55 UTC, 1835 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it · measured by the runner
2026-12-10 19:24:16–19:48:25 UTC, 1449 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 19:48:47–20:12:16 UTC, 1409 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 21:12:49–21:31:27 UTC, 1118 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 21:31:49–21:56:10 UTC, 1461 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-10 23:15:54–2026-12-11 00:25:17 UTC, 4163 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-11 02:31:25–02:55:13 UTC, 1429 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-11 04:19:52–04:38:49 UTC, 1137 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-11 04:39:12–05:02:45 UTC, 1413 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-11 05:03:07–05:28:08 UTC, 1500 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-11 11:34:35–12:07:00 UTC, 1945 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-11 12:07:24–12:33:02 UTC, 1538 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-11 14:49:42–15:09:19 UTC, 1177 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-11 15:09:46–15:37:16 UTC, 1649 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-11 16:06:05–16:32:06 UTC, 1561 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
