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
the machine-wide lock, the kit, the seven phases.

## Rules for building it

Each answers a mistake of the old system and can be checked in ten seconds.

1. No program reads Markdown back.
2. No date turns anything red.
3. At most 3,000 lines, and no file over 1,000.
4. One in, one out: a new check names the check it removes.
5. At most three questions per change, all before the work starts.
6. Two repairs, then the change is parked.
7. No new part without a defect that really happened, outside Monotrope itself.
8. The record of a change is never longer than the change.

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
- The licence of the new core.
- Whether the merge on GitHub is signature enough, or whether a signed tag or commit
  is needed so that the chain holds without GitHub.
