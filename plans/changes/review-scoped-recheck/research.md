---
title: "Research — review-scoped-recheck"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-har2
class: feature
neighbours:
  - plans/changes/review-mechanism/spec.md
  - plans/changes/adr-0021-consumed-ladder/spec.md
owner: Data Architect
provenance: human-written
tags: [research]
---

# review scoped recheck — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-har2)

> Class: feature (amends ADR 0017, so an ADR change and five interview records).
>
> Why: on 2026-10-27 three PRs (#228, #250, #258) took 14 phase-6 rounds and 15.3 h of measured repair time, 8.5 h of it in rejected attempts (time lines in each plan.md). Every re-check was a full fresh review and found the next edge case; reviewers reported one case, not every path sharing the mechanism.
>
> What (maintainer approved 2026-10-27): (b) a phase-6 re-check reviews the repair diff and whether it closes the finding's class; a new finding outside the repair below MAJOR becomes a bead, not another round. (c) the review-loop and phase-6 prompts ask, for every finding, for all places sharing its mechanism, so one repair closes them together. Scheduled after the red-first repair (coding-harness-0ho, -y17, -a7m). Related: coding-harness-7av1.
