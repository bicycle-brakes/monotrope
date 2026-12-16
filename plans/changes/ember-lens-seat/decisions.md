---
title: "Decisions — ember-lens-seat"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-mwzv.10
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-16", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — ember-lens-seat

The interview record of phase 1a. Q-1 to Q-3 are the maintainer's answers of
2026-12-15, asked in the conversation of that day and recorded on bead
coding-harness-mwzv.10 (description and comment of 2026-12-15 16:52). Their
`context` fields keep what the bead records was shown; where the bead does not
record a part of the context, the field says so instead of supplying one. Q-4
and Q-5 are open: they are this change's questions for the maintainer, in the
order the frontier rule gives (`docs/WORKFLOW.md`, "The question protocol").

## Q-1 · Ember may read the repository on a fixed seat

asked: 2026-12-15
answer: "Ja"
answered_by: maintainer
status: answered
context: |
  Topic: whether the free model muse-ember-1.1-free ("Ember") may read the repository when it holds a fixed seat of the review loop (phase 4b).
  Intention: the Codex subscription ended on 2026-12-15; the maintainer decided the same day that phase 4b runs with Ember and DeepSeek V4.1 Flash ("Phase 4b läuft mit Ember und DeepSeek 1214").
  Today: a lens seat is called with the read tools (read, grep, find, ls) in the worktree; a free model is called only in the free class, with no tools and the implementation diff as its only input (ADR 0021, decision 3).
  Repository change: Ember gets a declared record in model-endpoints.yaml and sits on lens seat 2; as a lens seat it runs with the read tools.
  Architecture change: the bead records that this departs from ADR 0021 decision 3 (a free call gets no tools); no further architecture part is recorded with the question.
  Question (as recorded): "Darf Ember auf einem festen Sitz das Repository lesen?"

In the context of a review loop that lost Codex and runs on Ember and DeepSeek,
facing a rule that keeps every free model away from tools, we decided that Ember
reads the repository with the read tools on a fixed lens seat, to achieve a
second reviewer with the same view of the code as seat 1, accepting that a model
whose data are retained for 30 days reads the worktree. — 2026-12-16

## Q-2 · The tool rule is "read terms", not "costs money"

asked: 2026-12-15
answer: "Maßstab: gelesene Bedingungen"
answered_by: maintainer
status: answered
context: |
  Topic: how the rule about tools shall read once Ember may read the repository on a fixed seat.
  Intention: Q-1 lets one free model read the repository; the rule behind it decides which other models may do so later.
  Today: ADR 0021 decision 3 gives no tools to any free call; a paid model with a dated terms reading gets the read tools.
  Repository change: none in this change beyond Ember's record; the ADR 0021 edit follows as a small change of its own, and Ember starts before it on the recorded decision.
  Architecture change: the meaning shown with the option: a model gets the read tools when it has a declared record with read data terms, whether or not it costs money; without a record it stays without tools.
  Question (as recorded): how shall the tool rule read after Ember may read the repository on a fixed seat?

In the context of a free model that may now read the repository, facing a tool
rule tied to whether a model costs money, we decided that read data terms in a
declared record decide the tools, to achieve one rule for every model,
accepting that the ADR 0021 edit lags behind the first Ember run. — 2026-12-16

## Q-3 · Measure Ember's false alarms before tuning

asked: 2026-12-15
answer: "Erst messen"
answered_by: maintainer
status: answered
context: |
  Topic: how to handle Ember's false alarms; Code Review Bench (Kodus, Balanced, read 2026-12-15) gives Muse Ember 1.1 a precision of 56.3 %, against 66.2 % for DeepSeek V4.1 Flash 1214.
  Intention: Ember will raise more rows that the orchestrator rejects; the question is whether to limit it before it runs.
  Today: every lens seat may report at most finding_cap (5) MINOR rows per answer; MAJOR and BLOCKER rows are never dropped.
  Repository change: none now; Ember runs unchanged with finding_cap 5.
  Architecture change: none recorded with the question.
  Question (as recorded): how to handle Ember's false alarms?

In the context of a second seat with lower measured precision, facing the choice
to limit it before any run in this repository, we decided to run it unchanged
and count its accepted and rejected rows after five changes, to achieve a
decision on measured rows of this repository, accepting more rejected rows
until then. — 2026-12-16

## Q-4 · Ember leaves the free class, and with it the research swarm's free seats

asked: 2026-12-16
answer:
answered_by:
status: open
context: |
  Topic: a declared Ember is no longer a free model anywhere, so it drops out of the research swarm's free online seats.
  Intention: Q-1 and Q-2 need a declared record for Ember; the runner treats every declared id as paid and never as free (bead coding-harness-wb40), and the research swarm never seats a -free id as a paid seat. On 2026-12-11 you asked to use Ember on the free seats ("nutze ember 1.1 immer auf den free seats").
  Today: the research swarm selects Ember for its free online seats (topics 9 to 11) through the free rule; the review loop does not seat it.
  Repository change: with the recommendation, nothing beyond this change: the record removes Ember from the free selection of both the review loop and the research swarm. With option B, the shared free selection (scripts/stage2_free.py) and the research swarm's preparation change so that a declared -free id stays a free member too.
  Architecture change: with the recommendation none; with option B the rule "a paid id is never a free member" gets an exception.
  Options:
    A (recommended): accept that Ember leaves the research swarm's free seats while it sits on the lens seat. Downside: research topics 9 to 11 lose one optional free seat until a later change brings it back.
    B: keep Ember in both classes. Downside: more runner code in this change, and the paid-free separation gets its first exception.
  Question: Ja (accept A), or B?

## Q-5 · How Ember passes the cost check of prepare-loop

asked: 2026-12-16
answer:
answered_by:
status: open
context: |
  Topic: prepare-loop (the reachability check before every review-loop run) skips a paid model that has no declared request value anfragen_5h, so Ember would never be seated.
  Intention: the free offer has no "estimated requests per 5 hours" in any reading the repository holds (the Go page read 2026-12-10 lists none for a free model); ADR 0021 (amendment of 2026-10-17) says "Unknown terms or costs confer no admission" there, while its decision 4 says a model without the value "goes last and is named" in the ladder.
  Today: every review-ladder model with a current reading carries anfragen_5h; the two without it (gemini-4-argon, beam-free) are marked skipped.
  Repository change: with the recommendation, prepare-loop probes a declared model without a cost value instead of skipping it; such a model goes last in the old paid ladder, as decision 4 says. With option B, you or the watch session read Ember's request allowance on the Go console, and the record carries it with its source.
  Architecture change: with the recommendation, a second departure from ADR 0021 (the preparation's cost rule), written into ADR 0021 by the same later small change as Q-2; with option B none.
  Options:
    A (recommended): probe a model without a cost value and rank it last. Downside: one ADR 0021 sentence is departed from until the later edit, and a model of unknown cost can be probed.
    B: read and record Ember's request value. Downside: the change waits for the reading, and if the console shows no value for a free model, B is not possible.
  Question: Ja (accept A), or B?

## Recorded for information (no defensible alternative)

- **qwen3.7-plus is marked skipped.** The maintainer asked for it in the bead
  (2026-12-15, "switched off in the Go console, seen 2026-12-15") and the
  orchestrator reports 403 "Model access is disabled" in every prepare-loop of
  2026-12-15/16. A model that refuses every call cannot sit on a seat; the
  `uebersprungen` mark keeps its dated record as evidence, as for the five ids
  struck on 2026-12-10. The 403 lines themselves were not found in a committed
  file (research.md, "What is unclear", item 4).
- **The maintainer's wish for model assignment (2026-12-16):** changing a model
  should be one line in the registry, no code. Recorded as the measure the spec
  states its progress against; it decides nothing in this change by itself.

## Decisions taken by the agent ([DETAIL])

- **Class `feature`, not `bounded`.** The change needs runner code and alters
  what the system must do (research.md, "Class"). Reversible by a later
  reclassification; it raises the interview minimum to three, which Q-1 to Q-3
  meet.
- **No research swarm for phase 1.** Taken on the orchestrator's instruction
  before the class was known; recorded, not waived — the maintainer may ask
  for a swarm run.
- **Seat 2 is fixed through a one-member challenger pool**, not a new key: the
  policy already draws seat 2 from `challenger_pool`; one member makes the draw
  fixed, and swapping the model is one line. The lens substitutes stay where
  they are; the validator stops requiring them to be pool members.
- **Ember's purposes are `review_ladder` and `flash` only.** The admission
  rule requires the two together; `research` would be inert (the research
  swarm never seats a `-free` id) and `spec_review_fallback` is not asked for.
- **The terms reading is the one the repository holds** (2026-12-10, watch
  session, curl; `valid_until` reading plus 30 days, ADR 0022). A later
  reading of 2026-12-15, if one exists with its source, may replace it in the
  decision pull request.
