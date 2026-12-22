---
title: "What Monotrope is, whether there is a market, and what is worth building out"
category: research
status: proposed
created: 2026-12-22
last_reviewed: 2026-12-22
updated: 2026-12-22
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.6, 2026-12-22"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research, market, roadmap, differentiation, evaluation]
---

# What Monotrope is, whether there is a market, and what is worth building out

> **Answer.** No market was found for Monotrope as a paid product for everyone.
> It can pay off as the maintainer's own tool, and one part of it, the red-first
> proof, is worth taking out as a small tool. No single idea in it is unique.
> What better models make unnecessary is telling them how to work; what they do
> not make unnecessary is checking the result from outside.

**How it was made.** Seven read-only sub-agents on 2026-12-22: three on market,
competitors and business models, two that tried to refute uniqueness, two on this
repository at `8cc3a2b4a`. The orchestrating session then read the sources marked
**[checked]** itself: abstracts for papers, page or code for tools. Everything
else is the sub-agents' reading. "Not found" means not found in these searches.
The searches used general terms, never this project's name.

## 1. What it is today

Rules, prompts and scripts that lead coding agents through fixed phases and check
their claims.

- No installer, no measured benefit (`README.md`: "There is no comparison run"),
  and the kit does not contain the runner (`scripts/kit/probe.py --list`). [checked]
- 19 of 577 merged pull requests (2026-09-16 to 2026-12-18) name the kit, the
  export or another repository in their title; a rough title search. [checked]
- Runner attempts in the time lines of all `plan.md` files, 2026-10-22 to
  2026-12-18: 106 of 363 implement attempts and 532 of 1,001 repair attempts were
  accepted; the rejected ones took about 331 hours. A rejection can be a correct
  refusal or a format fault. [checked; one sub-agent had undercounted the
  accepted ones]

## 2. The market

- **The problem is real.** In one company with 802 developers the review load per
  reviewer doubled ([2607.01904](https://arxiv.org/abs/2607.01904)). [checked]
- **The field is full, and free.** GitHub stars on 2026-12-22: Superpowers about
  342,000, Spec Kit 157,000, OpenSpec 78,000, GSD Core 12,500 with 105,000 npm
  downloads in a month; all under MIT. [checked]
- **[GSD Core](https://github.com/open-gsd/gsd-core) is the closest.** It covers
  phases, files, questions, review by other vendors, gates, handover and overnight
  runs, several of them opt-in. [partly checked]
- **Free users did not pay.** Vibe Kanban closed its company with thousands of
  daily users: "we couldn't find a business model"
  ([source](https://vibekanban.com/blog/shutdown)). [checked]
- **Money goes elsewhere:** hosted code review, and data migrations with a checked
  result.
- **The licence stands in the way.** PolyForm Noncommercial keeps companies out
  without a separate contract.
- **A legal point for a lawyer.** Anthropic's consumer terms, as served on
  2026-12-22, contain "Non-commercial use only"; which regions and plans that
  covers was not settled here. [text checked]

## 3. What others do not have

| Mechanism | Caught something here? | Exists elsewhere? | Build out? |
|---|---|---|---|
| Red-first proof: a script runs the named test on the old code | yes: 120 refusals, 94 findings in 54 changes [checked] | at least five small tools, 0 to 11 stars; GSD Core checks a record the agent writes [checked] | yes, as a small tool |
| Final review in a fresh session | yes: a serious finding in 99 of 169 changes after the loop | yes, common | keep, measure |
| Review by several vendors | yes: 2,270 of 3,435 loop rows fixed | becoming common | keep |
| Leak check, data terms with an expiry date | no catch on record; it is insurance | leak checks common; expiry not found | keep |
| Question, interview and handover checks | no catch on record; the question check was red 13 times locally, causes not read | common | do not extend |
| Rules that need a check or a date | no catch on record | rare | do not extend |
| Working with many agents under limited attention, as a whole | never measured | not found as a whole; the answer style is a free skill with 67,000 stars [checked] | only after a test with other people |

"Serious" and "fixed" are the labels of this project's own reviewers, and nearly
all of this evidence comes from work on this repository itself.

## 4. Do others have a runner like this one?

Yes, in the main idea: ordinary code, not a model, decides what runs next.

- **[BMAD Loop](https://github.com/bmad-code-org/bmad-loop)** (since 2026-06, 215
  stars) is the closest match: "No LLM in the control loop", fresh sessions, its
  own checks after each session, six agent programs, resumable unattended runs. [checked]
- **[Claude Code workflows](https://code.claude.com/docs/en/workflows)** move the
  plan into a script that starts many agents of one vendor. [checked]
- **[Omnigent](https://github.com/omnigent-ai/omnigent)** mixes agents of many
  vendors and applies policies. [checked]

What this runner does and the README of BMAD Loop does not mention (its code was
not read): it repeats the red-first proof itself, and it checks content before it
leaves for another vendor. It also keeps a settled record per finding.
The advantage lies in those checks, not in the starting of models. Its cost is
19,837 lines in one file.

## 5. Does the bitter lesson make it obsolete?

Partly. The evidence splits along one line.

**What better models make unnecessary: instructions on how to work.**
- Freehand gives the model a shell, a memory and a meter, and beat the vendors'
  own harnesses in all 11 settings at 45% lower cost; with weaker models the order
  reverses ([2612.02442](https://arxiv.org/abs/2612.02442)). The authors' own
  result, no replication found. [checked]
- The harness hardly changes the success rate, but changes the cost
  ([2612.05657](https://arxiv.org/abs/2612.05657)). [checked]
- Splitting one judge into four role specialists did not measurably help
  ([2511.16708](https://arxiv.org/abs/2511.16708)). [checked]
- Anthropic: "every component in a harness encodes an assumption about what the
  model can't do on its own", and these "can quickly go stale as models improve"
  ([source](https://www.anthropic.com/engineering/harness-design-long-running-apps)). [checked]

**What it does not make unnecessary: a check from outside.**
- Ten agents finished 95% of single requests, but 51% when 20 requests built on
  each other. Asked whether an implementation was correct, they were right 53% of
  the time. One external "that's wrong" and one repair round gave 59%
  ([2611.02207](https://arxiv.org/abs/2611.02207)). [checked]
- Independent review raised accuracy by 3.9 to 9.5 points at up to 1.25 times the
  cost ([2610.34577](https://arxiv.org/abs/2610.34577)). [checked]

**For the two swarms** this means: several independent reviewers have support,
role descriptions have little. The review loop already uses questions instead of
role-play (ADR 0030). The research swarm, eleven topics with three seats each, has
never been compared with one strong model on the same question.

## 6. Subjects that are still open

1. **Long chains of changes that build on each other.** The 51% above. This is the
   closest to long autonomous work; no solution was found.
2. **Data engineering.** The best of 16 agents reached 74.9 points, and in about a
   third of the low-scoring runs (102 of 292) the program finished with a wrong
   table and no error ([2607.28033](https://arxiv.org/abs/2607.28033)). [checked]
3. **Few interruptions with many agents.** A supervision tool raised throughput by
   63% with 16 participants, without a significant gain in perceived control
   ([2609.33113](https://arxiv.org/abs/2609.33113)). [checked]
4. **Knowing which rule is still needed after a new model.** One search found
   scripts and proposals in single repositories, no finished tool.

## 7. Consequences

Accepted by the maintainer on 2026-12-22 (chat: "Ja, arbeite die vier Punkte in
PR #596 ein") and written into [`ROADMAP.md`](../../ROADMAP.md):

1. No product for everyone is planned; demand is tested first, then decided.
2. The LakeSwitch proof becomes a comparison with GSD Core on the same change.
3. The red-first proof is taken out as a small tool and used in LakeSwitch first.
4. No new rule or gate without a real defect behind it.

5. Accepted later the same day ("ja, kill your darlings"): when a new model
   arrives, single parts are switched off on trial, a few finished changes are
   replayed, and only what still helps stays. The first comparison is the
   research swarm against one strong model.

**Later on 2026-12-22** the maintainer went further: a small new core is written
beside the old system, without deadlines. That replaces point 3 and widens point 2;
see [the product and its small core](../architecture/2026-12-22-product-and-small-core.md).
Its reasons, from four more sub-agents, in short:

- **Overbuilt:** the research swarm (6,422 lines and 14,142 lines of tests), findings
  kept as Markdown, about 780 recorded maintainer answers, 440 hours of full local
  checks since 2026-11-04. The runner grew from 1,757 lines on 2026-10-10 to 19,837.
  [counted]
- **A coordinator over small models:** GLM 5.3 Flash was accepted in 31 of 174
  implement attempts (median 38 minutes), Sonnet 5.5 in 68 of 165 (13 minutes); the
  tasks differed. [counted] Outside, a strong manager with a weak worker reached 62%
  against 60% for the strong model alone
  ([2603.26458](https://arxiv.org/abs/2603.26458)). [checked] Claude Code switches off
  its advisor on 2027-01-05 and recommends a single strong model
  ([source](https://code.claude.com/docs/en/advisor)). [checked]
- **Mistral:** 43 points on the Coding Agent Index against 49 for DeepSeek V4.1 Flash;
  its best model is a preview whose inputs may be used for training
  ([terms](https://legal.mistral.ai/terms/commercial-terms-of-service)). [checked]
  87% of German companies call the origin of an AI vendor important, and none of
  those asked used Mistral (Bitkom, 603 companies). [checked]

## Not read

The full text of most papers; the code of the small red-first tools; Codex,
Cursor and Copilot documentation on handover; real contract prices. No buyer was
asked. Nothing was tried hands-on, GSD Core included.
