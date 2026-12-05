---
title: "Plan — minor-rows-do-not-hold"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-fyf8
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, spec-review]
---

# Plan — minor-rows-do-not-hold

```text
For you:     Small spec-review rows can be answered without an extra review from round two.
Done when:   Admission and boundary tests pass and the repository instructions match the rule.
Appetite:    4 hours for implementation and repairs; stop at the limit.
Not now:     Changes to review rounds, model routing or substantive decisions.
Pre-mortem:  suppose it failed: most likely because an unrelated spec edit is mistaken for a detail answer.
Starts unless you say stop.
```

## Steps

1. Change `scripts/stage2.py`: use the existing reviewed-body history and round counting in the shared review admission, including inventory, to recognize only appended `[DETAIL]` entries naming eligible rows in the newest review; compare all other body text exactly and fail closed when the reviewed body or section cannot be established. Settle only matching open ambiguities through this exception; retain the independent third-round final-draft allowance and all other gates, including legacy review handling.
2. Change `tests/test_stage2.py`: exercise admission through implement and inventory with round-two and round-three MINOR and ambiguity answers, multiple rows, absent or mismatched references, other section edits, missing history, legacy reviews, round one and the existing final-draft route. Show explicitly that a criterion edit cannot use the exception even when the independent final-draft rule admits it.
3. Change `docs/WORKFLOW.md` to reconcile currency, ambiguity, final draft and night-run destination with the exception. After accepting the implementation attempt, the orchestrator edits held path `AGENTS.md` to describe the same rule; the attempt must not edit it.
4. Run `python3 -m pytest tests/test_stage2.py` and `python3 scripts/jobs.py start -- make verify`; wait for and record the detached verification result before phase 6.

Phase 1 fallback: Stage 1, `claude-haiku-5-5` through `claude-code-plan`, because Z.ai returned `unrecognized_model` for `glm-5.3-flash` on 2026-12-05.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_detail_only_answers_keep_review_current — round-two or round-three eligible detail answers make admission stale.
- 2: not yet written tests/test_stage2.py::test_detail_answer_settles_open_ambiguity — a matching answer still holds admission.
- 3: not yet written tests/test_stage2.py::test_detail_exception_rejects_other_body_edits — a changed criterion qualifies under the exception.
- 4: not yet written tests/test_stage2.py::test_detail_exception_requires_eligible_review_row — an absent, unrelated or major-row reference qualifies.
- 5: not yet written tests/test_stage2.py::test_detail_exception_requires_reviewed_body — missing history or an unreadable section is accepted.
- 6: not yet written tests/test_stage2.py::test_detail_exception_starts_at_second_round — a first-round edit qualifies.
- 7: not yet written tests/test_stage2.py::test_unanswered_ambiguity_still_holds — an unmatched open ambiguity passes solely after round two.
- 8: not yet written tests/test_stage2.py::test_final_draft_route_remains_independent — an otherwise eligible final draft is refused.
- 9: not a test — phase-6 review compares both documents with criteria 1–8; a conflicting or missing rule fails review.

## Do not touch

Leave tracker data, ADRs, phase-4b review-loop rules, other changes and held paths other than the orchestrator's `AGENTS.md` edit alone.

## Time used

2026-12-05 06:28:56–06:31:05 UTC, 129 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
