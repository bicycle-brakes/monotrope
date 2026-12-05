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

**Detail answer:** one line `[DETAIL] S-<n>: <answer and reason>` in Open decisions, naming exactly one row ID that occurs exactly once in the newest qualifying review block; text after the colon must be nonempty, but its content is not judged.

**Open decisions section:** the section starting at the line `## Open decisions` and ending at the next line beginning `## ` outside a fenced block, or at end of file; a missing, duplicated or fenced heading makes the section unreadable.

## Acceptance criteria

1. When the newest qualifying review is a full Opus review in round two or later and every body change since it consists only of eligible detail answers and blank lines in Open decisions, the review remains current for implementation admission.
   *Refuted by:* a round-two detail-only edit or two separate detail-only commits after round three make admission refuse a stale review.
2. When the exception in criterion 1 applies and an open ambiguity row has a matching detail answer, that row does not independently hold implementation admission.
   *Refuted by:* the matching row still holds admission, or a detail answer releases it when another body change prevents the exception.
3. When a detail answer is added and any version since the review also changes another part of the spec body, implementation refuses the review as stale, including through the final-draft route.
   *Refuted by:* a round-three detail answer accompanied by an edited criterion is admitted, whether in one edit or separate edits in either order.
4. When a detail answer does not uniquely name one row whose Severity cell is `MINOR` or `[AMBIGUITY]` in the newest qualifying review, it does not qualify for the exception.
   *Refuted by:* a missing, duplicated, multiple, unrelated, MAJOR or BLOCKER row reference qualifies, even if the Finding cell starts with `[AMBIGUITY]`.
5. When the reviewed body or either Open decisions section cannot be established reliably, the exception does not admit implementation.
   *Refuted by:* a missing, duplicated or fenced heading, or an unavailable reviewed body, is treated as a match.
6. When fewer than two review rounds have run, detail answers do not qualify for the exception.
   *Refuted by:* a first-round detail-only edit is treated as current under the exception.
7. When an ambiguity has no matching eligible detail answer, the existing ambiguity admission rules remain in force.
   *Refuted by:* an unanswered open ambiguity is admitted solely because the second round has run.
8. When no detail answer is added since the review, the existing final-draft rule after round three remains available.
   *Refuted by:* an otherwise eligible final draft without a detail answer is refused solely because this exception exists.
9. When a fallback review is the newest qualifying review, the existing fallback and Opus re-check rules remain in force without the exception.
   *Refuted by:* a detail-only edit to a fallback review qualifies under the exception or changes its existing re-check treatment.
10. When the exception applies, the reviewed Open decisions lines remain unchanged and in order, except that `None open.` may be removed when the first detail answer is added.
    *Refuted by:* an existing substantive line is removed or changed, or replacing the placeholder with the first answer is refused.
11. The repository instructions, workflow and spec-review prompt describe the exception and the continuing rules for other edits and unresolved rows.
    *Refuted by:* the workflow directs the night-run answer to `decisions.md`, or the workflow or prompt still says that only the maintainer settles every ambiguity.

## Non-goals

Changing review qualification, model routing, the number of rounds, the existing final-draft allowance for drafts without detail answers, or maintainer authority over substantive decisions and fourth rounds is out of scope.

## Protected areas

Tracker data, ADRs, review-loop rules for phase 4b, and unrelated changes remain untouched because this change concerns spec-review admission.

## Definition of Done

- `make verify` green.
- `docs/WORKFLOW.md`, `prompts/02a-spec-review.md` and `AGENTS.md` move with the code in the same pull request.
- The pull request's file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes bead `coding-harness-fyf8` and its last commit carries `Closes-Bead: coding-harness-fyf8`.
- Special runs: none.

## Open decisions

[DETAIL] The detail-answer syntax and section boundary are explicit so admission can distinguish eligible answers from unrelated edits (round-one review S-6–S-8).

[DETAIL] A detail answer releases an ambiguity only when the exception applies; edits accompanying any detail answer do not use the final-draft route, while drafts without detail answers keep that route (round-one review S-1–S-4).

[DETAIL] Eligibility uses the Severity cell and excludes fallback reviews, preserving the existing re-check and severity rules (round-one review S-9–S-10).
