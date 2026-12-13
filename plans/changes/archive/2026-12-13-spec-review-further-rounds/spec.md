---
title: "Spec — spec-review-further-rounds"
status: accepted
implementation_status: done
date: 2026-12-09
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, spec-review]
class: bounded
appetite: 4
adr_files: []
---

# Spec — spec-review-further-rounds

A maintainer can release each further spec-review round through a separate recorded answer, keeping the review inside the runner (bead coding-harness-yv9i.6). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-09, research found that the runner admits three rounds and one authorized fourth, but refuses a fifth even when the maintainer wants another review. The fourth-round admission is a boolean, so additional records do not extend it; the refusal and workflow text also describe a hard stop after four.

## Acceptance criteria

1. When fewer than three spec-review rounds have run, the next round is admitted without a further-round authorization.
   *Refuted by:* A first, second or third round is refused for lacking such a record.
2. When three rounds have run, the existing maintainer-answered `Q-<n> · Fourth spec-review round` record whose answer begins `authorized` or `authorised` admits round four.
   *Refuted by:* That existing record is refused or releases a later round.
3. When at least three rounds have run, an answered maintainer record headed `Q-<n> · Further spec-review round <N>` whose answer begins `authorized` or `authorised`, ignoring case and leading quotation marks, admits round N if N is the next round.
   *Refuted by:* A valid record for the next round is refused, including round four, a round after five, or an answer written as `"Authorized — round five"`.
4. When a record names a round other than the next round, that record does not admit the next round.
   *Refuted by:* A round-six record admits round five, or a round-five record admits round six.
5. When no qualifying authorization exists for the next round after the third, the runner refuses that round and names the exact required heading and round number.
   *Refuted by:* A missing, declined, rule-quoting note, non-maintainer or otherwise unqualified record releases the round, or the refusal names a different heading or number; after three rounds it omits either the existing fourth-round heading or `Further spec-review round 4`.
6. When an Opus re-check replaces a fallback review, it remains part of the same round and needs no additional round authorization.
   *Refuted by:* The re-check increments the round count or is refused solely for lack of another authorization.
7. When a further review completes, the existing rules for review fingerprints, currency and detail answers apply to that newest review.
   *Refuted by:* A further round bypasses those rules or changes their outcome for equivalent reviews.
8. The Gate line of `prompts/02a-spec-review.md`, the phase-table row 2a and “The spec review before the plan card” in `docs/WORKFLOW.md`, the `spec-review` verb-list entry in `docs/WORKFLOW.md`, “After the spec review” in `prompts/02-spec.md`, and row 2a of `AGENTS.md` each state that every round beyond the third needs its own maintainer record.
   *Refuted by:* Any named location omits that rule or states a fixed upper number of rounds.
9. When a numbered further-round heading is matched, the whole title `Further spec-review round <N>` is matched case-insensitively with decimal digits without leading zeroes and no trailing text.
   *Refuted by:* `round 50` releases round 5, or a heading with `05` or trailing text qualifies, or a case-only variant fails.
10. When implement refuses admission after three or more rounds for a stale review, an open blocker, a detail answer alongside another edit, or an open ambiguity and no next-round authorization exists, the remedy names the next-round record and re-slicing; after exactly three rounds it names both fourth-round headings.
   *Refuted by:* A remedy after three rounds omits either `Q-<n> · Fourth spec-review round` or `Q-<n> · Further spec-review round 4`, or after four rounds omits `Q-<n> · Further spec-review round 5` or re-slicing.
11. The sections “The spec review before the plan card” in `docs/WORKFLOW.md` and “After the spec review” in `prompts/02-spec.md` each give the full numbered heading `Q-<n> · Further spec-review round <N>` accepted by the runner.
   *Refuted by:* Either section omits or changes that heading while the doctrine check passes.
12. The spec-review instructions retain re-slicing as the maintainer's alternative to authorizing another round.
   *Refuted by:* The workflow or spec prompt removes re-slicing as an alternative.

13. When implement refuses admission for an open ambiguity without a next-round authorization, its remedy also names the maintainer settlement `Q-<n> · Ambiguity <row id>`.
   *Refuted by:* The remedy omits that still-valid settlement route.
14. When implement refuses admission for a stale review, an open blocker or a detail answer alongside another edit after at least three rounds and a next-round authorization exists, its remedy directs a new `spec-review`, names the released round and the number already run, and states no upper limit.
   *Refuted by:* The remedy asks for an existing record, omits the released or completed round count, or says “4 of three”.

## Non-goals

Changing review model routing, review content, the definition of a round, currency rules, the detail-answer exception, or automating maintainer decisions is out of scope.

## Protected areas

Historical handovers, other changes and architecture decision records stay untouched; they are not needed to change this admission rule.

## Definition of Done

- `make verify` green, and the criterion ledger's checks pass.
- `docs/WORKFLOW.md`, `prompts/02-spec.md`, `prompts/02a-spec-review.md` and `AGENTS.md` agree with the admission behavior in the same pull request.
- Protected areas and non-goals remain untouched, shown by the pull request's file list.
- The pull request closes bead `coding-harness-yv9i.6` and its last commit carries `Closes-Bead: coding-harness-yv9i.6`.
- Special runs: none.

## Open decisions

[DETAIL] S-1: The numbered heading also releases round four; both forms are named in its refusal, as settled in `decisions.md`.

[DETAIL] S-2: Implement admission remedies name the next round and re-slicing, so the remedy remains actionable.

[DETAIL] S-3: The named instruction locations and doctrine check make omissions detectable.

[DETAIL] S-4: Whole, case-insensitive numbered titles with canonical decimal numbers avoid prefix collisions.

[DETAIL] S-5: After three rounds each remedy names both round-four headings, matching the admission rule.

[DETAIL] S-6: The ambiguity settlement remains a remedy alongside a further round and re-slicing, because it still works.

[DETAIL] S-7: Quotation marks and case in answers follow the existing fourth-round grant; quoting a rule in a note is not a grant.

[DETAIL] S-8: Both instruction sections spell out the numbered heading so readers can find its form.

[DETAIL] S-9: The verb list and spec prompt are checked too, so no named instruction retains a fixed cap.

[DETAIL] S-10: An existing grant makes the next review the actionable remedy, with the completed count and no cap.

[DETAIL] S-11: No runner refusal or remedy keeps the hard-stop wording: a text that says no round runs after the fourth, or that counts rounds "of three", fails the check even when it also names the numbered heading.

[DETAIL] S-12: Reading A. The two refusals that end in "commit the spec, then rerun spec-review" keep their text at every round count; only remedies that today name a fourth round or a count "of three" change.

[DETAIL] The implementation appetite is four hours including repairs; this reversible stop keeps the bounded change time-limited, and neither research nor the interview specifies an appetite.
