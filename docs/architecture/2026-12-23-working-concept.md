---
title: "Monotrope: the working concept"
category: architecture
status: proposed
created: 2026-12-23
last_reviewed: 2026-12-23
updated: 2026-12-23
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.6, 2026-12-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [concept, working-concept, tests, orchestrator, blueprint]
---

# Monotrope: the working concept

**Start here.** What to build, in which order, who does what, and how tests stay small.
A proposal; nothing here is built. You need no other page for step 1. The exact rules
stand in the [foundation](2026-12-22-foundation.md), the measurements and their limits in
[the experiments](../research/2026-12-23-experiments.md).

> Words: **LakeSwitch** is your data tool and the first place of use. The **old system** is
> what lies in `scripts/` today. **Cheap models** are open ones at a few cents a call.

## In one minute

1. **You and a strong model agree on one change:** goal, a few criteria, one example
   each, the files that may be touched.
2. **A small program runs the work.** It calls a cheap model to write and a fresh one to
   look for faults. It runs every test itself and believes nobody.
3. **The strong model is called at three points only:** to draft the agreement with you, to
   answer a short card when a change is stuck, and to read the finished change once before
   you sign. For a wish of several steps it also reads the whole once at the end. It never
   watches.
4. **You get a finished change and three lists:** what was shown, what was decided on the
   way, what was not shown. You sign, or say why not.

**Build first: `monotrope check`.** It needs no model, no night and no orchestrator, and
everything else stands on it.

### What has to be shown for every change

| Gap | Closed when |
|---|---|
| 1. Files | only agreed files were touched |
| 2. Old tests | they still hold; one that breaks untouched sends the work back, one the writer changed is listed for you |
| 3. Criteria | each has a test: a *new* one breaks on the old code and holds on the new, a *stays* holds on both |
| 4. Faults found | every fault shown so far is gone |
| 5. Attack | a fresh agent planted a wrong result, a test noticed, and it could show no other fault |

## The most important thing the night showed

**The agreement decides more than the model.** On 16 finished changes, three cheap models
got the same nine right and the same seven wrong. Four of the seven were looked at
closely, also with the strongest model:

| Why it failed | Changes | What helped |
|---|---|---|
| the agreement was wrong in one place | 1 | corrected: a cheap model was right at the first attempt, twice, another one too. Before, nobody was, the strongest model included |
| a rule nobody had written down | 1 | one added sentence: right at the first attempt, in both runs |
| very rare cases of a file format | 1 | nothing so far |
| the cheap models could not do it | 1 | the strongest model could |

The corrections were written by someone who knew the answer. So this shows what a right
agreement is worth, not how to get one. A research note, a plan by another model and
splitting the agreement into dozens of criteria did not help.

**How to get one was tried the next morning,** on twenty changes
([results](../research/2026-12-23-agreements.md)). The content of a long spec fits into a
short agreement. With good content 10 to 12 of 12 changes up to 35 lines of program code
succeeded, above 60 lines 1 to 2 of 8. So a wish is cut into small steps, and you check examples instead of prose:
**[from a wish to signed steps](2026-12-23-from-wish-to-steps.md)**.

## Who does what

| Role | Who | Called when | Measured |
|---|---|---|---|
| **You** | a person | agreement, signature, what only you can say | – |
| **Decider** | the strongest model | drafts the agreement with you; later answers cards about parked changes | 0.05 USD a card. In 7 of 8 cases it passed the question on to you, in plain words. Whether it is worth more is open |
| **Researcher** | one cheap model that starts from the existing tests | before the agreement, when the places are not known | 0.03 USD; found 93% of the places, 74% of what it named was right; three at once cost three times as much and were no better |
| **Writer** | one cheap model | every attempt | 0.03 to 0.10 USD a change, 2 to 8 minutes |
| **Reviewer** | a fresh cheap model that did not write it | when all tests hold | about 0.03 USD. Showed a real gap in 6 of 12 faulty works and sent back none of 7 right ones. Three reviewers: 8 of 12 |
| **Last reader** | the strongest model, once | when the cheap reviewer finds nothing more, before you sign | about 0.22 USD. On the six works hardest for cheap reviewers it showed a gap in 4; a cheap look in 1 on average |
| **Driver** | the program, no model | always | – |

**Why the strong model does not run the work.** Your Claude sessions from late November to
2026-12-18 were worth about 2,130 USD at list price, the sub-agents about 560. About two
thirds of the session cost was re-reading the same conversation. The sum covers all your
sessions, not only steering agents, but it shows where the money goes: into long
conversations. So: short fresh calls, one card a decision, one reading a change, and the
program waits instead of a model.

## How one change goes

1. **Agree.** One small step, five criteria at most, each with an example
   ([how](2026-12-23-from-wish-to-steps.md#from-the-wish-to-the-start)). The program refuses to
   start when an agreed file does not exist and is not marked as new.
2. **Write.** The writer works in a throwaway copy. At the end it lists **every point the
   agreement left open, and what it chose.** Asked directly, even cheap models name real
   choices; not all of them.
3. **Check.** Files, all old tests, the new tests on old and new code.
4. **Review.** A cheap reviewer plants the wrong result and looks for faults. When it finds
   nothing more, the strongest model looks once. A fault counts when its test breaks.
5. **Again, or not.** A shown fault is a new attempt with that reason. After three
   attempts, or the same reason twice, the change is parked and the next one runs.
6. **Sign.** You read the examples and the three lists, not every line of code.

**Each of the two gets one free look:** the first cheap review and the first last reading may
send back anything they show. In every look after that only what got **worse** sends the
work back; the rest is listed for you. Otherwise a fresh reviewer always finds one more
thing.

## What to build, in this order

Each step is useful alone, is used on a real change, and ends with your *go on*, *change*
or *stop*.

| Step | You build | You can then | Done when |
|---|---|---|---|
| **0. Dates out** (merged 2026-12-23) | nothing new: 18 rules and several tests of the old system lose their date ([record](2026-12-23-restart-without-deadlines.md)) | work on without `main` turning red on 2026-12-31 | no check turns red because a day has come |
| **1. Check** | `monotrope check` for Python projects | hand any change, from any tool or person, to a checker | it says the right thing about ten finished changes, five from LakeSwitch, with the right answers written down before |
| **2. One change** | the record, one writer, one cheap reviewer, the last reader, started by hand step by step | let a model write and get a checked result | the LakeSwitch change `sources coverage` is ready to sign, written by Claude; one change of Monotrope itself is, written by a cheap model |
| **3. Sign and trace** | GitHub, an account for agents that cannot merge | see for a line on `main` who agreed, wrote, checked and signed | one signed change can be traced |
| **4. The night** | the driver: next change, waiting, the morning report, the decider's cards | agree in the evening, sign in the morning | several changes run with no question |
| **5. Compare** | nothing | know whether it was worth it | the same change with GSD Core, the nearest free tool, and with Claude Code alone |

LakeSwitch content goes to no cheap model before you have decided and recorded it.

### Step 1 in detail

**Your first action:** take one finished change you remember and write its agreement by
hand. This is the whole form:

```json
{"goal": "`sources coverage` refuses a missing file instead of crashing",
 "files": ["src/lakeswitch/sources/", "tests/sources/"],
 "criteria": [
  {"kind": "new",   "text": "a missing file is refused",
   "example": "--declaration nowhere.yaml -> exit code 2, stderr names nowhere.yaml",
   "tests": ["tests/sources/test_coverage.py::test_missing_file"]},
  {"kind": "stays", "text": "real gaps still end with code 1",
   "example": "a file that names a missing member -> exit code 1",
   "tests": ["tests/sources/test_coverage.py::test_gaps"]}]}
```

**What you will see** (the numbers are made up):

```text
files      only the 2 agreed files changed                            holds
old tests  2,169 hold, 0 no longer hold                               holds
new        a missing file is refused     old: breaks   new: holds     holds
stays      real gaps end with code 1     old: holds    new: holds     holds
time       14 s, slowest five: …
not shown  gap 5: nobody has attacked this change
```

It ends with 0 (all it can check is shown), 1 (something is not so) or 2 (could not be
checked, which never counts as good). Four parts, built in this order, each in a short
Claude Code session of its own and one small pull request that you merge:

1. *workspace*: a private copy of the old and the new state.
2. *room*: runs a command without network and home folder, always at the same path, and
   ends everything it started when the time is up.
3. *check*: runs pytest and reads every single test, never only the exit code.
4. *judge*: turns the answers into *holds*, *not so* or *no answer*.

Until the reviewer exists in step 2, you plant wrong results by hand for the ten changes.

**Stop here and try it.** If you cannot explain each part in two sentences, it is too big
and gets smaller before step 2.

## Tests, in plain words

**What a test is:** one example with the expected result, run by a machine. It is good for
one thing: turning red when that result is wrong.

**So a good suite is not a big one.** It is one that notices planted faults: put a small
fault into the program, run the tests, see whether one turns red.

**What was wrong before.** 143,000 lines of tests for 64,000 lines of code, one file of
44,500 lines, about 24 minutes for a full run. In a sample of six programs, 77 of 624
tests noticed every planted fault that all 624 noticed. A cheap model then wrote new,
smaller test files for these programs: they noticed 87% of new planted faults, the old
ones 79%, in a quarter of the time. That is a sample, not the whole suite, and a test can
guard something no planted fault touches.

**Why it grew:** every finding added a test, nothing took one away, and nobody was shown
the time.

| | Rule from now on | Held by |
|---|---|---|
| 1 | **A time budget:** the whole suite in 60 seconds on your Mac, in parallel. LakeSwitch needs 12 for 2,169 tests | the program: it measures each run; over budget, it starts only changes marked *faster tests* |
| 2 | **A new test for a criterion must prove itself:** it breaks on the old code or notices a planted fault | the program (gaps 3 and 5). Other new tests are listed for you |
| 3 | **The five slowest tests are named** in every report | the program |
| 4 | **No network, and the same answer on any day** | the room, for the network; for the day, the core's suite also runs with a clock a year ahead |
| 5 | **A part that goes takes its tests along** | you: the report lists them, you sign |
| 6 | **Tests use the front door,** as a user or another part would. Then rebuilding the inside breaks none | you: the report counts how many old tests a change broke |
| 7 | **At every stop: plant faults and thin out** what notices nothing of its own | you start it and sign the removal |

**Which tests run when.** Always all of them. Choosing by imports overlooked something in
2 of 12 changes that broke old tests. Only the tests a change names run three times, to
catch the ones that change their answer.

**The old suite is not repaired.** The old system is frozen, and its tests go with each
part the new core replaces.

## How you stay in charge

| Rule | Held by |
|---|---|
| Only you merge | you, now; from step 3 GitHub, with an account for agents that has no right to |
| One open pull request for the core | you |
| Nothing is built past a stop | you: no agreement, no next step |
| No blanket permissions; taking something away needs one green check and no essay | you |
| No question can stop a run; a question parks the change | the program, step 2 |
| The words, the five gaps and the ways to stop stand in one file. A change to it needs an agreement that names it | you until step 2, then the program (gap 1) |
| At every stop you see what came in and what went out: words, settings, exceptions | the program, step 2 |
| When three changes wait for you, the run ends | the program, step 4 |
| A job that stands still is reported | the program, step 4 |
| A change has a limit of attempts and of money | the program: attempts in step 2, money where the vendor reports it |
| Nothing new without a real defect | you |

The rows held by **you** are the weak ones. That is why there are few, and why each step is
small.

## A blueprint for other projects

A project gets **one file** and no copied rules, prompts or scripts:

```toml
[tests]
command = "pytest"
budget_seconds = 60
[reserved]
files = ["AGENTS.md", "decisions/**"]   # only you
[models]
writer = "…"
reviewer = "…"
[data]
may_go_to = ["…"]                       # vendor by vendor; an agreement can only narrow it
```

Everything else sits in the one program, so a repair reaches every project. The old kit
copied files. LakeSwitch in step 2 is the first test of this.

## Models, cost, Europe

- **The model is a setting.** Every role answers in one form, a JSON object at the end.
- **Cost of one attempt with its cheap review:** below 0.20 USD; the last reading adds about
  0.22. One LakeSwitch
  change with Sonnet writing and Opus reviewing cost 1.60. What a change costs *that you
  really sign* is not known yet: of 25 run by cheap models alone, nine were fully right.
- **Mistral could not be tried,** there is no key here. The trial is simple: the same kind
  of finished changes, the same hidden tests. Read on 2026-12-22: a data processing
  agreement, a [European address](https://docs.mistral.ai/inference/regional-inference) at
  10% more, and [terms](https://legal.mistral.ai/terms/commercial-terms-of-service) that
  let preview models learn from input.
- **Data protection.** [OpenCode Go](https://opencode.ai/docs/go) routes to Europe and the
  United States by default and states no storage for most open models (read 2026-12-22).
  DeepSeek needs the "global" setting, and its no-storage promise is stated **only until
  2026-12-31**; look again then. No data processing agreement was found. So: **your own
  code without personal data may go there, customers' or personal data may not.** The
  program checks to whom a call goes and blocks keys and known names. Whether other
  personal data is in a file, only you can say. For customer work ask a lawyer.

## What is different from others

Phases, fresh sessions, cheap models and a program as the driver exist elsewhere, free.
Not found in the pages of GSD Core, BMAD Loop, Superpowers or Claude Code's workflows
(their code was not fully read):

1. The program itself runs the new tests on the **old** code.
2. A **planted wrong result** has to be noticed before a test counts.
3. The report says what was **not shown** and what was **decided on the way.**
4. Your signature belongs to exactly the state that was checked.

All four come in steps 1 to 3. If step 5 shows no advantage, `monotrope check` is kept and
the rest is not.

**Why Rust for the program:** one file to install, no environment, and a forgotten case in
the rules does not compile. It does not make writing easier: one of two cheap models got
only three of ten small Rust parts right at once, against ten of ten in Python.

## Yours to decide

One at a time, in this order:

1. **May the dates leave the old system before 2026-12-31?** Proposed: yes.
2. **Start with step 1, `monotrope check`?** Proposed: yes. With it comes one permission:
   tests that a model wrote run on your Mac, in the closed room.
3. Before step 2, the other two [open questions](2026-12-22-foundation.md#open-for-you).
4. Before step 2: does [the way from a wish to signed steps](2026-12-23-from-wish-to-steps.md#yours-to-decide)
   hold, and does the old tracker list stay behind? Proposed: yes to both.
5. Before old tests go: the old gate `criterion-ledger`, which keeps every test that an old
   plan names, has to be retired.

# Appendix

To look things up. Not needed for step 1.

## What is taken along, and where it lives

| Learned or liked | Its place now | Held by |
|---|---|---|
| Red first; every criterion names its proof | gap 3 | program, step 1 |
| A fresh final review | gap 5 | program, step 2 |
| "Not read", "could not measure" as honest answers | *no answer*, exit code 2, the list "not shown" | program, step 1 |
| Classes `spike`, `bounded`, `feature`, `architectural` | how much is agreed before the start; from `feature` on a [spec](2026-12-23-from-wish-to-steps.md#the-two-papers) with several steps | you; the program knows only `bounded` until step 4 |
| Explore, interview, spec, plan | they end in one agreement | program: it starts from nothing else |
| Interview | by which example will you recognise it; up to ten rows to correct; three questions at most | program refuses a criterion without an example |
| Merge is the signature | the same | GitHub, step 3 |
| Leak check before content leaves | once, before every call | program, step 2 |
| What may leave is a decision, the model a setting | the project file | program, step 2 |
| Failed work is kept | each attempt is a commit beside the project | program, step 2 |
| The merge queue caught breakage | checks run again when `main` has moved | program and GitHub, step 3 |
| Audits by a strong model found the most harmful bugs of all checks | the last reader of every change; one audit of the new part at every stop | program, step 2; you |
| Real use found more than any check | "done when" names a real change | you |
| Comparing models on findings | the same finished changes again, when a new model arrives; single parts are switched off on trial | you |
| Handover between sessions | the record for the program; the handover file for people | you |
| Many cheap models | one per role; more seats must first win on finished changes | setting |
| Lean and Rattle: only the checker counts, gaps stay visible | *judge* and the gaps | types in the core |
| Generated inputs for rules that must always hold | tests of the core over all its states | the core's suite |
| Fifteen cases from old failures, nine lessons that cost nights | [with the step that builds each](../research/2026-12-22-lessons-from-the-old-system.md#fifteen-cases-the-new-core-has-to-pass) | tests of the core |
| The Rust library of pull request 595 | types for a reviewer's answer stay; `TriageDecision` and `Origin` go | step 2 |
| No `CLAUDE.md`, no committed tracker copy, no Touch ID signing | stay as they are | existing checks |

**Left out, because…**

| Left out | Why |
|---|---|
| State in Markdown read back by programs | the largest single cause of bugs |
| Repairing a used folder | one repair deleted four runs' work |
| Research and review swarms, roles for reviewers | three times the cost for little or nothing |
| A note or plan by a model for a small change | rescued none of seven. For a `feature` the list of steps on the spec's page stays, because *you* read it |
| Dozens of criteria | 4 became 15 to 51; nothing got better and nobody could sign it |
| Substitute models, routes, paid ladders | a limit means wait |
| Gates for questions, interviews and prose | no catch on record |
| Parallel lanes | more at once brought less |
| The kit that copies files | a copy does not get repairs |
| Tidying the old tracker (six finished items still open) | small and separate; the list is in the lessons |

## Mistakes a restart makes, and what holds each

| Mistake | What holds it |
|---|---|
| Rewriting everything at once | five steps, each with a stop |
| Carrying old code over "for now" | the core lies in a folder of its own and may import nothing from `scripts/`; in Rust it cannot |
| Losing small hard-won knowledge | the fifteen cases and nine lessons carry their step |
| Two systems that both grow | the old one is frozen: repairs only when `main` is red. Held by you |
| Building before using | every "done when" is a real change |
| Too general too early | Python projects only, `bounded` changes only |
| Moving the target | only you change the roadmap; other wishes wait as agreements |
| Believing the new one because it is new | step 5 compares, and stopping is allowed |

## Not tested

- The whole way in one piece, over a night, with a person signing.
- Whether **your** agreements are good enough. In the trials a model played you and knew
  the answer. This is the most important open question; one try by hand is the first
  answer, step 2 the second.
- Whether cutting a larger change into small steps helps. Likely, not shown.
- How often a thorough reviewer sends back honest work: strong models did it for one or two
  of four, the cheap one for none of seven.
- Mistral or any other European model; changes above about 400 lines; the time budget over
  months; GSD Core and BMAD Loop hands-on.
