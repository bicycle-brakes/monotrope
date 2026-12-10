---
title: "Research — runner-call-time-limits"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.7
owner: Data Architect
provenance: human-written
tags: [research]
---

# runner call time limits — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-yv9i.7)

> Class: bounded. Cut 2 of 4 towards the first usable headless night (maintainer decisions D7 and D9, 2026-12-09, handed over from a read-only Antigravity /grill-me session checked against origin/main e3dcb4a58). The handing session read that on e3dcb4a58 the model calls in scripts/stage2.py run without a timeout: run_codex() for draft, implement, repair and review, and run_work_model() for explore, draft, implement and repair. Scope: every such call gets a finite, configurable limit. Defaults: 30 minutes for explore, draft and review; 60 minutes for implement and repair. A call stopped by its limit is recorded as timed out, not as an ordinary failure. Related: coding-harness-phop (every runner time limit in one checked configuration) takes these limits in; the outer job safety cap of 90 minutes and the 20-minute agent turn belong to the supervisor core, not to this bead.
