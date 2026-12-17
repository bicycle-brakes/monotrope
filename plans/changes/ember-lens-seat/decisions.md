---
title: "Decisions — ember-lens-seat"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-18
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
coding-harness-mwzv.10 (description and comment of 2026-12-15 16:52). Q-4 to
Q-7 are his dialog answers of 2026-12-16, relayed by the orchestrating session.
Their `context` fields keep what was recorded or relayed as shown; where that
is not known, the field says so instead of supplying it.

On 2026-12-16 the provider replaced the free id `muse-ember-1.1-free` with the
paid `muse-ember-1.1` (research.md, "The catalog change of 2026-12-16"). Q-1
to Q-4 and Q-7 were answered before that was known; each record says what of
it still holds. Q-8 is his answer of 2026-12-18, relayed by the orchestrating
session.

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


**What of Q-1 to Q-3 holds for the paid id.** Q-1: the paid Ember sits on the
seat and reads the repository; for a paid model with a read record that is the
ordinary rule (ADR 0021, decision 4), so the departure Q-1 accepted no longer
arises. Q-2: the rule stands as stated; this change no longer needs it. Q-3:
unchanged.

## Q-4 · Ember leaves the free class

asked: 2026-12-16
answer: "A: Ja, nur noch fester Prüfsitz (Empfohlen)"
answered_by: maintainer
status: answered
context: |
  Topic: a declared Ember is no longer a free model anywhere, so it drops out of the research swarm's free online seats.
  Intention: Q-1 and Q-2 needed a declared record for the free id; the runner treats every declared id as paid and never as free (bead coding-harness-wb40). On 2026-12-11 the maintainer had asked to use Ember on the free seats.
  Today: the research swarm selected muse-ember-1.1-free for its free online seats (topics 9 to 11).
  Repository change: option A, nothing beyond the record; option B, runner code so that a declared -free id stays a free member too.
  Architecture change: A none; B an exception to "a paid id is never a free member".
  Options shown: A (recommended), accept that Ember leaves the research swarm's free seats, downside one optional free seat fewer; B, keep Ember in both classes, downside more runner code and the first exception to the paid/free separation.
  Question: Ja (accept A), or B?

In the context of a free Ember that a declared record takes out of the free
class, facing the maintainer's earlier wish to keep it on the free seats, we
decided that Ember only holds the fixed review seat, to achieve one clear role
for it, accepting that the research swarm loses it as a free seat. — 2026-12-16

Answered before the catalog change was known. In substance it is moot: the
provider removed the free id, so no free seat can hold it either way.

## Q-5 · Ember's request allowance

asked: 2026-12-16
answer: "165.000 anfragen je 5 stunden"
answered_by: maintainer
status: answered
context: |
  Topic: the request value anfragen_5h (estimated requests per five hours, more is cheaper) of the paid muse-ember-1.1, which prepare-loop needs before it probes a paid model.
  Intention: without the value prepare-loop skips the model as "no admitted cost value" (ADR 0021, amendment of 2026-10-17: unknown costs confer no admission).
  Today: no value for any Ember id is recorded in the repository.
  Repository change: the record carries anfragen_5h with its reading date and source.
  Architecture change: none.
  Shown as relayed: the maintainer was asked for the allowance from the Go console and answered in free text; he also pasted the console row "Muse Ember 1.1 Neu 41.200 165.000 60 $ 240 $". The other three values of the row are not explained and are not recorded.
  Question (as relayed): the allowance of Muse Ember 1.1 from the Go console.

In the context of a paid Ember that prepare-loop skips without a cost value,
facing a console row with more than one number, we decided to record 165,000
requests per five hours as the maintainer read it, to achieve a cost value
with a dated source, accepting that the row's other values stay unexplained
and that the value orders Ember first among the paid models. — 2026-12-16

This settles the earlier cost-check question (option B in effect).

## Q-6 · Where the paid Ember sits

asked: 2026-12-16
answer: "Fester Prüfsitz 2 (Empfohlen)"
answered_by: maintainer
status: answered
context: |
  Topic: where the paid muse-ember-1.1 sits in the review loop after the free id disappeared.
  Intention: the free Ember was meant for lens seat 2; the provider now offers only the paid id.
  Today: seat 2 of every lens is drawn at random from 17 paid models; Ember is in no pool.
  Repository change: as relayed, the options were a fixed seat 2, Ember only as one more member of the seat-2 pool, or no Ember for now.
  Architecture change: not relayed.
  Options shown: "Fester Prüfsitz 2 (Empfohlen)", "Nur im Topf für Sitz 2", "Vorerst gar nicht".
  Question (as relayed): where shall the paid Ember sit?

In the context of a paid Ember after the free offer ended, facing a seat 2
that is drawn from 17 models, we decided that Ember holds seat 2 of every lens,
to achieve the DeepSeek-and-Ember pairing decided on 2026-12-15, accepting that
seat 2 is no longer drawn among several models while Ember is reachable.
— 2026-12-16

## Q-7 · The ADR question, answered under the free-id facts

asked: 2026-12-16
answer: "Ja, 0021 jetzt anpassen"
answered_by: maintainer
status: answered
context: |
  Topic: whether this change edits ADR 0021 now.
  Intention: the question still described the -free departures: a free model with read tools (decision 3) and a model without a cost value in the preparation.
  Today: ADR 0021 confines free models to no tools and admits paid models only with read terms and a cost value.
  Repository change: option "Ja", the ADR 0021 edit in this change; option "Nein", a later small change.
  Architecture change: the tool rule follows read terms (Q-2).
  Options shown: "Nein (Empfohlen)", "Ja, 0021 jetzt anpassen".
  Question (as relayed): does this change edit ADR 0021 now?

In the context of a free Ember that departed from ADR 0021, facing the choice
of editing the ADR now or later, we decided to edit it now, to achieve an ADR
that says what runs, accepting a larger decision pull request. — 2026-12-16

With the paid id this answer has no object: a paid Ember with a read record, a
cost value and the read tools departs from no ADR 0021 decision (research.md,
"ADR text the change touches"). The question is put again with the new facts
as Q-8.

## Q-8 · Ember's terms are enough, and ADR 0030 gets the fixed seat

asked: 2026-12-18
answer: "Ja, vorbereiten"
answered_by: maintainer
status: answered
context: |
  Topic: whether the terms of the paid muse-ember-1.1 are enough for lens seat 2, and whether the fixed seat is written into ADR 0030 as a decision pull request.
  Intention: the only held terms reading named the free id; ADR 0030 decision 2 says the seat-2 challenger is "drawn at random"; the earlier ADR answer (Q-7) was given under the free-id facts.
  Today: no terms record for muse-ember-1.1; seat 2 is a random draw from 17 paid models.
  Shown as relayed by the orchestrating session: the Go docs page https://opencode.ai/docs/console/go/, fetched 2026-12-17 by a web-fetch sub-agent and not read by the orchestrating session itself, has the row "| Muse Ember 1.1 | 30 days |" and the note "Muse Ember 1.1: No data training: your prompts and completions are not used to train models. Data is retained for 30 days. Availability is limited to regions permitted by Meta's Geographic Use Policy"; the page names no hosting provider and no per-model request count. The maintainer's answer as relayed: 30 days retention without training is enough; prepare the ADR 0030 amendment as a decision pull request; Ember reviews nothing until he has merged it.
  Repository change: a muse-ember-1.1 record in model-endpoints.yaml and an amendment of ADR 0030 decision 2, in one decision pull request.
  Architecture change: seat 2 becomes a fixed challenger from a one-member pool; the shadow calibration compares two fixed seats.
  Question (as relayed): is 30 days of retention without training enough for Ember, and shall the amendment be prepared?

In the context of a paid Ember whose terms keep requests for 30 days and do
not train on them, facing an ADR that describes seat 2 as a random draw, we
decided to admit Ember's terms and amend ADR 0030 decision 2 in a decision pull
request, to achieve a fixed seat the ADR states, accepting 30 days of retention
by the provider and that Ember reviews nothing before the merge. — 2026-12-18

## Recorded for information (no defensible alternative)

- **qwen3.7-plus is marked skipped.** The maintainer asked for it in the bead
  (2026-12-15, "switched off in the Go console, seen 2026-12-15") and the
  orchestrator reports 403 "Model access is disabled" in every prepare-loop of
  2026-12-15/16. A model that refuses every call cannot sit on a seat; the
  `uebersprungen` mark keeps its dated record as evidence, as for the five ids
  struck on 2026-12-10.
- **The maintainer's wish for model assignment (2026-12-16):** changing a model
  should be one line in the registry, no code. The spec states how far this
  change gets.

## Decisions taken by the agent ([DETAIL])

- **Class `bounded`.** Declaration lines plus one validator rule and its tests
  (research.md, "Class"); the earlier `feature` reading rested on the
  free-id obstacles, which are gone.
- **No research swarm for phase 1:** a bounded change explores without it.
- **Seat 2 is fixed through a one-member challenger pool**, not a new key; the
  lens substitutes stay, and the validator stops requiring them to be pool
  members.
- **Purposes `review_ladder` and `flash` only.** The admission rule needs both
  together; `research` and `spec_review_fallback` were not asked for, and with
  the highest request value Ember would otherwise take research seats.
