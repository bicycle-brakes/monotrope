---
title: "Research — review-mechanism"
status: draft
implementation_status: none
date: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-har2.1
class: bounded
owner: Data Architect
provenance: human-written
tags: [research]
---

# review mechanism — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-har2.1)

> Class: bounded. Part (c) of coding-harness-har2, split off by the maintainer on 2026-11-30 (~23:30 CET, AskUserQuestion). The review-loop prompt (prompts/04b-review-loop.md) and the phase-6 prompt (prompts/06-review.md) ask, for every finding, for every place sharing its mechanism. One finding row = one mechanism; the Where cell lists every place (where_locations in scripts/stage2.py already reads several paths and grants repair scope for each); the finding text carries a fixed line 'Mechanism: <short name>' and names the choke point where one fix closes every place, if there is one. A repair of such a row is accepted only when its red-first or guard test covers every place listed in Where. The Mechanism: line also lets the orchestrator detect a returning mechanism across rounds (coding-harness-7v65, docs/WORKFLOW.md 'When the same mechanism returns'). Maintainer: 'das muss eine nachhaltige und smarte Lösung sein'.
