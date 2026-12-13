---
title: "Research — handoff-gate-legacy"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-in27
owner: Data Architect
provenance: human-written
tags: [research]
---

# handoff gate legacy — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-in27)

> Class: bounded. Measured 2026-10-31: scripts/check_research_handoff.py reports 'go-access-point: exempt - legacy, no research-swarm/v2 evidence' for a feature change opened that day (bead coding-harness-4tr4), whose phase 1 ran through Flash and a Haiku sub-agent by the maintainer's recorded exception. A new feature without swarm evidence should be a finding or a recorded exception, not legacy; otherwise the gate never holds a feature that skipped the swarm. Read the gate's legacy rule (adoption day vs evidence) before deciding.
