---
title: "Spec — minor-rows-do-not-hold"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-fyf8
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, spec-review]
class: bounded
appetite: 4
adr_files: []
---

# Spec — minor-rows-do-not-hold

From the second spec-review round, an orchestrator can settle small review rows without an otherwise unnecessary new review (bead `coding-harness-fyf8`). Research: `research.md`. Decision: `decisions.md` Q-1.

## Problem

- On 2026-12-05 research found that the review fingerprint covers the whole spec body: adding a detail after round two makes the review stale, even when the change addresses only a MINOR row.
- The same research found that an open `[AMBIGUITY]` row independently holds implementation, and an orchestrator's detail in the spec does not settle it.

## Terms

**Detail answer:** a new `[DETAIL]` entry in the spec's Open decisions section that identifies a row in the newest qualifying spec review and states the answer and its reason.

## Acceptance criteria

1. When the newest qualifying review is round two or later and the only body changes since it are detail answers to its MINOR or `[AMBIGUITY]` rows, the review remains current for implementation admission.
   *Refuted by:* a third-round MINOR row answered only by a detail makes implementation refuse the review as stale.
2. When an open `[AMBIGUITY]` row in the newest qualifying review is answered by its detail answer from round two onward, that row does not independently hold implementation admission.
   *Refuted by:* admission still refuses that answered row as open.
3. When a detail answer is accompanied by a change elsewhere in the spec body, the detail-answer exception does not make the review current.
   *Refuted by:* a detail answer and an edited acceptance criterion are admitted as current under the exception.
4. When a detail answer does not identify a MINOR or `[AMBIGUITY]` row in the newest qualifying review, it does not qualify for the exception.
   *Refuted by:* an unrelated, missing or major-row reference is accepted as an eligible answer.
5. When the reviewed body cannot be established reliably, the detail-answer exception does not admit implementation.
   *Refuted by:* an unavailable reviewed fingerprint or unreadable section is assumed to match.
6. When fewer than two review rounds have run, detail answers do not qualify for the exception.
   *Refuted by:* a first-round detail-only edit is treated as current under the exception.
7. When an ambiguity has no matching eligible detail answer, the existing ambiguity admission rules remain in force.
   *Refuted by:* an unanswered open ambiguity is admitted solely because the second round has run.
8. When the existing final-draft rule after round three applies independently of the detail-answer exception, it remains available.
   *Refuted by:* an otherwise eligible final draft is refused solely because this exception exists.
9. The repository instructions and workflow describe the exception, its section boundary and the continuing rules for other edits and unresolved rows.
   *Refuted by:* either document says all spec edits or all ambiguity rows pass without review.

## Non-goals

Changing review qualification, model routing, the number of rounds, the existing final-draft allowance, or maintainer authority over substantive decisions and fourth rounds is out of scope.

## Protected areas

Tracker data, ADRs, review-loop rules for phase 4b, and unrelated changes remain untouched because this change concerns spec-review admission.

## Definition of Done

- `make verify` green.
- `docs/WORKFLOW.md` and `AGENTS.md` move with the code in the same pull request.
- The pull request's file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes bead `coding-harness-fyf8` and its last commit carries `Closes-Bead: coding-harness-fyf8`.
- Special runs: none.

## Open decisions

[DETAIL] A detail answer names its review row and gives a reason so that an answer can be distinguished from an unrelated edit. Only additions of those entries qualify; preserving the reviewed section's existing text prevents unrelated edits from silently using the exception.

[DETAIL] The existing final-draft allowance and this exception are separate admission routes: an edit outside Open decisions cannot use the exception, but may still qualify under the already established final-draft rule. This preserves the existing third-round rule while keeping the exception narrow.
