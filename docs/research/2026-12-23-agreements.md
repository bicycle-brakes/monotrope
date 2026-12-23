---
title: "From a wish to a good agreement: specs, steps, research and the tracker"
category: research
status: proposed
created: 2026-12-23
last_reviewed: 2026-12-23
updated: 2026-12-23
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.6, 2026-12-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research, specs, planning, tracker, experiments]
---

# From a wish to a good agreement

> **State: in work, 2026-12-23.** Written while the trials run; what is still open is
> marked *running*.

## 1. What our own spec rounds brought

Read from all 221 specs under `plans/changes/` and their findings files, at `ce52a4c29`.

| | Result |
|---|---|
| Growth | median 757 words in the first committed draft, 1,111 at the end |
| Do the rounds run dry? | No. Changes with four rounds: median 8.5, 5.5, 4 and 4.5 new rows in rounds 1 to 4. The cheap first round alone: median about 22 rows |
| Were changes with more rounds better at the final review? | No sign of it. Share with a serious finding in the first final review, `bounded` changes: 59% of 88 without a spec review, 44% of 25 with one or two rounds, 68% of 63 with three or more |

The last line is an observation, not a trial: the groups come from different weeks and
different changes. The trial in section 3 is the fairer test.

## 2. Why the tracker grew

841 items, read 2026-12-23. Open items after each month of work: 24 at the start of October, 251
in the first week of November, 427 on 2026-12-20. In 13 of 14 weeks more items came than went.

| Cause | Measured |
|---|---|
| **Priority 3 was a place to forget things** | 309 items, 28 ever closed. Priority 1: 175, of them 162 closed |
| **Epics were subjects, not results** | 21 epics such as "Gates and evidence quality", none ever closed. A subject cannot be finished |
| **The work made its own work** | 190 of 406 open items speak of a finding, a review or a follow-up; 6 name the product LakeSwitch in the title |
| **Rules demanded items** | a small finding could be left alone only by opening an item for it |
| **Nothing took anything away** | 120 open items were not touched again after their first day; no item ever ran out |

## 3. Trials (*running*, state 12:00)

The same cheap writer builds finished changes from different agreements; hidden tests of the
finished change are the truth.

- First committed draft of the spec against the version after all rounds, 15 changes: 72% and
  97% of the wanted tests. The rounds did bring content. A short agreement with the same content
  in about 370 words instead of 930 reaches about 90%. A plan on top adds nothing.
- Of 59 new demands the finished changes were held to, 20 stood nowhere in the wish.
- Starting from the original wish alone, no way of drafting reaches the final version: asking up
  to three questions, or letting the owner correct ten example rows, ends near the first draft.
- Before every model call the old leak check reads the whole repository and its history: 42
  seconds of processor time for a call that took the model 4 seconds.
