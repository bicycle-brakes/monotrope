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

1. In `scripts/stage2.py`, extend the existing `spec-review` path with configured five-pass dispatch, leak admission, durable attributed results, skip and triage/redraft admission; record its body fingerprint, uniquely identify rows as `F<pass>-<n>`, and admit Opus only after rows are marked taken, rejected with reason, or answered as details and taken rows have changed the body fingerprint; a successful pass completes the round, while zero successful passes record a skip and permit Opus but retry on a later call before the first completed Opus review. Pass the base prompt and role text with read-only access to the full spec, decisions, research, ADRs and neighbours; retry failures once, allow one format reminder, record failures and stop on leak BLOCK. Retain the existing fallback and round-count behavior.
2. In `tests/test_stage2.py`, add the criterion-ledger tests with simulated model responses and exercise failure, interruption, stale input and ordering.
3. Orchestrator after the accepted implement attempt: update held `model-endpoints.yaml` with the centrally editable `spec_review.first_round` declaration with DeepSeek v4.1 Flash, four named role texts and a role-free pass; update `docs/WORKFLOW.md`, `prompts/02a-spec-review.md`, and `AGENTS.md` to describe the actual behavior. Amend held `docs/adr/0007-stage-2-reviews-by-codex-and-glm.md` and `docs/adr/0016-codex-drafts-and-opus-reviews-the-spec.md` in the decision pull request, and update the decision-continuity references in `docs/architecture/2026-09-17-omnigent-first-target.md` and `scripts/check_decision_continuity.py` for both amendments.
4. Run the targeted tests and the full verification below through the detached job runner; review the resulting decision pull request against the spec.

Verification: `python3 scripts/jobs.py start -- make verify`

Do not change the review-loop ladder, its diff bound, provider terms, or the customer instance.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_1 — Opus starts first.
- 2: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_2 — A second round starts.
- 3: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_3 — The skip prevents a retry.
- 4: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_4 — A later Opus round starts a Flash round.
- 5: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_5 — A pass uses a different model.
- 6: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_6 — A default role, model or role-free pass is missing.
- 7: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_7 — An added, removed, renamed or edited role or changed model is ignored.
- 8: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_8 — Any part of the spec is omitted.
- 9: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_9 — A required source is inaccessible.
- 10: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_10 — The base prompt or role text is absent.
- 11: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_11 — A role text is added or the base prompt omitted.
- 12: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_12 — Two passes produce the same ID or a finding is lost.
- 13: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_13 — Opus starts with an unresolved Flash ambiguity.
- 14: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_14 — Opus starts or the refusal omits an outstanding row.
- 15: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_15 — Opus starts or the refusal omits an outstanding row.
- 16: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_16 — Opus starts after a taken finding with the same body fingerprint.
- 17: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_17 — The call reports another exit code or omits the next step.
- 18: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_18 — The call stops before Opus.
- 19: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_19 — The failure is silent.
- 20: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_20 — The missing answers block Opus or the skip has no reason.
- 21: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_21 — A partial successful round is treated as a skip.
- 22: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_22 — A Flash pass starts between them.
- 23: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_23 — The Opus counter includes the Flash record.
- 24: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_24 — The implementation review ladder advances.
- 25: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_25 — A model call or fallback runs after a BLOCK.
- 26: not a test — phase-6 review checks both ADR amendments; either missing amendment or a new adopted ADR number fails.

## Time used

2026-12-07 22:31:39–22:34:31 UTC, 172 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 23:40:26–23:42:39 UTC, 133 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
