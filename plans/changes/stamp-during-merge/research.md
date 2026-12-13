---
title: "Research — stamp-during-merge"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-y6h0
owner: Data Architect
provenance: human-written
tags: [research]
---

# stamp during merge — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-y6h0)

> Measured 2026-11-23 on fix/repair-hand-held-rows (merge 6228348b): after pr_sync merge-main, check_frontmatter_current counts the merge commit as each merged-in file's last change, so --stamp bumped updated: in about twenty files of four other changes plus two handovers and gate-catalog.md; the lane's pull request then carries stamp-only diffs of other changes (review-loop row L3-6). Reverting them to origin/main's content makes them stale again (the revert is a new change). What: the gate dates a file by the last commit that changed its content relative to origin/main (or ignores merge commits whose result equals the merged-in side), so a merge needs no stamps; --stamp touches only files whose content differs from origin/main. Related: coding-harness-5v6t (UTC vs local date).
