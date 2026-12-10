---
title: "Decisions — adr-0021-free-round-record"
category: decisions
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-hf4f
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, adr, review-loop, stage-2]
---

# adr-0021-free-round-record — Decisions

Class: bounded. The change claims `docs/adr/0021-review-swarms-until-clean.md` under `adr_files` (bead `coding-harness-hf4f`), so `interview-minimums` owes five maintainer-answered records.
- `Q-1` to `Q-3` are the maintainer's answers of 2026-12-10. He gave them in interviews in the watch session's window, and the bead's notes record them; the orchestrator copies them here.
- `Q-4` and `Q-5` were written by the night session during night run 2026-12-10-a. The maintainer answered them the same day in the watch session's window, and the watch session relayed the answers.

## Q-1 · Does part 2, the cause in the rejection status, come before the shadow changes?

asked: 2026-12-10
answer: "(a) part 2, the cause in the rejection status, comes after the ten shadow changes of coding-harness-3rtn, not before" — as recorded in bead coding-harness-hf4f, notes of 2026-12-10.
answered_by: maintainer
status: answered
context: |
  Topic: bead coding-harness-hf4f part 2. Each rejected loop row would carry one of a small fixed set of causes: already settled, not introduced here, runner-owned, measured false, unreadable input, other.
  Intention: the share of each cause, per model, becomes a number in the report. The question came up now because bead coding-harness-3rtn's ten shadow changes calibrate the review loop, and a new status field could disturb that calibration.
  Today: a rejection is free text, and the watch session grouped 59 rejections by keyword on 2026-12-10.
  Repository change: none in this change; part 2 is a later change.
  Architecture change: none.

In the context of counting loop-row rejections by cause, facing the running calibration of the ten shadow changes of coding-harness-3rtn, we decided that the cause field comes after those shadow changes, to achieve an undisturbed calibration, accepting that the per-cause numbers wait. — 2026-12-10

## Q-2 · May a free review round carry the extract of the settled record?

asked: 2026-12-10
answer: "(b) A free review round may carry the full extract of the settled record, the same as a paid round. This needs an amendment of ADR 0021, which confines it to the diff, as a decision pull request the maintainer merges" — as recorded in bead coding-harness-hf4f, notes of 2026-12-10; consequence named to him: spec and decision text then goes to free models.
answered_by: maintainer
status: answered
context: |
  Topic: the prompt of a free loop reviewer under ADR 0021 decision 3.
  Intention: fewer rejected rows that report points already settled. It came up now because of the measurement of 2026-12-10: of 59 rejections, 32 by keyword cited a settled point.
  Today: `prompts/04b-review-loop.md` gives a free round the implementation diff and nothing else. A paid round reads the diff against the merge base.
  Repository change: `docs/adr/0021-review-swarms-until-clean.md`, a dated amendment of decision 3. The runner and prompt change follows in part 1.
  Architecture change: the data boundary of a free call widens from code hunks to spec and decision text. The leak check still runs before every call.

In the context of free review rounds that see only the diff, facing rows that repeat settled points and cost hand rejections, we decided that a free round may carry the same bounded extract of the settled record as a paid round, amending ADR 0021 decision 3, to achieve fewer repeated findings, accepting that spec and decision text goes to free models whose data terms are unread. — 2026-12-10

## Q-3 · When is the amendment written, and when does the implementation follow?

asked: 2026-12-10
answer: "the ADR 0021 amendment (a free round may carry the full extract) is written in night run 2026-12-10-a as a decision pull request only; the implementation follows after he merged it" — as recorded in bead coding-harness-hf4f, notes of 2026-12-10 (third interview).
answered_by: maintainer
status: answered
context: |
  Topic: the order of the ADR amendment and the runner change of part 1.
  Intention: no runner code relies on a rule before the maintainer has merged that rule.
  Today: ADR 0021 decision 3 is unamended.
  Repository change: this change folder and the ADR section, as decision pull request #546.
  Architecture change: none beyond Q-2.

In the context of the hf4f amendment, facing a night run that could also write code, we decided that night run 2026-12-10-a writes the amendment as a decision pull request only and the implementation follows the maintainer's merge, to achieve that code never runs ahead of the decision record, accepting one more pull request. — 2026-12-10

## Q-4 · How large may the extract be in a free round?

asked: 2026-12-10
answer: "Höchstens 300 Zeilen (Empfohlen)" — option (a): above that the runner cuts at whole items (criteria, [DETAIL] lines, non-goals, slice cuts) and names the cut in the prompt. Relayed by the watch session, interview of 2026-12-10 (16:32Z).
answered_by: maintainer
status: answered
context: |
  Topic: the bound on the settled-record extract in a free call. The amendment says "one bounded extract" but names no number.
  Intention: free models have smaller context windows, and every added line competes with the diff. The question comes up now because the gate needs five answers before the amendment merges, and part 1 needs the number.
  Today: `REVIEW_DIFF_MAX_LINES = 4000` bounds the diff of a paid round. No bound exists for an extract.
  Repository change: one sentence in the amendment (the bound and what happens above it); the constant in part 1.
  Architecture change: none.
  Offered: (a) at most 300 lines; above that, the runner cuts at whole items in the order criteria, [DETAIL] lines, non-goals, slice cuts, and names the cut in the prompt (the orchestrator's recommendation). (b) No bound of its own; the extract counts against the diff budget. (c) Another number.

In the context of the settled-record extract in a free review call, facing small free context windows and an amendment that named no bound, we decided that the extract holds at most 300 lines and that above it the runner cuts at whole items and names the cut in the prompt, to achieve a predictable prompt size, accepting that a long record reaches a free reviewer incomplete. — 2026-12-10

## Q-5 · Which free models may receive the extract?

asked: 2026-12-10
answer: "Alle schon zugelassenen (Empfohlen)" — option (a): every free model the loop admits today; one list. Shown to him before answering: the free models' terms are mostly unread; the Go page lists several as "Not ZDR"; the explicitly training ones are already excluded; the extract is framework text, not customer data; the leak check still runs. Relayed by the watch session, interview of 2026-12-10 (16:32Z).
answered_by: maintainer
status: answered
context: |
  Topic: the data boundary of the amendment. Spec and decision text would go to free models whose retention and training terms are unread.
  Intention: Q-2 accepted that consequence in general. This question settles whether it holds for every admitted free model or only for some.
  Today: free models are admitted by the suffix policy (`free_stage`, `online_free` in `model-endpoints.yaml`), and their terms are not read.
  Repository change: one sentence in the amendment; the selection in part 1.
  Architecture change: none if (a); a second admission list if (b).
  Offered: (a) every free model the loop already admits, as Q-2 reads (the orchestrator's recommendation: one list, and the leak check still runs). (b) Only free models with a dated terms reading. (c) Free models receive the extract only for changes without a `confidential` tag.

In the context of sending settled-record text to free reviewers, facing free models whose terms are mostly unread, we decided that every free model the loop already admits receives the extract, with no second admission list, to achieve one list and the full benefit of the extract, accepting that framework spec and decision text reaches models whose retention is unread or not zero. — 2026-12-10
