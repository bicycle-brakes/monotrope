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

The downside was shown to the maintainer with the question, in the orchestrating session's words: "Eine solche Zeile kann eine nie korrigierte Ortsangabe behalten" (such a row can keep a location that was never corrected), in the loop record and later in `findings.md`. The context above is this change's draft of the question. The option the maintainer saw and took, in the orchestrating session's words: 1a "Alle außer dem einfachen taken. Nachteil: Eine solche Zeile kann eine nie korrigierte Ortsangabe behalten." (all decisions except the plain taken; downside: such a row can keep a location that was never corrected).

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

The option the maintainer saw and took, in the orchestrating session's words: 2a "Ja. Die Liste der geprüften Schreibweisen bleibt geschützt. Die Verweigerung wird nur noch dort geprüft, wo triage den Ort liest." (yes; the list of tested spellings stays protected; the refusal is tested only where triage reads the location). No separate downside was shown with it; the clause after "accepting" restates what the answer itself does to the test.

## Q-3 · Ambiguity R2-3

asked: 2026-12-18
answer: "1. Frage 3 → 3a („wie heute eingelesen“): 3b wäre unsinnig: Die Neu-Nummerierung (L13-1) und das Zusammenfassen von | im Befundtext sind bestehendes Kernverhalten des Parsers und dürfen in diesem kleinen Fix nicht angefasst werden. 2. Frage 4 → 4a (zweiter Satz nur für Linsenrunden): Geprüft an scripts/stage2.py:19292: admit_loop_rows läuft wirklich nur bei stage['kind'] in ('focused', 'free-round'), nicht bei den älteren Stufen. Mit 4b würde der Prompt bei älteren Stufen nachweislich lügen (was im nächsten Review garantiert ein false-statement-Finding erzeugt); mit 4c würde die Schutzregel aus PR #588 verloren gehen. Kleiner Hinweis für Claude: Beim Aufteilen von LOCATION_SENTENCE (scripts/stage2_review_lenses.py:47) die festen Wortlaut-Tests aus PR #588 (tests/test_stage2_review_lenses.py) sauber auf die Kombination beider Sätze mitziehen." (pasted text the maintainer sent as his answer to questions 3 and 4, verbatim except that the double quotes inside `stage["kind"] in ("focused", "free-round")` are written as single quotes here; relayed by the orchestrating session; this record is its point 1)
answered_by: maintainer
status: answered
context: |
  Topic: what "every other cell of the row stays as the reviewer wrote it" means in criterion 6 of the spec, which says that only the Where cell is rewritten when the review loop takes a reviewer's answer.
  Intention: Opus row R2-3 of the spec review (2026-12-18) showed two readings; a test of the criterion would be written differently under each.
  Today: the runner already changes two things when it reads an answer: it replaces the reviewer's ID with its own number (for example L13-1), and it folds a row with too many cells into the Finding cell, joined by an escaped pipe.
  Repository change: under 3a nothing beyond the Where cell changes and the criterion says "as the runner reads the row today"; under 3b the renumbering and the folding would have to be rebuilt.
  Architecture change: none under 3a.
  Options shown, in the orchestrating session's words: 3a "Gemeint ist „wie heute eingelesen“. Der Change fügt keine weitere Bereinigung anderer Zellen hinzu, und das heutige Einlesen bleibt." (meant is "as read today"; the change adds no further cleaning of other cells, and today's reading stays); 3b "Wortwörtlich, Zeichen für Zeichen. Dann müssten Neu-Nummerierung und Zusammenfassen umgebaut werden" (verbatim, character by character; then renumbering and folding would have to be rebuilt).

In the context of a criterion that keeps every cell but the Where cell as the reviewer wrote it, facing a runner that already renumbers the ID and folds surplus cells into the Finding when it reads an answer, we decided that the criterion means the row as the runner reads it today and that this change adds no further rewriting of any other cell, to achieve that the small fix leaves the parser's existing behaviour alone, accepting that a stored row is not character for character what the reviewer wrote. — 2026-12-18

No separate downside was shown with 3a; the clause after "accepting" restates what the answer itself leaves as it is.

## Q-4 · Ambiguity R2-7

asked: 2026-12-18
answer: "1. Frage 3 → 3a („wie heute eingelesen“): 3b wäre unsinnig: Die Neu-Nummerierung (L13-1) und das Zusammenfassen von | im Befundtext sind bestehendes Kernverhalten des Parsers und dürfen in diesem kleinen Fix nicht angefasst werden. 2. Frage 4 → 4a (zweiter Satz nur für Linsenrunden): Geprüft an scripts/stage2.py:19292: admit_loop_rows läuft wirklich nur bei stage['kind'] in ('focused', 'free-round'), nicht bei den älteren Stufen. Mit 4b würde der Prompt bei älteren Stufen nachweislich lügen (was im nächsten Review garantiert ein false-statement-Finding erzeugt); mit 4c würde die Schutzregel aus PR #588 verloren gehen. Kleiner Hinweis für Claude: Beim Aufteilen von LOCATION_SENTENCE (scripts/stage2_review_lenses.py:47) die festen Wortlaut-Tests aus PR #588 (tests/test_stage2_review_lenses.py) sauber auf die Kombination beider Sätze mitziehen." (the same pasted text, verbatim with the same change of quotes; relayed by the orchestrating session; this record is its point 2)
answered_by: maintainer
status: answered
context: |
  Topic: what becomes of the clause "a row whose Where cell holds no `path:line` is not admitted", with which the location sentence for reviewers ends today, once that sentence goes to every review-loop prompt.
  Intention: Opus row R2-7 of the spec review (2026-12-18): the rule of that clause holds only in the focused stages; the older stages write every readable row.
  Today: only the focused seat and a focused run's free round get the sentence, and only there the admission (`admit_loop_rows`) leaves a row without `path:line` out.
  Repository change: under 4a the clause becomes a second sentence of its own that only the prompts of the stages with the admission carry; every stage gets the form rule. Under 4b the clause stays in the one sentence for all stages; under 4c it is dropped.
  Architecture change: none.
  Options shown, in the orchestrating session's words: 4a "Der Halbsatz wird ein eigener zweiter Satz, den nur die Linsenrunden sehen. Alle Stufen bekommen die Formregel, und kein Modell liest eine Regel, die für es nicht gilt." (the clause becomes a second sentence of its own that only the lens rounds see; every stage gets the form rule, and no model reads a rule that does not hold for it); 4b the clause stays for all stages; 4c the clause is dropped.

In the context of a location sentence that from now on goes to every review-loop prompt, facing a closing clause whose rule holds only where the admission runs, we decided that the clause becomes a second sentence carried only by the prompts of the stage kinds `focused` and `free-round`, and that the fixed-wording tests of pull request 588 move to the pair of sentences, to achieve that every stage is told the form and no model is told a rule that does not apply to it, accepting two sentences and their tests in place of one. — 2026-12-18

No separate downside was shown with 4a; the clause after "accepting" restates what the answer itself brings. The maintainer checked at `scripts/stage2.py:19292` that `admit_loop_rows` runs only for the stage kinds `focused` and `free-round`; the sub-agent read the same lines at `origin/main` `a751dbb79`. He names `LOCATION_SENTENCE` at `scripts/stage2_review_lenses.py:47`; at `a751dbb79` the constant begins at line 54.

## Q-5 · Ambiguity R3-2

asked: 2026-12-18
answer: "Frage A: ganz klar a (logisch konsistent, keine 3. Spec-Runde, geht sofort in Plan & Bauen)." (the maintainer's answer, verbatim; relayed by the orchestrating session on 2026-12-18)
answered_by: maintainer
status: answered
context: |
  Topic: whether the `Resumed:` note of a resumed review-loop round still names a saved answer that the round drops because its Where cell is unreadable, and where the new line for that answer stands.
  Intention: Opus row R3-2 of the spec review, round 2 (2026-12-18): criterion 5 adds one line per unreadable saved answer "where the `Resumed:` note stands" and has the model called again, but does not say whether the dropped model stays in the `Resumed:` note.
  Today: `_resumed_seats` in `scripts/stage2.py` writes the note "Resumed: <models> answered in an earlier attempt of this round on the same input; they are not called again." and names every saved answer it returns.
  Repository change: reading B of the row (option a below): the `Resumed:` note names only the saved answers that are replayed, a dropped model gets a line of its own, and when no saved answer is left the `Resumed:` note is not written. A test of the round's notes expects the replayed model only in the note and the dropped model in its own line.
  Architecture change: none.
  Options shown, in the orchestrating session's words: a) "Die Notiz nennt nur die wirklich wiederverwendeten Antworten (empfohlen). Das verworfene Modell bekommt eine eigene Zeile. Ist keine Antwort mehr übrig, entfällt die Notiz." (the note names only the answers that are really reused (recommended); the dropped model gets a line of its own; when no answer is left the note is dropped); b) "Die Notiz nennt weiter alle gespeicherten Antworten, und die neue Zeile kommt dahinter. Das Protokoll sagt dann über dasselbe Modell „nicht erneut gefragt“ und „erneut gefragt“." (the note keeps naming all saved answers and the new line follows; the record then says "not asked again" and "asked again" of the same model). Option a is reading B of the row, option b is reading A.

In the context of a resumed round whose saved answer holds a Where cell the strict reader refuses, facing a `Resumed:` note that says of every saved answer that its model is not called again, we decided that the `Resumed:` note names only the saved answers that are replayed and is not written when none is left, and that each dropped answer gets one line of its own that names the model, to achieve that the record never says of one model both that it was not called again and that it was, accepting that the note is no longer a list of every answer the run saved. — 2026-12-18

No separate downside was shown with option a; the clause after "accepting" restates what the answer itself does to the note. The downside shown with option b was the contradiction in the record. The maintainer's reason in his words: logically consistent, no third spec round, goes straight into plan and build.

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

Opus rows R2-1, R2-3 and R2-7 are answered by the maintainer in Q-2, Q-3 and Q-4; R2-6 follows Q-1.

[DETAIL] Opus row R2-6: with Q-1 answered as recommended, the opening sentence, the last clause of criterion 10 and criterion 11 stand as written; the spec's Open decisions no longer call anything open on Q-1.

[DETAIL] Opus row R3-1 (round 2), the orchestrating side's choice: the location sentence says that an answer with an unreadable Where cell is not accepted, and no longer that it is asked again. Reason: whether a second call follows depends on the caller (none for a substitute, for the second call itself or after the deadline), and the maintainer's answer Q-4 wants no model told a rule that does not hold for it; "not accepted" is true in every loop prompt.

Opus row R3-2 (round 2, `[AMBIGUITY]`: whether the `Resumed:` note still names a saved answer that is dropped) is answered by the maintainer in Q-5: reading B.
