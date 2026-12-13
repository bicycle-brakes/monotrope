---
title: "Decisions — spec-review-further-rounds"
class: bounded
status: accepted
implementation_status: done
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-08", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# Decisions — spec-review-further-rounds

## Q-1 · A maintainer record admits one further spec-review round each time

asked: 2026-12-08
answer: "A – erst den Runner erweitern (meine Empfehlung): Eine kleine eigene Änderung erlaubt je Maintainer-Eintrag eine weitere Opus-Runde. Der night-launcher bekommt dann eine echte Runde auf seiner Schlussfassung."
answered_by: maintainer
status: answered
context: |
  Topic: how many spec-review rounds the runner admits, and who releases a further one.
  Intention: fix the cause — a large spec that the maintainer wants reviewed again gets a real Opus round, not a read by hand the runner cannot count.
  Today: `review_round_open` in `scripts/stage2.py` admits three rounds and a fourth by a maintainer record headed `Q-<n> · Fourth spec-review round` whose answer begins `authorized` (`fourth_round_authorized`); after four rounds the rule says the change is re-sliced. night-launcher (bead coding-harness-a6ns.5) stood there on 2026-12-08: four rounds, a read by hand the maintainer asked for (rows S-79 to S-88), two redrafts, and implement refused its review as stale with no verb left to review it. Offered: extend the runner first (the orchestrator's recommendation); move the spec to a fresh change folder; reword the spec so the admission's count passes, which goes around the gate.
  Repository change: every round beyond the third needs its own answered maintainer record in the change's `decisions.md`; one record releases exactly one round. The fourth round's existing record keeps working unchanged. A fifth and any later round is released by a record headed `Q-<n> · Further spec-review round <N>` that names the round number and whose answer begins `authorized`; a record releases only the round it names, and a round whose number is not the next one is not released. Without a record the verb refuses as today and names the record it needs. `docs/WORKFLOW.md` and `prompts/02a-spec-review.md` say this in place of "after four rounds the change is re-sliced"; re-slicing stays the maintainer's other choice.
  Architecture change: none. Admission rule of one verb; no new gate, no new file kind.

In the context of a spec that four rounds did not settle, facing a choice between a further round by record, a fresh change folder and going around the admission, we decided that a maintainer record releases one further Opus round each time, to keep every review inside the runner where implement can count it, accepting that the number of rounds is bounded only by the maintainer's own records. — 2026-12-08

## Details settled by the orchestrator (2026-12-08)

- **D-1:** the detail-answer exception and the currency rules are unchanged; a further round is an ordinary Opus round with its own fingerprint, after which the existing rules apply to that newest review.
- **D-2:** the refusal after round four names the exact heading and the next round number.
- **D-3:** tests: a planted record for round five releases round five and not round six; a record naming round six while four rounds stand releases nothing; a declined or quoted record releases nothing; the fourth-round record still releases only round four.
- **D-4:** the class is bounded: one admission rule, its tests, two document sentences. `docs/WORKFLOW.md` and the prompt are held paths where they are held; such an edit is the orchestrator's own step after the accepted attempt.

## Spec review round 1 — settled by the orchestrator (2026-12-09)

Four rows, inside Q-1.

- **[DETAIL] S-1:** reading B. A `Further spec-review round <N>` record releases the next round from four on, so `Further spec-review round 4` releases round four; the `Fourth spec-review round` heading keeps releasing round four as today. The refusal after three rounds names both headings.
- **[DETAIL] S-2 (MAJOR, settled here and in the plan):** implement's admission refusals name the same remedy as the verb: once three or more rounds stand, every refusal that pointed to a fourth round names the record for the next round — its exact heading with the round number — or re-slicing. The message "no further review round can run" goes.
- **[DETAIL] S-3 (MAJOR, settled here and in the plan):** criterion 8 names its texts: the Gate line of `prompts/02a-spec-review.md`, row 2a of the phase table and the section "The spec review before the plan card" in `docs/WORKFLOW.md`, and the matching row of `AGENTS.md`. Each says that a round beyond the third needs its own maintainer record. The doctrine test reads these places and fails when one still states a fixed upper number of rounds. Where a path is held, the edit is the orchestrator's step after the accepted attempt, and the test is written to go green with it.
- **[DETAIL] S-4:** the heading is matched whole and without regard to case: `Further spec-review round <N>`, `<N>` in decimal digits without a leading zero, nothing after it. `round 50` does not release round five.

## Spec review round 2 — settled by the orchestrator (2026-12-09)

Six rows (S-5 to S-10), inside Q-1.

- **[DETAIL] S-5:** reading A. After exactly three rounds every remedy names both headings, `Q-<n> · Fourth spec-review round` and `Q-<n> · Further spec-review round 4`, as the verb's refusal does; from four rounds on it names the numbered heading for the next round.
- **[DETAIL] S-6:** reading B. The open-ambiguity refusal names three ways: the record for the next round, the maintainer's `Q-<n> · Ambiguity <row id>` settlement, which keeps working, and re-slicing.
- **[DETAIL] S-7:** reading A. The answer is read as the fourth-round grant is read today: leading quotation marks and case are ignored, so `answer: "Authorized — round five"` releases. "Quoted" in criterion 5 means a note that quotes the rule, not an answer in quotation marks.
- **[DETAIL] S-8:** the section "The spec review before the plan card" of `docs/WORKFLOW.md` and the section "After the spec review" of `prompts/02-spec.md` give the numbered heading in full, `Q-<n> · Further spec-review round <N>`; the doctrine check requires it in both, beside the fourth-round form.
- **[DETAIL] S-9:** criterion 8's places also name the `spec-review` entry of the verb list in `docs/WORKFLOW.md` and the section "After the spec review" of `prompts/02-spec.md`; no named place keeps a fixed upper number of rounds.
- **[DETAIL] S-10:** when the record for the next round exists, a stale-review remedy says to run `spec-review` again and names the round the record releases; it states how many rounds have run and no upper number. The open-BLOCKER and detail-answer remedies read the record the same way.

## Spec review round 3 — settled by the orchestrator as detail answers (2026-12-09)

Two rows (S-11, S-12), inside Q-1. They go into the spec as detail lines and nothing else in the spec body changes.

- **[DETAIL] S-11:** no runner refusal or remedy keeps the hard-stop wording. A text that says no round runs after the fourth, or that counts rounds "of three", fails the check even when it also names the numbered heading; the tests assert the absence of both phrases in the verb's refusal and in implement's remedies.
- **[DETAIL] S-12:** reading A. The two refusals that end in "commit the spec, then rerun spec-review" (reviewed fingerprint in no commit; body versions not countable) keep their text at every round count. Only remedies that today name a fourth round or a count "of three" change.
