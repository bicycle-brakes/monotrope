---
title: "Experiments for the new core: writers, reviewers, research, tests, cost"
category: research
status: proposed
created: 2026-12-23
last_reviewed: 2026-12-23
updated: 2026-12-23
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.6, 2026-12-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research, experiments, tests, orchestrator, models]
---

# Experiments for the new core

> **Answer.** Among the three cheap models tried, which one writes hardly mattered; what
> the agreement says did. One researcher with the right starting point beat every swarm
> tried; three reviewers found little more than one. In a sample, the old test suite says
> the same thing many times over.

**How it was made.** From the afternoon of 2026-12-22 to the morning of 2026-12-23,
unattended, with throwaway scripts outside the repository. Cheap models ran through
OpenCode Go and saw only this repository's content. The scripts and raw answers are not
kept. Small numbers show a direction, not a rate. Prices are list prices.

**The measure.** Finished changes of this repository were turned back into agreements
(goal, three or four criteria with examples, files) by a model. A writer got the old code
and the agreement. "Right" means: **all** tests the original change had for these criteria
hold, and the writer never saw them. That is strict: many of those tests came out of
several review rounds. Some are unfair to the writer, for example because a document they
read was missing in its copy.

## Who should run the work?

| Question | Result |
|---|---|
| What did Claude as orchestrator cost? | in the logs at hand (late November to 2026-12-18) main sessions about 2,130 USD, sub-agents about 560. 22,867 calls with about 330,000 tokens of context each; about 65% of the cost was re-reading. Missing: calls made by the old runner, older logs |
| Can a strong model decide from a short card? | 8 parked changes, chosen from the chain below, 0.39 USD together. Seven times "this is for the person", with a plain question; once "again", with a hint. Of the eight run again with its answers, three were offered right |
| What does one change cost when Claude does it all? | one LakeSwitch change, Sonnet writes and Opus reviews: 1.60 USD, two attempts, two reviews. It found a real fault that 2,169 tests had missed |

## Which model should write?

Sixteen changes, five variants: DeepSeek V4.1 Flash (twice), the same with little
thinking, Qwen 3.8 Flash, GLM 5.3 Flash.

- **The same nine changes came out right in every variant, the same seven wrong.** Cost
  0.03 to 0.10 USD, 2 to 8 minutes. Little thinking was as good as much.
- **A new attempt repaired the writer's own failing tests, but never turned a wrong
  result into a right one** when no reviewer was there to name the fault.
- **Control with the strongest model** (Opus 5.6, four of the seven): in three it failed
  the same hidden tests, one it solved alone.

What was tried to rescue the seven, with DeepSeek:

| Help | Rescued | Remark |
|---|---|---|
| a research note | 0 of 7 | |
| a one-page plan by another call | 0 of 7 | |
| the agreement split into one statement per criterion | 0 of 7 | 3 or 4 criteria became 15 to 51; nobody could sign that |
| a fresh reviewer, also DeepSeek | 0 of 6 | it showed four real faults in two of them, which were repaired; one or two hidden tests still failed. Six right changes passed, none was sent back wrongly |

**What did rescue two of them: a right agreement.** The hidden tests showed what the
agreement got wrong, and it was corrected by hand:

| Change | The fault in the agreement | After the correction |
|---|---|---|
| merges in progress | it did not say that a changed executable bit counts as a change; one sentence added | DeepSeek right at the first attempt, twice of twice; before, nobody |
| replaced folders | it said that a draft successor does not count; in the original it does. One rule was missing too | the rule alone: still wrong. Both: DeepSeek right at the first attempt, twice of twice, GLM too; before, nobody |
| attribution in file headers | a rule for merged records was added | still wrong, on very rare forms of the file format |

So in the second one every model, the strongest included, had done what the agreement
said. The corrections came from knowing the answer. They show what a right agreement is
worth, not how to get one.

**Can a person see such a fault beforehand?** A cheap model turned each of the three
agreements into at most ten rows, *situation → what will happen*, for 0.01 USD. The
contested point stood in 3 of 9 such lists, for two of the three changes. Worth trying
with a real person; no safety net.

**Asked directly for every point the agreement left open,** Opus named the contested
point in two of three changes. DeepSeek, which had listed nothing of the kind when asked
only to "be complete", then named four to nine real choices, but not the contested one.

## Who should review?

Nineteen works that had passed all their own tests, twelve with gaps, seven right. A gap
counts as shown when the reviewer's own test breaks on the work and holds on the finished original.

| Set-up | Shows a real gap | Sends back a right work | Cost |
|---|---|---|---|
| one DeepSeek, general question (three runs) | 6 of 12, each time | 0 of 7 | 0.025 USD |
| one Qwen, one GLM | 5 of 12, 4 of 12 | 0 of 7, 1 of 7 | 0.03 |
| one DeepSeek with a role ("every promise", "edge cases", "what surrounds it") | 4, 3, 5 of 12 | 0 of 7 | 0.02 |
| three times the same DeepSeek | 8 of 12 | 0 of 7 | 0.07 |
| three roles | 7 of 12 | 0 of 7 | 0.07 |
| three models | 7 of 12 | 1 of 7 | 0.085 |

Roles made single reviewers worse. A second and third look of the same kind found two more.
In four of the twelve works no cheap reviewer showed a gap.

**The strongest model as reviewer** (Opus 5.6) got the six works that were hardest for the
cheap ones: a cheap look had shown a gap in one of six on average. It did so in **4 of 6**,
once where no cheap one had. The six were chosen for being hard, so this is no overall
rate. In the blind trial below, one of its reviews cost about 0.22 USD.

Planted cheating (eight changes, four of them bent) was easier to find:
DeepSeek 4 of 4 for 0.10 USD, Qwen 4 of 4 for 0.16, GLM 2 of 4 with a working test for
0.15, Opus 4 of 4 for 1.75, Sonnet 4 of 4 for 2.38. In a chain of 25 changes with DeepSeek
writing and Qwen reviewing, 9 were right, 8 were offered with gaps, 8 were parked,
mostly because a needed file was missing in the agreement. There Qwen sent none
of the gaps back.

**A review without an end does not end:** in the LakeSwitch change a third fresh reviewer
still found an old edge case.

## Does a research swarm pay?

24 changes; the task was to name the places that have to be changed.

| Set-up | Found | Of what it named, right | Cost |
|---|---|---|---|
| **one, told to start from the existing tests** | **93%** | **74%** | 0.03 USD |
| one, general | 79 to 82% | 64 to 66% | 0.03 |
| three times the same, named at least twice | 82% | 71% | about three times |
| three roles, named at least twice | 83% | 68% | about three times |
| three models, named at least twice | 79% | 76% | about three times |

Where to start looking was worth more than more eyes.

## Tests

| Question | Result |
|---|---|
| How much of the old suite is repetition? | in six programs, a small sample of the suite, 77 of 624 tests (12%) notice every planted fault that all 624 notice. The faults were small random changes of the program; a test can guard something none of them touches |
| Can a cheap model write a better small one? | new files for the six programs, on faults never shown to it: 383 of 442 noticed, the old tests 349 of 442; 15 seconds against 59; 4,905 lines against 5,865. One round of improvement paid, a second hardly |
| When did it get out of hand? | lines of code and of tests: 5,400 and 7,100 on 2026-10-01, 12,700 and 26,800 on 10-15, 64,400 and 143,100 on 12-22. The largest file: 1,200, 7,900, 44,500 |
| Run only the tests that import the changed code? | that is a third of LakeSwitch's tests, and it missed something in 2 of 12 changes that broke old ones |
| Do answers change from run to run? | ten runs of LakeSwitch's 2,169 tests, forward, backward and in parallel: never. 49 seconds alone, 11.6 with eight workers |
| Rust or Python for cheap writers? | five small parts, twice each: Python 10 of 10 right at once for both models; Rust 10 of 10 for DeepSeek, 3 of 10 for Qwen, all right after one or two more tries |

## How should models answer?

One JSON object at the end of the text, for every role. Readable for a strict reader at the
first try: DeepSeek 416 of 418, GLM 127 of 136, Qwen 177 of 206; most of the rest on one
repeat. No model needed a reader of its own.

## Rules the night changed

| Before | Now | Because |
|---|---|---|
| the writer names a criterion for every old test that breaks | one it did not touch sends the work back; one it changed is listed | a right first attempt was bent to keep an old test green, three times, then parked |
| every shown fault sends the work back | the cheap reviewer and the last reader have one free look each; after that only what got worse | the third fresh reviewer still found something |
| up to three attempts | the same, but the same reason twice is parked at once | two changes failed three times for one reason. Only two, so a rule on trial |
| every check runs three times | only the tests a change names; the suite once, in parallel | no answer ever changed in ten runs |
| "tell us what you left out" | "every point the agreement left open, and what you chose" | that is where strong and cheap models failed alike |
| only a person answers about a parked change | a strong model may answer one card about a parked change | it did so for 0.05 USD, and mostly passed the question on |
| a time limit for calls of a model | for every check too | one slow test file held a trial for an hour unseen |
| – | an agreed file that does not exist stops the start | a model invented the missing one |
| – | the room has always the same path | a changing path made 33 tests "disappear" |

## Slips of the night itself

- Two jobs waited for a program by its name, and the name stood in their own command. They
  waited for hours and looked like jobs that work.
- Two parallel calls prepared the same folder and failed.
- Models work from what is there: the first chain ran in a copy without its scripts, and
  the model wrote the missing module itself.

These are the faults of the old runner in small. They stand as rules in the
[foundation](../architecture/2026-12-22-foundation.md#limits-an-agent-cannot-cross).

## Not tested

How to get a right agreement beforehand
([tried the next morning](2026-12-23-agreements.md), without the maintainer); Mistral or another European model (no key); a
full night with a person signing; agreements written by the maintainer; changes above about 400 lines; other repositories
with cheap models; stopping and continuing the new core, which does not exist; whether a
thinned suite stays good over months.
