---
title: "Spec — phase6-mark-meaning"
status: accepted
implementation_status: done
date: 2026-12-09
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-h9a7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, phase6]
class: bounded
appetite: 2
adr_files: []
---

# Spec — phase6-mark-meaning

Phase 6 marks judge whether the recorded disposition of each released review-loop row stands, so a clean change is not refused because the reviewer agreed that a fault was fixed (bead `coding-harness-h9a7`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- On 2026-12-09 the research read the runner and reviewer prompt: both request `agree` or `disagree` without saying what is judged; the queue refuses disagreement. The orchestrator reported 22 such refusals on PR #523 at `dfc568252` and four on PR #525, without independent verification in this worktree.
- The mark request lists rows as `- <ID> [<Severity>, <Dimension>] <Where>: <Finding>` without the Status cell (read on 2026-12-09).
- The workflow text read on 2026-12-09 calls the reviewer's view information without explaining that disagreement prevents queue admission.

## Terms

**Disposition:** the recorded Status cell of a loop row, including `fixed`, `rejected` or `taken — <reason>`. For a fixed row, the status holds when no fault of the finding remains; for a rejected row, it holds when the finding needs no repair. The mark judges the status alone: an incorrect recorded reason or a named test that does not exercise the fault changes no mark and is not recorded by this change. For a released `taken` row with a filled `Broke a test` cell, the mark judges whether the recorded repair holds, as for a fixed row.

## Acceptance criteria

1. When the Codex reviewer is asked to mark released rows, its instruction says the mark judges the recorded disposition, with `agree` meaning that the recorded status holds and `disagree` meaning that it does not; for a released `taken` row with a filled `Broke a test` cell, the mark judges whether the recorded repair holds as for a fixed row.
   *Refuted by:* the instruction asks for agreement without defining the object, reverses either meaning, makes the recorded reason or named test part of the judgment, or omits the released `taken` row with a filled `Broke a test` cell.
2. When the Codex reviewer is asked to mark released rows, each row presented includes its recorded disposition and any recorded reason.
   *Refuted by:* a fixed, rejected or taken row is presented without its Status cell, including any recorded reason.
3. When the Claude-path reviewer is instructed to mark released rows, the prompt gives the same status-only meaning for both marks, including the recorded repair of a released `taken` row with a filled `Broke a test` cell, and asks for a reason for disagreement.
   *Refuted by:* the prompt leaves the object ambiguous, reverses a meaning, makes the recorded reason or named test part of the judgment, omits the released `taken` row with a filled `Broke a test` cell, or omits the disagreement reason.
4. When the workflow describes phase-6 marks, it states their disposition-based meaning and that disagreement prevents queue admission.
   *Refuted by:* the workflow presents disagreement as merely informational, gives another meaning, or states both meanings but says nothing about queue admission.
5. When a released row is fixed or rejected and marked `agree`, the released-row queue check does not refuse that row.
   *Refuted by:* either settled status with `agree` produces a released-row problem.
6. When a released row is marked `disagree`, the released-row queue check refuses it with a diagnostic naming its recorded status and mark.
   *Refuted by:* a disagreement is admitted, the diagnostic describes disagreement with the original finding, or it names no recorded status.
7. When a released row is unsettled, has no mark or has an unrecognised mark, the released-row queue check refuses it.
   *Refuted by:* any of those cases passes the released-row check.
8. When a previously released mark exists, this change does not automatically rewrite or reinterpret it from its reason.
   *Refuted by:* an existing `disagree — the fault is fixed` is silently changed to or admitted as `agree`.

## Non-goals

- A third mark, automatic correction of historical marks, and a new re-check or release mechanism.
- Changing the phase-6 verdict, the loop's disposition rules, or queue requirements outside released rows.

## Protected areas

Historical findings remain evidence of what was recorded; this change does not rewrite them.

## Definition of Done

- `make verify` green; `prompts/06-review.md` and `docs/WORKFLOW.md` move with the code and tests in the same pull request; no ADR or special run is due.
- The protected areas remain untouched and the non-goals unbuilt, as shown by the pull request's file list.
- The pull request closes `coding-harness-h9a7`, and its last commit carries `Closes-Bead: coding-harness-h9a7`.

## Open decisions

- [DETAIL] Keep the two existing marks: a third value adds no necessary distinction to the agreed disposition judgment.
- [DETAIL] Preserve and apply existing marks as written; their original intent cannot reliably be inferred from free text. Previously mis-marked rows therefore still require explicit review outside this change.
- [DETAIL] Set a two-hour phase-4 appetite including repairs, a reversible stop for this bounded change.

[DETAIL] S-8: The instruction carries an exclusion sentence: a wrong recorded reason, or a named test that does not exercise the fault, changes no mark. An instruction without that sentence turns AC1 and AC3 red.

[DETAIL] S-9: AC8 is red for any reading or rewriting of an old `disagree` mark as `agree`, with or without a notice; historical marks stay as written and are refused as written.
