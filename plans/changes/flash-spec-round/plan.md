---
title: "Plan — flash-spec-round"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-08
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

1. In `scripts/stage2.py`, extend the existing `spec-review` path with configured five-pass dispatch, leak admission, durable attributed results, skip and triage/redraft admission; record its body fingerprint, uniquely identify rows as `F<pass>-<n>`, and admit Opus only after rows are marked taken, rejected with reason, or answered as details and taken rows have changed the body fingerprint; a successful pass completes the round, while zero successful passes record a skip: the first stops and requests another spec-review call; the second consecutive skip starts Opus in the same call. A qualifying phase-2a fallback block prevents another Flash round. Run passes in parallel at the configured spec-review call limit, record each role name, validate the declaration only before an eligible Flash round; require named roles with text and exactly one `free: true` entry without role text; label its findings `role-free`. Leak-check all prompts before dispatch, and stop the whole call on a BLOCK. The orchestrator manually records Flash statuses in findings.md and reasoned detail answers in decisions.md, never in the spec body; allow details for ambiguity or MINOR rows, and require MAJOR or BLOCKER rows to be taken or rejected with reason. Role texts can widen their pass without changing the base prompt. Pass the base prompt and role text with read-only access to the full spec, decisions, research, ADRs and neighbours; retry failures including timeouts once with the configured limit per attempt, allow one format reminder, and record failures. Retain the existing fallback and round-count behavior. The Status values the triage reads are fixed in decisions.md (spec review round 4, row S-29).
2. In `tests/test_stage2.py`, add the criterion-ledger tests with simulated model responses and exercise failure, interruption, stale input and ordering.
3. Orchestrator after the accepted implement attempt: update held `model-endpoints.yaml` with the centrally editable `spec_review.first_round` declaration with DeepSeek v4.1 Flash, four named role texts and a role-free pass; update `docs/WORKFLOW.md` and `AGENTS.md` to describe the actual behavior. Amend held `docs/adr/0007-stage-2-reviews-by-codex-and-glm.md` and `docs/adr/0016-codex-drafts-and-opus-reviews-the-spec.md` in the decision pull request, and update the decision-continuity references in `docs/architecture/2026-09-17-omnigent-first-target.md` and `scripts/check_decision_continuity.py` for both amendments.
4. Run the targeted tests and the full verification below through the detached job runner; review the resulting decision pull request against the spec.

Verification: `python3 scripts/jobs.py start -- make verify`

Do not change the review-loop ladder, its diff bound, provider terms, or the customer instance.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_1 — Opus starts first.
- 2: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_2 — A second round starts.
- 3: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_3 — The skip prevents a retry.
- 4: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_4 — A later Opus round starts a Flash round.
- 5: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_5 — A pass uses a different model, runs sequentially, or ignores the configured call limit.
- 6: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_6 — A default role, model or role-free pass is missing.
- 7: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_7 — An added, removed, renamed or edited role or changed model is ignored.
- 8: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_8 — Any part of the spec is omitted.
- 9: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_9 — A required source is inaccessible.
- 10: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_10 — The base prompt or role text is absent.
- 11: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_11 — A role text is added or the base prompt omitted.
- 12: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_12 — Two passes produce the same ID, a finding is lost, or its role name is absent.
- 13: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_13 — Opus starts with an unresolved Flash ambiguity.
- 14: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_14 — Opus starts or the refusal omits an outstanding row.
- 15: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_15 — Opus starts or the refusal omits an outstanding row.
- 16: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_16 — The call reports another exit code or omits the next step.
- 17: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_17 — The call stops before Opus.
- 18: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_18 — The failure is silent.
- 19: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_19 — The skip or its reason is missing.
- 20: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_20 — A partial successful round is treated as a skip.
- 21: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_21 — A Flash pass starts between them.
- 22: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_22 — The Opus counter includes the Flash record.
- 23: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_23 — The implementation review ladder advances.
- 24: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_24 — Any pass starts before all prompts pass the leak check, or the call records a skip, starts Opus or exits with another code.
- 25: not a test — phase-6 review checks both ADR amendments; either missing amendment or a new adopted ADR number fails.
- 26: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_26 — Opus starts, the exit code differs, or the next step is absent.
- 27: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_27 — The record omits that permission or the same call stops before Opus.
- 28: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_28 — An invalid eligible declaration is accepted, or a later Opus call is blocked by that declaration.
- 29: not a test — phase-6 review checks that each shipped role text asks for findings beyond the base prompt; a role that does not widen its pass fails.

## Time used

2026-12-07 22:31:39–22:34:31 UTC, 172 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 23:40:26–23:42:39 UTC, 133 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 00:11:43–00:15:19 UTC, 216 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 01:17:14–01:20:22 UTC, 188 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
