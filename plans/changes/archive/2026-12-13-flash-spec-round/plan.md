---
title: "Plan — flash-spec-round"
status: accepted
implementation_status: done
date: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1ajx
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, stage-2]
---

# Plan — `flash-spec-round`

```text
For you: One configured model checks the complete spec in five passes before the first eligible Opus review.
Done when: Tests show the five passes, configurable roles and inputs, triage and redraft ordering, partial failures, skip, leak check and unchanged Opus round limit.
Appetite: 8 hours for phase 4 including repairs; stop at the limit.
Not now: A new ADR number, changes to the implementation review ladder, or a cost-reduction claim.
Pre-mortem: suppose it failed: the runner admits Opus before a taken finding is repaired.
Starts unless you say stop.
```

## Steps

1. In `scripts/stage2.py`, extend the existing `spec-review` path with configured five-pass dispatch, leak admission, durable attributed results, skip and triage/redraft admission; record its body fingerprint, uniquely identify rows as `F<pass>-<n>`, and admit Opus only after rows are marked taken, rejected with reason, or answered as details and taken rows have changed the body fingerprint; a successful pass completes the round, while zero successful passes record a skip: the first stops and requests another spec-review call; the second consecutive skip starts Opus in the same call. A qualifying phase-2a fallback block prevents another Flash round. Run passes in parallel at the configured spec-review call limit, record each role name, validate the declaration only before an eligible Flash round; require named roles with text and exactly one `free: true` entry without role text; label its findings `role-free`. An unusable declaration refuses the call with exit 2 before any model call and names the problem, in each of these six cases: a missing or malformed entry; an empty role list; a role without text; anything other than exactly one role-free entry; a model that is not an OpenCode Go model; a model the endpoint does not admit on its terms. Leak-check all prompts before dispatch, and stop the whole call on a BLOCK. The orchestrator manually records Flash statuses in findings.md and reasoned detail answers in decisions.md, never in the spec body; allow details for ambiguity or MINOR rows, and require MAJOR or BLOCKER rows to be taken or rejected with reason. Role texts can widen their pass without changing the base prompt. Pass the base prompt and role text with read-only access to the full spec, decisions, research, ADRs and neighbours; retry failures including timeouts once with the configured limit per attempt, allow one format reminder, and record failures. Retain the existing fallback and round-count behavior. The Status values the triage reads are fixed in decisions.md (spec review round 4, row S-29).
2. In `tests/test_stage2.py`, add the criterion-ledger tests with simulated model responses and exercise failure, interruption, stale input and ordering.
3. Orchestrator after the accepted implement attempt: update held `model-endpoints.yaml` with the centrally editable `spec_review.first_round` declaration with DeepSeek v4.1 Flash, four named role texts and a role-free pass; update `docs/WORKFLOW.md` and `AGENTS.md` to describe the actual behavior. Amend held `docs/adr/0007-stage-2-reviews-by-codex-and-glm.md` and `docs/adr/0016-codex-drafts-and-opus-reviews-the-spec.md` in the decision pull request, and update the decision-continuity references in `docs/architecture/2026-09-17-omnigent-first-target.md` and `scripts/check_decision_continuity.py` for both amendments.
4. Run the targeted tests and the full verification below through the detached job runner; review the resulting decision pull request against the spec.

Verification: `python3 scripts/jobs.py start -- make verify`

Do not change the review-loop ladder, its diff bound, provider terms, or the customer instance.

## Criterion ledger

- 1: tests/test_stage2.py::test_flash_spec_round_criterion_1 — Opus starts first.
- 2: tests/test_stage2.py::test_flash_spec_round_criterion_2 — A second Flash round starts for a change whose Flash round had a successful pass.
- 3: tests/test_stage2.py::test_flash_spec_round_criterion_3 — The skip prevents a retry.
- 4: tests/test_stage2.py::test_flash_spec_round_criterion_4 — A later Opus round starts a Flash round.
- 5: tests/test_stage2.py::test_flash_spec_round_criterion_5 — A pass uses a different model, runs sequentially, or ignores the configured call limit.
- 6: tests/test_stage2.py::test_flash_spec_round_criterion_6 — A default role, model or role-free pass is missing.
- 7: tests/test_stage2.py::test_flash_spec_round_criterion_7 — An added, removed, renamed or edited role or changed model is ignored.
- 8: tests/test_stage2.py::test_flash_spec_round_criterion_8 — Any part of the spec is omitted.
- 9: tests/test_stage2.py::test_flash_spec_round_criterion_9 — A required source is inaccessible.
- 10: tests/test_stage2.py::test_flash_spec_round_criterion_10 — The base prompt or role text is absent.
- 11: tests/test_stage2.py::test_flash_spec_round_criterion_11 — A role text is added or the base prompt omitted.
- 12: tests/test_stage2.py::test_flash_spec_round_criterion_12 — Two passes produce the same ID, a finding is lost, or its role name is absent.
- 13: tests/test_stage2.py::test_flash_spec_round_criterion_13 — Opus starts with an unresolved Flash ambiguity.
- 14: tests/test_stage2.py::test_flash_spec_round_criterion_14 — While a Flash row is untriaged, Opus starts, the call does not exit 2, or the refusal omits an outstanding row.
- 15: tests/test_stage2.py::test_flash_spec_round_criterion_15 — While a taken Flash row is unrepaired (the spec body fingerprint equals the one recorded for the Flash round), Opus starts, the call does not exit 2, or the refusal omits an outstanding row.
- 16: tests/test_stage2.py::test_flash_spec_round_criterion_16 — A Flash round with findings exits other than 0 or does not print `next: decide the Flash rows of <change> in findings.md, then spec-review <change>`.
- 17: tests/test_stage2.py::test_flash_spec_round_criterion_17 — The call stops before Opus.
- 18: tests/test_stage2.py::test_flash_spec_round_criterion_18 — The failure is silent.
- 19: tests/test_stage2.py::test_flash_spec_round_criterion_19 — The skip or its reason is missing.
- 20: tests/test_stage2.py::test_flash_spec_round_criterion_20 — A partial successful round is treated as a skip.
- 21: tests/test_stage2.py::test_flash_spec_round_criterion_21 — A Flash pass starts between the failed Opus attempt and the substitute reviewer's call.
- 22: tests/test_stage2.py::test_flash_spec_round_criterion_22 — The Opus counter includes the Flash record.
- 23: tests/test_stage2.py::test_flash_spec_round_criterion_23 — The implementation review ladder advances.
- 24: tests/test_stage2.py::test_flash_spec_round_criterion_24 — Any pass starts before all prompts pass the leak check, or the call records a skip, starts Opus or exits with another code.
- 25: not a test — phase-6 review checks both ADR amendments; either missing amendment or a new adopted ADR number fails.
- 26: tests/test_stage2.py::test_flash_spec_round_criterion_26 — On the first consecutive skip, Opus starts, the exit code is not 0, or `next: spec-review <change>` is absent.
- 27: tests/test_stage2.py::test_flash_spec_round_criterion_27 — The record omits that permission or the same call stops before Opus.
- 28: tests/test_stage2.py::test_flash_spec_round_criterion_28 — An invalid eligible declaration is accepted, its refusal does not exit 2 before any model call or does not name the problem, or a later Opus call is blocked by that declaration.
- 29: not a test — phase-6 review checks that each shipped role text asks for findings beyond the base prompt; a role that does not widen its pass fails.

## Runner route — 2026-12-08

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-08

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-08

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-09

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-09

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-07 22:31:39–22:34:31 UTC, 172 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 23:40:26–23:42:39 UTC, 133 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 00:11:43–00:15:19 UTC, 216 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 01:17:14–01:20:22 UTC, 188 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 11:54:02–12:01:12 UTC, 430 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08 12:01:44–12:38:58 UTC, 2234 s — implement · attempt 2 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-08 14:43:56–14:45:49 UTC, 113 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 14:46:14–14:47:57 UTC, 103 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 14:48:21–14:50:07 UTC, 106 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08 15:31:50–15:35:02 UTC, 192 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 15:35:21–15:36:33 UTC, 72 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 15:36:51–15:39:15 UTC, 143 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08 19:23:49–19:26:42 UTC, 173 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 19:27:10–19:29:24 UTC, 134 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 19:29:53–19:32:12 UTC, 139 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08 20:53:37–21:53:25 UTC, 3588 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-08 23:27:11–2026-12-09 00:30:43 UTC, 3812 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 00:31:14–01:22:20 UTC, 3067 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 01:22:59–02:36:40 UTC, 4421 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-09 09:02:49–09:35:18 UTC, 1949 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 09:35:48–10:10:00 UTC, 2052 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 10:10:34–10:44:18 UTC, 2024 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 13:17:40–15:15:30 UTC, 7070 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
