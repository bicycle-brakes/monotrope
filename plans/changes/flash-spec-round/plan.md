---
title: "Plan — flash-spec-round"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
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
Done when: Tests show the five passes, triage and redraft ordering, skip, leak check and unchanged Opus round limit.
Appetite: 8 hours for phase 4 including repairs; stop at the limit.
Not now: A new ADR number, changes to the implementation review ladder, or a cost-reduction claim.
Pre-mortem: suppose it failed: the runner mistakes an incomplete pre-round for a completed one.
Starts unless you say stop.
```

## Steps

1. In `scripts/stage2.py`, extend the existing `spec-review` path with configured five-pass dispatch, leak admission, durable attributed results, skip and triage/redraft admission; bind the pre-round to reviewed spec bytes and prevent repeated or partial runs from silently admitting Opus. Retain the existing fallback and round-count behavior.
2. In `tests/test_stage2.py`, add the criterion-ledger tests with simulated model responses and exercise failure, interruption, stale input and ordering.
3. Orchestrator after the accepted implement attempt: update held `model-endpoints.yaml` with the centrally editable model and role declarations; update `docs/WORKFLOW.md`, `prompts/02a-spec-review.md`, and `AGENTS.md` to describe the actual behavior. Amend held `docs/adr/0007-stage-2-reviews-by-codex-and-glm.md` and `docs/adr/0016-codex-drafts-and-opus-reviews-the-spec.md` in the decision pull request, and update the decision-continuity references in `docs/architecture/2026-09-17-omnigent-first-target.md` and `scripts/check_decision_continuity.py` if required by the ADR template.
4. Run the targeted tests and the full verification below through the detached job runner; review the resulting decision pull request against the spec.

Verification: `python3 scripts/jobs.py start -- make verify`

Do not change the review-loop ladder, its diff bound, provider terms, or the customer instance.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_1 — Opus starts first or a second verb is required.
- 2: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_2 — A role is missing or uses another model.
- 3: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_3 — The fifth pass has a role or uses another model.
- 4: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_4 — A configuration-only change is ignored.
- 5: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_5 — A suffix of a long spec is omitted.
- 6: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_6 — A finding is lost or its pass cannot be identified.
- 7: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_7 — Opus starts with an open Flash finding.
- 8: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_8 — Opus reviews the unrepaired spec after a finding was taken.
- 9: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_9 — Unavailability blocks Opus or the skip has no reason.
- 10: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_10 — That route starts a Flash round.
- 11: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_11 — The counter includes the Flash record.
- 12: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_12 — The next implementation review has a consumed ladder stage.
- 13: not yet written tests/test_stage2.py::test_flash_spec_round_criterion_13 — A call runs after a leak-check BLOCK.
- 14: not a test — phase-6 review compares both ADR amendments with Q-5; missing amendment or new adopted ADR number fails.

## Time used

2026-12-07 22:31:39–22:34:31 UTC, 172 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
