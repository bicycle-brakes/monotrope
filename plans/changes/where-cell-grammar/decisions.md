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
answer:
answered_by:
status: open
context: |
  Topic: whether the decision command `triage` may record `rejected`, `taken — not a test` and `taken — guard test` on a review-loop row without reading the row's Where cell (the cell that names the files and lines a finding is about).
  Intention: bead coding-harness-mwzv.19 asks for the rejection as its third point, and the reading serves only the plain `taken`; on 2026-12-18 three rejections of change routes-without-codex (rows L13-1 to L13-3) were refused because the reviewer had joined the places with a slash, and the lane stood until a hand edit of the loop record was allowed.
  Today: `triage` reads the Where cell for every decision and refuses when a token looks like a path but is not an exact tracked path. That is the boundary the maintainer set on 2026-11-10 (archived change triage-verb): triage does not guess, the location is corrected by hand first. The reading is only used for one thing: refusing a plain `taken` on a row that names test files only.
  Repository change: in `scripts/stage2.py` the command reads the Where cell only for a plain `taken`; the three other decisions are written whatever the cell holds. The test that holds "an unrecognised token refuses every decision" changes to "refuses a plain taken", and the `triage` entry of `docs/WORKFLOW.md` §4 says so.
  Architecture change: none. The strict reader and its four spellings stay as they are; the boundary of 2026-11-10 keeps holding for the plain `taken`, the one decision that uses the reading.
  Options shown: (recommended) only a plain `taken` reads the cell, downside a rejected row or a row taken as `not a test` or as a guard test may keep a Where cell nobody ever corrected, in the loop record and later in `findings.md`, and the strict reader's refusal text still says "after correcting the location" for test-only work; (1) only `rejected` skips the reading, as the bead words it, downside `taken — not a test` and `taken — guard test` on a row with an unreadable cell in a record written before this change still need a hand edit; (2) keep the refusal for every decision, downside the same hand edit for rejections too.

The record stays open; one part is answered.

Partial answer of the maintainer, 2026-12-18, relayed by the orchestrating session from an analysis he sent as his answer, verbatim: "Und zu der erwähnten Frage aus coding-harness-mwzv.19: „Ob triage beim Ablehnen die Ortsangabe gar nicht mehr liest“ → klares Ja, genau das löst die L13-1..L13-3-Blockade sauber." In English: to the question whether `triage`, when it rejects, no longer reads the location at all, a clear yes; exactly that resolves the blockage of rows L13-1 to L13-3 cleanly.

Settled by it: `rejected` is recorded without reading the Where cell (the part options "recommended" and 1 share; option 2 is declined). Still open: whether `taken — not a test` and `taken — guard test` skip the reading too (recommended) or keep it (option 1); the orchestrating session asks the maintainer next. The record becomes `answered`, with its decision statement, when that part is answered. Until then the spec stands on the recommendation (criterion 8, and with it the last clause of criterion 10, criterion 11 and the opening sentence, Opus row R2-6) and changes with the other answer.

## Decided by the agent

[DETAIL] Class `bounded`: the change makes an existing flow (answer intake, the format retry, `triage`) apply a rule the repository already has, the strict reader; it adds no verb, no option and no record field. Appetite 3 hours of phase 4, repairs included: one check at intake, a small normaliser, one branch in `triage`, the sentence and their tests.

[DETAIL] What happens after the second unreadable answer is not a new decision. The bead asks that an unreadable Where cell count as a malformed answer; the maintainer's answer of 2026-10-24 (notes of bead coding-harness-70rw) settles what a malformed answer costs: one second call with the format reminder, both answers recorded, and a second malformed answer fails the member as before. The alternative, keeping the member's other rows and leaving only the unreadable row out, would let a round count clean although a finding was left out for its form, the fault bead coding-harness-76os describes.

[DETAIL] The normalisation happens at intake and its result is what the loop record keeps; the strict reader behind `triage` is not made more tolerant. Reason: the bead says "at intake, before the strict read", and the boundary of 2026-11-10 (triage does not guess) then stays untouched. The other reading, teaching the strict reader itself to skip the separators, would also make records written before this change readable, but it changes what `triage` accepts, which is the maintainer's boundary.

[DETAIL] The normalisation changes two things and nothing else: every backtick is removed, and then a slash that stands alone, with whitespace or the cell's edge on each side, becomes a comma. Commas and semicolons already separate places for the strict reader and need nothing. Brackets or parentheses around places, prose with a slash or a dot, and a place the repository does not track are not normalised: they are asked again. Reason: each further rule would be a guess about what the reviewer meant, and the second call costs one request.

[DETAIL] The round writes no note when the normalisation changed a cell. Reason: it removes backticks and replaces a lone slash, never a path, a line or a word, and a note on nearly every row would bury the round's other statements.

[DETAIL] The check applies to every review-loop stage kind and to a saved answer that a resumed round replays, not only to the focused stages. Reason: `triage` reads every loop row, whichever stage wrote it; a saved answer bypasses the call path.

[DETAIL] The location sentence goes to every review-loop prompt, the legacy free swarm and a legacy paid round included, but not into `ANSWER_FORMAT`. Reason: a seat that is judged by a form must be told the form before its first answer; `ANSWER_FORMAT` also feeds phase 6 and the spec review, whose Where cells name sections and criteria and are not loop rows. Change review-loop-where-form left the legacy prompts alone because the runner did not judge their rows; with this change it does.

[DETAIL] The admission rule of the focused stages stays: a row needs a `path:line`, and the MINOR cap holds. It runs after the readable check, on the normalised cell. A row that is readable but has no `path:line` is still left out with its reason and not asked again; that asked-again call (maintainer, 2026-12-11, bead coding-harness-76os) remains its own follow-up.

[DETAIL] The spec follows the wider recommendation of Q-1: only a plain `taken` reads the Where cell. Reason: `triage` uses the reading for nothing but the test-only refusal of a plain `taken` (read at `origin/main` `a751dbb79`, also by the orchestrating session), and repair reads the cell through readers that never refuse. The bead names only the rejection; that narrower form is option 1 of Q-1.

[DETAIL] A place in a file `git ls-files` does not list (a new file not yet added, a deleted file, a directory) is unreadable at intake as it is for `triage` today. Reason: one grammar means the same reader with the same tracked set; widening it for intake alone would bring the second grammar back. The second call tells the reviewer which token was refused. The limit is named in the spec.

[DETAIL] Who gets a second call stays as it is. A focused or free-round substitute is tried once today and moves on to the next substitute after a malformed answer; a round whose deadline has passed starts no second call. Both hold for an unreadable Where cell too (first-round rows F1-8, F1-9, F2-1, F3-1). Reason: the change makes one more fault count as malformed and changes nothing about what a malformed answer costs.

[DETAIL] The second prompt quotes each unreadable Where cell as the reviewer wrote it and the first token the strict reader refused, and names no row ID (rows F1-2, F1-3, F2-5, F4-5). Reason: the reviewer's ID cell may be empty or repeated, the runner numbers a row only when it writes it, and the strict reader stops at its first refusal.

[DETAIL] An unreadable saved answer is dropped from the run's saved answers, with one note line per answer, and the model it seated is called fresh; readable saved answers are replayed (rows F1-4, F1-10, F2-3, F4-3). Reason: the case arises only for answers saved before this change, and the shortest safe rule is to treat the seat as not answered.

[DETAIL] Readable means exactly what the strict reader says of the normalised cell; the words "plain words" of the first draft are gone (rows F1-1, F3-2, F4-2). The normalisation removes backticks first and replaces lone slashes second (rows F1-11, F4-1, F5-3); a path with a backtick cannot be named, as the location sentence has said since pull request 588 (row F1-7).

[DETAIL] The location sentence may forbid a form the strict reader tolerates (one place in parentheses, a Markdown link) and must not offer one it refuses; it says that only tracked files can be named (rows F1-6, F2-7). Its examples stay placeholders that this repository does not track, and the test tracks them in its own repository (row F5-2). Reason: one simple rule is easier for a model to follow than the reader's full tolerance, and a real file name in every prompt would draw reviewers to that file.

[DETAIL] Of the four readers of the Where cell, the change brings the admission (`LOCATION`) under the strict reader (`where_locations`) and leaves the two readers of repair (`where_named_tokens` with `repair_scope_locations`, and `where_places`) alone (spec, "The four readers of the Where cell"). Reason: those two never refuse and stop no lane; one structured location record for all four is bead coding-harness-k7tv.

[DETAIL] The asked-again call for a row without a `path:line` (bead coding-harness-76os) is not folded in. Reason: on 2026-12-11 and 2026-12-14 most rows of some rounds had no `path:line` (bead notes: 20 of 23 in one change); counted as malformed with the settled rule, a second such answer would fail the seat, which is a different trade and deserves its own look. This change leaves the hook: the same check and the same second call.

[DETAIL] Opus row R2-8, the orchestrating side's choice: the tests' scripted loop answers name a tracked path, `plans/changes/demo/spec.md:<n>`, in the shared stub `rows()` (`tests/test_stage2.py`) and in the inline loop answers. Measured on 2026-12-18 at `a751dbb79` with a measurement-only pytest plugin around `parse_rows` inside `run_swarm` (3299 tests passed, nothing changed): 210 tests hand the review loop at least one answer, 149 of them (138 in `tests/test_stage2.py`, 11 in `tests/test_stage2_terms_expiry.py`) at least one whose Where cell the strict reader refuses; 346 of 486 answers. Reason for this path: the test world already tracks it, a path in the change folder is no place for the repair's proof breadth and lies inside the repair scope anyway, so the tests after the loop keep their meaning, and assertions that look for `spec.md:` still match. A root `spec.md` in the test world would add a tracked file to every test repository; a loop-only stub would be a second stub. The appetite rises from 3 to 5 hours: one stub line reaches most of the 149 tests, the inline answers and the assertions on exact cells are edited by hand.

[DETAIL] Opus row R2-2, the orchestrating side's choice: protected functions and constants inside `scripts/stage2.py` are shown untouched by the diff, not by the file list. Reason: the file list cannot fail for them.

[DETAIL] Opus row R2-4, the orchestrating side's choice: one normalisation before every reader of the round, the row evidence and the not-admitted statement included. Reason: a row admitted to the record with evidence that carries no file and no line would be a third reading of one cell.

[DETAIL] Opus row R2-5, the orchestrating side's choice: a git failure is not an unreadable cell; the round stops as with any `Refused` today. Reason: asking every member again for a fault of the checkout would spend calls and fail every seat.

Opus rows R2-1, R2-3 and R2-7 (`[AMBIGUITY]`) and R2-6 (depends on Q-1) wait for the maintainer.
