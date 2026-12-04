---
title: "Research — implement-without-zai"
status: draft
implementation_status: none
date: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-364q
owner: Data Architect
provenance: human-written
tags: [research]
class: bounded
---

# implement without zai — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-364q)

> Topic: the routes of the runner's implement step. Today implement() in scripts/stage2.py checks the Z.ai endpoint (GLM_FLASH) before any route and refuses once its terms have expired (2026-12-08). Maintainer, 2026-12-04: build it in this night run; implement runs on Sonnet first, then Codex. Deadline: before 2026-12-08. Part of coding-harness-wq1m (one model registry), taken out as a small change of its own. Explore for small changes also starts on Z.ai (scripts/stage2.py, endpoint = GLM_FLASH) and moves to Haiku; the last draft fallback moves to Opus.
