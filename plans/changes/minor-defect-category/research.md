---
title: "Research — minor-defect-category"
status: draft
implementation_status: none
date: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-2xz9
owner: Data Architect
provenance: human-written
tags: [research]
---

# minor defect category — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-2xz9)

> Class: bounded
>
> Close before the ten shadow changes of the focused review loop are evaluated.
>
> Row P6-1 of the seventh phase-6 verdict of change review-fewer-rounds (bead coding-harness-3rtn, reviewed at commit 6b2b5be09, 2026-12-10), accepted there as a limit by a one-time maintainer exception from house rule 10 (accepted minor limits) on 2026-12-10 and moved here.
>
> Finding (Codex, MAJOR): an accepted MINOR logic defect reported as MAINT with status taken and no category is classified as maintainability. It can therefore permit the minor-only early end without repair; the same fallback can let an unrepaired free-round defect pass phase 6. Classification must follow the defect's nature. Mechanism: dimension-as-defect-category; choke point: scripts/stage2.py:_decision_row (criteria 9, 12, 13 of the change's spec).
>
> Where (lines as named by the maintainer and the review row, not re-read by the orchestrator): scripts/stage2.py:16714-16715 (the fallback dimension == MAINT in _decision_row; the review row names scripts/stage2.py:16690), scripts/stage2_review_lenses.py:497.
>
> Done when: a taken MINOR row without an explicit category is not classified as maintainability from its dimension alone; a test shows the row no longer permits the minor-only early end.
