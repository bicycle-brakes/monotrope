---
title: "Research — research-synthesis"
class: bounded
status: draft
implementation_status: none
date: 2026-12-03
last_reviewed: 2026-12-03
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-0yui
owner: Data Architect
provenance: human-written
tags: [research]
---

# research synthesis — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-0yui)

> Class: bounded. Maintainer 2026-11-25, step 2 (after the substitute-seat bead). Measured on detached-job-launcher: research.md has 65,590 lines, 80 % JSON; the useful part is the reconciliation (38 supported facts, 11 disagreements, 16 gaps, 13 human questions, three comparisons) and three incomplete runs were appended in full (~32,000 lines). Change: (1) research.md carries a synthesis rendered by code from the reconciliation (no extra model call): facts with their existing claim ids and sources, disagreements, gaps, open handoff items (H-<n>), the three comparisons; (2) the unchanged fenced research-swarm/v2 records move to plans/changes/<change>/research-evidence/<run>.md, marked linguist-generated in .gitattributes and excluded from review diffs and markdownlint, but scanned by the leak check (plain text, never compressed); research.md names path and digest; (3) an incomplete run is one line in research.md (status, failed slots, evidence path). check_research_handoff.py, research_census.py and stage2.py read records through one reader that covers research.md and its sidecars; archived legacy changes keep working.
