---
title: "Spec — minor-rows-do-not-hold"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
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

**Detail line:** a line beginning `[DETAIL]` added in a readable Open decisions section after the newest qualifying review, whether or not it is eligible. An eligible detail answer is one such line in the form `[DETAIL] <row id>: <answer and reason>`, naming exactly one row ID occurring exactly once in that review block; the text after the colon must be nonempty, but its content is not judged. Row IDs are those assigned by the reviewer, including IDs such as `R-1`.

**Detail line with an unreadable reviewed section:** when the current section is readable but the reviewed section is not, a current line beginning `[DETAIL]` that the reviewed body does not hold is an added detail line.

**Open decisions section:** the section starting at the line `## Open decisions` and ending at the next line beginning `## ` outside a fenced block, or at end of file; only unfenced headings count; zero or multiple unfenced headings make the section unreadable.

## Acceptance criteria

1. When the newest qualifying review is an Opus review, including an Opus re-check of a fallback, in round two or later and at least one eligible detail answer has been added and every body change since it consists only of eligible detail answers and blank lines in Open decisions, the review remains current for implementation admission.
   *Refuted by:* a round-two detail-only edit or two separate detail-only commits after round three make admission refuse a stale review.
2. When the exception in criterion 1 applies and an open ambiguity row has a matching detail answer, that row does not independently hold implementation admission.
   *Refuted by:* the matching row still holds admission, or an answer already present when the newest review ran releases a newly raised row with the same ID.
3. When the newest qualifying review is an Opus review and a detail line is added, any change in any version since that review other than added detail lines and blank lines makes implementation refuse the review as stale, including through the final-draft route.
   *Refuted by:* a round-three detail line accompanied by an edited criterion, a wrapped answer or a removed reviewed line is admitted; or a fallback review is refused under this criterion instead of its existing rules.
4. When a detail answer does not uniquely name one row whose Severity cell is exactly `MINOR` or `[AMBIGUITY]` in the newest qualifying review, it does not qualify for the exception.
   *Refuted by:* a missing, duplicated, multiple, unrelated, MAJOR or BLOCKER row reference qualifies, even if the Finding cell starts with `[AMBIGUITY]`.
5. When the reviewed body or either Open decisions section cannot be established reliably, the exception does not admit implementation.
   *Refuted by:* a missing or duplicated unfenced heading or an unavailable reviewed body is treated as a match, or a fenced example alongside one real heading makes it unreadable. When either section is unreadable, the existing rules decide admission, subject to criterion 3 when the current section is readable and the reviewed section is unreadable.
6. When fewer than two review rounds have run, detail answers do not qualify for the exception.
   *Refuted by:* a first-round detail-only edit is treated as current under the exception.
7. When an ambiguity has no matching eligible detail answer, the existing ambiguity admission rules remain in force.
   *Refuted by:* an unanswered open ambiguity is admitted solely because the second round has run.
8. When no detail line is added since the review, the existing final-draft rule after round three remains available.
   *Refuted by:* an otherwise eligible final draft without a detail answer is refused solely because this exception exists.
9. When a fallback review is the newest qualifying review, the existing fallback and Opus re-check rules remain in force without the exception.
   *Refuted by:* a detail-only edit to a fallback review qualifies under the exception or changes its existing re-check treatment; an Opus re-check itself is excluded from the exception.
10. When the exception applies, the reviewed Open decisions lines remain unchanged and in order, except that `None open.` may be removed when the first detail answer is added.
    *Refuted by:* an existing substantive line is removed or changed, or replacing the placeholder with the first answer is refused.
11. The repository instructions, workflow and spec-review prompt describe the exception and the continuing rules for other edits and unresolved rows.
    *Refuted by:* the workflow directs a night-run MINOR or `[AMBIGUITY]` answer to `decisions.md`, the workflow or prompt says only the maintainer settles every ambiguity, or `AGENTS.md` lacks a sentence describing the exception or contradicts admission, or the night-run rule parks an eligible detail answer merely because it edits the spec. Night-run MAJOR answers retain the existing `decisions.md` route, redraft and review.

## Non-goals

Changing review qualification, model routing, the number of rounds, the existing final-draft allowance for drafts without detail answers, or maintainer authority over substantive decisions and fourth rounds is out of scope. An open MAJOR or BLOCKER row neither prevents the exception nor refuses admission beyond the existing rules; severity decides eligibility only.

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

[DETAIL] Eligibility uses the exact Severity cell and excludes fallback blocks, while an Opus re-check is an Opus review; this preserves the existing severity and re-check rules (round-two review S-1, S-5–S-6).

[DETAIL] Only lines added after the newest review can answer its rows; any added `[DETAIL]` line triggers the other-edit restriction even when ineligible, and unreadable sections leave admission to existing rules subject to criterion 3 (round-two review S-2–S-4; decisions Q-4).

[DETAIL] Fenced headings are ignored, reviewer-assigned row IDs are accepted, and night-run MAJOR answers keep their existing route; these choices preserve the existing review format and substantive review process (round-two review S-7–S-9).

[DETAIL] The night-run wording distinguishes eligible detail answers from substantive spec or criterion changes, so the exception does not itself park the lane (round-three review S-4).
