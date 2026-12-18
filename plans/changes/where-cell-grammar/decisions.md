---
title: "Decisions — where-cell-grammar"
status: draft
implementation_status: none
date: 2026-12-18
last_reviewed: 2026-12-18
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-mwzv.19
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — where-cell-grammar

## Q-1 · May triage record a decision other than a plain taken without reading the Where cell

asked: 2026-12-18
answer: "1 (Ja, einengen) – die 10 Schreibweisen bleiben für einfaches taken auf exit 2 geschützt; dazu ein kompakter Gegentest, dass rejected, taken — not a test und taken — guard test trotz unerkanntem Token mit exit 0 buchen." (pasted text the maintainer sent as his answer, verbatim; relayed by the orchestrating session, which put Q-1 as its own question in the same message as the question on Opus row R2-1 and reads the Q-1 part from this sentence)
answered_by: maintainer
status: answered
context: |
  Topic: whether the decision command `triage` may record `rejected`, `taken — not a test` and `taken — guard test` on a review-loop row without reading the row's Where cell (the cell that names the files and lines a finding is about).
  Intention: bead coding-harness-mwzv.19 asks for the rejection as its third point, and the reading serves only the plain `taken`; on 2026-12-18 three rejections of change routes-without-codex (rows L13-1 to L13-3) were refused because the reviewer had joined the places with a slash, and the lane stood until a hand edit of the loop record was allowed.
  Today: `triage` reads the Where cell for every decision and refuses when a token looks like a path but is not an exact tracked path. That is the boundary the maintainer set on 2026-11-10 (archived change triage-verb): triage does not guess, the location is corrected by hand first. The reading is only used for one thing: refusing a plain `taken` on a row that names test files only.
  Repository change: in `scripts/stage2.py` the command reads the Where cell only for a plain `taken`; the three other decisions are written whatever the cell holds. The test that holds "an unrecognised token refuses every decision" changes to "refuses a plain taken", and the `triage` entry of `docs/WORKFLOW.md` §4 says so.
  Architecture change: none. The strict reader and its four spellings stay as they are; the boundary of 2026-11-10 keeps holding for the plain `taken`, the one decision that uses the reading.
  Options shown: (recommended) only a plain `taken` reads the cell, downside a rejected row or a row taken as `not a test` or as a guard test may keep a Where cell nobody ever corrected, in the loop record and later in `findings.md`, and the strict reader's refusal text still says "after correcting the location" for test-only work; (1) only `rejected` skips the reading, as the bead words it, downside `taken — not a test` and `taken — guard test` on a row with an unreadable cell in a record written before this change still need a hand edit; (2) keep the refusal for every decision, downside the same hand edit for rejections too.

In the context of a decision command that reads a loop row's Where cell for every decision and refuses a token it cannot recognise, facing rejections and test-only decisions that stood until the loop record was edited by hand, we decided that `triage` reads the Where cell only for a plain `taken` and records `rejected`, `taken — not a test` and `taken — guard test` whatever the cell holds, to achieve that a decision which uses no location never waits for a correction of one, accepting that such a row can keep a location nobody ever corrected, in the loop record and later in `findings.md`. — 2026-12-18

The downside was shown to the maintainer with the question, in the orchestrating session's words: "Eine solche Zeile kann eine nie korrigierte Ortsangabe behalten" (such a row can keep a location that was never corrected), in the loop record and later in `findings.md`. The context above is this change's draft of the question; the wording the maintainer saw was the orchestrating session's and is not in this file.

Earlier the same day the maintainer had answered the part about the rejection, relayed by the orchestrating session from an analysis he sent as his answer, verbatim: "Und zu der erwähnten Frage aus coding-harness-mwzv.19: „Ob triage beim Ablehnen die Ortsangabe gar nicht mehr liest“ → klares Ja, genau das löst die L13-1..L13-3-Blockade sauber." In English: to the question whether `triage`, when it rejects, no longer reads the location at all, a clear yes; exactly that resolves the blockage of rows L13-1 to L13-3 cleanly.

## Q-2 · Ambiguity R2-1

asked: 2026-12-18
answer: "1 (Ja, einengen) – die 10 Schreibweisen bleiben für einfaches taken auf exit 2 geschützt; dazu ein kompakter Gegentest, dass rejected, taken — not a test und taken — guard test trotz unerkanntem Token mit exit 0 buchen." (pasted text the maintainer sent as his answer, verbatim; relayed by the orchestrating session)
answered_by: maintainer
status: answered
context: |
  Topic: whether a test that the spec lists as protected may change: `test_triage_refuses_unrecognised_path_spellings_without_prefix_matching` in `tests/test_stage2.py`, which holds the ten spellings the strict reader of the Where cell must refuse.
  Intention: Opus row R2-1 of the spec review (2026-12-18) showed that the spec protects "the tests of its spellings" while its criterion 8 makes that very test fail: the test runs every spelling against every decision and expects a refusal each time.
  Today: the test asserts exit 2 for each of the ten spellings with each of the four decisions (`taken`, `rejected`, `taken — not a test`, `taken — guard test`).
  Repository change: Reading B, option 1 of the question: the test keeps its ten spellings and asserts the refusal for a plain `taken` only; one compact counter-test asserts that the three other decisions are recorded with exit 0 although the cell holds an unrecognised token. Reading A would have kept the test whole, so that criterion 8 could not be built.
  Architecture change: none; the strict reader and its spellings stay.
  The question's wording and its options were the orchestrating session's; this context is written from Opus row R2-1 and the relayed answer.

In the context of a spec that protects the tests of the strict reader's spellings, facing a criterion that lets three of the four decisions be recorded without reading the Where cell, we decided that the test of the ten spellings is narrowed to the plain `taken`, where each spelling still refuses with exit 2, and that one compact counter-test holds that `rejected`, `taken — not a test` and `taken — guard test` are recorded with exit 0 despite an unrecognised token, to achieve that the boundary of the spellings stays tested where it applies and the new rule is tested where it does not, accepting that a test inside a protected area changes its decision parameter. — 2026-12-18

The clause after "accepting" restates what the answer itself does to the test; the orchestrating session relayed no separate downside for this question.


[DETAIL] Opus row R2-6: with Q-1 answered as recommended, the opening sentence, the last clause of criterion 10 and criterion 11 stand as written; the spec's Open decisions no longer call anything open on Q-1.
