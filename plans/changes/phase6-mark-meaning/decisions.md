---
title: "Decisions — phase6-mark-meaning"
class: bounded
status: draft
implementation_status: none
date: 2026-12-09
created: 2026-12-09
last_reviewed: 2026-12-09
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-h9a7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-09", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# Decisions — phase6-mark-meaning

## Q-1 · What the phase-6 mark of a released loop row judges

asked: 2026-12-09
answer: "Ja, P1 und als Nächstes"
answered_by: maintainer
status: answered
context: |
  Topic: the `agree` / `disagree` mark the phase-6 reviewer writes on each released loop row, and what the merge-queue script makes of it.
  Intention: a change whose loop rows are all fixed or rejected and whose phase 6 is clean reaches the queue on the agent path.
  Today: the runner's instruction and `prompts/06-review.md` say only "agree or disagree"; the reviewer marked fixed rows `disagree — <the fault is fixed>` (22 rows on PR #523, 4 on PR #525, measured 2026-12-09), and `scripts/enqueue_pr.py` refuses a pull request for every such row. The marks are written once at release; a re-check does not change them. Offered: raise the bead to P1 and work it next as a change of its own, in which the instruction says that the mark judges the row's recorded disposition — agree means the fix or the rejection stands (the orchestrator's recommendation); leave it at P2 with the maintainer's own enqueue as the way round; measure first how often the mark was set wrongly.
  Repository change: the runner's instruction, the prompt and the workflow text state that the mark judges the recorded disposition of the row (its status: fixed or rejected), not the original finding; the queue script and the texts agree on what a `disagree` means; a test holds the instruction text.
  Architecture change: none.

In the context of clean changes refused at the queue for marks that meant "the fault is fixed", facing a choice between fixing the instruction now and working round it with the maintainer's own enqueue, we decided to fix it now as a change of its own at P1, to give every finished change an agent path into the queue again, accepting one more lane beside the open ones. — 2026-12-09
