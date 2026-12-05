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
For you:     The next question follows settled prerequisites and offers a recommendation that yes accepts, plus two alternatives.
Done when:   The protocol and both question prompts agree, their regression checks pass, and make verify is green.
Appetite:    2 hours for phase 4 including repairs; stop at the limit.
Not now:     Automatic judgment of questions, an ADR amendment, or asking the whole frontier at once.
Pre-mortem:  suppose it failed: most likely because a question form retains conflicting instructions.
Starts unless you say stop.
```

## Build sequence and files

1. The orchestrator updates `docs/WORKFLOW.md` in the question protocol with the frontier definition, most-unblocking selection, yes-accepts wording, and recommendation plus two named alternatives. The orchestrator updates held `prompts/01a-interview.md` and `prompts/02-spec.md` to carry the same rules without weakening the existing context, downside or one-question rules; update the spec prompt's answer examples to include yes. These held prompt edits belong to the orchestrator.
2. The orchestrator adds `tests/test_question_frontier.py` after those edits: check the protocol and both prompt forms for each rule and preserve the existing one-question, context and downside rules; make each check fail when its required text is removed or contradicted. These checks protect the declared instructions, not a model's judgment on an individual question.
3. The runner updates `plans/changes/question-frontier/plan.md` ledger markers and time evidence, and `plans/changes/question-frontier/findings.md` review and call evidence. Regenerate `plans/INDEX.md` through `python3 scripts/plans_registry.py --index` when the artefact headers change. No files are deleted.

Leave `docs/adr/0018-every-question-carries-its-context.md`, the existing question-context gate, historical records and the separate context-line change untouched. This bounded change has no design or ADR.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_question_frontier.py tests/test_check_question_context.py
make verify
```

Run `make verify` detached through `python3 scripts/jobs.py start -- make verify`.

## Criterion ledger

- 1: not yet written tests/test_question_frontier.py::test_frontier_order_is_required — deleting the settled-prerequisite or most-unblocking rule passes.
- 2: not yet written tests/test_question_frontier.py::test_yes_accepts_recommendation — deleting or contradicting the yes rule passes.
- 3: not yet written tests/test_question_frontier.py::test_recommendation_has_two_alternatives — allowing fewer alternatives passes.
- 4: not yet written tests/test_question_frontier.py::test_question_forms_carry_frontier_rules — a prompt missing or contradicting a rule passes.
- 5: not yet written tests/test_question_frontier.py::test_existing_question_safeguards_remain — removing or contradicting one-question, context or downside instructions passes.

## Explore route

Stage-1 route: explore · model claude-haiku-5-5 · reason: Z.ai answered `unrecognized_model` for `glm-5.3-flash` on 2026-12-05.

## Time used

2026-12-05 10:20:38–10:22:57 UTC, 139 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
