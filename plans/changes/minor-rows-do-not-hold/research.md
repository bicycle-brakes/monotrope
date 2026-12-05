---
title: "Research — minor-rows-do-not-hold"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-fyf8
owner: Data Architect
provenance: human-written
tags: [research]
class: bounded
---

# minor rows do not hold — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-fyf8)

> Class: bounded. Why (2026-11-28, Run 2026-11-25-a): after round 3 the runner refuses implement when the spec changed ('the newest qualifying spec review is stale'), and a fourth round needs a maintainer-answered record in decisions.md, which an unattended orchestrator may not write; so every lane whose round 3 raised even one MINOR row parked (stamp-day-source, verify-lock-handle, restore-keeps-runner-entries, export-import-closure, triage-where-cell). Maintainer 2026-11-28: 'mache das' to the orchestrator's recommendation 'lever 2 as a rule the maintainer decides' — taken as the decision to build it; the AGENTS.md wording is the maintainer's to insert (AGENTS.md is human-written). What: (1) scripts/stage2.py: from round 2 on, rows of severity [AMBIGUITY] or MINOR that the orchestrator answers with a [DETAIL] line in the spec's Open decisions do not make the newest qualifying review stale, as long as only the Open decisions section changed; any change to Terms, Acceptance criteria, Non-goals or Protected areas still requires a new round. (2) AGENTS.md phase-2a rule text (proposed to the maintainer): 'From round two, only MAJOR and BLOCKER rows hold a change; [AMBIGUITY] and MINOR rows are answered by the orchestrator as [DETAIL] in Open decisions without a new round.' Acceptance: a test where round 3 leaves one MINOR row, the orchestrator adds a [DETAIL] line in Open decisions only, and implement starts; a test where the same answer edits a criterion and implement refuses as stale.
