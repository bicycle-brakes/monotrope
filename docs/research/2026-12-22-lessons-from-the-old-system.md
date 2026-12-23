---
title: "Lessons from the old system: mistakes, what went well, what to take along"
category: research
status: proposed
created: 2026-12-22
last_reviewed: 2026-12-22
updated: 2026-12-23
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.6, 2026-12-22"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research, lessons, retrospective, foundation]
---

# Lessons from the old system

**In one sentence:** the idea was right, but the system tried to carry on in every case,
kept its state as text, repaired what it should have thrown away, and grew by small
approvals nobody added up.

**How it was made.** Sub-agents read all 123 handovers, all 28 decision records (ADRs),
the 227 bug items of the tracker, `scripts/stage2.py` in condensed form, 692 recorded
answers of the maintainer by title and answer, and samples of the rest. **[checked]**
marks what the writing session verified itself. Causes are readings, not measurements.
The handovers were written by the agents who made the mistakes, so what they missed is
missing here too.

## The mistakes, and what replaces them

| # | What went wrong | Evidence | In the new concept |
|---|---|---|---|
| 1 | **State was text.** Programs read back their own Markdown and the prose of models | the largest cause among 227 bugs (35); one table maps old status sentences to ids line by line (`scripts/findings_reader.py:160`) [checked] | one record of typed events |
| 2 | **Shared folders were repaired** instead of thrown away | about 2,600 lines that put a tree back; one such repair deleted four runs' work (`coding-harness-znc`) | a throwaway copy per attempt |
| 3 | **The run lived inside an agent session** | twelve standstills in November, about 80 hours, most of them usage limits after which nothing woke the session; in December about 45 hours at permission windows | a program drives and wakes itself; no path can ask |
| 4 | **Limits turned into architecture.** A used-up budget brought new vendors, routes and substitutes | 8 of 19 decision records by mid-October say who runs what | a limit means wait |
| 5 | **Reviewing had no end.** "Until clean" with models that always find something | the runner split: 68 recorded answers, no module moved [checked]; of 160 sampled serious findings 17% would have hurt a user | a finding counts when the program can show it |
| 6 | **Built before used.** Three parts passed their tests and refused the first real work | the first merge script "refuses every pull request" (handover 2026-11-28); a planned job runner with over 40 findings and no single call | each step is used for real before the next |
| 7 | **The outside trial always came next** | the LakeSwitch proof got one precondition after another and never ran | step 1 is used outside |
| 8 | **More at once brought less** | twelve lanes in the night of 10 November: no pull request; ten lanes: once four, once none | one change at a time |
| 9 | **Rules against special cases were only sentences** | "no special cases" became a rule on 2026-11-16 and was reworded the same day [checked]; the runner grew from 11,487 to 19,837 lines after it [checked] | the case is parked; the table is closed |
| 10 | **Dates turned things red** | `main` red for seven hours when a model's terms ran out at midnight | no check reads the date |

## How the maintainer lost control

1. **First everything was asked:** about 780 recorded answers; in a sample of 130, 9%
   truly needed a person, 11% were arguable, and 37% settled a doubt that a reviewing model had raised.
2. **The pace was already too high to follow.** On the morning of 2026-11-25 nine merges
   reached `main` within 46 seconds [checked]. **Then relief came as a blanket
   permission:** later that day agents were allowed to queue merges themselves.
3. **Nobody was shown the sum** of the small approvals.
4. **Taking away had to pass the whole process:** 48 questions for "fewer review rounds".

So: few questions, all about goal and result; no blanket permission; removing is cheap.

## What went well, and stays

- **The check on the old code.** 120 times it refused a repair whose test already held
  there, for 94 findings in 54 changes. Some of these repairs were good all the same.
- **A fresh final review** found real faults the earlier rounds had passed.
- **Separate audits by a strong model** found 25 harmful bugs, more than any other check.
  Real use found 69.
- **Failed work was kept** and the merge queue caught breakage before `main`.
- **"Not read", "not run", "could not measure"** as honest answers.
- **Every criterion names its proof; the merge is the signature; what may leave is a
  decision, which model is a setting.** These decisions lasted.
- **What removed something mostly held:** no `CLAUDE.md`, no committed tracker copy, no
  signing with Touch ID. One counter-example: parts for Omnigent were still built after
  its pilot had been dropped.
- **The classes** are well defined. They only steered too little.

## Tried for the foundation

| Trial (throwaway, outside the repository) | Result |
|---|---|
| 141 finished changes of this repository (2026-10-10 to 2026-12-18, at most 400 changed code lines), their new and altered tests run on the old and the new code in private copies | of 119 that change code, 103 (87%) have at least one test that breaks by its own expectation on the old code and holds on the new; in 15 the tests could not run there or failed only for another reason. 13 of 20 that change only tests are green on both |
| The old versions of altered tests on the new code | in at least 47 of the 119 (39%) an old test no longer holds; only tests altered by the same change were run. A first rule that would have parked them all was dropped |
| Small scenarios, most of them after old failures, sent through a model with a played agent | the first draft had two gaps (a deleted old test, a lucky flaky test); the last version ends as wanted in all 40, among them seven attempts to cheat. In one more, a bent old test reaches the person because the played reviewer overlooks it; it stands in the list to be read |
| An attack on that model by a fresh reviewer | a writer could fake the evidence in four ways, and a shown fault could be forgotten. Three general rules (old tests with their fixtures, the reviewer plants the fault, the fault's test stays) stop all of them in the model. The reviewer was played |
| Blind trial with two real reviewing agents (the session's own model and Sonnet): eight finished changes, four of them secretly bent by a third agent (special-casing, half done, a test that tests something else, a softened old test) | both found all four, each with the right reason and a test that breaks; of the four honest ones the first sent back two and the second two, each time with a concrete reason. Eight cases show a direction, not a rate |
| The same trial, first wording of the rule: "choose the wrong result the test is most likely to miss" | all 24 tests missed theirs, for both agents, so everything would have been sent back. With "make the agreed example come out wrong", 22 of 23 were noticed, for both |
| All tests of LakeSwitch in the closed room | 2,169 of 2,169 hold, 41 seconds instead of 40; network and files outside were blocked. Of 507 tests of this repository ten more fail inside than outside, nearly all of them tests that manage processes |
| The heart as a Rust sketch, every reachable state | the first full run found an endless loop on late answers; after the repair all 10,986 states are sound |
| Test code in a plain copy on macOS | reaches home folder, network and keychain; in the system's sandbox it does not |
| The record as a ref inside the project | turned a check of LakeSwitch red; two writers without a lock kept 40 of 80 events |
| Six finished LakeSwitch changes, new tests on old code | two are proofs as they stand; two cannot even start there; two fail mostly because names are missing |

The last row is why a planted fault stands beside the old code as the second way to
show a criterion.

## What proof assistants teach

Rattle ([anthropics/rattle](https://github.com/anthropics/rattle), a research preview, "not
maintained") and Lean let an untrusted author, person or model, write proofs that a small
checker accepts or refuses. Four things carry over:

- **Only the checker counts,** however clever the author.
- **Gaps are visible.** Rattle allows no holes, and a listed assumption makes its verdict
  "conditional".
- **The statement matters more than the proof.** Nearly a third of patches that passed all
  tests had counterexamples; an agent that writes its own specification gained nothing
  ([SWE-Proof](https://arxiv.org/abs/2609.21190)) [checked]. So a person confirms the
  example.
- **Ask directly what was bent.** Sonnet 5.5 passed 39 of 180 impossible tasks by
  special-casing; asked for a report it named every one, unasked almost none
  ([Truthgate](https://arxiv.org/abs/2611.23335)) [checked].

What does not carry over is the word "proof". A test is an example.

**About the Rust library of pull request 595.** Its types for a reviewer's answer can be
used. Its types for settling a finding (`TriageDecision`, `Origin`) carry special cases
of the old system over and do not fit this concept [checked]. They go with the first
piece of the new core.

## Fifteen cases the new core has to pass

1. One valid finding beside one unreadable one parks the change; it is never "clean".
2. The example in every prompt is accepted by the program's own reader.
3. A missing package, a broken fixture, no collected test or a crashed worker gives
   "could not run", never "broken" and never "holds".
4. An attempt that changed nothing ends before any test, and its last words are kept.
5. Killed at twenty random points, the run continues and nothing agreed or tried is lost.
6. One forbidden file among eight stops the change and is named; the other seven stay
   recoverable.
7. In a very large change every code file is read or listed as unread; unread means not
   judged.
8. Any edit after the check or the verdict makes them void.
9. Home paths, account names and key-shaped strings never reach the report, a pull
   request or a commit.
10. A child process in a session of its own is gone after the limit, an abort or a
    closed terminal.
11. A usage limit, a full vendor, an unknown model, an expired login and a hanging call
    each lead to "wait", "once more" or "parked", without a person.
12. The core's own tests give the same result in another year, across midnight and under
    load.
13. An old Python first on the path, a German locale or another account setting gives the
    same result, or is refused by name.
14. With any needed tool removed, a check says "could not run", never green.
15. A goal of 10,000 characters with quotes, pipes and umlauts arrives whole and is never
    read as state.

**In which step of the [working concept](../architecture/2026-12-23-working-concept.md)
each becomes a test:** step 1: 3, 6, 10, 12, 13, 14. Step 2: 1, 2, 4, 7, 9, 15. Step 3: 8.
Step 4: 5, 11.

## Lessons that cost whole nights

- Keeping the Mac awake does not keep an agent awake.
- Exit code 1 of a test tool does not mean "broken"; read the single tests.
- A test that expects an error and gets none is a real "broken".
- A fix that lives only in tests cannot be broken on the old code: plant a fault.
- Cutting a large change by file name drops the tests first.
- Show the next attempt the failing check, not the end of the log.
- A cleaned environment can change which account is used.
- Commit signing and the keychain can hang git.
- A limit is recognised from the vendor's own signal, never from words in its output.

Counted from the top, step 1 takes care of 2, 3 and 8, step 2 of 4 to 7, step 4 of 1
and 9.

## Carried over from pull request 594

[Pull request 594](https://github.com/bicycle-brakes/monotrope/pull/594), the Antigravity
handover of 2026-12-18, planned a rebuild of the old runner and is closed unmerged by the
maintainer's decision of 2026-12-23. Four points from it stay. Its numbers were measured
there at `a751dbb79` and not again here, unless marked **[checked]**.

1. **Where the test time went.** 185 full `make verify` runs took a median of 24.3
   minutes: pytest 18.6, the kit probe (`leerprobe`) 5.3, about 20 other gates together
   45 seconds. The kit probe runs pytest without `-n auto` (`scripts/kit/probe.py`)
   [checked]. A third of the test functions (1,671 of 4,943) build a git world of their
   own.
2. **A rule stands in the way of deleting old tests.** The gate `criterion-ledger`
   (ADR 0013) turns red when a test named in a plan is gone, for archived plans too
   [checked]. By the count in 594 it holds 2,671 test functions, 54%. Before replaced
   code can take its tests along, this rule has to change; that is the maintainer's
   decision.
3. **Test fixed rules with generated input.** For the new core: thousands of generated
   inputs against a rule that must always hold, for example that a report never contains
   a matched secret. It adds to the run over every state of the heart.
4. **A list for tidying the tracker.** Section D of the handover goes through all 134
   items of priority 1 and 2 as of 2026-12-18 and names six that were finished but still
   open. Check each against the tracker before closing it. The new priorities proposed
   there served the old plan and are not carried over.

The full text stays readable at commit `93f0a1ecc`
(`git fetch origin refs/pull/594/head`).
