---
title: "Spec — cut-rounds-no-headings"
status: accepted
implementation_status: done
date: 2026-12-01
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-jmtl
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, review-loop]
class: bounded
appetite: 1
adr_files: []
---

# Spec — cut-rounds-no-headings

A loop record without valid round headings is read without a crash (bead coding-harness-jmtl). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-01, research found that `cut_rounds` pairs zero headings with one end position for a non-empty heading-less record, raising `ValueError`. Both review-loop stop logic and release rendering can reach it. Its heading grammar also recognizes incomplete headings that the other record readers do not. No actual run of this crash was found.

## Acceptance criteria

For criteria 4 and 5, a heading-less record is non-empty, has a valid `Loop state:` line, and has no valid round heading. A record without a valid state line retains the existing named `Refused` outcome.

1. When a non-empty loop record has no valid round heading, its cut-round list is empty, even if it contains a cut marker.
   *Refuted by:* an exception or a reported cut round.
2. When a record contains a line that fails the existing round-heading grammar, cut detection treats it as content of the preceding valid round, or as preamble if none precedes it.
   *Refuted by:* an incomplete heading starts or ends a round, or a marker after it is not attributed to the preceding valid round.
3. When valid rounds contain cut markers, cut detection returns exactly their numbers in record order.
   *Refuted by:* a marked round is omitted, an unmarked round is included, or their order changes.
4. When a heading-less record is combined with released cut-round history, the review-loop cut check still recognizes the released cut rounds.
   *Refuted by:* a released cut round is reported uncut or the check raises an exception.
5. When a heading-less record is rendered for release, the release reports zero rounds and no cut rounds.
   *Refuted by:* release rendering raises an exception, reports a nonzero round count, or emits a cut-round list.

## Non-goals

Changing the round-heading grammar for other readers, release or review-loop policy, and packaging unrelated fixes are outside this change.

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond this change's artifacts.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-jmtl` and its last commit carries `Closes-Bead: coding-harness-jmtl`.
- Special runs: none.

## Open decisions

[DETAIL] Return an empty list for no cut rounds, matching the declared return type. Use the existing round-heading grammar and spans between valid headings so sibling readers agree. For review and release, require the existing valid state line; preserving its named refusal keeps the existing policy. These reversible choices are recorded in `decisions.md`. A one-hour phase-4 appetite is a stop for this bounded fix, including repairs.

None open.
