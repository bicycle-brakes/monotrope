---
title: "Plan — question-frontier"
status: draft
implementation_status: implemented
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-e4zd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, question-protocol]
---

# Plan — question-frontier

```text
For you:     Questions follow settled prerequisites, and yes accepts the recommendation with its stated downside, while the ADR question keeps its literal answer.
Done when:   The protocol and its restatements agree, regression checks pass, and make verify is green.
Appetite:    2 hours for phase 4 including repairs; continue to 4 hours and then cut to a draft pull request.
Not now:     Automatic judgment of questions, an ADR amendment, or asking the whole frontier at once.
Pre-mortem:  suppose it failed: most likely because a question form retains conflicting instructions.
Starts unless you say stop.
```

## Build sequence and files

1. The orchestrator updates `docs/WORKFLOW.md`: define the frontier and ordering, including ranking by the recommended answer, lane-count and earliest dated bead note, asked line or handover ties, one independently answerable question per change in a ranked 15:00 list, bead and unowned grouping, separate merge requests, and urgent prerequisites asked first; specify yes/Ja alongside ok and the shown downside, and require the recommendation and up to two real alternatives. A reviewer reports ambiguity without choosing; the orchestrator frames the question. A vetoable plan card is a notice unless it widens scope; bead notes and handovers park questions immediately. Record a decision with no defensible alternative for information instead of asking. Name the two strongest alternatives and the count omitted when more exist. Keep the ADR question literal: yes and no answer whether an ADR is needed, and the answer is recorded exactly as stated.
2. After the accepted implementation attempt, the orchestrator updates held `prompts/01a-interview.md` and `prompts/02-spec.md` where they restate these rules; retain the spec prompt's pointer for rules it does not restate, adjust its option and answer forms, and preserve context, downside and one-question requirements.
3. After the accepted attempt, the orchestrator updates held `prompts/03-plan.md` so widening cards retain six lines and their last line makes yes accept; updates held `prompts/04-implement.md` and `docs/WORKFLOW.md` for the appetite checkpoint: at 1x continue with doubled appetite and inform at 15:00; at 2x cut a draft pull request listing open findings for the merge decision; updates held `templates/agents-working-pace.md` to point to the workflow decision-block section rather than restate its rules.
4. The pull request description proposes this exact replacement in human-written `AGENTS.md` for the maintainer to apply: “Say what behavior changed and why it matters; mark proposed, implemented and tested work apart. Ask one decision at a time per change (the 15:00 block lists at most one per change), selecting from questions whose prerequisites are settled the one that brings most open questions onto that frontier if its recommendation is accepted; break ties by build work unblocked, then earliest dated record in a bead note, asked line or handover. Record a decision with no defensible alternative for information instead of asking. Give a recommendation with its shown downside and up to two real alternatives; say when only one exists and invent none; when more exist name the strongest two and the number omitted. Word the question so yes or Ja, like ok, accepts the recommendation and its shown downside, except that the ADR question retains its literal yes/no meaning; do not re-ask settled decisions or existing permission.” Preserve the following sentence on recording open questions. The maintainer decides the human-written edit.
5. The orchestrator adds `tests/test_question_frontier.py` after those edits: one test holds required rule sentences and checks the workflow question-protocol section; tests check matching key phrases in the two prompts that restate rules and exercise missing-rule fixtures. Key phrases cannot detect every contradiction, so phase-6 review reads restatements for conflicting meaning. These tests check declarations, not the semantic quality of individual questions.
6. The runner updates `plans/changes/question-frontier/plan.md` ledger markers and time evidence, and `plans/changes/question-frontier/findings.md` review and call evidence. Regenerate `plans/INDEX.md` through `python3 scripts/plans_registry.py --index` when artefact headers change. No files are deleted.

Leave `docs/adr/0018-every-question-carries-its-context.md`, the existing question-context gate, historical records and the separate context-line change untouched. This bounded change has no design or ADR.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_question_frontier.py tests/test_check_question_context.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached job's exit and require it to be green.

## Criterion ledger

- 1: tests/test_question_frontier.py::test_frontier_requires_settled_prerequisites — an unsettled prerequisite is permitted.
- 2: tests/test_question_frontier.py::test_frontier_maximizes_new_questions — the number joining under the recommended answer is ignored.
- 3: tests/test_question_frontier.py::test_frontier_tie_breaks — lane count or earliest dated record including handover is omitted.
- 4: tests/test_question_frontier.py::test_yes_and_ok_accept_shown_downside — yes, Ja or ok fails to accept the shown downside.
- 5: tests/test_question_frontier.py::test_real_alternatives — the one-alternative case requires an invention or omits its explanation.
- 6: tests/test_question_frontier.py::test_decision_block_frontier_order — the ranked list, independent answers or per-change limit is omitted.
- 7: tests/test_question_frontier.py::test_urgent_questions_keep_frontier — an eligible urgent question waits, or an open prerequisite does not inherit urgency.
- 8: tests/test_question_frontier.py::test_question_rule_restatements_agree — a required phrase or pointer is removed; phase-6 review checks semantic contradictions.
- 9: tests/test_question_frontier.py::test_existing_question_safeguards_remain — one-question, context or downside instructions are removed or contradicted.

- 10: tests/test_question_frontier.py::test_extra_alternatives_are_counted — selection or omitted count is absent.
- 11: tests/test_question_frontier.py::test_urgent_prerequisite_inherits_urgency — the prerequisite may wait.
- 12: tests/test_question_frontier.py::test_adr_answer_remains_literal — the protocol applies recommendation acceptance to the ADR question or changes literal recording.

- 13: tests/test_question_frontier.py::test_no_defensible_alternative_is_information — the protocol asks instead of recording the decision.
- 14: tests/test_question_frontier.py::test_unattached_question_grouping — bead or standalone grouping is absent.
- 15: tests/test_question_frontier.py::test_merge_requests_are_separate — merge requests count toward the question cap or ranking.
- 16: tests/test_question_frontier.py::test_widening_card_yes — the six-line card changes shape or yes does not accept.
- 17: tests/test_question_frontier.py::test_first_appetite_checkpoint — the lane parks or the 15:00 information is missing.
- 18: tests/test_question_frontier.py::test_second_appetite_checkpoint — the draft pull request or its open findings are missing.
- 19: tests/test_question_frontier.py::test_kit_points_to_decision_block — the kit restates the rules or lacks the section pointer.

## Explore route

Stage-1 route: explore · model claude-haiku-5-5 · reason: Z.ai answered `unrecognized_model` for `glm-5.3-flash` on 2026-12-05.

## Time used

2026-12-05 10:20:38–10:22:57 UTC, 139 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 10:28:57–10:31:05 UTC, 128 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 10:37:51–10:39:56 UTC, 125 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 10:41:48–10:43:24 UTC, 95 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 06:04:29–06:06:34 UTC, 125 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 06:07:49–06:08:44 UTC, 55 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-07 06:09:05–06:09:26 UTC, 22 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 07:41:33 UTC — implement · orchestrator hand implementation (held paths: WORKFLOW, four prompts, the kit template) and tests/test_question_frontier.py, committed in 1d03181d9 · accepted · span not read from the clock, so not counted
