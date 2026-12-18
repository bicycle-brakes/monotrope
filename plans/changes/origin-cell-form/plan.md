---
title: "Plan — origin-cell-form"
category: plan
status: draft
implementation_status: none
date: 2026-12-18
created: 2026-12-18
last_reviewed: 2026-12-18
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-mwzv.14
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, review-loop]
---

# Plan — origin-cell-form

```text
For you:     You no longer set Origin cells by hand in a loop record: the decision command takes --origin, and reviewers are told to write a dash there.
Done when:   The tests of the criterion ledger pass and make verify is green.
Appetite:    2 hours of phase 4, repairs included; stop at the limit.
Not now:     Origin and Status of phase-6 rows, the Where cell (bead coding-harness-mwzv.19), the sentence in prompts/04b-review-loop.md (proposed text below).
Pre-mortem:  suppose it failed: most likely because reviewers keep inventing an Origin although the prompt asks for the dash, which only the next real loop shows.
Starts unless you say stop.
```

## Files

1. `scripts/stage2.py`, beside `ORIGIN_VALUE`: add the constant `ORIGIN_SENTENCE = "Write `—` in the Origin cell: the orchestrator sets the value when it decides the row."` (the character is U+2014, the one `answer_block` writes for a row without a test mark; the sentence holds neither the word base nor the letters fix-r) and the constant `ORIGIN_TRIAGE_HINT`, the fixed sentence of criterion 10: ``"For a taken row of the loop record, set the cell with `python3 scripts/stage2.py triage <change> '<row>=<status>' '<reason>' --origin <value>`; correct any other row's cell (a phase-6 row in `findings.md`, a fixed or marked loop row) by hand."`` Both must be defined before their first use; move `ORIGIN_SENTENCE` above `ANSWER_FORMAT` if the order requires it.
2. `scripts/stage2.py`, `ANSWER_FORMAT`: insert `ORIGIN_SENTENCE` as a line of its own after the two severity lines and before "The runner adds the reviewer". The severity lines stay byte for byte (`spec_review_answer_format` counts them), and so do the two phrases `PHASE6_ANSWER_FORMAT` replaces. No prompt builder changes.
3. `scripts/stage2.py`, `origin_refusal` and `target_origin_refusal`: replace "correct the cell, not the reviewer's answer." by `ORIGIN_TRIAGE_HINT` followed by "The reviewer's answer stays as it is." in both; row list, places, allowed values and the closing sentence of each stay.
4. `scripts/stage2.py`, `triage` and `_write_triage_row`: `triage` takes a keyword `origin: str | None = None`. Given, it is stripped, must match `ORIGIN_VALUE` in full (else `Refused`, naming `base` and `fix-r<N>`), and is refused with the decision `rejected`; both refusals come before the record is read. `_write_triage_row` takes the origin and splices the Origin cell by the same separator arithmetic as the Status cell, in the same pass and the same single `replace_record`; with `None` the Origin cell is not touched. After a successful write of a taken decision without `origin`, when the row's existing Origin does not match `ORIGIN_VALUE`, print to standard error `notice: <row> has no valid Origin; set it with --origin base or --origin fix-r<N>.` The standard-output line stays `triage: <row> recorded as <status>`; with an origin it ends `, Origin <value>`.
5. `scripts/stage2.py`, `main` and `_run`: add `--origin` (`metavar="VALUE"`, help: "triage only: the Origin of a taken row, `base` or `fix-r<N>`"); refuse it for every verb but `triage` and add it to the option list the `--spec-review-inventory` branch refuses; pass it to `triage`. In the module docstring add one comment line under the triage example: a taken decision takes `--origin base` or `--origin fix-r<N>`.
6. `docs/WORKFLOW.md` §4, three places (criterion 11, detail lines R1 and R2 of the spec): the `triage` entry of the verb list (the Status cell and, with `--origin` on a taken decision, the Origin cell; `rejected` with `--origin` and an invalid value refuse); the row-decision paragraph (the sentence "the orchestrator corrects the cell and runs the verb again" becomes: for a taken loop row without a `Broke a test` mark the orchestrator sets it with `triage --origin`, for a `fixed` or marked loop row and a phase-6 row it corrects the cell by hand, then runs the verb again; "never leaves it to a reviewer" stays, and reviewers are told to leave the cell empty); the repair paragraph ("the orchestrator corrects the cell and starts the repair again" becomes the same distinction by file). The other pinned sentences of `tests/test_stage2.py::test_origin_workflow_assigns_provenance_to_the_orchestrator` stay.
7. `tests/test_stage2.py`: the tests of the ledger (the test of criterion 3 imports `findings_reader` and reads `row_error` for a released and a phase-6 row, once with the placeholder and once blank), beside the existing Origin and triage tests, with the helpers `triage_record`, `triage_row`, `INVALID_ORIGINS` and `flat`. In `test_origin_workflow_assigns_provenance_to_the_orchestrator` the needle "the orchestrator corrects the cell" is replaced by needles for `triage` with `--origin` and for the hand correction of the other rows. Existing tests that compare the old refusal wording or the old `triage` output are adjusted to the new text and nothing else; `test_reviewer_origin_is_not_filled_automatically` is not edited.
8. `plan.md`: turn the "not yet written" ledger lines into test entries once the tests exist.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_stage2.py -k "origin or triage or answer_format"
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: tests/test_stage2.py::test_every_row_prompt_carries_the_origin_sentence — `ORIGIN_SENTENCE` missing from `ANSWER_FORMAT`, from the phase-6 or spec-review format, or from a review-loop prompt as sent
- 2: tests/test_stage2.py::test_the_origin_sentence_offers_no_valid_origin — the sentence names base or fix-r in any form, carries a second backticked token, or loses the placeholder or "the orchestrator sets the value"
- 3: tests/test_stage2.py::test_the_placeholder_origin_is_read_and_still_refused_when_taken — a row reader drops the row, intake replaces the placeholder, `findings_reader.row_error` reports a released or phase-6 row with it or stops reporting a blank Origin, or the Origin check passes a taken row with it
- 4: tests/test_stage2.py::test_triage_writes_origin_and_status_in_one_replacement — two replacements, or another byte of the record changed
- 5: tests/test_stage2.py::test_triage_origin_accepts_exactly_the_checked_values — an `INVALID_ORIGINS` member written, a valid value refused, a padded value refused or written padded, or a value `origin_refusal` then refuses
- 6: tests/test_stage2.py::test_triage_refuses_origin_with_rejected — a rejected row's Origin changed
- 7: tests/test_stage2.py::test_triage_without_origin_leaves_the_cell_and_keeps_its_refusals — the cell emptied or filled without the option, or a fixed or marked row's Origin changed with it
- 8: tests/test_stage2.py::test_triage_notice_names_the_origin_option — no `notice:` line on standard error, or one for a valid Origin, a call with `--origin` or a rejected decision
- 9: tests/test_stage2.py::test_origin_option_belongs_to_triage_alone — another verb or the inventory starting with `--origin`
- 10: tests/test_stage2.py::test_origin_refusals_carry_the_triage_command_form — one refusal without `ORIGIN_TRIAGE_HINT`, or a placeholder filled in
- 11: tests/test_stage2.py::test_origin_workflow_assigns_provenance_to_the_orchestrator — the row-decision paragraph still directs a hand correction of a taken loop row's cell
- 11: tests/test_stage2.py::test_workflow_and_help_describe_the_origin_option — the verb list still says only the Status cell changes, the repair paragraph lacks the option, or the help omits it

## What stays untouched

`prompts/` (held), `templates/`, `ORIGIN_VALUE`, `fix_r_only` and the brake, intake (`answer_block`), the prompt builders, `where_locations`, `LOCATION`, `scripts/findings_reader.py`, and the phase-6 and spec-review code; their prompts change only through the text of `ANSWER_FORMAT`. No step edits a held path.

## Proposed text for the held prompt

For the maintainer, to carry in the pull request body; `prompts/04b-review-loop.md` is `human-written` and is not edited here.

- "For the reviewer", after the paragraph that ends "answer exactly: `No finding.`", one sentence: ``Write `—` in the Origin cell: the orchestrator sets the value when it decides the row.``
- "For the orchestrator", step 1, in place of "changes only that row's `Status` cell and refuses": `changes only that row's `Status` cell and, with `--origin base` or `--origin fix-r<N>` on a taken decision, its `Origin` cell (`base` for a finding no repair caused, `fix-r<N>` for one repair round N caused), and refuses`

## Explore route

On 2026-12-18 exploration ran through the runner's Stage-1 route, model `claude-haiku-5-5` (job `20261218T000259Z-2dc331`, exit 0), with `--stage2-off`, reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex. The orchestrating sub-agent (Fable 5.2) added a section of its own. Phases 2 and 3 were written by hand: the `draft` verb takes no `--stage2-off` (`docs/WORKFLOW.md` §4, "The draft").

## Runner route — 2026-12-18

Stage-1 route: implement · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Time used

2026-12-18 11:55:59–12:22:30 UTC, 1592 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
