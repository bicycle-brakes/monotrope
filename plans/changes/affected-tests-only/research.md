---
title: "Research — affected-tests-only"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-s3kf
class: feature
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# affected tests only — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-s3kf)

> Class: feature (changes how the targeted check selects tests; interview owed). Maintainer, 2026-11-05: 'Ja' to the orchestrator's list of ideas (items 2-7).
> Why: make verify takes about 20 minutes of execution (median 1,223 s, 2026-11-05, bead coding-harness-1um6) and the file-link selection of bead coding-harness-gxwg needed nine review rounds of edge cases. Do: evaluate a coverage-based selector against the link inventory — correctness (a test that should run but is not selected), freshness after a branch switch, cost of keeping the coverage database, CI behaviour. Relates to coding-harness-0swp.
