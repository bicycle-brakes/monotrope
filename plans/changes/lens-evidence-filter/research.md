---
title: "Research — lens-evidence-filter"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-5lpq
owner: Data Architect
provenance: human-written
tags: [research]
---

# lens evidence filter — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-5lpq)

> The lens diff is the whole diff against the merge base, raw research records included. Measured 2026-12-13: runner-modules 102369 lines, 96304 of them in plans/changes/runner-modules/research/*.md (28 parts; job d9d481 ran 67 minutes and was stopped, two members had failed on malformed output); research-blocking-items 32699 lines, 29768 of them one record (10 parts; job 94e5c0 failed on the 45 minute round limit). So no architectural or feature change with a swarm record gets through phase 4b. Change lives in scripts/stage2.py (diff assembly for review-loop); that file is locked for other lanes while the runner split is open (runner-modules Q-43).
