---
title: "Decisions — cut-rounds-no-headings"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-01
created: 2026-12-01
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-jmtl
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: antigravity, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, review-loop]
---

# cut-rounds-no-headings — Decisions

Class: bounded (bead coding-harness-jmtl).

## SKIP · interview

status: skipped
reason: "Maintainer approved a reasoned interview skip on 2026-11-07 (bead coding-harness-jmtl notes): a bounded bug with a measured cause (strict zip in scripts/stage2.py::cut_rounds when a non-empty loop record carries zero round headings) and one obvious remedy; the night run may draft spec and plan."

## Orchestrator [DETAIL] notes for draft (2026-12-01, run 2026-12-01-a)

- [DETAIL] **Heading-less non-empty record:** `cut_rounds` returns an empty list (`[]`, matching its `list[int]` return type) when `heads` is empty, matching the behaviour of every sibling reader (`record_rows`, `_record_lines`, `rounds_run`, `record_identity`, `write_round`), so `round_was_cut` and `release_block` never raise `ValueError`.
- [DETAIL] **Heading pattern alignment:** `cut_rounds` uses the same strict `ROUND_HEADING` grammar (or a shared compiled pattern derived from it) that `rounds_run` and `record_rows` use, so all loop-record readers agree on what counts as a round heading.
- [DETAIL] **Standalone pull request:** Delivered as its own bounded change on `fix/cut-rounds-no-headings` (the 2026-10-27 packaging with `coding-harness-m98e` is superseded by the standalone change folder).

## Orchestrator [DETAIL] decisions on spec review round 1 (2026-12-01, run 2026-12-01-a)

- [DETAIL] **S-1 (heading-less record definition):** In acceptance criteria 4 and 5, a "heading-less record" means a non-empty loop record that carries a valid `Loop state:` line (so `read_state` succeeds) and zero valid round headings. A record missing `Loop state:` keeps `read_state`'s existing `Refused` behaviour unchanged; that named `Refused` is not a refuting unhandled exception.
- [DETAIL] **S-2 (malformed heading line inside a round):** Reading A — round spans run strictly between valid `ROUND_HEADING` matches (matching `_record_lines` and `rounds_run`). A line that fails `ROUND_HEADING` (such as `## Round 2 — x` without a comma) is ordinary content of the preceding valid round (or preamble if no valid round precedes it) and does not terminate a round.
- [DETAIL] **S-3 (empty return type):** Corrected above: `cut_rounds` returns `[]` (`list[int]`), never `set()`.
