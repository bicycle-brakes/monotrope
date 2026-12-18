---
title: "Plan — where-cell-grammar"
category: plan
status: draft
implementation_status: none
date: 2026-12-18
created: 2026-12-18
last_reviewed: 2026-12-18
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-mwzv.19
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-sonnet-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, review-loop]
---

# Plan — where-cell-grammar

```text
For you:     A reviewer's Where cell that triage could not read no longer reaches the loop record: the runner asks the reviewer once more, tidies backticks and lone slashes itself, and triage reads the cell only for a plain taken, so no lane waits for a hand edit.
Done when:   The tests of the criterion ledger pass and make verify is green.
Appetite:    5 hours of phase 4, repairs included; stop at the limit.
Not now:     The strict reader and its spellings, the Origin cell (change origin-cell-form), bare file names (bead coding-harness-3ha6), the asked-again call for a row without a path:line (bead coding-harness-76os), structured locations (bead coding-harness-k7tv), the sentence in prompts/04b-review-loop.md (proposed text below).
Pre-mortem:  suppose it failed: most likely because an inline answer of the roughly 149 existing loop tests still names a bare spec.md:<n> and becomes a malformed answer that only the full test run shows.
Starts unless you say stop.
```

Read `spec.md` first; it is the yardstick (11 criteria, 2026-12-18, `origin/main` at `a751dbb79`). Line numbers below are from that commit and drift.

## Design in five sentences

1. One helper in `scripts/stage2.py` turns an answer into loop rows: `parse_rows`, then the normalisation of cell 5 (backticks removed, then each lone slash replaced by a comma), then `where_locations(cell, root)` on the result; a `Refused` whose message starts "unrecognised Where location" marks the cell unreadable and yields the refused token, any other `Refused` (git failed) is re-raised (spec, R2-5).
2. `run_swarm`, inner function `one`, uses that helper after `parse_rows` and raises `MalformedAnswer(answer, unreadable=[(cell as written, token), ...])` when any row is unreadable, so every stage kind and every call (first, second, replacement, substitute, chunk) is judged alike.
3. `review_loop` takes its rows through the same helper where it now calls `parse_rows(outcome, ...)`, so the record, `admit_loop_rows`, `source_row` and the not-admitted statement all see the normalised cell; the raw answer stays what the quotes show.
4. `ask_malformed_again` adds, after `FORMAT_REMINDER` and before `ANSWER_FORMAT`, one paragraph from `first.unreadable` (each cell as written, the refused token) plus the location sentence; the chunked path passes the same paragraph in its extra text.
5. `_resumed_seats` judges each saved answer with the helper: an unreadable one is removed from `seat_answers` (persisted, so a later resume does not find it), its model stays seated and is called fresh, one note line names it, and the `Resumed:` note names only the replayed answers and is not written when none is left (decisions.md#Q-5).

## Files

1. `scripts/stage2.py`, beside `parse_rows`: the helper of design point 1 and the cell normaliser (two `re.sub`, backticks first). `MalformedAnswer.__init__` takes an optional `unreadable` list and keeps it as an attribute; its message gains no new text for the old case.
2. `scripts/stage2.py`, `run_swarm.one`: the check of design point 2, beside the existing `mechanism_problem` check. `ctx.root` is the worktree.
3. `scripts/stage2.py`, `review_loop`: the row intake after the answers (`rows, rest = parse_rows(outcome, notes=widened)`) goes through the helper; `ask_malformed_again` and its chunked branch carry the paragraph of design point 4; the seat prompts of every stage kind carry the location sentence (item 5).
4. `scripts/stage2.py`, `_resumed_seats` (and its call site): design point 5; it needs the root and a way to persist the state, so its signature may grow.
5. `scripts/stage2.py`, prompts: `focused_review_requirements` carries the location sentence and the admission sentence (it is built only for `focused` and `free-round`, and for the free round through `prompt_for`'s `requirements`); `free_round_prompt` (the legacy free swarm and the availability probe), `loop_round_prompt` and the no-lens branch of `prompt_for` (the paid swarm and the ladder rungs) carry the location sentence alone. `ANSWER_FORMAT`, the phase-6 prompt and the spec-review prompt carry neither.
6. `scripts/stage2_review_lenses.py`: `LOCATION_SENTENCE` is rewritten as the location sentence of criterion 9 (keep the clause "The path has no <characters> in it", it is what the character-class test reads; keep one example with a line above 0 and `docs/example.md:0`) and the closing clause becomes the new constant `ADMISSION_SENTENCE = "A row whose Where cell holds no `path:line` is not admitted."`. Draft of the location sentence: "Begin the Where cell with `path:line`, for example `scripts/example.py:42`; further places follow after a comma, each a path with an optional `:line`, `:line-line`, `#L<line>` or `#L<line>-L<line>`. A path is the exact path of a file that git tracks, written from the repository root, so a file not yet added, a deleted file and a directory cannot be named; the path has no whitespace, backtick, colon, comma, semicolon, parenthesis, bracket or pipe in it. The cell holds places only: no sentence, no bracket or parenthesis, no section or function name; the form `path::function` is not a location. Line 0, as in `docs/example.md:0`, names an item that is absent from a tracked file. An answer with a Where cell that cannot be read is not accepted." (R3-1: no promise of a second call.) `LOCATION`, `location_of`, `admit_loop_rows` and `admit_rows` stay as they are.
7. `scripts/stage2.py`, `triage`: `where_is_test_only` is called only when the decision is a plain `taken`; the three other decisions are written whatever the cell holds; every other refusal stays. Shared with change origin-cell-form: expect a merge here.
8. `docs/WORKFLOW.md` §4: the malformed-answer paragraph names an unreadable Where cell beside the missing six-cell row and says that backticks and lone slashes are normalised in code; the `triage` entry of the verb list and the `4b Triage` row of the routing table say that only a plain `taken` reads the Where cell. The `triage` entry is shared with origin-cell-form.
9. `tests/test_stage2.py`: the tests of the ledger; the shared stub `rows()` (and the other inline loop answers whose Where cell the strict reader refuses) names `plans/changes/demo/spec.md:<n>` instead of the bare `spec.md:<n>` (R2-8: 149 of 210 tests that hand the loop an answer, 346 of 486 answers, measured on `a751dbb79`; 138 in this file, 11 in `tests/test_stage2_terms_expiry.py`), and assertions that look for `spec.md:` still match; `test_triage_refuses_unrecognised_path_spellings_without_prefix_matching` keeps its ten spellings and asserts exit 2 and the unchanged record for a plain `taken` only (Q-2). A test stub that tracks the sentence's example paths lives in the new test of criterion 10.
10. `tests/test_stage2_review_lenses.py`: the fixed-wording tests of pull request 588 move to the pair of sentences (full text of each, the character list against `LOCATION`, both kinds of example, the examples admitted as written); the test that holds the sentence in the requirements asserts both sentences there.
11. `tests/test_stage2_terms_expiry.py`: the inline answers that name a bare `spec.md:<n>` (11 tests, R2-8).
12. `plan.md`: turn the "not yet written" ledger lines into test entries once the tests exist (the runner does it when verification finds the named test).

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_stage2.py tests/test_stage2_review_lenses.py tests/test_stage2_terms_expiry.py -k "where or triage or location or malformed or resumed or loop"
.venv/bin/python scripts/jobs.py start -- make verify
```

The runner runs its own check; nobody runs `make verify` by hand before the review.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_review_loop_writes_only_readable_where_cells — a row with `a.py:1 / a.py:2`, a parenthesis glued to a place or an untracked path reaches the record, for a focused seat, a free round, the legacy free swarm, the paid swarm or a ladder rung
- 2: not yet written tests/test_stage2.py::test_an_unreadable_where_cell_makes_the_whole_answer_malformed — a readable row of the same answer is written, a third call to one member, an unaudited second call, a missing quote of the first answer, a substitute called twice, or a second call after the deadline
- 3: not yet written tests/test_stage2.py::test_the_second_call_quotes_the_unreadable_cell_and_the_refused_token — a second prompt without the cell as written, the token, the location sentence or the answer format, or a chunk of a chunked seat asked again without the paragraph
- 4: not yet written tests/test_stage2.py::test_a_second_unreadable_answer_fails_the_member — a row of that member in the record, a further call, or the round counted as answered by that member
- 5: not yet written tests/test_stage2.py::test_a_resumed_round_drops_an_unreadable_saved_answer — the answer replayed, the model not called fresh, a readable saved answer discarded, no note line, the dropped model still named in the `Resumed:` note, a `Resumed:` note when none is left, or the same answer found by a later resume
- 6: not yet written tests/test_stage2.py::test_intake_normalises_backticks_and_lone_slashes_only — `` `scripts/a.py`:12 / scripts/b.py:3 `` asked again, a stored cell that still holds a backtick or a lone slash, a changed word, parenthesis or line number, or a changed ID, Finding or Origin cell
- 7: not yet written tests/test_stage2.py::test_a_readable_row_without_a_path_and_line_is_left_out_not_asked_again — the plain-words cell asked again or written, a changed reason text, the MINOR cap lost
- 8: tests/test_stage2.py::test_triage_refuses_unrecognised_path_spellings_without_prefix_matching — one of the ten spellings removed or no longer refused (exit 2, record unchanged) for a plain `taken`
- 8: not yet written tests/test_stage2.py::test_triage_records_the_other_decisions_on_an_unrecognised_token — `rejected`, `taken — not a test` or `taken — guard test` refused with "unrecognised Where location", or a plain `taken` accepted on a test-only row
- 9: tests/test_stage2_review_lenses.py::test_the_location_sentence_states_the_admitted_form — a changed word of either sentence, a lost statement, example or character list
- 9: not yet written tests/test_stage2.py::test_every_loop_prompt_carries_the_location_sentence — a loop prompt of any stage kind without it, the admission sentence in a legacy prompt or missing from a focused or free-round prompt, either sentence in `ANSWER_FORMAT`, the phase-6 prompt or the spec-review prompt
- 10: not yet written tests/test_stage2.py::test_sentence_intake_and_triage_hold_one_grammar — `where_locations` changed while intake keeps its verdict, a second pattern at intake, a plain `taken` that stops reading the cell, or an example of the sentence the strict reader refuses
- 11: not yet written tests/test_stage2.py::test_where_cell_workflow_says_what_holds — the malformed-answer paragraph without the unreadable cell and the normalisation, or the `triage` entry or routing row still implying that every decision reads the cell

## What stays untouched

`prompts/` (held), `templates/`, `AGENTS.md`, `provenance.yaml`, `docs/adr/`; inside `scripts/stage2.py` the bodies of `where_locations`, `where_named_tokens`, `where_named_paths`, `repair_scope_locations`, `where_places`, `ANSWER_FORMAT`, the Origin refusals and the phase-6 and spec-review routes (shown by the diff: no changed line inside them); `LOCATION`, `location_of`, `admit_rows` and `admit_loop_rows`; the Origin cell; the runner's numbering of the ID and folding of surplus cells; loop records of other changes. No step edits a held path.

## Named limit

A place in a file `git ls-files` does not list (a new file not yet added, a deleted file, a directory) is unreadable at intake as for `triage`: a reviewer who correctly names such a place is asked again and told the token. It goes into the pull request body.

## Proposed text for the held prompt

For the maintainer, to carry in the pull request body; `prompts/04b-review-loop.md` is `human-written` and is not edited here.

- "For the reviewer", after the sentence "name every affected place you can establish in the Where cell": ``Write only places in the Where cell: the exact path of a file git tracks with `:line`, further places after a comma; no sentence, no bracket or parenthesis, no slash between places. An answer whose Where cell cannot be read is not accepted.``
- "For the orchestrator", step 1, after "refuses a plain `taken` on a row whose finding touches only tests, naming the corrective form `taken — not a test — <reason>`": `Only a plain `taken` reads the Where cell; `rejected`, `taken — not a test` and `taken — guard test` are recorded whatever the cell holds.`

## Explore route

On 2026-12-18 exploration ran through the runner's Stage-1 route, model `claude-haiku-5-5` (job `20261218T115240Z-3ced6c`, exit 0), with `--stage2-off`, reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex. The earlier sub-agent (Fable 5.2) added a section of its own to `research.md`. The spec was written by hand and reviewed by the runner (cheap round, then Opus 5.5 rounds 1 and 2); the plan was written by hand because the `draft` verb takes no `--stage2-off` (`docs/WORKFLOW.md` §4, "The draft").

## Time used
