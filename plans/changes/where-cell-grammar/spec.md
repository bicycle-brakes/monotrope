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
appetite: 3
adr_files: []
---

# Spec — where-cell-grammar

The review loop writes a row into the loop record only when the reader behind `triage` can read its Where cell, and a rejection is recorded without reading that cell, so no lane stands for a hand edit of a Where cell (bead coding-harness-mwzv.19). Research: `research.md`. Decisions: `decisions.md`.

## Problem

Read on `origin/main` at `a751dbb79` (2026-12-18).

- Two readers judge one cell. The admission of the focused stages takes a row when a `path:line` stands anywhere in its Where cell (`scripts/stage2_review_lenses.py`, `LOCATION`, `location_of`, `admit_loop_rows`); the legacy stages take every parsed row. `triage` reads the same cell with the strict reader (`scripts/stage2.py`, `where_locations`, through `where_is_test_only`), which refuses every token that looks like a path and is not an exact tracked path (`research.md`, "The reported cause, checked").
- Reviewers write cells the first reader takes and the second refuses: places joined by ` / ` (rows L13-1 to L13-3 of change routes-without-codex, 2026-12-18, refusal read from the log of job `20261218T110625Z-972954`), a parenthesis around several places (row L2-2 of change setup-timeout-test-clock, 2026-12-17, from the bead), and others (`research.md`, the same section). The prompt has stated a form since pull request 588 (`LOCATION_SENTENCE`), but the form it states is the first reader's.
- `triage` reads the Where cell for every decision, although it uses the result only to refuse a plain `taken` on a test-only row. A rejection of a row with an unreadable cell is refused too.
- Each case stops the lane until the maintainer allows a hand edit of the loop record, which lies outside the repository.

## Terms

- **Strict reader**: the function `where_locations` of `scripts/stage2.py` with the tracked files of the worktree the loop runs in. Its spellings are the boundary of 2026-11-10 (archived change triage-verb) and do not change here.
- **Normalisation**: a fixed rewriting of a Where cell in code, with no model call: every backtick is removed, and every slash that stands alone, with whitespace or the cell's edge on both sides, is replaced by a comma. Nothing else in the cell changes.
- **Readable**: a Where cell is readable when the strict reader reads its normalised form without refusing. A cell without any place (empty, or plain words) is readable.
- **Intake**: the step in which the review loop accepts a member's answer as rows for the loop record. It covers every stage kind (focused seat, a focused run's free round, the legacy free swarm, the paid swarm, a ladder rung), every caller (a first call, a second call after a malformed answer, a replacement, a substitute, a chunked seat) and a saved answer that a resumed round replays.
- **Location sentence**: the text of `LOCATION_SENTENCE` (`scripts/stage2_review_lenses.py`) that tells a reviewer how to write the Where cell.
- **Loop prompt**: a prompt the runner builds for a review-loop member, in any stage kind, the second call after a malformed answer included. The phase-6 prompt and the spec-review prompt are not loop prompts.

## Acceptance criteria

1. When a round is written into the loop record, the Where cell of every row it writes is readable as stored: the strict reader reads the stored cell without refusing.
   *Refuted by:* a round whose record holds a row with the cell `a.py:1 / a.py:2`, with a parenthesis glued to a place, or with a path the worktree does not track, for a member of any stage kind.
   *Basis:* bead coding-harness-mwzv.19, point 1.
2. When a member's answer holds at least one row whose Where cell is not readable, intake treats the whole answer as a malformed answer: none of its rows is numbered or written, and the member is asked once more under the rules of the existing format retry (one second call, checked and audited, under the round's one deadline, a chunked seat on every chunk, both answers kept in the record).
   *Refuted by:* such an answer whose readable rows are written while the unreadable one is dropped; a third call to the same member; a second call that is not audited; a record that lacks the first answer's quote.
   *Basis:* bead coding-harness-mwzv.19, point 1; the maintainer's answer of 2026-10-24 in the notes of bead coding-harness-70rw.
3. When the second call follows an answer with an unreadable Where cell, its prompt carries, after the member's own prompt: the format reminder, for each unreadable row the row's own ID and the token the strict reader refused, the location sentence, and the answer format.
   *Refuted by:* a second prompt that only says the answer was not in the required format; one that names no row or no token; one without the location sentence.
4. If the second answer again holds a row whose Where cell is not readable, the member fails as after any second malformed answer: no row of the member is written, the record keeps both answers as quotes that are not rows, and the round's existing rules for a failed member (replacement in the paid swarm, substitute in a focused or free round, the round's failure when no member answered) apply unchanged.
   *Refuted by:* a row of that member in the record; a fourth call to it; a round counted as answered by that member.
   *Basis:* the maintainer's answer of 2026-10-24 in the notes of bead coding-harness-70rw.
5. When a resumed round holds a saved answer with a row whose Where cell is not readable, the saved answer is not replayed: the round says so in one notice and calls the seat as a seat without a saved answer.
   *Refuted by:* a resumed round that writes such a row; one that fails without calling the seat.
6. When intake reads a Where cell, it normalises the cell first, and the normalised cell is what the readable check, the admission of the focused stages and the loop record see. Every other cell of the row stays as the reviewer wrote it, and no model is called for the normalisation.
   *Refuted by:* the answer cell `` `scripts/a.py`:12 / scripts/b.py:3 `` (both files tracked) asked again instead of stored as `scripts/a.py:12 , scripts/b.py:3` or the same with other whitespace; a stored cell that still holds a backtick or a lone slash; a normalisation that changes a path, a line number or a word, or that removes a parenthesis; a stored row whose Finding or Origin cell differs from the answer.
   *Basis:* bead coding-harness-mwzv.19, point 2.
7. The admission of the focused stages keeps its rule and its reasons: a readable row without a `path:line` is left out with the reason it gets today and is not asked again, and the MINOR cap holds.
   *Refuted by:* a row with the cell `the retry path` asked again or written; a changed reason text; the cap no longer applied.
8. When `triage` records `rejected`, it does not read the row's Where cell: the decision is written whatever the cell holds, and every other refusal of `triage` stands. For `taken`, `taken — not a test` and `taken — guard test` it reads the cell with the strict reader as today.
   *Refuted by:* `triage <change> 'L1-1=rejected' '<reason>'` refused with "unrecognised Where location" on a row whose cell is `a.py:1 / a.py:2`; the same row accepted for `taken`; a rejection written on a `fixed` row.
   *Basis:* decisions.md#Q-1 (open; the criterion follows its recommendation).
9. The location sentence states the form the strict reader reads, and every loop prompt carries it. It says: the cell begins with `path:line`; a path is the exact path of a file in the repository, written from the repository root; further places follow after a comma, each a path with an optional `:line`, `:line-line`, `#L<line>` or `#L<line>-L<line>`; the cell holds places only, no sentence, no bracket or parenthesis, no section or function name; line 0 names an item that is absent from an existing file; and an answer with a Where cell that cannot be read is asked again. The phase-6 answer format and the spec-review answer format do not carry it.
   *Refuted by:* a loop prompt of any stage kind without the sentence; a sentence without one of the statements; the sentence inside `ANSWER_FORMAT`, the phase-6 prompt or the spec-review prompt.
   *Basis:* bead coding-harness-mwzv.19, point 4.
10. A test that `make verify` runs holds sentence, intake and `triage` to the strict reader. In a repository that tracks the paths of the sentence's examples, every example location of the sentence passes intake and is read by the strict reader. For a fixed list of cells that holds at least the two observed forms (places joined by ` / `, a parenthesis around several places), a cell of tracked places, a cell with an untracked path and a cell of plain words, intake accepts a cell exactly when the strict reader reads its normalised form, and `triage` with a plain `taken` then does not refuse the stored cell for its location. The test goes red when intake or `triage` decides readability by anything other than the strict reader.
    *Refuted by:* `where_locations` changed to refuse or accept another spelling while intake keeps its old verdict and the test stays green; a second pattern at intake that refuses a cell the strict reader reads; an example of the sentence that the strict reader refuses.
    *Basis:* bead coding-harness-mwzv.19, point 4.
11. The workflow document says what holds: the paragraph of `docs/WORKFLOW.md` §4 on a malformed answer names an unreadable Where cell beside the missing six-cell row and says that the separators are normalised in code; the `triage` entry of its verb list and the triage row of its routing table say that a rejection is recorded without reading the Where cell.
    *Refuted by:* `docs/WORKFLOW.md` still describing a malformed answer only as one without a six-cell row, or still implying that every decision reads the Where cell.

## Non-goals

- The strict reader does not change: its spellings, its refusal text and its tracked set stay (boundary of 2026-11-10). It is not made tolerant of separators; records written before this change keep their cells.
- No command corrects a Where cell in an existing loop record. A plain `taken` on a row with an unreadable cell in a record written before this change still needs the hand edit; after this change no new row needs one.
- A place in a file the worktree does not track (a new file not yet added, a deleted file, a directory) is not readable, at intake as for `triage` today. Named limit: a reviewer who correctly names such a place is asked again and told the token.
- The asked-again call for a readable row without a `path:line` (maintainer, 2026-12-11, bead coding-harness-76os) and a count of left-out rows in the round line stay follow-ups.
- Brackets, parentheses, prose with a slash or a dot, and any separator other than the lone slash are not normalised.
- The Origin cell: change origin-cell-form (bead coding-harness-mwzv.14) owns it.
- Phase-6 rows and spec-review rows: their Where cells are not loop rows and are not checked.
- `prompts/04b-review-loop.md` is not edited (`human-written`); a matching sentence for it goes to the maintainer as proposed text in the pull request body.

## Protected areas

- `prompts/`, `templates/`, `provenance.yaml`, `model-endpoints.yaml`, `docs/adr/`, `AGENTS.md`: held or decided by a person; nothing here needs them.
- The body of `where_locations` and the tests of its spellings: the maintainer's boundary.
- `ANSWER_FORMAT` and the Origin refusals in `scripts/stage2.py`: change origin-cell-form edits them.
- The phase-6 and spec-review routes in `scripts/stage2.py`: change routes-without-codex rebuilds the phase-6 route (its piece 1c edits the phase-6 history readers).
- Loop records of other changes: nothing is backfilled or edited.
- Shared with change origin-cell-form, to be merged with care in whichever order the two land: the function `triage` (it adds `--origin`; this change adds the branch for `rejected`), the triage tests in `tests/test_stage2.py`, and the `triage` entry of the verb list in `docs/WORKFLOW.md` §4. The loop prompt builders (`focused_review_requirements`, `free_round_prompt`, `loop_round_prompt`, the seat prompt inside `review_loop`) change only here; that change reaches them through `ANSWER_FORMAT` alone.

## Definition of Done

- `verify` green.
- Moved in the same pull request: `docs/WORKFLOW.md` (the malformed-answer paragraph of §4, the `triage` entry of the verb list, the triage row of the routing table).
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request body carries the proposed text for `prompts/04b-review-loop.md` and names the limit for untracked paths.
- Bead: the pull request closes `coding-harness-mwzv.19`, and its last commit carries the trailer `Closes-Bead: coding-harness-mwzv.19`.
- Special runs: none; the tests use local model stand-ins.

## Open decisions

[DECISION] decisions.md#Q-1, open: whether a rejection may be recorded without reading the Where cell. It narrows the boundary of 2026-11-10 and is the maintainer's; criterion 8 follows the recommendation and changes with another answer.

[DETAIL] The normalised cell is stored, and the strict reader stays as it is. Reason: the bead says "at intake", and `triage` then accepts nothing it refused before (`decisions.md`, "Decided by the agent").
[DETAIL] A second unreadable answer fails the member; the member's readable rows are not kept. Reason: the settled rule for a malformed answer (bead coding-harness-70rw), and a round must not count clean after a finding was left out for its form.
[DETAIL] Criteria 3, 5 and 7 rest on the agent's choices and carry no Basis line for that reason; each stands with its reason in `decisions.md`, "Decided by the agent".
