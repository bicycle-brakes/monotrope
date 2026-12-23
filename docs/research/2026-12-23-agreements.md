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

> **Answer.** The content of a long spec fits into a short agreement with little loss. Review
> rounds mostly settled points the wish had left open; they hardly made the wished part more right. Small
> changes succeed, larger ones do not. No way of drafting from the wish alone reached the
> reviewed spec. The tracker grew because nothing could end there.

What follows from this for the new core:
[from a wish to signed steps](../architecture/2026-12-23-from-wish-to-steps.md).

**State:** measured on 2026-12-23 and stopped at 12:20, because the machine ran out of
memory. What did not finish is listed at the end. Small numbers show a direction, not a
rate.

## 1. What our own spec rounds brought

Read from all 221 specs under `plans/changes/` and their findings files, at `ce52a4c29`.

| | Result |
|---|---|
| Growth | median 757 words in the first committed draft, 1,111 at the end |
| Do the rounds run dry? | No. Changes with four rounds: median 8.5, 5.5, 4 and 4.5 new rows in rounds 1 to 4. The cheap first round alone: median about 22 rows |
| Were changes with more rounds better at the final review? | No sign of it. Share with a serious finding in the first final review, `bounded` changes: 59% of 88 without a spec review, 44% of 25 with one or two rounds, 68% of 63 with three or more |
| What were the findings about? | Two cheap models sorted a sample of 120 and agreed on 82: 40 on normal behaviour left open, 21 on the process itself, 18 on rare cases, 2 contradictions, 1 false statement about the code |
| How many needed the owner? | 13 of the 120 according to one model, none according to the other |

The third line is an observation, not a trial: the groups come from different weeks and
different changes.

## 2. The trial: one writer, different agreements

**How.** Twenty finished `bounded` changes of this repository. The same cheap writer
(DeepSeek V4.1 Flash) got the old code and one form of the agreement, once each. The truth
is the tests of the finished change, which it never saw. Three cheap models sorted the
demands behind these tests by the original wish in the tracker; the majority counts.

**Three things that make the figures kinder or harsher than real life**

- The short agreement was condensed **afterwards**, by a model that saw the finished change
  and its tests. It shows that the content can be short, not that someone can write it
  beforehand.
- Every writer, also in the rows *from the wish*, got the exact names, messages and the list
  of files of the finished change. With a real wish the figures would be lower.
- Only changes were taken whose spec had been revised at least twice and had grown by a fifth
  or more. Changes that needed no rounds are missing.

| The writer got | Changes fully right, of 20 | Tests on what was **wished** (45) | on what the wish **left open** (35) | on what was **added** later (32) | on what had to **stay** (52) |
|---|---|---|---|---|---|
| the first draft of the spec | 7 | 39 | 14 | 19 | 48 |
| the spec after all rounds | 13 | 42 | 28 | 21 | 52 |
| the same and its plan | 12 | 41 | 25 | 20 | 52 |
| **a short agreement with the final content** | 12 | 39 | 27 | 22 | 51 |
| *from the wish:* a cheap draft, up to three questions answered | 4 | 35 | 14 | 17 | 45 |
| *from the wish:* a cheap draft, up to ten example rows corrected | 7 | 37 | 18 | 18 | 49 |
| *from the wish:* the same, then written anew | 7 | 37 | 18 | 20 | 49 |

Eight more tests belong to demands nobody could sort clearly.

**What it says**

1. **Length does not carry it.** About 400 words did nearly as well as about 920 (medians). A plan on
   top added nothing.
2. **The rounds bought decisions, not correctness.** On what was wished: 39 to 42 of 45. On
   what the wish left open: 14 to 28 of 35. On those points another sensible developer might
   have chosen otherwise. So part of what looks like a gap is a different choice.
3. **About a third of the new demands stood nowhere in the wish:** 20 of 59 that could be
   sorted, in 23 changes.
4. **Correcting example rows was no worse than answering questions,** and in this trial a
   little better. Writing the agreement anew afterwards changed nothing measurable.

**What to be careful about.** The hidden tests were written for the final spec, so the final
spec plays at home. The owner was played by a model that knew the finished change. One run
each; differences of one or two changes mean nothing.

### Also tried

| Trial | Result |
|---|---|
| The strongest model drafts instead of a cheap one, eight changes at which cheap drafts had failed | 0 of 8 fully right, the cheap draft also 0 of 8. But the drafts were shorter (184 words against about 320), and the owner had 7 wrong rows to correct instead of 17 |
| Show the owner what the **built** program does, correct once, build again, eleven changes | 5 fully right before, 6 after; one change got much worse. No gain |

## 3. Size decides more than anything else tried

The same twenty changes, sorted by the changed lines of program code, tests not counted. None
lay between 36 and 60 lines.

| Fully right with | up to 35 lines (12 changes) | 61 to 202 lines (8 changes) |
|---|---|---|
| the spec after all rounds | **12** | **1** |
| a short agreement with the final content | 10 | 2 |
| the first draft | 7 | 0 |
| from the wish, rows corrected | 7 | 0 |

- The night's trials point the same way: 16 changes, five runs each, always the same result.
  Up to 35 lines: 8 of 10 right. More: 1 of 6. Eight of these changes are not in the table
  above; among them it was 3 of 5 and 1 of 3.
- On what was actually **wished**, small changes held 14 of 14 tests with the short agreement,
  larger ones 25 of 31.
- **Careful:** the border was found by looking, not set beforehand. Larger changes have more
  tests, so one miss is likelier. And it is not shown that *cutting* a large change into small
  steps helps; that trial did not finish.

## 4. Why the tracker grew

841 items, read 2026-12-23. Open items: 24 at the start of October, 251 in the first week of
November, 427 on 2026-12-20. In 13 of 14 weeks more items came than went.

| Cause | Measured |
|---|---|
| **Priority 3 was a place to forget things** | 309 items, 28 ever closed. Priority 1: 175, of them 162 closed |
| **Epics were subjects, not results** | 21 epics such as "Gates and evidence quality", none ever closed. A subject cannot be finished |
| **The work made its own work** | 190 of 406 open items speak of a finding, a review or a follow-up; 6 name the product LakeSwitch in the title |
| **Rules demanded items** | a small finding could be left alone only by opening an item for it |
| **Nothing took anything away** | 120 open items were not touched again after their first day; no item ever ran out |

So "nothing was worked off" is not quite right: 414 items were closed. More was let in than
anyone could finish.

## 5. How to research before an agreement

Twenty finished changes; one cheap model names the places that have to be changed.

| Set-up | Found | Of what it named, right | Cost | Time |
|---|---|---|---|---|
| **starts from the existing tests** | **93%** | 73% | 0.03 USD | 147 s |
| starts from a map of the code | 83% | 78% | 0.03 | 230 s |
| has to quote every place | 81% | 67% | 0.04 | 277 s |
| the map, then strikes out its own doubtful places | 78% | 73% | 0.05 | 359 s |

Asking the model for more care cost more and found less. Care belongs in the program.

**What search services do that can be copied without buying one** (vendor pages, read
2026-12-23):

- **A question has two parts:** one sentence on what is wanted and why, and one to three short
  keyword queries ([Parallel](https://docs.parallel.ai/search/search-quickstart)).
- **Passages come back, not pages,** within a fixed budget
  ([Brave](https://api-dashboard.search.brave.com/documentation/services/llm-context)).
- **Every statement has its source and the exact words**
  ([Parallel](https://docs.parallel.ai/task-api/guides/access-research-basis)). Models cite
  wrongly: in an audit of four search engines 74.5% of the citations supported their sentence
  ([2023](https://arxiv.org/abs/2304.09848)). So the program looks whether the quoted words
  stand there.
- **The effort is fixed beforehand:** a simple fact is one agent with three to ten calls
  ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)).

If a service is wanted one day, Parallel's European address is the first to try: about 5 USD
a month for ten changes a week, by its price list and our estimate. Nothing was tried, no
account exists.

## 6. What others do

Read by sub-agents on 2026-12-23. **[checked]** marks what the writing session read itself.

| Finding | Source |
|---|---|
| **No framework read reviews a spec until nothing more comes.** Those that name a limit stop after one to five rounds; Kiro names none | Spec Kit, OpenSpec, BMAD, Superpowers, GSD, Kiro |
| One tool **removed** its review of specs and plans by a second agent: about 25 minutes more, same quality, five versions with five trials each. A short self-check stayed | [Superpowers](https://github.com/obra/superpowers/commit/e6221a48c54141e0ef04adaea4895a8150fc57a1) [checked], own figures |
| Specs written by agents swell by themselves: 1.8 to 5 duties a requirement within a month | [OpenSpec](https://github.com/Fission-AI/OpenSpec/issues/2139) [checked], own figures |
| Few questions, each with a recommended answer: at most three to five | [Spec Kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/templates/commands/clarify.md) |
| What the person approved is frozen; the agent may change only the part below it | BMAD 6.5 |
| "A spec is an epic, its steps are the items below" is the usual pattern. But an epic gives no order, and the tracker offers it as if it were work | [Beads](https://github.com/gastownhall/beads/issues/5583) [checked] |
| Do not plan every step at the start; the real ones show up during the work | [Shape Up](https://basecamp.com/shapeup/3.4-chapter-12), Backlog.md |
| A fixed budget, and no extension by default. Whoever hits it cut the work wrongly | [Shape Up](https://basecamp.com/shapeup/2.2-chapter-08) |
| Missing details cost a strong model 16 points on known tasks; asking brought nearly all of it back | [2603.26233](https://arxiv.org/html/2603.26233v3) |
| Confirming examples: people judged code right in 84% instead of 40%, with less effort (15 people) | [TiCoder](https://arxiv.org/html/2404.10100v2) |
| An architecture rule as a test held where prose alone did not always; what no test held was not protected | [ArchUnitTS study](https://github.com/LukasNiessen/ArchUnitTS-Agent-Study/blob/main/paper/paper.md), by the tool's author |
| No study was found that shows a notation (EARS, Gherkin, JSON) makes code more right | – |
| No measured step size for cheap models was found; section 3 is our own first number | – |

## 7. A cost found on the way

Before every call of a model the old leak check reads the whole repository and its history:
42 seconds of processor time for a call that took the model 4 seconds. The new core has to
check what is new, not everything again.

## Not finished, not tested

- **Do small steps rescue a larger change?** Prepared, never run. The most useful next trial.
- **Fault or other choice?** Three judges were to decide it test by test; stopped at the
  start. The sorting in section 2 is the substitute.
- **Can a program pick the rows worth showing?** Stopped at the start.
- **A real owner.** Every answer here came from a model that knew the result.
- Other writers than DeepSeek for section 2; repeated runs; changes outside this repository.

The scores, scripts and the owner's played answers are kept on the maintainer's machine
(`~/monotrope-trials/2026-12-23/`), not in this repository.
