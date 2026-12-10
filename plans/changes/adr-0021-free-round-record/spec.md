---
title: "Spec — adr-0021-free-round-record"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-hf4f
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, adr, review-loop]
class: bounded
appetite: 1
adr_files: [docs/adr/0021-review-swarms-until-clean.md]
---

# Spec — adr-0021-free-round-record

This change amends the decision record ADR 0021 decision 3 (`docs/adr/0021-review-swarms-until-clean.md`). After the amendment, a free review round may carry one bounded extract of the change's settled record. That holds before part 1 of bead `coding-harness-hf4f` implements it in the runner. Decisions: `decisions.md`.

## Problem

ADR 0021 decision 3 confines a free review call to the implementation diff, with nothing else in its prompt. A reviewer who never sees what a change has already settled reports those points again.
- Over 297 loop rows of eight lanes, read on 2026-12-10, 59 rows were rejected.
- By a keyword grouping, 32 of those rejections reported a point that the spec, a decision or an ADR already settles. The grouping comes from the watch session and was not read row by row.

## Acceptance criteria

1. ADR 0021 carries a dated section that amends decision 3. In it, a free call may carry one bounded extract of the settled record: acceptance criteria, `[DETAIL]` lines, non-goals and named slice cuts, placed ahead of the diff.
   *Refuted by:* the ADR still confines a free call to the diff alone, or the amendment names other content.
2. The amendment keeps every other limit of decision 3: no tools, no repository-reading instructions, no context loaders, no whole-worktree prompt, and the per-call declaration and leak checks.
   *Refuted by:* the amended text drops or weakens any of these.
3. The amendment names the accepted consequence: spec and decision text now goes to free models whose data terms are unread.
   *Refuted by:* the consequence is missing.

## Non-goals

- The runner change that builds and sends the extract (part 1 of bead `coding-harness-hf4f`). It follows after the maintainer merges this amendment.
- The cause field in the rejection status (part 2). It follows after the ten shadow changes of bead `coding-harness-3rtn`.

## Protected areas

- Decisions 1, 2 and 4 to 7 of ADR 0021 stay unchanged.

## Definition of Done

- The decision pull request changes only `docs/adr/0021-review-swarms-until-clean.md`, this change folder and `plans/INDEX.md`.
- `interview-minimums` is green: five maintainer-answered records stand in `decisions.md`.
- The maintainer merges it himself (label `decision`).

## Open decisions

None. The extract's bound (Q-4: at most 300 lines, cut at whole items, and the cut named) and the models that receive it (Q-5: every free model the loop already admits) are answered in `decisions.md`. The amendment states both.
