---
title: "Research — where-cell-grammar"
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
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# where cell grammar — Research

## Topic (bead coding-harness-mwzv.19)

> Reviewers keep writing Where cells that the loop admits but triage refuses: setup-timeout-test-clock L2-2 (prose with parentheses, 2026-12-17), routes-without-codex 1c L13-1, L13-2, L13-3 (places joined by ' / ', qwen3.8-flash, 2026-12-18; triage jobs 972954, 59fa65, 5d48ab exit 2: 'refused: unrecognised Where location /; correct the location by hand first'). Each case stops the lane until the maintainer allows a hand edit of the loop record. Cause as read by the lane sub-agent of origin-cell-form (not re-read by the orchestrating session): two grammars for one cell — the admission's LOCATION accepts tokens that the strict reader where_locations behind triage refuses. The prompt already states the form (LOCATION_SENTENCE, PR 588) and models still deviate. Wanted: (1) intake applies the same strict reader; a row whose Where cell it cannot read counts as a malformed answer and the member is asked once more with the format reminder (as bead coding-harness-70rw does for malformed answers), so no unreadable row reaches the record; (2) deterministic normalisation of harmless separators at intake (' / ', ';', ',', backticks) before the strict read, in code, never by a model; (3) triage accepts 'rejected' on a row without parsing its Where cell — a rejection repairs no place; (4) a test pins prompt sentence, intake and triage to one grammar. Related: coding-harness-mwzv.14 (Origin cell).

Stage-2 call, 2026-12-18: explore · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-haiku-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1747 files, 8443 commits, 12 rules.

## Runner exploration — 2026-12-18

## Research: where-cell-grammar (topic: bead coding-harness-mwzv.19)

The change folder holds only the skeleton `plans/changes/where-cell-grammar/research.md`, whose topic section is the only content. The code facts below were read from the worktree. No bead, triage log or loop record was read, so the reports in the topic are not verified here.

### What exists today

**1. The prompt sentence (admission-side form).** `scripts/stage2_review_lenses.py`, constant `LOCATION_SENTENCE`, is inserted into the focused review requirements by `scripts/stage2.py`, `focused_review_requirements`. It tells reviewers to begin the Where cell with `path:line`, and says the path holds no whitespace, backtick, colon, comma, semicolon, parenthesis, bracket or pipe. `tests/test_stage2_review_lenses.py`, `test_the_location_sentence_states_the_admitted_form`, pins this sentence to the character class of the `LOCATION` regex in the same module. It does not pin the sentence to the strict reader `where_locations`.

**2. Intake (admission) reader: loose.** `scripts/stage2_review_lenses.py`, `location_of`, uses `LOCATION.search` on the whole Where cell. The regex is `([^\s`:,;()\[\]|]+):(\d+)`. It is not anchored to the start of the cell, so the first `path:line` anywhere in the cell counts. `admit_loop_rows` calls `location_of` and `admit_rows` (a row without file and line is not admitted; line 0 is admitted as an absent item; a MINOR cap applies). `scripts/stage2.py`, around line 19296, calls `admit_loop_rows` on each seat answer. Nothing else at intake reads the Where cell. In particular, `where_locations` is not called at intake.

**3. Strict reader used by triage.** `scripts/stage2.py`, `where_locations` (around line 13599), splits the cell on whitespace, commas, semicolons and the escaped pipe. It strips wrapper characters (backticks, asterisks, quotes, brackets, angle brackets), skips URLs, and accepts a token only if it is a tracked path or a tracked path plus a line suffix. Any other token that contains `/` or a file extension raises `Refused`: "unrecognised Where location `<token>`; correct the location by hand first…". This is the message in the topic. A token of just `/`, such as the separator in `L13-1 places joined by ' / '`, matches the `/` branch and is refused.

**4. Triage calls the strict reader before it reads the decision.** `scripts/stage2.py`, `triage` (around line 14057) computes `test_only = where_is_test_only(targets[0][4], root)` at around line 14117 for every decision. `where_is_test_only` calls `where_locations`, so a `Refused` from the strict reader stops triage even for `rejected`. The `test_only` value is used only in the `taken` branch. This is the mechanism behind topic item (3): a `rejected` row whose Where cell the strict reader cannot read is refused although no place is repaired.

**5. The malformed-answer retry (70rw).** `scripts/stage2.py`, `MalformedAnswer` (around line 840), is raised when an answer has no six-cell row and is not exactly `No finding.`. `ask_malformed_again` (around line 19111) retries once with `FORMAT_REMINDER`. The retry is triggered only by this shape failure. An unreadable Where cell is not a `MalformedAnswer` and does not trigger it.

**6. Net effect in code.** A row whose Where cell has a valid `path:line` anywhere passes intake, even when the rest of the cell holds tokens that the strict reader refuses. Such a row is written to `loop.md`. Triage then refuses it with the strict reader's message, and the `where_is_test_only` call makes that refusal apply to `rejected` too.

### Where it lives

- `scripts/stage2.py`: `where_locations` (about 13599), `where_is_test_only` (about 13682), `where_places` (about 13704), `triage` (about 14057), `MalformedAnswer` (about 840), `ask_malformed_again` in the review-loop runner (about 19111), the `admit_loop_rows` call site (about 19296), `FORMAT_REMINDER` (about 345).
- `scripts/stage2_review_lenses.py`: `LOCATION` (about 52), `LOCATION_SENTENCE` (about 54), `location_of` (about 280), `admit_loop_rows` (about 288), `admit_rows` (about 253).
- `tests/test_stage2_review_lenses.py`: the location-sentence tests (about 694–739).
- `tests/test_stage2.py`: `where_locations` tests (about 30724), `where_places` tests (about 39374 onward, and about 42194).

### What is unclear

- Not read: the triage jobs named in the topic (972954, 59fa65, 5d48ab) and the routes-without-codex 1c loop record. The exact Where cells that reached intake are therefore not verified, and so is the claim that the refusal came from the `/` token.
- Not read: bead `coding-harness-mwzv.14` (Origin cell) and bead `coding-harness-70rw`. The retry's description in the topic is taken from the code comment at `stage2.py` about line 843, not from the bead.
- Not found: any test that runs `LOCATION_SENTENCE`, `location_of` and `where_locations` on the same input. The existing tests pin each one separately.
- The sentence says the cell must *begin* with `path:line`, but `location_of` accepts a match anywhere in the cell. Whether any intake test pins the "begin" wording is not checked (the test file was read only at about 694–739).
- Not read: `docs/WORKFLOW.md` on the question of whether a malformed Where cell is a malformed answer (topic item 1). Only the code comment was read.

### Files a change would have to touch

Read-only findings, no design. The topic's items map to these files: `scripts/stage2_review_lenses.py` (`location_of`, `admit_loop_rows`, `LOCATION_SENTENCE`), `scripts/stage2.py` (`where_locations`, `triage`, `ask_malformed_again`, the admission call site near 19296), and `tests/test_stage2_review_lenses.py` and `tests/test_stage2.py` (the pin tests).

## Orchestrator exploration — 2026-12-18

Added by the lane's sub-agent (Fable 5.2, Claude Code) after the runner's explore (job `20261218T115240Z-3ced6c`, exit 0), from its own reading of `origin/main` at `a751dbb79`. Facts only.

### The reported cause, checked

- Both readers were run on the same cells in this worktree (a throw-away probe, not kept). The cell `scripts/stage2.py:6325 / scripts/stage2.py:6327 / scripts/stage2.py:6331` is admitted by `location_of` (`scripts/stage2_review_lenses.py`) as `scripts/stage2.py`, line 6325, and refused by `where_locations` (`scripts/stage2.py`) with the token `/`. A cell with a parenthesis around several places (`scripts/stage2.py:12 (also scripts/jobs.py:5, scripts/stage2.py:99)`) is admitted and refused with the token `scripts/stage2.py:99)`.
- Further cells the admission takes and the strict reader refuses: a path that is not tracked (`scripts/nonexistent.py:12`), a bare file name (`stage2.py:12`), prose with a slash or a dot after the place (`scripts/stage2.py:12 — the read/write path`, `scripts/stage2.py:12 e.g. here`), a second path with a glued parenthesis (`scripts/stage2.py:12 (see docs/WORKFLOW.md)`).
- Cells both read: places joined by a comma, a semicolon or a word (`and`), each place in its own pair of backticks, one place in parentheses, prose without a slash or a dot.
- The refusal of the triage job `20261218T110625Z-972954` was read from its job log: `refused: unrecognised Where location `/`; …`, the text of `where_locations`. The loop record of that change was not read.
- The strict reader has one caller chain: `where_is_test_only`, called by `triage` for every decision. Repair reads the cell through other readers that never refuse (`where_named_tokens`, `where_places`, `repair_scope_locations`).

### The earlier decisions that bind the two readers

- The strict reader is a maintainer boundary: `plans/changes/archive/2026-11-16-triage-verb/spec.md`, "Boundary" (maintainer, 2026-11-10): triage does not guess what a Where cell means; a token names a location only as a tracked path with one of four suffixes or a Markdown link to one; a path-like token in another spelling "makes triage refuse without writing and name the token, so the row's location is corrected by hand first". `tests/test_stage2.py::test_triage_refuses_unrecognised_path_spellings_without_prefix_matching` holds that such a token refuses every decision.
- The admission rule comes from change review-fewer-rounds (criteria 27 and 28: a row without file and line is not admitted) and change review-loop-where-form (`plans/changes/review-loop-where-form/spec.md`), which added `LOCATION_SENTENCE` and left as follow-ups the asked-again call for a row without a location (maintainer, 2026-12-11, notes of bead coding-harness-76os) and the count of refused rows.
- The malformed-answer retry: the maintainer's answer of 2026-10-24 in the notes of bead coding-harness-70rw (read with `tools/bd show`): a malformed answer is asked once more with the format reminder, both answers are recorded, and a second malformed answer fails the member as before. `docs/WORKFLOW.md` §4 states it in the paragraph that begins "A member whose answer is malformed".

### Where an answer becomes rows

- `run_swarm` (`scripts/stage2.py`), inner function `one`: after the call it parses the rows and raises `MalformedAnswer` for an answer without rows that is not `No finding.`, and for a row that breaks the mechanism contract (`mechanism_problem`). This is the one place every review-loop member's answer passes, in every stage kind (`focused`, `free-round`, the legacy `free`, `paid-swarm` and the ladder rung).
- `review_loop`, inner function `ask_malformed_again`: one second call per member whose answer is a `MalformedAnswer`, with `FORMAT_REMINDER` and `ANSWER_FORMAT` after the member's prompt; a chunked seat is asked again on every chunk. A replacement of the paid swarm gets the same second call; a focused or free-round seat that still fails goes to `_retry_and_substitute`, which does not call a malformed seat a third time and tries the declared substitutes.
- A saved seat answer (`_resumed_seats`) is replayed on a resumed round without passing `run_swarm` again.
- The admission (`admit_loop_rows`) runs only for the stage kinds `focused` and `free-round`; the legacy stages number every parsed row.
- `LOCATION_SENTENCE` reaches the focused seat prompt and the focused run's free round (`focused_review_requirements`); the legacy free swarm (`free_round_prompt`) and a legacy paid round carry no sentence about the Where cell. `ANSWER_FORMAT` is shared with phase 6 and the spec review, whose Where cells are not loop rows.
- The examples of `LOCATION_SENTENCE` (`scripts/example.py:42`, `docs/example.md:0`) name files this repository does not track; the strict reader refuses both as written.

### What the strict reader cannot name

- A path that `git ls-files` does not list: a new file not yet added, a deleted file, a directory (`tests/` is refused: it contains a slash and is no tracked file). The review-loop diff carries uncommitted and untracked code (`docs/WORKFLOW.md` §4, the free swarm's input), so a reviewer can correctly name a place the strict reader refuses.

### Overlap with change origin-cell-form (bead coding-harness-mwzv.14)

Read from `origin/fix/origin-cell-form` at `32ea50ad0`: that change adds `--origin` to `triage` (it edits `triage`, `_write_triage_row`, the option parsing and the two Origin refusals), puts an Origin sentence into `ANSWER_FORMAT`, and rewrites the `triage` entry of the verb list and the row-decision paragraph of `docs/WORKFLOW.md` §4. Its non-goals leave the Where cell to this change. Both changes edit the function `triage`, the triage tests in `tests/test_stage2.py` and the `triage` entry of the verb list.

### What is unclear, continued

- Whether a rejection may be recorded on a row whose Where cell the strict reader refuses: the boundary of 2026-11-10 says the location is corrected by hand first, for every decision. Only the maintainer narrows a boundary.
