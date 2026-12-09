---
title: "Plan — implement-without-zai"
category: plan
status: accepted
implementation_status: done
date: 2026-12-04
created: 2026-12-04
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-364q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, runner]
---

# Plan — implement-without-zai

```text
For you:     Implement and small-change exploration keep working after Z.ai expires.
Done when:   Route and safety tests pass with expired Z.ai terms and no credential, and full verification passes.
Appetite:    4 hours for phase 4, including repairs; stop at the limit.
Not now:     The draft fallback, research swarm, review, repair, historical accounting and model registry.
Pre-mortem:  suppose it failed: most likely because a retry bypassed an existing safety check.
Starts unless you say stop.
```

## Steps

1. In `scripts/stage2.py`, preflight normal implement on Sonnet, route it through Sonnet then a fresh writable Codex session at medium effort only after a failed post-run check, and retain the shared admission, leak and secret checks, attempt records, targeted checks including their existing full-verification fallback and single-Sonnet Stage-1 override. After both post-run checks fail, exit 1 without a checkpoint or third attempt; after a failed normal Sonnet call advise restarting implement. Stop on model-call failure. Route normal bounded/spike explore to Haiku without reading or scanning for the Z.ai key. Label normal attempts `sonnet`, `codex` and `haiku`; retain `stage-1` and its reason block for the override. Give Codex implement instructions permitting sandbox tests and forbidding commits.
2. In `tests/test_stage2.py`, update displaced assertions and add the ledger tests, exercising actual calls, expired terms, absent keys, failure handling and safety checks; retain Stage-1 reason and swarm coverage.
3. In `docs/WORKFLOW.md` and `docs/how-it-works.md`, update current explore and implement route descriptions. After accepting the implement attempt, the orchestrator updates held paths `README.md`, `AGENTS.md`, `prompts/01-explore.md`, `prompts/03-plan.md` and `prompts/04-implement.md` where they state these routes; the implement attempt must not edit held paths. Update criterion 4 of `plans/specs/implementation-verification/spec.md` to name Sonnet followed by one Codex attempt. The pull request discloses a Codex implementation reviewed by a fresh Codex session and names the departures from ADR 0007 decision 5 and ADR 0017 decision 6, pending the parent registry change.
4. Run `python3 -m pytest tests/test_stage2.py -q` for targeted verification, then `python3 scripts/jobs.py start -- make verify` and inspect the completed job result; the orchestrator reruns appropriate checks after held-path edits.

Do not touch `model-endpoints.yaml`, `scripts/stage2_runs.py`, historical ADRs, draft fallback, research swarm or repair and review routes. A bounded change has no design phase.

## Criterion ledger

- 1: tests/test_stage2.py::test_implement_starts_with_sonnet — another first model fails.
- 2: tests/test_stage2.py::test_implement_postcheck_retries_with_fresh_codex — wrong model or resumed session fails.
- 3: tests/test_stage2.py::test_implement_call_failure_stops — a fallback after a failed call fails.
- 4: tests/test_stage2.py::test_implement_ignores_expired_zai_and_missing_key — a Z.ai check blocks either call.
- 5: tests/test_stage2.py::test_implement_stage2_off_stays_single_sonnet — an extra call or missing plan reason fails.
- 6: tests/test_stage2.py::test_small_explore_uses_haiku_without_zai — wrong endpoint or Z.ai dependency fails.
- 7: tests/test_stage2.py::test_new_routes_keep_admission_and_checks — an unchecked call or missing attempt record fails.
- 8: tests/test_stage2.py::test_implement_routes_use_targeted_postchecks_for_new_models — acceptance without a passing targeted check or the admitted full verification fails.
- 9: tests/test_stage2.py::test_codex_implement_prompt_allows_tests_but_forbids_commits — incorrect instructions fail.
- 10: tests/test_stage2.py::test_new_route_labels_and_stage1_reason — an incorrect label or normal Stage-1 block fails.
- 11: not a test — phase-6 review compares the named current documentation with the implemented routes.

- 12: tests/test_stage2.py::test_implement_exhausted_postchecks_stop_without_checkpoint — a third attempt, checkpoint or successful exit fails.
- 13: tests/test_stage2.py::test_failed_sonnet_call_advises_restart — advice to use the override or missing restart advice fails.

## Runner route — 2026-12-04

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Time used

2026-12-04 18:52:15–18:54:01 UTC, 106 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 18:57:59–19:00:22 UTC, 143 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 19:05:20–19:07:37 UTC, 138 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 19:49:19–21:20:18 UTC, 5459 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-04 21:20:42–21:42:21 UTC, 1299 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-12-04 21:42:46–21:45:07 UTC, 141 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-05 01:04:46–01:43:18 UTC, 2311 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 01:43:46–02:24:57 UTC, 2471 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-05 02:34:31–03:02:27 UTC, 1676 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-05 03:52:07–04:14:03 UTC, 1316 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
