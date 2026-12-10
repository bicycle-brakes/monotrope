---
title: "Research — rerecheck-released-marks"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-s37r
class: bounded
neighbours: [plans/changes/review-scoped-recheck/spec.md]
owner: Data Architect
provenance: human-written
tags: [research]
---

# rerecheck released marks — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-s37r)

> Class: bounded
>
> Asked for by the maintainer through the watch session on 2026-12-10 ('ja, bitte die nachtsession um ein bead'); option B of the night session's question of 2026-12-10 13:05 UTC.
>
> Why: PR #535 (bead coding-harness-h9a7) changed what the phase-6 mark judges, but a mark is written only in the review that releases the rows. In scripts/stage2.py, function review (origin/main 306a9b09a): 'released = release(root, change); if not released: return' — the mark call runs only over rows this review releases. A later review releases nothing, returns before the mark call, and old marks stay. scripts/enqueue_pr.py::released_problems takes the latest row per id and refuses any mark beginning 'disagree'. Measured 2026-12-10 by the night session on review-scoped-recheck: a fresh phase-6 review gave no finding on 71b951751, 'disagree' still stood 22 times in findings.md, and the log had no 'loop rows marked' line. Five lanes held 67 such marks (29, 18, 9, 6, 5; counts by the watch session); four needed pull requests the maintainer admits by hand with --maintainer (#536 to #539).
>
> Wanted: when a phase-6 review ends and the findings hold released rows whose latest mark is missing, unrecognised or begins with disagree, the runner asks the same reviewer thread for marks on exactly those rows, with MARK_FORMAT and the Status and Broke-a-test cells, and writes them; rows marked agree are not asked again. The call is audited as a call line of its own.
>
> Refuted by: a planted findings file with one released row marked disagree and a later clean review after which the mark is unchanged; or a row marked agree that is asked again.
>
> Open for the maintainer: whether a re-check scoped to the repair (change review-scoped-recheck, bead coding-harness-har2) may judge old rows at all, or only a review of the whole change.
