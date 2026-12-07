---
title: "Research — cloud-env-python-312"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-uxx
class: bounded
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# cloud env python 312 — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-uxx)

> Class: bounded (proposed 2026-10-27). Small installer update to Python 3.12 in an existing script, to be done after a dependency merges.
>
> tools/cloud-env/ installs lakeswitch-ai's interpreter (>=3.11,<3.12). It goes stale when lakeswitch-ai-6sj (enforce Python 3.12, P0) lands. Found during the replanning of change ci-minutes (coding-harness-cac), 2026-10-13; left out of that change on purpose. Do after lakeswitch-ai-6sj merges.
