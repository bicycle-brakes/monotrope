---
title: "Monotrope: what the product is, and its small new core"
category: architecture
status: proposed
created: 2026-12-22
last_reviewed: 2026-12-22
updated: 2026-12-22
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.6, 2026-12-22"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [product, architecture, core, rust]
---

# Monotrope: what the product is, and its small new core

The maintainer decided on 2026-12-22: a small new core is written, the best of the
old system comes along, the mistakes do not, there are no deadlines any more, and it
must be clear what Monotrope is as a product. This page is the proposal for that.
Nothing here is built.

## Above everything

> **Machines check, people decide, AI agents have fixed limits, and everything can be
> traced from the source to the signature. Independent of the vendor.**

The maintainer's guiding idea for software engineering (2026-12-22). Each part has to
be held by the program, or it is only a sentence:

| Principle | What the program does | How to see that it holds |
|---|---|---|
| Machines check | it runs the tests and the proof itself and never takes an agent's word | the evidence is written by the program, not by a model |
| People decide | a person agrees at the start and merges at the end; in between nothing decides on their behalf | the program has no command that merges |
| Agents have fixed limits | allowed paths, time, attempts and what may leave are set before the start | crossing a limit ends the attempt and is in the report |
| Traceable from source to signature | one evidence file per change links every step | `monotrope trace <commit>` shows the whole chain |
| Independent of the vendor | every model is a setting; the evidence is plain files in git | the same change runs with another vendor's agent |

**The chain in one evidence file:** the source (who asked for what, in their words) →
each criterion → the commit → the test that proves it, red on the old code and green
on the new → who reviewed, with model and version → the signature.

**The signature** is the merge by a person, with name, time and the exact commit. The
program records it and can never give it.

**The trap to avoid.** The old system wanted traceability too and ended with more than
800,000 lines of records. So: one file per change, written by code, never longer than
the change, and never read back from Markdown.

## The product

> **Monotrope lets a coding agent work alone on your repository for hours, and hands
> you only changes whose proof the agent could not write itself.**

**For whom.** One developer with a git repository that has tests, who wants long
unattended work and few interruptions. The first user is the maintainer, the first
repository outside this one is LakeSwitch (`lakeswitch-ai`).

**Three promises**, each one checkable:

| Promise | What it means | How to see that it holds |
|---|---|---|
| It never waits for you | a question parks the change, and the next one starts | a night run ends with zero open prompts |
| No "done" without proof from outside | the program itself runs the new test on the old code, and it must fail there | every pull request carries the result, written by the program |
| Nothing is lost | a failed attempt is kept, a stopped run continues | stop the program at any point and start it again |

**What it is not.** Not an agent, not a method with phases, not a model gateway, not
a dashboard, not a review swarm, not a tool for teams.

**What sets it apart.** Others also run agents overnight, and code controls the
sequence there too. The difference is who writes the evidence. The closest free
workflow, GSD Core, checks a record its agent writes, and that check is off by
default. Small tools that run the test on the old code exist, without the unattended
run around them. The combination was not found
([market note](../research/2026-12-22-market-and-differentiation.md)). It is a small
lead and easy to copy; it is a reason to use Monotrope, not proof of a market.

## What using it looks like

```text
monotrope add change.toml     you agree to a goal, its criteria and the allowed paths
monotrope run                 it works through all agreed changes, alone
monotrope report              what is ready, what is parked and why, at most one screen
monotrope trace <commit>      from the source to the signature, for any merged change
monotrope prove <test>        the proof on its own, for any fix, without the rest
```

## The way of working, and the classes

The development approach stays: understand, agree, build, prove, review, sign. What
goes is one file and one gate per phase. A change has one agreed file and one evidence
file, and **the class decides how much happens**:

| Class | What it is | Before the start | Runs alone? | You decide |
|---|---|---|---|---|
| `spike` | answers a question, nothing is merged | the question | yes | what follows from the answer |
| `bounded` | changes something that exists, decides nothing new | goal, criteria, allowed paths | yes | the merge |
| `feature` | a new, self-contained piece | the same, at most three questions, and a plan of one page you agree to | yes, after the plan | plan and merge |
| `architectural` | a new part, or an interface breaks | the same, and a recorded decision (ADR) | no, only with you there | decision, plan and merge |

In the old system the class steered too little: `bounded` got the same spec review,
review loop and final review as `architectural` (`docs/WORKFLOW.md`, "Which change
gets what"), and 183 of 221 classed changes were `bounded`. A change moves up a class
when it turns out larger, never down.

## The core

```mermaid
flowchart LR
    A["1 change.toml: you agree"] --> B["2 throwaway copy"]
    B --> C["3 a model writes"]
    C --> D["4 code proves"]
    D --> E["5 a fresh strong model reviews"]
    E --> F["6 pull request"]
    D -->|"red, at most two repairs"| C
    E -->|"open finding"| C
    C -->|"question or limit"| P["parked, next change starts"]
```

**Code decides, never a model:** pass or fail, the number of attempts, the allowed
paths, which model may see what, when to park, and whether a pull request is opened.
You merge.

| Part | Job | Lines, at most |
|---|---|---|
| change and state | read `change.toml`, write `state.json`, continue after a stop | 400 |
| copy | a private clone per attempt; failed work goes to a side ref | 250 |
| process | own process group, hard time limit, closed input, clean environment | 250 |
| models | one thin adapter per command-line agent; writer and reviewer are settings | 350 |
| prove | the new test on the old and the new code, then all checks | 500 |
| review | one fresh, read-only review; findings as typed data | 350 |
| outbound check | what must not leave, before any call to another vendor | 200 |
| evidence | one file per change, from the source to the signature | 200 |
| run and report | the unattended loop, parking, pull request, report | 500 |
| **Together** | | **3,000** |

The figures are limits, not measurements. Tests are extra.

- **Language: Rust**, one program without a Python environment (the maintainer's
  "Mache Rust jetzt" of 2026-12-21). It lives beside the library of pull request 595
  in `tools/harness/`, whose finding types the review part uses.
- **Models:** one strong model writes and another fresh session reviews. Two adapters
  of different vendors exist from step 2 on, so that independence is tried, not
  claimed. A cheaper
  writer, a coordinator or a European vendor is a changed setting, and it stays only
  if finished changes, replayed, show that it helps.
- **Data terms without a date.** A model entry must say what its vendor does with the
  data, or it is not called. The report shows how old that reading is; nothing turns
  red on a day. The price: a vendor can change its terms unnoticed until someone
  reads them again.

## What comes along

| From the old system | How |
|---|---|
| The test must fail on the old code by its own assertion | the rules and their test cases; the code is written again in Rust |
| Failed work is saved, never committed to the branch | the design |
| Kill the whole process group at the limit | the design |
| A fresh final review | the design and the prompt |
| A check before content leaves | the design, much smaller |

**Lessons that cost whole nights or days:**

1. A permission prompt freezes a night: every prompt is answered with no.
2. Keeping the Mac awake does not keep the agent awake: the program drives the run.
3. A usage limit means sleep until it resets, not stop.
4. Exit code 1 of pytest is not "red": a missing package or a broken fixture gives 1
   as well.
5. A test that expects an error and gets none is a real red.
6. Worktrees share their refs: use a private clone.
7. A fix that lives only in test code cannot be red first: plant a fault instead.
8. Cutting a diff by path order drops the tests.
9. Show the repairing model the failing check, not the end of the log.
10. A wrong answer format looks like a bad model: ask for typed data.
11. A cleaned environment can change the account that is used.
12. Commit signing and the keychain can hang git.
13. No test reads a real date.

## What stays behind

The research swarm, the review lenses and the ladder of models, Markdown that code
reads back, the interview and question gates, the rule ramps, the merge admission,
the machine-wide lock, the kit, and a file with a gate for each of the seven phases.

## Rules for building it

The seven rules in [`ROADMAP.md`](../../ROADMAP.md) hold. For the code besides:

1. No program reads Markdown back.
2. No date turns anything red.
3. At most three questions per change, all before the work starts.
4. Two repairs, then the change is parked.

**Why these rules and not only good intentions** (measured 2026-12-22):

| What went wrong | Evidence | Answer |
|---|---|---|
| Pace, more than size | 577 merges from 2026-09-16 to 2026-12-18, up to 25 a day, 19 open at once; the median code change had only 109 lines | one piece at a time, a stop after each step |
| Limits in prose were raised or forgotten | the cap on top-priority items went from 10 to 15, the kit probe's from 31 to 52; the roadmap was last checked on 2026-11-26 | limits are checks |
| Agents were allowed to queue merges themselves | standing grant of 2026-11-25; all 577 merges carry the maintainer's account, so nobody can see who decided | an account of its own without the right to merge |
| The work served itself | about 3% of the pull requests name anything outside | every step is used outside |

| What went well | Evidence | Kept as |
|---|---|---|
| `main` stayed usable | 385 of the last 400 runs on `main` green, 5 reverts | pull requests and full checks in CI |
| The merge queue caught breakage | 20 of 319 runs failed before `main` | merge only on green |
| Outside proof and a fresh review found real errors | [market note](../research/2026-12-22-market-and-differentiation.md) | parts 4 and 5 of the core |
| Work could be picked up again | 123 handovers and one folder per change | state and evidence, one file each |
| Changes were small and had a class | 183 of 221 `bounded` | the classes, now with weight |

**Good practice outside agrees on:** small pieces (Google: about 100 lines is
reasonable, 1,000 usually too large,
[source](https://google.github.io/eng-practices/review/developer/small-cls.html);
DORA: small batches strengthen what AI gives,
[source](https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model)),
and on active understanding: 54 students who let an agent write understood their code
less, most of all when they accepted without engaging
([2607.26375](https://arxiv.org/abs/2607.26375)). The limit of 3,000 lines has no
outside source; it is this project's own choice.

## The order, without dates

| | Step | Done when |
|---|---|---|
| 1 | `monotrope prove` on its own | it gives the right answer on ten finished fixes, among them known false proofs, here and in LakeSwitch |
| 2 | one change from `change.toml` to the signature | one real LakeSwitch change arrives with its proof, and `monotrope trace` shows its whole chain |
| 3 | the unattended run | several changes run overnight with zero prompts, and a stopped run continues |
| 4 | the comparison | the same real change with Monotrope, with GSD Core and with Claude Code alone: time, cost, defects found, interruptions |

After each step you can stop and still have something useful. If step 4 shows no
advantage, only `monotrope prove` is kept.

## Open

- The old system is frozen: it only keeps `main` green, and gets no new parts. What
  is deleted from it, and when, is decided after step 4.
- The new core is built under the rules above, not through the seven phases. That
  needs a sentence in `AGENTS.md`, which the maintainer writes.
- `monotrope prove` starts with pytest. Other languages follow a real need.
- The account for agents: a second GitHub account, or an app with limited rights.
- The licence of the new core.
- Whether the merge on GitHub is signature enough, or whether a signed tag or commit
  is needed so that the chain holds without GitHub.
