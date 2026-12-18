---
title: "Decisions — origin-cell-form"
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
tags: [decisions]
---

# Decisions — origin-cell-form

## Q-1 · Who writes the valid Origin of a taken loop row, and through what

asked: 2026-12-18
answer: "triage setzt sie (Empfohlen)" (dialog answer to the question "Welcher Weg?", verbatim label; relayed by the orchestrating session)
answered_by: maintainer
status: answered
context: |
  Topic: who writes the valid Origin value of a taken loop row (the provenance the review loop's repair brake reads), and through what.
  Intention: bead coding-harness-mwzv.14 asks that the reviewer prompt state the allowed values; phase 1 showed that this and each alternative reverses a standing statement, so the spec could not be written without the maintainer's choice.
  Today: reviewers write anything into the Origin cell; the runner refuses taken rows whose Origin is neither `base` nor `fix-r<N>`; no runner verb writes the cell, so the orchestrating session edits the loop record by hand, each time with the maintainer's consent.
  Repository change: in `scripts/stage2.py` the verb `triage` takes an optional `--origin base|fix-r<N>` and writes the Origin cell together with the Status under the record lock; one sentence in the loop prompts tells reviewers to leave the Origin cell empty because the orchestrator fills it; tests hold the sentence, the allowed values and triage together; the triage sentence of `docs/WORKFLOW.md` §4 and its test move with it; the matching sentence for the held file `prompts/04b-review-loop.md` goes to the maintainer as proposed text.
  Architecture change: none and no ADR; the maintainer's answer of 2026-10-25 (the orchestrator decides Origin, archived change origin-cell, Q-1) stays, and only the WORKFLOW statement that triage changes only the Status cell gives way.
  Options shown: (recommended) triage sets it, downside a new command form on `triage` and a larger change than the bead's wording; (1) the prompt names the values to the reviewer, downside it reverses "no prompt change" and "never leaves it to a reviewer", the refusal no longer forces a decision and the repair brake only bites if the orchestrator still edits `fix-r<N>` by hand; (2) intake blanks invalid values, downside it reverses criterion 6 of the archived origin-cell spec and leaves the hand edit.

In the context of taken review-loop rows whose reviewers write an Origin outside `base` and `fix-r<N>`, facing a runner that refuses such rows while no verb can write the cell, we decided that `triage` takes `--origin base|fix-r<N>` and writes the Origin cell with the Status under the record lock, and that the loop prompts tell reviewers to leave the Origin cell empty, to achieve that the orchestrator sets provenance at the moment it decides a row without editing the loop record by hand, accepting a new command form on `triage` and a larger change than the bead's wording. — 2026-12-18

With the answer the maintainer stated: his ownership answer of 2026-10-25 stays; only the WORKFLOW statement "triage changes only the Status cell" gives way; `prompts/04b-review-loop.md` is not edited, the exact sentence goes into a proposal the pull request body carries.

## Q-2 · What a reviewer writes into the Origin cell

asked: 2026-12-18
answer: "Ja, `—` (Empfohlen)" (dialog answer to the question "Sollen die Prüfmodelle `—` schreiben?", verbatim label; relayed by the orchestrating session)
answered_by: maintainer
status: answered
context: |
  Topic: what reviewers put into the Origin cell (the provenance column of a finding row), now that the decision command `triage --origin` sets the real value.
  Intention: the answer to Q-1 says reviewers leave the cell empty; spec-review row R3 (BLOCKER, Opus, 2026-12-18) showed that an empty cell makes released rows and phase-6 rows unreadable for the findings reader.
  Today: reviewers write any word, so the cell is rarely blank; the findings reader (`scripts/findings_reader.py`) asks only that Origin is not blank, the maintainer's rule of 2026-11-20, and counts a row with a blank one as a gap.
  Repository change: the prompt sentence says to write `—` in the Origin cell, and that the orchestrator sets the value when it decides the row, instead of "leave it empty"; `—` is what the runner already writes for "no test mark", it is not blank, so the findings reader stays untouched, and it is no valid Origin, so the runner still refuses a taken row until `triage --origin` sets it. Everything else stays as decided in Q-1.
  Architecture change: none.
  Options shown: (recommended) reviewers write `—`, downside a reviewer who still leaves the cell blank produces a gap, as can happen today; (1) keep "empty" and let the findings reader accept a blank Origin, downside it changes the rule of 2026-11-20 in a file outside this change and touches what the phase-6 route reads; (2) keep "empty" and let intake write `—` into an empty cell, downside the runner rewrites a reviewer's cell, against criterion 6 of the archived origin-cell change.

In the context of an Origin sentence that told reviewers to leave the cell empty, facing a findings reader that counts a released or phase-6 row with a blank Origin as a gap, we decided that the sentence tells reviewers to write `—` in the Origin cell and that the findings reader's rule of 2026-11-20 stays untouched, to achieve that rows stay readable after release while the runner still refuses a taken row until `triage --origin` sets its Origin, accepting that a reviewer who still leaves the cell blank produces a gap as today. — 2026-12-18

This answer replaces the words "leave the Origin cell empty" of Q-1; the rest of Q-1 stands.

## Decided by the agent

[DETAIL] Phase-6 rows: the prompt sentence reaches the phase-6 reviewer, a writer for phase-6 rows does not belong here. The sentence stands in `ANSWER_FORMAT`, from which the phase-6 and spec-review formats are derived, so the phase-6 reviewer is told the same thing at no extra cost. Setting the Origin or the Status of a phase-6 row is left out: that row lives in `findings.md`, a tracked repository file written by the `review` verb, while `triage` owns only the loop record outside the repository, its lock and loop ids; a second writer for `findings.md` is a change of its own, a follow-up whose bead the orchestrating session creates (dirty-tree rules, the newest-block rule, Status forms of phase 6), and the phase-6 route in `scripts/stage2.py` is being rebuilt by change routes-without-codex. Evidence for the follow-up: row P6-1 of change setup-timeout-test-clock, Origin `change`, 2026-12-18. Until then a phase-6 row's Origin is corrected in `findings.md` by hand as today; with the sentence the cell at least carries the placeholder instead of an invented word.

[DETAIL] Intake keeps a reviewer's Origin as written, empty or not, and the runner refuses a taken row with an invalid one as today. Criterion 6 of the archived origin-cell spec (`tests/test_stage2.py::test_reviewer_origin_is_not_filled_automatically`) stays untouched: what a reviewer wrote is evidence, and with `--origin` the correction is one option on the decision the orchestrator records anyway, so blanking would buy nothing.

[DETAIL] `--origin` stays optional, as the maintainer's answer words it ("the option"). A taken decision recorded without it on a row whose Origin is not valid still succeeds and prints a notice that names the option; the refusal of the consuming verbs remains the net. Reason: every existing call form keeps working, and the gap is visible at the moment of the decision.

[DETAIL] `--origin` belongs to taken decisions only; with `rejected` it is refused. Reason: a rejected row needs no provenance (archived origin-cell spec, criterion 5), and a value there would read as a decision nobody took.

[DETAIL] The unparseable Where cell named beside the bead (change setup-timeout-test-clock, loop row L2-2) stays out. It was held by the strict reader `where_locations`, not by the Origin check: two readers with two grammars for one cell (`research.md`, "The Where case named beside it"). That is another rule with another choke point; the follow-up is bead coding-harness-mwzv.19 (intake refuses what triage cannot read).

[DETAIL] Appetite: 2 hours of phase 4, repairs included. Reason: one option, one sentence, their tests and two documentation paragraphs; the precedent change review-loop-where-form took 1 hour for the sentence alone.

[DETAIL] `--origin` on any invocation other than the verb `triage` is refused, the verb-less inventory included (spec, criterion 9). Reason: the runner already refuses every option outside its verb; an option that is silently ignored would look as if it had set something.

[DETAIL] The Origin refusal carries one fixed sentence with the `triage` command form in placeholders, the same for every refused row (spec, criterion 10). Reason: the runner cannot know the value, since only the orchestrator decides causality, and a text that depends on which rows are refused would need a second reading of the rows for a hint.

[DETAIL] `triage` keeps its refusals for a `fixed` row and for a row that carries a `Broke a test` mark, with `--origin` too (spec, criterion 7). Reason: a row reaches those states only after a repair, and `repair` refuses before any call while a selected row's Origin is invalid, so the case arises only in legacy records; re-deciding finished repair evidence is what those refusals exist to prevent.

[DETAIL] An `--origin` value is trimmed like a record cell before it is checked and written, and the notice of criterion 8 goes to standard error as a `notice:` line. Reason: the Origin check reads trimmed cells, so trimming keeps one meaning of "valid"; the runner's other notices go to standard error, and standard output keeps the one line callers already read.

[DETAIL] Spec-review row R1, orchestrating side, to be confirmed by the maintainer: Reading B. The repair paragraph of `docs/WORKFLOW.md` §4 changes with the verb list and the row-decision paragraph. Reason: Reading A leaves one paragraph naming `triage --origin` and the next directing a hand edit of the same cell.

[DETAIL] Spec-review row R2, orchestrating side, to be confirmed by the maintainer: Reading B. "A loop row" in criterion 11 means a taken loop row without a `Broke a test` mark; `docs/WORKFLOW.md` names the hand correction for a `fixed` or marked loop row and for a phase-6 row. Reason: Reading A would have the document point at a command that `triage` refuses for those rows, against the runner's own refusal sentence.

[DETAIL] Spec-review row R4: Reading B, the Origin sentence names neither valid value in any form (spec, criterion 2). Reason: handing the reviewer the vocabulary invites a reviewer-written `base` that passes the Origin check unseen.
