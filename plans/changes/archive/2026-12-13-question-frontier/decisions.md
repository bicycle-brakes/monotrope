---
title: "Decisions — question-frontier"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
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

## Orchestrator `[DETAIL]` resolutions for round-2 spec review (S-7..S-17, 2026-12-05)

- **[DETAIL] S-7:** the criteria are refuted by the documents. A criterion goes red when the protocol text in `docs/WORKFLOW.md`, or a prompt that restates it, lacks the rule or contradicts it. No event while questions are asked is measured (Non-goals: no automation).
- **[DETAIL] S-8:** one test holds a list of the required rule sentences and checks that each stands in the question-protocol section of `docs/WORKFLOW.md`. Inconsistent means a prompt that restates a rule with a different meaning; the test checks the prompts that restate it today for the same key phrases. No registry and no new gate.
- **[DETAIL] S-9:** reading B. The plan card is not a question; it starts unless stopped. Only a card that widens the scope asks for an answer, and that question follows the rules.
- **[DETAIL] S-11:** reading B. `AGENTS.md` stays unchanged in this pull request; the pull request description proposes the exact text, and the maintainer writes it.
- **[DETAIL] S-12:** an urgent question's open prerequisite inherits the urgency and is asked first, at once.
- **[DETAIL] S-13:** reading A. Frontier order is the ranking of criteria 2 and 3.
- **[DETAIL] S-14:** reading B. A 15:00 block holds at most one question per change, the first of that change's frontier; "one question at a time" holds per change.
- **[DETAIL] S-15:** build work counts the lanes (changes) a question blocks. "Older" is the date the question was first recorded (bead note or `asked:`); a question not yet recorded ranks after recorded ones.
- **[DETAIL] S-16:** where more than two real alternatives exist, the question names the two strongest and says how many it left out.
- **[DETAIL] S-17:** reading B. Writing a question into a bead note or a handover records it and is not putting it to a person, so it happens at once; the frontier rule governs only when it is asked.
- **[DETAIL] S-10** (added after the redraft; the row was marked answered with the others by mistake): reading B. The ADR question keeps its literal yes/no form, recorded exactly as stated (`harness.py decide adr`); criterion 4's yes-accepts wording does not apply to it.

## Q-2 · Ambiguity S-18 (round 3): the plan card that widens the scope

asked: 2026-12-05
answer: "Ja (A) — maintainer answered on 2026-12-06 (chat, one question at a time): the card keeps its six fixed lines; only its last line is worded so that yes accepts."
answered_by: maintainer
status: answered
context: |
  Topic: the question protocol's open readings after spec-review round 3.
  Intention: write the final draft and implement.
  Today: the spec allows two readings each.
  Repository change: spec.md, docs/WORKFLOW.md, the question templates.
  Architecture change: none.

In the context of S-18 of the third spec review, facing several readings, we decided that the card keeps its six fixed lines and only its last line is worded so yes accepts, to keep every card in one shape, accepting a card that is also a question — 2026-12-06

## Q-3 · Ambiguity S-22 (round 3): what 'unblocks most' counts

asked: 2026-12-05
answer: "A — maintainer answered on 2026-12-06 (chat): count the questions that join the frontier if the recommended answer is taken."
answered_by: maintainer
status: answered
context: |
  Topic: the question protocol's open readings after spec-review round 3.
  Intention: write the final draft and implement.
  Today: the spec allows two readings each.
  Repository change: spec.md, docs/WORKFLOW.md, the question templates.
  Architecture change: none.

In the context of S-22 of the third spec review, facing several readings, we decided that count the questions that join the frontier if the recommended answer is taken, to match how the maintainer answers, accepting a ranking that assumes yes — 2026-12-06

## Q-4 · Ambiguity S-23 (round 3): the 15:00 block

asked: 2026-12-05
answer: "Ja (A) — maintainer answered on 2026-12-06 (chat): one list, at most one question per change, each answerable alone; one at a time holds per change."
answered_by: maintainer
status: answered
context: |
  Topic: the question protocol's open readings after spec-review round 3.
  Intention: write the final draft and implement.
  Today: the spec allows two readings each.
  Repository change: spec.md, docs/WORKFLOW.md, the question templates.
  Architecture change: none.

In the context of S-23 of the third spec review, facing several readings, we decided that the block is one list with at most one question per change, to answer several changes in one message, accepting a list instead of single questions — 2026-12-06

## Q-5 · Ambiguity S-24 (round 3): the appetite stop

asked: 2026-12-05
answer: "Ja (A) — maintainer answered on 2026-12-06 (chat): the appetite stop keeps its own block as a named exception. Refined the same night: the appetite stop never parks a lane — at 1x appetite the lane continues with a doubled appetite and the question goes into the 15:00 block for information; at 2x it is cut to a draft pull request listing the open findings, and the maintainer decides at the merge."
answered_by: maintainer
status: answered
context: |
  Topic: the question protocol's open readings after spec-review round 3.
  Intention: write the final draft and implement.
  Today: the spec allows two readings each.
  Repository change: spec.md, docs/WORKFLOW.md, the question templates.
  Architecture change: none.

In the context of S-24 of the third spec review, facing several readings, we decided that the appetite stop keeps its own block and never parks a lane, to lose no begun work, accepting a draft pull request may carry open findings — 2026-12-06

## Orchestrator `[DETAIL]` resolutions for round-3 spec review (S-19, S-20, S-21, S-25, S-26, 2026-12-07)

- **[DETAIL] S-19:** a question's age counts from the first dated place it was recorded, whichever comes first: a bead note, an `asked:` line or a handover.
- **[DETAIL] S-20:** a question with no defensible alternative is not asked; it is recorded as a decision with its reason and shown for information.
- **[DETAIL] S-21:** a question that belongs to no change counts under the bead it concerns; one with no bead is its own entry in the 15:00 block.
- **[DETAIL] S-25:** a merge request is not a question; it is listed in the 15:00 block apart and does not count toward the one-question cap.
- **[DETAIL] S-26:** the kit template names WORKFLOW as its source and restates no rule text; it points to the decision block by section.
