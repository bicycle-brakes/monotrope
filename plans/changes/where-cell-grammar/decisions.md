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

## Q-1 · May a rejection be recorded on a row whose Where cell cannot be read

asked: 2026-12-18
answer:
answered_by:
status: open
context: |
  Topic: whether the decision command `triage` may record `rejected` on a review-loop row without reading the row's Where cell (the cell that names the files and lines a finding is about).
  Intention: bead coding-harness-mwzv.19 asks for it as its third point; on 2026-12-18 three rejections of change routes-without-codex (rows L13-1 to L13-3) were refused because the reviewer had joined the places with a slash, and the lane stood until a hand edit of the loop record was allowed.
  Today: `triage` reads the Where cell for every decision and refuses when a token looks like a path but is not an exact tracked path. That is the boundary the maintainer set on 2026-11-10 (archived change triage-verb): triage does not guess, the location is corrected by hand first. The reading is only used for one thing: refusing a plain `taken` on a row that names test files only.
  Repository change: in `scripts/stage2.py` the command reads the Where cell only when the decision is not `rejected`; a rejection is written whatever the cell holds. The test that holds "an unrecognised token refuses every decision" changes to "every decision except a rejection", and the `triage` entry of `docs/WORKFLOW.md` §4 says so.
  Architecture change: none. The strict reader and its four spellings stay as they are; the boundary of 2026-11-10 keeps holding for every taken decision.
  Options shown: (recommended) a rejection needs no readable place, downside a rejected row may keep a Where cell nobody ever corrected, in the loop record and later in `findings.md`; (1) keep the refusal for every decision, downside each rejection of a row with an unreadable cell in a record written before this change still needs a hand edit the maintainer must allow.

The record is open: the question goes to the maintainer through the orchestrating session. The spec is written on the recommendation (criterion 8) and changes with another answer.

## Decided by the agent

[DETAIL] Class `bounded`: the change makes an existing flow (answer intake, the format retry, `triage`) apply a rule the repository already has, the strict reader; it adds no verb, no option and no record field. Appetite 3 hours of phase 4, repairs included: one check at intake, a small normaliser, one branch in `triage`, the sentence and their tests.

[DETAIL] What happens after the second unreadable answer is not a new decision. The bead asks that an unreadable Where cell count as a malformed answer; the maintainer's answer of 2026-10-24 (notes of bead coding-harness-70rw) settles what a malformed answer costs: one second call with the format reminder, both answers recorded, and a second malformed answer fails the member as before. The alternative, keeping the member's other rows and leaving only the unreadable row out, would let a round count clean although a finding was left out for its form, the fault bead coding-harness-76os describes.

[DETAIL] The normalisation happens at intake and its result is what the loop record keeps; the strict reader behind `triage` is not made more tolerant. Reason: the bead says "at intake, before the strict read", and the boundary of 2026-11-10 (triage does not guess) then stays untouched. The other reading, teaching the strict reader itself to skip the separators, would also make records written before this change readable, but it changes what `triage` accepts, which is the maintainer's boundary.

[DETAIL] The normalisation changes two things and nothing else: every backtick is removed, and a slash that stands alone between whitespace becomes a comma. Commas and semicolons already separate places for the strict reader and need nothing. Brackets or parentheses around places, prose with a slash or a dot, and a place the repository does not track are not normalised: they are asked again. Reason: each further rule would be a guess about what the reviewer meant, and the second call costs one request.

[DETAIL] The round writes no note when the normalisation changed a cell. Reason: it removes backticks and replaces a lone slash, never a path, a line or a word, and a note on nearly every row would bury the round's other statements.

[DETAIL] The check applies to every review-loop stage kind and to a saved answer that a resumed round replays, not only to the focused stages. Reason: `triage` reads every loop row, whichever stage wrote it; a saved answer bypasses the call path.

[DETAIL] The location sentence goes to every review-loop prompt, the legacy free swarm and a legacy paid round included, but not into `ANSWER_FORMAT`. Reason: a seat that is judged by a form must be told the form before its first answer; `ANSWER_FORMAT` also feeds phase 6 and the spec review, whose Where cells name sections and criteria and are not loop rows. Change review-loop-where-form left the legacy prompts alone because the runner did not judge their rows; with this change it does.

[DETAIL] The admission rule of the focused stages stays: a row needs a `path:line`, and the MINOR cap holds. It runs after the readable check, on the normalised cell. A row that is readable but has no `path:line` is still left out with its reason and not asked again; that asked-again call (maintainer, 2026-12-11, bead coding-harness-76os) remains its own follow-up.

[DETAIL] Only `rejected` skips the reading of the Where cell. `taken — not a test` and `taken — guard test` keep it although they do not use the result. Reason: the bead names the rejection; a taken decision sends a repair to the places the cell names, so an unreadable cell there is worth stopping for.

[DETAIL] A place in a file `git ls-files` does not list (a new file not yet added, a deleted file, a directory) is unreadable at intake as it is for `triage` today. Reason: one grammar means the same reader with the same tracked set; widening it for intake alone would bring the second grammar back. The second call tells the reviewer which token was refused. The limit is named in the spec.
