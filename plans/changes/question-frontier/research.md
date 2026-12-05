---
title: "Research — question-frontier"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-e4zd
owner: Data Architect
provenance: human-written
tags: [research]
class: bounded
---

# question frontier — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-e4zd)

> Class: bounded, unless the change amends ADR 0018's text — then feature with an ADR addendum, decided in a decision PR; bundle with bead coding-harness-04xk (the same protocol, one more context line) so the maintainer decides both at once.
>
> Why: the question protocol (ADR 0018, docs/WORKFLOW.md "The question protocol") fixes the form of a question and one question at a time, but not which question comes next or how cheap the answer is. A question asked before its prerequisites are settled is asked again; a question that needs a typed answer costs more attention than a yes.
>
> Source: Matt Pocock's grilling skill (mattpocock/skills, skills/productivity/grilling/SKILL.md, read 2026-11-02): decisions form a design tree; the frontier is every question whose prerequisites are settled; each question carries a recommended answer and is "worded so 'yes' accepts" it; facts are found by the agent, never asked. Its practice of asking the whole frontier in one round is rejected here: one question at a time stays. Evaluation: docs/research/2026-11-02-mattpocock-skills-and-sandcastle.md (PR #311).
>
> What: two sentences in the question protocol — (1) the next question is one from the frontier (its prerequisites settled), the one that unblocks most; (2) the question is worded so that "yes" accepts the stated recommendation. Proposed text first; the maintainer decides.
