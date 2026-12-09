---
title: "Research — phase6-mark-meaning"
status: draft
implementation_status: none
date: 2026-12-09
last_reviewed: 2026-12-09
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-h9a7
owner: Data Architect
provenance: human-written
tags: [research]
---

# phase6 mark meaning — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-h9a7)

> Measured 2026-12-09 on runner-caller-profile (PR #523, head dfc568252): the Codex re-check marked all 22 released loop rows 'disagree — <the fault is fixed / not a fault>', i.e. it disagreed with the original finding, not with the recorded disposition (fixed/rejected). scripts/enqueue_pr.py::released_problems refuses the PR for every such row. prompts/06-review.md line 45 says only 'mark the Phase 6 cell of each loop row agree or disagree — <reason>' and the runner's Codex path fills the cell. Wanted: the prompt and the runner's instruction state that the mark judges the row's recorded disposition (agree = the fix or rejection stands), with a test on the instruction text; consider a closed third mark. Until then a re-check can refuse a clean change at random.

## Pointer from the orchestrator (2026-12-09)

- Measured on PR #523 (runner-caller-profile, head dfc568252) and PR #525 (night-allow-list): the phase-6 reviewer marked released loop rows `disagree — <the fault is fixed / is not a fault>`; `scripts/enqueue_pr.py::released_problems` refuses the pull request for every such row (22 rows on #523, 4 on #525). The marks are written once at release; a re-check does not change them (two re-checks of #523 measured).
- The instruction: `MARK_FORMAT` in `scripts/stage2.py` ("For each loop row answer one line … `<ID>: agree` or `<ID>: disagree — <reason>`") and `prompts/06-review.md` ("mark the `Phase 6` cell of each loop row `agree` or `disagree — <reason>`"). Neither says what the mark judges. `docs/WORKFLOW.md` says "Nothing is netted: the reviewer's view of the loop's rows is the information", while the queue script treats a disagreement as a refusal.
- Wanted (maintainer, 2026-12-09, interview question 7: P1, next): the mark judges the row's recorded disposition — agree means the fix or the rejection stands — and the instruction, the prompt and the queue script say the same thing, with a test. Open for the spec: what happens to marks already written under the old wording.
