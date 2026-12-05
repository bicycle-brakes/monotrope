---
title: "Plan — question-frontier"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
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
For you:     Questions follow settled prerequisites, and yes accepts the recommendation with its stated downside.
Done when:   The protocol and its restatements agree, regression checks pass, and make verify is green.
Appetite:    2 hours for phase 4 including repairs; stop at the limit.
Not now:     Automatic judgment of questions, an ADR amendment, or asking the whole frontier at once.
Pre-mortem:  suppose it failed: most likely because a question form retains conflicting instructions.
Starts unless you say stop.
```

## Build sequence and files

1. The orchestrator updates `docs/WORKFLOW.md`: define the frontier and ordering, including ties, 15:00 blocks and urgent questions; specify yes/Ja alongside ok and the shown downside, and require the recommendation and up to two real alternatives. A reviewer reports ambiguity without choosing; the orchestrator frames the question.
2. After the accepted implementation attempt, the orchestrator updates held `prompts/01a-interview.md` and `prompts/02-spec.md` where they restate these rules; retain the spec prompt's pointer for rules it does not restate, adjust its option and answer forms, and preserve context, downside and one-question requirements.
3. The orchestrator proposes the exact replacement in human-written `AGENTS.md` for the maintainer to apply: “Say what behavior changed and why it matters; mark proposed, implemented and tested work apart. Ask one decision at a time, selecting from questions whose prerequisites are settled the one that brings most open questions onto that frontier; break ties by build work unblocked, then age. Give a recommendation with its shown downside and up to two real alternatives; say when only one exists and invent none. Word the question so yes or Ja, like ok, accepts the recommendation and its shown downside; do not re-ask settled decisions or existing permission.” Preserve the following sentence on recording open questions. The maintainer decides the human-written edit.
4. The orchestrator adds `tests/test_question_frontier.py` after those edits, asserting the declared instructions and relevant pointers in workflow, prompts and `AGENTS.md`, with targeted missing-rule and conflicting-rule fixtures. These tests check declarations, not the semantic quality of individual questions.
5. The runner updates `plans/changes/question-frontier/plan.md` ledger markers and time evidence, and `plans/changes/question-frontier/findings.md` review and call evidence. Regenerate `plans/INDEX.md` through `python3 scripts/plans_registry.py --index` when artefact headers change. No files are deleted.

Leave `docs/adr/0018-every-question-carries-its-context.md`, the existing question-context gate, historical records and the separate context-line change untouched. This bounded change has no design or ADR.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_question_frontier.py tests/test_check_question_context.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached job's exit and require it to be green.

## Criterion ledger

- 1: not yet written tests/test_question_frontier.py::test_frontier_requires_settled_prerequisites — an unsettled prerequisite is permitted.
- 2: not yet written tests/test_question_frontier.py::test_frontier_maximizes_new_questions — the number joining the frontier is ignored.
- 3: not yet written tests/test_question_frontier.py::test_frontier_tie_breaks — build work or age tie-break is omitted.
- 4: not yet written tests/test_question_frontier.py::test_yes_and_ok_accept_shown_downside — yes, Ja or ok fails to accept the shown downside.
- 5: not yet written tests/test_question_frontier.py::test_real_alternatives — the one-alternative case requires an invention or omits its explanation.
- 6: not yet written tests/test_question_frontier.py::test_decision_block_frontier_order — a dependent question can precede its settled prerequisite.
- 7: not yet written tests/test_question_frontier.py::test_urgent_questions_keep_frontier — an eligible urgent question must wait or bypasses prerequisites.
- 8: not yet written tests/test_question_frontier.py::test_question_rule_restatements_agree — a restatement conflicts or the pointer is removed.
- 9: not yet written tests/test_question_frontier.py::test_existing_question_safeguards_remain — one-question, context or downside instructions are removed or contradicted.

## Explore route

Stage-1 route: explore · model claude-haiku-5-5 · reason: Z.ai answered `unrecognized_model` for `glm-5.3-flash` on 2026-12-05.

## Time used

2026-12-05 10:20:38–10:22:57 UTC, 139 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 10:28:57–10:31:05 UTC, 128 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
