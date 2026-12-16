---
title: "Spec — review-loop-where-form"
status: draft
implementation_status: partial
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-76os
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-16", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, review-loop]
class: bounded
appetite: 1
adr_files: []
---

# Spec — review-loop-where-form

Every review-loop prompt whose rows the runner admits only with a `path:line` location says so, in words that match the admission rule, and a test keeps the two from drifting apart (bead coding-harness-76os). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- The runner admits a row of a focused seat or of a focused run's free round only when its Where cell holds a `path:line` location (`scripts/stage2_review_lenses.py`, `LOCATION`, `location_of`, `admit_loop_rows`; called at `scripts/stage2.py:19235` for these two stage kinds), on `origin/main` at `28bcc4735`.
- None of the texts these prompts are built from asks for that form (`focused_review_requirements`, `MECHANISM_ROW_INSTRUCTIONS`, `ANSWER_FORMAT`, the lens questions, the reviewer section of `prompts/04b-review-loop.md`); `MECHANISM_ROW_INSTRUCTIONS` even asks for "every affected place", which the seats write as prose.
- Effect, measured 2026-12-16 on the loop record of change night-status: 19 rows not admitted, all for "no file and line", 0 admitted, over two focused rounds; a real defect was among them (`research.md`, "Measured effect"). A round that admits nothing is reported as clean.

## Terms

- **Location sentence**: the text this change adds to the review requirements, stating the Where form the admission accepts.
- **Location example**: a backticked token in the location sentence that ends in a colon and decimal digits; the `path:line` placeholder and the `path::function` form are not location examples.

## Acceptance criteria

1. When the runner builds the prompt of a focused seat, the prompt carries the location sentence.
   *Refuted by:* a focused seat's prompt, as the runner sends it, without the location sentence.
2. When the runner builds the prompt of a focused run's free round, the prompt carries the location sentence.
   *Refuted by:* a free-round prompt of a focused run, as the runner sends it, without the location sentence.
3. The location sentence states four things: that the Where cell begins with a `path:line` location and further places may follow it; that line 0 names an item that is absent; that the form written literally as `path::function` is not a location; and that a row whose Where cell holds no `path:line` is not admitted. It carries at least two location examples, one with a line above 0 and one with line 0.
   *Refuted by:* a location sentence without one of the four statements, or without either location example.
4. Every location example of the location sentence is admitted with the path and line it shows, and a Where cell of the `path::function` form with a concrete path is refused for having no file and line.
   *Refuted by:* a location example the admission refuses or reads with another path or line, or a `path::function` cell the admission admits.
5. If the admission rule (`LOCATION`, `location_of`, `admit_rows`, `admit_loop_rows`) or the location sentence changes so that criterion 3 or criterion 4 no longer holds, a test that `make verify` runs goes red.
   *Refuted by:* `make verify` still green after one of these edits: `LOCATION` changed to refuse line 0 or to admit `path::function`; `admit_rows` changed to refuse line 0; the line-0 location example or the one with a line above 0 removed from the sentence.

## Non-goals

- The admission rule itself (`LOCATION`, `admit_rows`, `admit_loop_rows`) does not change.
- The asked-again call for a row without a location, which the maintainer chose on 2026-12-11 (bead notes), is a follow-up, not built here.
- A count of refused rows in the round line, and treating a round that admitted nothing but refused rows as not clean, are follow-ups.
- The legacy free swarm's prompt, the paid ladder's prompt, phase 6 and the spec review keep their texts: the runner does not judge their rows by `admit_loop_rows`.
- `prompts/04b-review-loop.md` is not edited (`human-written`); a proposed sentence goes to the maintainer.

## Protected areas

`prompts/`, `provenance.yaml`, `model-endpoints.yaml`, and the phase-6 route in `scripts/stage2.py` that change routes-without-codex rebuilds.

## Definition of Done

- `verify` green.
- Moved in the same pull request: none.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list for `prompts/`, `provenance.yaml` and `model-endpoints.yaml`, and by the diff of the two edited scripts: in `scripts/stage2.py` only `focused_review_requirements` changes, and in `scripts/stage2_review_lenses.py` only the location sentence is added beside `LOCATION`; phase 6 reads that diff.
- Bead: the pull request names `coding-harness-76os` and does not close it; the bead stays open for the asked-again path the maintainer chose on 2026-12-11.
- Special runs: none.

## Open decisions

[DETAIL] The examples are neutral paths (`scripts/example.py:42`, `docs/example.md:0`), not real lines. Reason: a real line drifts with every edit of the file it names.
[DETAIL] The sentence asks the reviewer to begin the Where cell with the location, though the admission reads the first `path:line` anywhere in the cell. Reason: beginning with it makes the first match the intended one; prose before it could hold an accidental match.

[DETAIL] S3-1: Reading A — the test pins each of the four statements of criterion 3 by its fixed words and both location examples, so a rewording of the sentence turns `make verify` red on purpose and is answered by changing the test with it.

[DETAIL] S3-2: Criteria 1 and 2 are held by tests of the prompt as the runner sends it, one per stage kind: `tests/test_stage2.py::test_focused_calls_keep_admission_and_leak_checks` (focused seat) and `::test_the_free_round_reads_the_whole_diff_without_lens_questions` (a focused run's free round) each assert the sentence in every sent prompt.
