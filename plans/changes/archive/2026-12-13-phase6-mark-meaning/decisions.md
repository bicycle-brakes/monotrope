---
title: "Decisions — phase6-mark-meaning"
class: bounded
status: accepted
implementation_status: done
date: 2026-12-09
created: 2026-12-09
last_reviewed: 2026-12-13
updated: 2026-12-13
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

## Spec review round 1 — answered by the orchestrator inside Q-1 (2026-12-09)

Instructions for the next draft; none of them changes Q-1.

- **S-1: Reading A, status only.** Q-1 says the mark judges the row's status (fixed or rejected). `agree` means: the status holds — for a fixed row no fault of the finding remains, for a rejected row the finding needs no repair. A wrong recorded reason or a named test that does not exercise the fault is not a `disagree`; the reviewer raises it as a finding of its own in the same verdict, and that finding blocks like any other. The Terms section drops "and its supporting reason" and says so.
- **S-2: Reading B.** The queue's refusal names the row's recorded status beside the mark (for example `L1-3 (fixed — tests/…): disagree — …`); AC6 gets a refuting case for a message that names no status.
- **S-3:** AC4's refutation gains the case of a workflow text that states both meanings and is silent on the queue; it is red.
- **S-4:** a released row whose status is `taken — <reason>` with a filled `Broke a test` cell: the instruction says the mark judges whether the recorded repair holds, as for a fixed row. No other wording is invented.

## Spec review round 2 — answered by the orchestrator inside Q-1 (2026-12-09)

Instructions for the next draft; none of them changes Q-1.

- **S-5: no finding is raised while marking.** The verdict is final before the reviewer sees the released rows, and the mark answer holds only `<ID>: agree` or `<ID>: disagree` lines. The round-1 sentence "raised as a separate finding in the same verdict" is withdrawn: Terms and the instruction say that the mark judges the row's status alone, and that a wrong recorded reason or a named test that does not exercise the fault changes no mark and is not recorded by this change. The mark parser is not extended.
- **S-6:** the Refuted-by lines of AC1 and AC3 gain two cases: an instruction that makes the recorded reason or the named test part of what the mark judges is red; an instruction with no sentence on a released `taken` row with a filled `Broke a test` cell is red.
- **S-7:** the list in the mark request shows the Status cell of every released row, a `taken — <reason>` row included; AC2's refutation names a taken row listed without its status. The spec states today's list form (`- <ID> [<Severity>, <Dimension>] <Where>: <Finding>`, no status) as the starting point.

## Spec review round 3 — settled by the orchestrator as detail answers (2026-12-09)

Two rows, inside Q-1. They go into the spec as detail lines; nothing else in the spec body changes.

- **[DETAIL] S-8:** The instruction carries an exclusion sentence: a wrong recorded reason, or a named test that does not exercise the fault, changes no mark. An instruction without that sentence turns AC1 and AC3 red.
- **[DETAIL] S-9:** AC8 is red for any reading or rewriting of an old `disagree` mark as `agree`, with or without a notice; historical marks stay as written and are refused as written.
