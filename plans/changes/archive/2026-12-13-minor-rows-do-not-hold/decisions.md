---
title: "Decisions — minor-rows-do-not-hold"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-fyf8
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, spec-review]
---

# Decisions — minor-rows-do-not-hold

Phase-1a record for `minor-rows-do-not-hold` (bead `coding-harness-fyf8`).

## Q-1 · Small spec-review rows from round two on

asked: 2026-11-28
answer: "Build it — maintainer answered on 2026-11-28 ('mache das') and on 2026-12-04 (chat, A): from round two on, [AMBIGUITY] and MINOR rows the orchestrator answers as [DETAIL] in Open decisions do not stale the newest review; the orchestrator writes the rule sentence into AGENTS.md on the pull request, and the maintainer merges it."
answered_by: maintainer
status: answered
context: |
  Topic: whether small spec-review rows hold a lane after round two.
  Intention: night runs do not stop on details.
  Today: any change to spec.md after the newest review makes implement refuse it as stale, and after round three only the maintainer may answer.
  Repository change: scripts/stage2.py, its tests and one sentence in AGENTS.md.
  Architecture change: none.

In the context of lanes that park on minor rows, facing a choice between building the exception and keeping every row a stop, we decided to build it, to keep night runs moving, accepting that the orchestrator settles small details itself — 2026-12-04

## Orchestrator `[DETAIL]` resolutions for round-1 spec review (S-1..S-11, 2026-12-05)

The change is `class: bounded`; the orchestrator settles these rows under WORKFLOW §4.

- **[DETAIL] S-1:** reading B, as Q-1's answer says: an orchestrator's detail answer releases the `[AMBIGUITY]` row it names from round two on; no `Q-<n> · Ambiguity` record is needed for it.
- **[DETAIL] S-2:** reading A. A row is released only when the exception itself applies, that is when the only body changes since the review are eligible detail answers.
- **[DETAIL] S-3 and S-4:** the bead's reading. Once a detail answer has been added since the review, any other body change in any version makes the review stale; the final-draft route then does not admit it either. The final-draft route stays unchanged for edits that add no detail answer (criterion 8).
- **[DETAIL] S-5:** the refuting cases name inputs today's code refuses: the newest review at round two plus one detail-only edit, and the newest review at round three plus two separate detail-only commits.
- **[DETAIL] S-6:** one detail answer is one line `[DETAIL] S-<n>: <answer and reason>` in Open decisions. `S-<n>` must occur exactly once as a row ID in the newest qualifying review block; an entry names exactly one row. The text after the colon must not be empty; its content is not judged.
- **[DETAIL] S-7:** Open decisions runs from the line `## Open decisions` to the next line starting `## ` outside a fenced block, or to the end of the file. A missing, duplicated or fenced heading is an unreadable section, and the exception does not apply. The reviewed section's lines must reappear unchanged and in order in the new section; added lines may only be detail answers and blank lines.
- **[DETAIL] S-8:** reading B. The template placeholder line `None open.` may be removed when the first detail answer is added; no other reviewed line may go.
- **[DETAIL] S-9:** reading B. Only rows whose Severity cell is `MINOR` or `[AMBIGUITY]` are eligible; a MAJOR or BLOCKER row holds as today, whatever its Finding text starts with.
- **[DETAIL] S-10:** the exception applies only when the newest qualifying review is a full Opus review; a fallback block keeps today's rules, including its Opus re-check.
- **[DETAIL] S-11:** the change also rewrites the night-run sentence in `docs/WORKFLOW.md` on non-BLOCKER answers and §4 step 4, and `prompts/02a-spec-review.md` names the exception; the Definition of Done lists the prompt. Criterion 9 is refuted as well when either document still says that only the maintainer settles every `[AMBIGUITY]` row.

## Orchestrator `[DETAIL]` resolutions for round-2 spec review (S-1..S-11, 2026-12-05)

- **[DETAIL] S-1:** reading B. Severity only decides eligibility; an open MAJOR or BLOCKER row neither stops the exception nor refuses implement beyond today's rules (Non-goals: review qualification unchanged).
- **[DETAIL] S-2:** a detail answer counts only when its line was added after the newest qualifying review; lines that review already read are not answers to it.
- **[DETAIL] S-3:** in criteria 3 and 8, "a detail answer is added" means any added line in Open decisions that begins with `[DETAIL]`, eligible or not. A criterion edit together with such a line is refused.
- **[DETAIL] S-4:** reading A. An unreadable section only takes the exception out of play; the existing rules, the final-draft route included, then decide.
- **[DETAIL] S-5:** reading A. The Severity cell must be exactly `MINOR` or `[AMBIGUITY]`; `[AMBIGUITY] BLOCKER` and similar cells hold as today.
- **[DETAIL] S-6:** reading A. The Opus re-check of a fallback is an Opus review; once it is the newest block, the exception applies to it. Only a fallback block itself is excluded.
- **[DETAIL] S-7:** in a night run, answers to MINOR and `[AMBIGUITY]` rows go into the spec's Open decisions as detail answers; answers to MAJOR rows keep today's route (a `[DETAIL]` in `decisions.md`, a redraft and a new review).
- **[DETAIL] S-8:** reading B. Only unfenced `## Open decisions` lines count; the section is unreadable when there is none or more than one.
- **[DETAIL] S-9:** a detail answer names the row by the ID the review gave it: `[DETAIL] <row id>: <answer and reason>`; the form `S-<n>` is not required.
- **[DETAIL] S-10:** the second refuting case of criterion 2 is dropped; when another body change prevents the exception, the refusal names the stale review, as today.
- **[DETAIL] S-11:** criterion 11 is also refuted when `AGENTS.md` carries no sentence about the exception or contradicts it. The orchestrator writes that sentence (maintainer, 2026-12-04).

## Q-2 · Ambiguity S-1 (round 3): the exception and a fallback review

asked: 2026-12-05
answer: "Ja — maintainer answered on 2026-12-06 (chat): reading A. Criterion 3 does not apply when the newest qualifying review is a fallback block; a fallback keeps today's rules entirely, as the round-1 answer S-10 says."
answered_by: maintainer
status: answered
context: |
  Topic: the detail-answer exception after a fallback review.
  Intention: the exception stays narrow.
  Today: the round-1 answer S-10 excludes fallback blocks from the exception.
  Repository change: the spec says that criterion 3 follows the same boundary.
  Architecture change: none.

In the context of a fallback review as the newest block, facing a choice between applying criterion 3 and keeping today's rules, we decided to keep today's rules, to keep the exception narrow — 2026-12-06

## Q-3 · Ambiguity S-2 (round 3): what counts as another body change

asked: 2026-12-05
answer: "Ja — maintainer answered on 2026-12-06 (chat): reading A. Any change except added detail lines and blank lines counts as another part of the spec body in criterion 3, as the round-1 answer S-3/S-4 says."
answered_by: maintainer
status: answered
context: |
  Topic: criterion 3's 'another part of the spec body'.
  Intention: a detail answer never carries a substantive edit past review.
  Today: the round-1 answer S-3/S-4 refuses any other body change beside a detail answer.
  Repository change: the spec states the boundary in criterion 3.
  Architecture change: none.

In the context of a round-3 ambiguity of minor-rows-do-not-hold, facing the reading the maintainer chose, we decided as answered above — 2026-12-06

## Q-4 · Ambiguity S-3 (round 3): an unreadable reviewed section beside a readable current one

asked: 2026-12-05
answer: "Ja — maintainer answered on 2026-12-06 (chat) to the corrected recommendation, reading B: a line beginning [DETAIL] in the readable current section that the reviewed body does not hold is an added detail line, so criterion 3 refuses the final-draft route when any other body change comes with it. The orchestrator first recommended reading A and corrected it before the answer, because A would let a criterion edit pass unreviewed beside a detail answer, against Q-3."
answered_by: maintainer
status: answered
context: |
  Topic: criteria 3 and 5 when only the reviewed Open decisions section is unreadable.
  Intention: a detail answer never carries a substantive edit past review (Q-3).
  Today: criterion 5 leaves admission to the existing rules when either section is unreadable.
  Repository change: the spec lets criterion 3 decide in this case.
  Architecture change: none.

In the context of an unreadable reviewed section, facing a choice between the existing rules and criterion 3, we decided criterion 3 decides, to keep criterion edits from passing unreviewed, accepting a new round in this rare case — 2026-12-06
