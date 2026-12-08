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
3. When at least four rounds have run, an answered maintainer record headed `Q-<n> · Further spec-review round <N>` whose answer begins `authorized` or `authorised` admits round N if N is the next round.
   *Refuted by:* A valid record for the next round is refused, including for a round after five.
4. When a record names a round other than the next round, that record does not admit the next round.
   *Refuted by:* A round-six record admits round five, or a round-five record admits round six.
5. When no qualifying authorization exists for the next round after the third, the runner refuses that round and names the exact required heading and round number.
   *Refuted by:* A missing, declined, quoted, non-maintainer or otherwise unqualified record releases the round, or the refusal names a different heading or number.
6. When an Opus re-check replaces a fallback review, it remains part of the same round and needs no additional round authorization.
   *Refuted by:* The re-check increments the round count or is refused solely for lack of another authorization.
7. When a further review completes, the existing rules for review fingerprints, currency and detail answers apply to that newest review.
   *Refuted by:* A further round bypasses those rules or changes their outcome for equivalent reviews.
8. The workflow and spec-review instructions describe the per-round authorization and retain re-slicing as the maintainer's alternative.
   *Refuted by:* A changed instruction still states a hard stop after the fourth round or omits the required record for later rounds.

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

[DETAIL] The implementation appetite is four hours including repairs; this reversible stop keeps the bounded change time-limited, and neither research nor the interview specifies an appetite.
