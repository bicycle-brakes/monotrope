---
title: "Spec — where-cell-grammar"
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
tags: [spec, review-loop]
class: bounded
appetite: 5
adr_files: []
---

# Spec — where-cell-grammar

The review loop writes a row into the loop record only when the reader behind `triage` can read its Where cell, and `triage` reads that cell only for the one decision that uses it, so no lane stands for a hand edit of a Where cell (bead coding-harness-mwzv.19). Research: `research.md`. Decisions: `decisions.md`.

## Problem

Read on `origin/main` at `a751dbb79` (2026-12-18).

- Two readers judge one cell. The admission of the focused stages takes a row when a `path:line` stands anywhere in its Where cell (`scripts/stage2_review_lenses.py`, `LOCATION`, `location_of`, `admit_loop_rows`); the legacy stages take every parsed row. `triage` reads the same cell with the strict reader (`scripts/stage2.py`, `where_locations`, through `where_is_test_only`), which refuses every token that looks like a path and is not an exact tracked path (`research.md`, "The reported cause, checked").
- Reviewers write cells the first reader takes and the second refuses: places joined by ` / ` (rows L13-1 to L13-3 of change routes-without-codex, 2026-12-18, refusal read from the log of job `20261218T110625Z-972954`), a parenthesis around several places (row L2-2 of change setup-timeout-test-clock, 2026-12-17, from the bead), and others (`research.md`, the same section). The prompt has stated a form since pull request 588 (`LOCATION_SENTENCE`), but the form it states is the first reader's.
- `triage` reads the Where cell for every decision, although it uses the result only to refuse a plain `taken` on a test-only row. A rejection, a `taken — not a test` and a `taken — guard test` on a row with an unreadable cell are refused too.
- Each case stops the lane until the maintainer allows a hand edit of the loop record, which lies outside the repository.

## The four readers of the Where cell

`scripts/stage2.py` and `scripts/stage2_review_lenses.py` read the cell in four ways (`research.md`). This change brings the first under the second and leaves the other two alone.

- `LOCATION` with `location_of` (admission of the focused stages): stays as the extractor of a row's first `path:line` and as the rule "a row needs one". It no longer decides alone what enters the record: it only sees cells the strict reader has read.
- `where_locations` (the strict reader behind `triage`): unchanged, and from now on also the judge at intake.
- `where_named_tokens` with `repair_scope_locations` and `where_named_paths` (the repair scope and the held-path classification): unchanged. They never refuse, and they read a cell the strict reader has read as the same tracked paths.
- `where_places` (the breadth of a multi-place proof): unchanged, for the same reason.

## Terms

- **Strict reader**: the function `where_locations` of `scripts/stage2.py` with the tracked files (`git ls-files`) of the worktree the loop runs in. Its spellings are the boundary of 2026-11-10 (archived change triage-verb) and do not change here.
- **Normalisation**: a fixed rewriting of a Where cell in code, with no model call, in two steps in this order: first every backtick is removed; then, in the result, every slash that stands alone, with whitespace or the cell's edge on each side, is replaced by a comma. Nothing else in the cell changes. A file whose path holds a backtick cannot be named in a Where cell.
- **Readable**: a Where cell is readable exactly when the strict reader reads its normalised form without refusing. Nothing else decides it. So a cell without any place is readable when none of its words looks like a path to the strict reader (an empty cell, `the retry path`), and not readable otherwise (`the read/write path`, `see e.g. here`).
- **Intake**: the step in which the review loop takes a member's answer as rows for the loop record. Every answer passes it, in every stage kind (focused seat, a focused run's free round, the legacy free swarm, the paid swarm, a ladder rung) and from every call (a first call, the second call after a malformed answer, a replacement, a substitute, each chunk of a chunked seat), and so does a saved answer that a resumed round replays.
- **Location sentence**: the text in `scripts/stage2_review_lenses.py` that tells a reviewer how to write the Where cell: today's `LOCATION_SENTENCE` without its closing clause.
- **Admission sentence**: a second sentence of its own, made from that closing clause: a row whose Where cell holds no `path:line` is not admitted.
- **Stages with the admission**: the stage kinds for which the review loop runs `admit_loop_rows`: `focused` and `free-round`, and no other (`scripts/stage2.py`, `review_loop`, read at `a751dbb79`).
- **Loop prompt**: a prompt the runner builds for a review-loop member, in any stage kind, the second call after a malformed answer included. The phase-6 prompt and the spec-review prompt are not loop prompts.

## Acceptance criteria

1. When a round is written into the loop record, the Where cell of every row it writes is readable as stored: the strict reader reads the stored cell without refusing.
   *Refuted by:* a round whose record holds a row with the cell `a.py:1 / a.py:2`, with a parenthesis glued to a place, or with a path the worktree does not track, for a member of any stage kind.
   *Basis:* bead coding-harness-mwzv.19, point 1.
2. When an answer at intake holds at least one row whose Where cell is not readable, the whole answer is a malformed answer: none of its rows is numbered or written, and everything the runner does today with a malformed answer happens with it, unchanged: the member that today gets one second call gets it (checked, audited, under the round's one deadline, a chunked seat on every chunk, both answers quoted in the record); where today no second call starts (the round's deadline has passed, or the answer is a focused or free-round substitute's), none starts, and the member fails as today.
   *Refuted by:* such an answer whose readable rows are written while the unreadable one is dropped; a third call to one member; a second call that is not audited; a record that lacks the first answer's quote although a second call ran; a substitute of a focused round called twice.
   *Basis:* bead coding-harness-mwzv.19, point 1; the maintainer's answer of 2026-10-24 in the notes of bead coding-harness-70rw.
3. When a second call follows an answer with an unreadable Where cell, its prompt carries, after the prompt of the first call: the format reminder; for each row with an unreadable cell, that Where cell as the reviewer wrote it and the first token of its normalised form that the strict reader refused; the location sentence; and the answer format. A chunked seat gets the same addition on every chunk's prompt.
   *Refuted by:* a second prompt that only says the answer was not in the required format; one that quotes no cell or no token; one without the location sentence; one without the answer format; a chunk of a chunked seat asked again without the addition.
4. If the answer to the second call again holds a row whose Where cell is not readable, the member fails as after any second malformed answer: no row of the member is written, the record keeps both answers as quotes that are not rows, the member is not called again, and the round's existing rules for a failed member (replacement in the paid swarm, substitute in a focused or free round, the round's failure when no member answered) apply unchanged.
   *Refuted by:* a row of that member in the record; any further call to that member in the round; a round counted as answered by that member.
   *Basis:* the maintainer's answer of 2026-10-24 in the notes of bead coding-harness-70rw.
5. When a resumed round finds a saved answer with a row whose Where cell is not readable, it does not replay that answer: the answer leaves the run's saved answers, the round's notes (where the `Resumed:` note stands) gain one line per such answer that names the model, the model that the saved answer seated is called on its prompt like a seat without a saved answer, and the other saved answers of the round are replayed as today.
   *Refuted by:* a resumed round that writes such a row; one that fails without calling the model; one that discards a readable saved answer with it; a round record without the line; the same answer found again by a later resume.
6. When intake reads a Where cell, it normalises the cell first, and the normalised cell is what the readable check, the admission of the focused stages and the loop record see. Every other cell of the row is stored as the runner reads the row today: this change adds no rewriting of any other cell, and the runner's own numbering of the ID and its folding of a row with more than six cells into the Finding stay as they are. No model is called for the normalisation.
   *Refuted by:* the answer cell `` `scripts/a.py`:12 / scripts/b.py:3 `` (both files tracked) asked again instead of stored as `scripts/a.py:12 , scripts/b.py:3`; the cell `` `scripts/a.py:1` `/` `scripts/b.py:2` `` asked again; a stored cell that still holds a backtick or a lone slash; a normalisation that changes anything but backticks and lone slashes, for example one that removes a parenthesis or changes a word, a path without a backtick or a line number; a stored row whose Finding or Origin cell differs from what the runner stores for the same answer row today; a changed numbering or folding.
   *Basis:* bead coding-harness-mwzv.19, point 2; decisions.md#Q-3.
7. The admission of the focused stages keeps its rule and its reasons: a row whose cell is readable but holds no `path:line` is left out with the reason it gets today, its answer is not asked again for that, and the MINOR cap holds.
   *Refuted by:* a focused answer whose only row has the cell `the retry path` asked again, or that row written; a changed reason text; the cap no longer applied.
8. When `triage` records `rejected`, `taken — not a test` or `taken — guard test`, it does not read the row's Where cell: the decision is written whatever the cell holds, and every other refusal of `triage` stands. For a plain `taken` it reads the cell with the strict reader as today and refuses an unreadable cell and a test-only row as today.
   *Refuted by:* `triage <change> 'L1-1=rejected' '<reason>'` or `'L1-1=taken — not a test'` refused with "unrecognised Where location" on a row whose cell is `a.py:1 / a.py:2`; the same row accepted for a plain `taken`; a plain `taken` accepted on a test-only row; a rejection written on a `fixed` row; one of the ten spellings removed from the test or no longer refused for a plain `taken`; no test that records the three other decisions on an unrecognised token.
   The test of the spellings moves with it: `tests/test_stage2.py::test_triage_refuses_unrecognised_path_spellings_without_prefix_matching` keeps its ten spellings and asserts the refusal (exit 2, the record unchanged) for a plain `taken` only, and one further test asserts that `rejected`, `taken — not a test` and `taken — guard test` are each recorded with exit 0 on a row whose cell holds an unrecognised token.
   *Basis:* decisions.md#Q-1, decisions.md#Q-2.
9. Every loop prompt carries the location sentence, and the sentence allows no form the strict reader refuses. It states at least: the cell begins with `path:line`; a path is the exact path of a file that git tracks, written from the repository root, so a file not yet added, a deleted file and a directory cannot be named; further places follow after a comma, each a path with an optional `:line`, `:line-line`, `#L<line>` or `#L<line>-L<line>`; the cell holds places only, no sentence, no bracket or parenthesis, no section or function name; line 0 names an item that is absent from a tracked file; and an answer with a Where cell that cannot be read is asked again. It keeps its statement of the characters a path cannot hold and at least one example with a line above 0 and one with line 0. The sentence may forbid a form the strict reader tolerates. The location sentence does not say that a row without a `path:line` is not admitted: that is the admission sentence, which follows the location sentence in every loop prompt of a stage with the admission and stands in no loop prompt of another stage kind. The fixed-wording tests of pull request 588 (`tests/test_stage2_review_lenses.py`, the tests that read `LOCATION_SENTENCE`) hold the two sentences together as they held the one: the full text of each, the list of characters a path cannot hold against `LOCATION`, both kinds of example, and the examples admitted as written. The phase-6 answer format and the spec-review answer format carry neither sentence.
   *Refuted by:* a loop prompt of any stage kind without the sentence; a sentence without one of the statements or without the two examples; a sentence that offers a form the strict reader refuses, such as places joined by a slash; a prompt of the legacy free swarm, the paid swarm or a ladder rung that says a row without `path:line` is not admitted; a focused seat prompt or a focused run's free-round prompt without the admission sentence; a changed word of either sentence with every test green; either sentence inside `ANSWER_FORMAT`, the phase-6 prompt or the spec-review prompt.
   *Basis:* bead coding-harness-mwzv.19, point 4; decisions.md#Q-4.
10. A test that `make verify` runs holds sentence, intake and `triage` to the strict reader, in a test repository that tracks the paths of the sentence's examples and the files the cells name. In this criterion "intake passes a cell" means that an answer whose one row carries the cell is not a malformed answer; whether the focused admission then writes the row is criterion 7's. The test holds three things. Every example location of the sentence passes intake and is read by the strict reader. For a fixed list of cells, intake passes a cell exactly when the strict reader reads its normalised form; the list holds at least: places joined by ` / `, a parenthesis around several places, tracked places joined by commas, one place in parentheses, a Markdown link to a place, a place with a `#L<line>` suffix, a cell with an untracked path, a cell of words that hold no slash and no dot, and a cell of words that hold a slash. And `triage` follows the same reader on stored cells: a plain `taken` is not refused for its location on any cell of the list as intake stores it, and is refused on a record row whose stored cell the strict reader refuses, while `rejected` on that row is written.
    *Refuted by:* `where_locations` changed to refuse or to read another spelling while intake keeps its old verdict and the test stays green; a second pattern at intake that makes an answer malformed for a cell the strict reader reads, with the test green; a `triage` that no longer reads the cell for a plain `taken`, with the test green; an example of the sentence that the strict reader refuses in the test repository.
    *Basis:* bead coding-harness-mwzv.19, point 4.
11. The workflow document says what holds: the paragraph of `docs/WORKFLOW.md` §4 on a malformed answer names an unreadable Where cell beside the missing six-cell row and says that backticks and lone slashes are normalised in code; the `triage` entry of its verb list and the triage row of its routing table say that only a plain `taken` reads the Where cell.
    *Refuted by:* `docs/WORKFLOW.md` still describing a malformed answer only as one without a six-cell row, or still implying that every decision reads the Where cell.

## Non-goals

- The strict reader does not change: its spellings, its refusal text and its tracked set stay (boundary of 2026-11-10). It is not made tolerant of separators; records written before this change keep their cells. No recorded row waits for this: rows L13-1 to L13-3 were corrected by hand on 2026-12-18.
- No command corrects a Where cell in an existing loop record. A plain `taken` on a row with an unreadable cell in a record written before this change still needs the hand edit; after this change no new row needs one.
- A place in a file the worktree does not track (a new file not yet added, a deleted file, a directory) is not readable, at intake as for `triage` today. Named limit: a reviewer who correctly names such a place is asked again and told the token.
- A bare file name without its directory (`stage2.py:12`) stays unreadable and is asked again; resolving it is bead coding-harness-3ha6.
- The asked-again call for a readable row without a `path:line` (maintainer, 2026-12-11, bead coding-harness-76os) and a count of left-out rows in the round line stay follow-ups.
- A focused or free-round substitute gets no second call, as today.
- Brackets, parentheses, prose with a slash or a dot, and any separator other than the lone slash are not normalised.
- Locations as validated structured data instead of a text cell: bead coding-harness-k7tv, a later step.
- The Origin cell: change origin-cell-form (bead coding-harness-mwzv.14) owns it.
- Phase-6 rows and spec-review rows: their Where cells are not loop rows and are not checked.
- `prompts/04b-review-loop.md` is not edited (`human-written`); a matching sentence for it goes to the maintainer as proposed text in the pull request body.

## Protected areas

- `prompts/`, `templates/`, `provenance.yaml`, `model-endpoints.yaml`, `docs/adr/`, `AGENTS.md`: held or decided by a person; nothing here needs them.
- The body of `where_locations` and the tests of its spellings: the maintainer's boundary. One split, decided by the maintainer (decisions.md#Q-2): in `test_triage_refuses_unrecognised_path_spellings_without_prefix_matching` the list of ten spellings and the refusal it asserts are protected; its decision parameter is narrowed to the plain `taken` (criterion 8). The readers `where_named_tokens`, `where_named_paths`, `repair_scope_locations` and `where_places`: not this change's.
- `ANSWER_FORMAT` and the Origin refusals in `scripts/stage2.py`: change origin-cell-form edits them.
- The phase-6 and spec-review routes in `scripts/stage2.py`: change routes-without-codex rebuilds the phase-6 route (its piece 1c edits the phase-6 history readers).
- Loop records of other changes: nothing is backfilled or edited.
- Shared with change origin-cell-form, to be merged with care in whichever order the two land: the function `triage` (it adds `--origin`; this change moves the reading of the Where cell under the plain `taken`), the triage tests in `tests/test_stage2.py`, and the `triage` entry of the verb list in `docs/WORKFLOW.md` §4. The loop prompt builders (`focused_review_requirements`, `free_round_prompt`, `loop_round_prompt`, the seat prompt inside `review_loop`) change only here; that change reaches them through `ANSWER_FORMAT` alone.

## Definition of Done

- `verify` green.
- Moved in the same pull request: `docs/WORKFLOW.md` (the malformed-answer paragraph of §4, the `triage` entry of the verb list, the triage row of the routing table).
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request body carries the proposed text for `prompts/04b-review-loop.md` and names the limit for untracked paths.
- Bead: the pull request closes `coding-harness-mwzv.19`, and its last commit carries the trailer `Closes-Bead: coding-harness-mwzv.19`.
- Special runs: none; the tests use local model stand-ins.

## Open decisions

None open. The maintainer's answers stand in `decisions.md#Q-1` (only a plain `taken` reads the Where cell), `decisions.md#Q-2` (the test of the ten spellings is narrowed to the plain `taken`), `decisions.md#Q-3` (the other cells are stored as the runner reads them today) and `decisions.md#Q-4` (the admission clause becomes a second sentence for the stages with the admission).

[DETAIL] The normalised cell is stored, and the strict reader stays as it is. Reason: the bead says "at intake", and `triage` then accepts nothing it refused before (`decisions.md`, "Decided by the agent").
[DETAIL] A second unreadable answer fails the member; the member's readable rows are not kept. Reason: the settled rule for a malformed answer (bead coding-harness-70rw), and a round must not count clean after a finding was left out for its form.
[DETAIL] The second prompt quotes the reviewer's Where cell, not a row ID, and one refused token per row. Reason: the reviewer's ID cell may be empty or repeated and the runner numbers rows only when it writes them; the strict reader stops at its first refusal, and the quoted cell shows the reviewer the rest.
[DETAIL] The sentence's examples stay placeholders that this repository does not track, and the test tracks them in its own repository. Reason: a real file name in every prompt would draw reviewers to that file.
[DETAIL] Criteria 3, 5 and 7 rest on the agent's choices and carry no Basis line for that reason; each stands with its reason in `decisions.md`, "Decided by the agent".

[DETAIL] R2-8: the scripted review-loop answers of the tests name a path their test repository tracks: the shared stub `rows()` and the inline loop answers write `plans/changes/demo/spec.md:<n>` instead of the bare `spec.md:<n>`, no root `spec.md` is added to the test world and no loop-only stub is made; measured on `a751dbb79`, 149 of the 210 tests that hand the loop an answer (346 of 486 answers) carry a cell the strict reader refuses, so the appetite in the header is 5 hours instead of 3.
[DETAIL] R2-2: for an area inside a file this change edits, "untouched" is shown by the pull request's diff, which has no changed line inside `where_locations`, `where_named_tokens`, `where_named_paths`, `repair_scope_locations`, `where_places`, `ANSWER_FORMAT`, the Origin refusals or the phase-6 and spec-review routes; the file list shows it for the areas that are whole paths.
[DETAIL] R2-4: the cell is normalised once, before anything in the round reads it, so the run's row evidence (`source_row`, its `file` and `line`) and the round statement for a row that is not admitted see the normalised cell as the record does.
[DETAIL] R2-5: only a refusal that names a token makes a cell unreadable; when the tracked files cannot be read (git fails), intake judges no answer, and the round stops as any `Refused` stops it today, with nothing written and no second call.
[DETAIL] R2-6: Q-1 is answered as recommended (2026-12-18), so the opening sentence, the last clause of criterion 10 and criterion 11 stand as written and no longer depend on an open answer.
[DETAIL] R3-1: the location sentence states the consequence without promising a call: it says that an answer with a Where cell that cannot be read is not accepted, in place of "is asked again" in criterion 9; that holds in every loop prompt, for a seat, a substitute, the second call and after the deadline alike.
[DETAIL] R3-2: the maintainer answered reading B (decisions.md#Q-5): the `Resumed:` note of a resumed round names only the saved answers that are replayed and is not written when none is left, and each dropped answer gets its own line naming the model, so the record never says of one model that it was not called again and that it was.
