---
title: "Decisions — question-frontier"
category: decisions
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-e4zd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, spec-review]
---

# Decisions — question-frontier

Phase-1a record for `question-frontier` (bead `coding-harness-e4zd`).

## Q-1 · Which question comes next, and how it is worded

asked: 2026-12-04
answer: "A, with two alternatives — maintainer answered on 2026-12-04 (chat), 'Mache a, aber gebe 2 Alternativen': a question is worded so that yes accepts the recommendation, the next question is the one from the frontier that unblocks most, and each question names the recommendation plus two alternatives."
answered_by: maintainer
status: answered
context: |
  Topic: the order and wording of questions to the maintainer.
  Intention: fewer repeated questions and cheaper answers.
  Today: the question protocol (ADR 0018, docs/WORKFLOW.md "The question protocol") fixes the form and one question at a time, but not which question comes next or how cheap the answer is.
  Repository change: sentences in the question protocol of docs/WORKFLOW.md and, where they restate it, the prompts.
  Architecture change: none; ADR 0018's text stays.

In the context of a question protocol without an order, facing a choice between the frontier rule with a yes-accepts wording and leaving the order open, we decided on the frontier rule with yes-accepts wording and two named alternatives, to make each answer cheap and asked once, accepting a longer question text — 2026-12-04

## Orchestrator `[DETAIL]` resolutions for round-1 spec review (S-1..S-6, 2026-12-05)

The change is `class: bounded`; the orchestrator settles these rows under WORKFLOW §4.

- **[DETAIL] S-1:** reading A. The rules cover every question an agent puts to a person. The AGENTS.md sentence (line 110) is human-written: the pull request proposes its exact new text, and the maintainer decides.
- **[DETAIL] S-2:** reading A with a limit. A question names the recommendation and up to two real alternatives; when only one real alternative exists, it says so and invents none.
- **[DETAIL] S-3:** the frontier rule orders questions wherever they are asked. The 15:00 block still collects several questions, but lists them in frontier order, each answerable on its own; urgent ones are still asked at once.
- **[DETAIL] S-4:** "yes" (German "Ja") sits beside "ok" as an equal accepting answer. Accepting takes the recommendation together with the downside the question shows.
- **[DETAIL] S-5:** reading B. A prompt that points to WORKFLOW for the protocol carries its rules; only prompts that restate a rule in their own text change it.
- **[DETAIL] S-6:** "unblocks most" counts the open questions that join the frontier once this one is settled. A tie goes to the question that blocks more build work, then to the older one.
