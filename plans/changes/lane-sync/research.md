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

> Corrections and later answers (bead notes, 2026-12-11): the answer above was relayed about 23:55Z on 2026-12-10 (UTC, measured by the night session). The maintainer later moved this change before the split ('Ja, vor dem Verschieben von Code (Empfohlen)': the only new `scripts/stage2.py` change before the split, kept small, as a command of its own) and asked for it tonight up to the pull request ('Heute bis zum PR (Empfohlen)'); the pull request waits for him.

## Questions for phase 1

1. Which runner rules does such a command touch? Two are known from night run 2026-12-10-a: `repair` acts only on taken finding rows, and `review` requires a fresh green full `make verify` of the head (`require_fresh_full_verification` in `scripts/stage2.py`). A merge command that gives conflicts to a model as a repair job must either repair on a red or conflicted tree or create finding rows without a review. State, with source paths, which ADRs, which `docs/WORKFLOW.md` rules and which runner checks such a command would have to change, and whether it can work without changing any of them (the class `bounded` holds only if it can).
2. How does the runner start a model on a tree today (implement, repair), what does it require of the tree before the call, and what does it record afterwards?
3. Which hand merges of night run 2026-12-10-a show the conflict kinds the command must handle (both sides append tests at one place; a moved function; a renamed variable; a maintainer-written file such as `AGENTS.md`)?

