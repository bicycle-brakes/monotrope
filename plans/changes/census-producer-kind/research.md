---
title: "Research — census-producer-kind"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-4bhp
owner: Data Architect
provenance: human-written
tags: [research]
---

# census producer kind — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-4bhp)

> Class: bounded. Follow-up of phase-6 finding EP6-5 of change explore-provenance (bead coding-harness-g19n, Codex 2026-11-09, reproduced): scripts/research_census.py:126 — with provenance: human-written and produced_by without kind, the census returns no findings despite missing kind, review and dates. Fix: explicit model attribution triggers validation even when kind or provenance is defective. Maintainer 2026-11-09: PR now, MAJOR as follow-up bead.
