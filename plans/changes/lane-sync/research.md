---
title: "Research — lane-sync"
status: draft
implementation_status: none
date: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-xq5p
owner: Data Architect
provenance: human-written
tags: [research]
---

# lane sync — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-xq5p)

> Maintainer, 2026-12-10 ~00:00Z Berlin+1 (relayed by the watch session, answer S3: 'Runner-Befehl als Bead, P1 (Empfohlen)'): the runner merges main into a lane itself and gives the conflicts to a model as a repair job, so the orchestrator no longer merges by hand. Changes the runner: starts after the stage2.py module split (bead coding-harness-vg9). Until then the orchestrator merges by hand, only once every slot is busy. Evidence of the cost: night run 2026-12-10-a, hand merges of rerecheck-released-marks, runner-call-time-limits, implement-stop-report and model-registry-routes after PR #540.
