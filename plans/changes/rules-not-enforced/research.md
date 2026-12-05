---
title: "Research — rules-not-enforced"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-eh3w
owner: Data Architect
provenance: human-written
tags: [research]
class: spike
---

# rules not enforced — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-eh3w)

> Class: spike. Why: the maintainer asked on 2026-11-14 (2026-11-14T17:35Z) how to get more compliance into the runner and the processes, and added: and thereby less redundancy. Observed on 2026-11-14: free-text cells and citations refused or misread (swarm citations with # marks, 3 unknown Where cells and 13 free-text Origin cells in the loop of verify-cheap-before-admission, a folder name read as a bead id in pull request 390); the orchestrator edited loop-record cells by script because the runner has no verb for it; a test pinned a read date; bead notes carried estimated instead of clock times; the same mechanism at many sites (seven git launches until run_git, four more tools launching git themselves; the worker default computed twice, in scripts/stage2.py and scripts/verify_run.py; one rule restated in four to six documents that then disagree, loop rows L1-4, L1-7, L1-10 of verify-cheap-before-admission; two free-model rules with separate exclusion lists). What: one ranked list, by observed failures, of (1) rules AGENTS.md or WORKFLOW.md state but no code enforces ('stated, not enforced'), (2) free-text fields in runner records that should take closed values, (3) places where a person or agent edits runner output by hand, (4) mechanisms or statements that exist more than once and drift; for each the choke point that would hold it (one helper plus a source test, a closed value set issued by the runner, a derived instead of stored value, a single source a document cites instead of restating) and whether a bead exists (coding-harness-z3d2, coding-harness-91bf, coding-harness-6zpj, coding-harness-t2wm are known). Output: a research note and one bead per item worth building. Appetite: 3 hours.
