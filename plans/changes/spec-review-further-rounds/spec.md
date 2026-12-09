---
title: "Spec — spec-review-further-rounds"
status: draft
implementation_status: none
date: 2026-12-09
last_reviewed: 2026-12-09
updated: 2026-12-09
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
3. When at least three rounds have run, an answered maintainer record headed `Q-<n> · Further spec-review round <N>` whose answer begins `authorized` or `authorised` admits round N if N is the next round.
   *Refuted by:* A valid record for the next round is refused, including round four and a round after five.
4. When a record names a round other than the next round, that record does not admit the next round.
   *Refuted by:* A round-six record admits round five, or a round-five record admits round six.
5. When no qualifying authorization exists for the next round after the third, the runner refuses that round and names the exact required heading and round number.
   *Refuted by:* A missing, declined, quoted, non-maintainer or otherwise unqualified record releases the round, or the refusal names a different heading or number; after three rounds it names both the existing fourth-round heading and `Further spec-review round 4`.
6. When an Opus re-check replaces a fallback review, it remains part of the same round and needs no additional round authorization.
   *Refuted by:* The re-check increments the round count or is refused solely for lack of another authorization.
7. When a further review completes, the existing rules for review fingerprints, currency and detail answers apply to that newest review.
   *Refuted by:* A further round bypasses those rules or changes their outcome for equivalent reviews.
8. The Gate line of `prompts/02a-spec-review.md`, the phase-table row 2a and “The spec review before the plan card” in `docs/WORKFLOW.md`, and row 2a of `AGENTS.md` each state that every round beyond the third needs its own maintainer record.
   *Refuted by:* Any named location omits that rule or states a fixed upper number of rounds.
9. When a numbered further-round heading is matched, the whole title `Further spec-review round <N>` is matched case-insensitively with decimal digits without leading zeroes and no trailing text.
   *Refuted by:* `round 50` releases round 5, or a heading with `05` or trailing text qualifies, or a case-only variant fails.
10. When implement refuses admission after three or more rounds for a stale review, an open blocker, or an open ambiguity, each remedy that previously pointed to a fourth round or said no further round can run names the exact heading for the next round and re-slicing as the alternative.
   *Refuted by:* After four rounds a refusal prescribes a fourth-round record or says no further round can run instead of naming `Further spec-review round 5` and re-slicing.
11. The documented numbered heading matches the heading accepted by the runner.
   *Refuted by:* The doctrine check passes while documentation names a heading the runner does not accept.
12. The spec-review instructions retain re-slicing as the maintainer's alternative to authorizing another round.
   *Refuted by:* The workflow or spec prompt removes re-slicing as an alternative.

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

[DETAIL] The implementation appetite is four hours including repairs; this reversible stop keeps the bounded change time-limited, and neither research nor the interview specifies an appetite.
