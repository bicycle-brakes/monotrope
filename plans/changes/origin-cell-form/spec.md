---
title: "Spec — origin-cell-form"
status: draft
implementation_status: none
date: 2026-12-18
last_reviewed: 2026-12-18
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-mwzv.14
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, review-loop]
class: bounded
appetite: 2
adr_files: []
---

# Spec — origin-cell-form

The orchestrator sets a taken loop row's Origin with the decision it records through `triage`, and reviewers are told to write the placeholder `—` into the cell, so no loop record is edited by hand for it (bead coding-harness-mwzv.14). Research: `research.md`. Decisions: `decisions.md`.

## Problem

Read on `origin/main` at `0a75d4d3a` (2026-12-18).

- The runner refuses `review-loop`, `review`, `release-loop` and `repair` while a taken or fixed row carries an Origin other than `base` or `fix-r<N>` (`scripts/stage2.py`, `ORIGIN_VALUE`, `origin_refusal`, `target_origin_refusal`).
- Every prompt that asks for rows names an Origin column and says nothing about its content (`ANSWER_FORMAT`; `research.md`, "Which prompts carry the Origin column"). Reviewers fill it with words of their own: `impl`, `change`, `diff`, `introduced`, `reviewer`, a model name, prose (bead coding-harness-mwzv.14; `plans/changes/review-loop-where-form/decisions.md`, Q-1).
- No runner verb writes the cell: `triage` changes only the Status (`research.md`, "Who can write the cell today"). Each taken row therefore needs a hand edit of the loop record, which lies outside the repository and which an agent may not edit without the maintainer's consent.

## Terms

- **Valid Origin**: a value `ORIGIN_VALUE` matches in full: `base`, or `fix-r<N>` with N a positive whole number without a leading zero. An `--origin` value is read like a record cell: whitespace around it is dropped first, and the value without it is what is checked and written.
- **Row readers**: the functions that turn an answer or a table into rows (`parse_rows`, `phase6_rows`, `record_rows`, `findings_rows` and the admission of loop rows). The Origin check (`origin_refusal`, `target_origin_refusal`) is not a row reader.
- **Placeholder**: the one character `—` (the dash the runner itself writes where a row has no test mark). It is not blank and it is not a valid Origin.
- **Origin sentence**: the text this change adds to the answer format, telling the reviewer to write the placeholder in the Origin cell.
- **Taken decision**: one of the triage decisions `taken`, `taken — not a test` and `taken — guard test`.
- **Row prompt**: a prompt the runner builds that carries the six-cell row format: every review-loop prompt (focused seat, a focused run's free round, the legacy free swarm, a paid round, the format retry), the phase-6 prompt and the spec-review prompt.

## Acceptance criteria

1. When the runner builds a row prompt, the prompt carries the Origin sentence.
   *Refuted by:* a review-loop prompt as the runner sends it, the phase-6 answer format or the spec-review answer format without the Origin sentence.
   *Basis:* decisions.md#Q-1.
2. The Origin sentence tells the reviewer to write the placeholder in the Origin cell and that the orchestrator sets the value when it decides the row. The placeholder is its only backticked token, and its text names no valid Origin in any form: neither the word `base` nor the letters `fix-r` occur in it, backticked or not.
   *Refuted by:* a sentence without one of the two statements; a second backticked token; the word `base` or the letters `fix-r` anywhere in the sentence, for example "the orchestrator fills it with base or fix-r<N>".
   *Basis:* decisions.md#Q-1, decisions.md#Q-2.
3. When a reviewer follows the Origin sentence, the row is read everywhere and still held where it must be: a six-cell row whose Origin cell is the placeholder is a row for the row readers of the review loop, of phase 6 and of the spec review; the loop record keeps the placeholder as written; a released row and a phase-6 row with the placeholder are rows, not gaps, for the findings reader (`scripts/findings_reader.py`, `row_error`), whose rule that Origin is not blank stays as it is; and the Origin check refuses a taken or fixed row whose Origin is the placeholder, until criterion 4 has set it.
   *Refuted by:* a row reader dropping or refusing a row because its Origin cell is the placeholder; intake replacing the placeholder; `row_error` reporting a released or phase-6 row with the placeholder; `review-loop` or `repair` passing the Origin check with a taken row whose Origin is the placeholder; `row_error` changed to accept a blank Origin.
   *Basis:* decisions.md#Q-2.
   *Basis:* decisions.md#Q-1.
4. When `triage` records a taken decision with `--origin <value>` and the value is a valid Origin, it writes that row's Status and Origin cells in one replacement of the record under the record lock, and every other byte of the record stays.
   *Refuted by:* a record after such a call whose row lacks the given Origin or the decided Status; a second replacement; another cell, another row, a line ending or the reviewer's quoted answer changed.
   *Basis:* decisions.md#Q-1.
5. `triage` accepts as `--origin` exactly the values the Origin check accepts: after a call of criterion 4 the Origin check no longer names that row, and if the value is not a valid Origin, `triage` refuses with exit 2, names the allowed values and leaves the record unchanged.
   *Refuted by:* a value `triage` writes and `origin_refusal` then refuses, or a valid Origin `triage` refuses; `--origin ' base '` refused, or written with its whitespace; an empty value, `fix-r0`, `fix-r01`, `BASE` or prose written into the record; `ORIGIN_VALUE` changed to admit another word while a test that `make verify` runs stays green without triage following it.
   *Basis:* decisions.md#Q-1.
6. If `--origin` is given with the decision `rejected`, `triage` refuses with exit 2 and leaves the record unchanged.
   *Refuted by:* a rejected row whose Origin cell `triage` changed, or exit 0 for that call.
7. When `triage` runs without `--origin`, the row's Origin cell stays byte for byte as it was, and every existing call form keeps its exit status, its record bytes and its standard output. With or without `--origin`, the existing refusals of `triage` stand: a `fixed` row and a row that already carries a `Broke a test` mark are not re-decided, so `--origin` cannot change their Origin.
   *Refuted by:* a call without `--origin` that changes, empties or fills the Origin cell, that now refuses where it succeeded before, or whose standard output differs; a `fixed` or marked row whose Origin a `triage` call changed.
8. When `triage` records a taken decision without `--origin` on a row whose Origin is not a valid Origin, it still succeeds with exit 0 and its unchanged line on standard output, and writes to standard error one further line that begins `notice:` and names the row and the option `--origin` with the allowed values.
   *Refuted by:* that call ending without the notice line on standard error, with the notice on standard output, or with a non-zero exit; the notice written for a row whose Origin is already valid, for a call that carries `--origin`, or for a `rejected` decision.
9. If `--origin` is given on any invocation other than the verb `triage`, the invocation without a verb (`--spec-review-inventory`) included, the runner refuses with exit 2 before any call or write.
   *Refuted by:* `review-loop`, `repair`, `release-loop`, `review` or `--spec-review-inventory` starting with `--origin` on its command line.
10. When the Origin check refuses a verb, its message carries one fixed sentence, the same in both refusals (`origin_refusal`, `target_origin_refusal`) and whichever rows are named: for a taken row of the loop record the cell is set with the command form `python3 scripts/stage2.py triage <change> '<row>=<status>' '<reason>' --origin <value>`, written with these placeholders, and any other row's cell (a phase-6 row in `findings.md`, a `fixed` or marked loop row) is corrected by hand. The message keeps naming each row, its place and the two allowed values.
    *Refuted by:* a refusal without the command form, with a concrete value or row filled in for a placeholder, or one that offers the command for a phase-6 row; the two refusals carrying different sentences.
11. The workflow document and the runner's help describe the option: the verb list of `docs/WORKFLOW.md` §4 says that `triage` changes the Status cell and, with `--origin` on a taken decision, the Origin cell; its row-decision paragraph says that the orchestrator sets a loop row's Origin through `triage --origin` and corrects a phase-6 row's cell in `findings.md`, in place of today's sentence that the orchestrator corrects the cell, and still says that Origin is never left to a reviewer; the runner's help names `--origin` as belonging to `triage`.
    *Refuted by:* `docs/WORKFLOW.md` still saying that only the Status cell changes, still directing a hand correction of a loop row's cell, or no longer assigning Origin to the orchestrator; a help text without the option.
    *Basis:* decisions.md#Q-1.

## Non-goals

- No writer for phase-6 rows: the Origin and the Status of a row in `findings.md` stay hand edits; `triage` keeps taking loop ids only. A follow-up, its bead to be created by the orchestrating session (`decisions.md`, "Decided by the agent", first entry).
- Intake does not blank, default or rewrite a reviewer's Origin; `tests/test_stage2.py::test_reviewer_origin_is_not_filled_automatically` stays unchanged.
- `--origin` is not made mandatory, and no verb infers provenance.
- No Origin-only update: `triage` does not change the Origin of a `fixed` row or of a row that carries a `Broke a test` mark; such a cell stays a hand edit.
- `ORIGIN_VALUE`, the repair brake, the scope of the Origin check and the status grammar do not change.
- The Where cell: the strict reader `where_locations` and the admission's `LOCATION` keep their two grammars; the follow-up is bead coding-harness-mwzv.19 (intake refuses what triage cannot read).
- The findings reader's rule that Origin is not blank (maintainer, 2026-11-20) does not change; a reviewer who leaves the cell blank against the sentence produces what a blank cell produces today.
- `prompts/04b-review-loop.md` is not edited (`human-written`); the proposed text for it goes to the maintainer in the pull request body.

## Protected areas

- `prompts/`, `templates/`, `provenance.yaml`, `model-endpoints.yaml`, `docs/adr/`, `AGENTS.md`: held or decided by a person; nothing here needs them.
- The phase-6 and spec-review routes in `scripts/stage2.py`: change routes-without-codex rebuilds the phase-6 route. Their prompts change only through the text of `ANSWER_FORMAT` they are derived from; no line of their code changes.
- `scripts/findings_reader.py`: the maintainer's rule of 2026-11-20 stands (decisions.md#Q-2); the change only adds a test that reads through it.
- Other changes' loop records and `findings.md` files: nothing is backfilled.

## Definition of Done

- `verify` green.
- Moved in the same pull request: `docs/WORKFLOW.md` (the `triage` entry of the verb list in §4 and the row-decision paragraph) and the runner's help text in `scripts/stage2.py`.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request body carries the proposed text for `prompts/04b-review-loop.md` (`plan.md`, "Proposed text for the held prompt") and names the two follow-ups (a writer for phase-6 rows, bead to be created by the orchestrating session; the Where cell, bead coding-harness-mwzv.19).
- Bead: the pull request closes `coding-harness-mwzv.14`, and its last commit carries the trailer `Closes-Bead: coding-harness-mwzv.14`.
- Special runs: none; the tests use local model stand-ins.

## Open decisions

None open. The maintainer's answers stand in `decisions.md#Q-1` and `decisions.md#Q-2`; the agent's own choices stand there under "Decided by the agent".

[DETAIL] The Origin sentence stands inside `ANSWER_FORMAT`, not in a text of the loop alone. Reason: one place reaches every row prompt, the format retry included, and the phase-6 reviewer invents Origins as well (row P6-1 of change setup-timeout-test-clock, `change`, 2026-12-18).
[DETAIL] Criterion 2 takes Reading B of spec-review row R4: the sentence names neither value in any form, and the test reads its plain text. Reason: a sentence that hands the reviewer the vocabulary invites a reviewer-written `base`, which the Origin check would pass unseen.
[DETAIL] Criteria 6 to 10 rest on the agent's choices, not on a maintainer answer, and carry no Basis line for that reason; each choice stands with its reason in `decisions.md`, "Decided by the agent".

[DETAIL] R1: Reading B — the repair paragraph of `docs/WORKFLOW.md` §4 ("Repairing taken findings") changes with the other two places: for a row its refusal names in `loop.md` it points to `triage --origin`, for a row in `findings.md` to a correction by hand; criterion 11 and the Definition of Done cover that third place, because a document that names the command in one paragraph and a hand edit of the same cell in the next contradicts itself.

[DETAIL] R2: Reading B — "a loop row" in criterion 11 and its refutation means a taken loop row without a `Broke a test` mark; `docs/WORKFLOW.md` names `triage --origin` for that row and, as the refusal sentence of criterion 10 does, the correction by hand for a `fixed` or marked loop row and for a phase-6 row, so the refutation is met only by a text that directs a hand correction of a taken, unmarked loop row's cell.
