---
title: "Research — night-launcher"
class: feature
neighbours: []
status: draft
implementation_status: none
date: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.5
owner: Data Architect
provenance: human-written
tags: [research]
---

# night launcher — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-a6ns.5)

> Class: feature. Maintainer, 2026-12-03: night.py must work for Claude Code, Codex, OpenCode, Antigravity (agy), Pi and further harnesses. Today night.py (tools/claude-code/) starts only Claude Code; Antigravity has its own shell function agy-night with its own settings file; for Codex, OpenCode and Pi no unattended launcher was found in the 2026-12-03 tracker and file search (not a full read). Wanted: one entry point (house rule 9) with a thin adapter per harness, one shared rule list, HARNESS_UNATTENDED=1 in every child, every ask becomes a deny, and one table naming what each harness cannot do. Phase 1 must read per harness: its non-interactive start, its permission configuration, and whether it can wake itself. Related: coding-harness-a6ns.2 (central permission policy with adapters), coding-harness-oswk (Claude night allow list into the repository), coding-harness-gmto (Antigravity night settings).
