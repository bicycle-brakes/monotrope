---
title: "Decisions — research-blocking-items"
category: decisions
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-6swr
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, research]
---

# research-blocking-items — Decisions

Basis: research run bc7098fb, 88 open handoff items. The interview ran on 2026-12-12 about 18:00 UTC (the watch session's statement) in the window of the watch session claude-mp, one question at a time, from the night session's grouping of the items. The night session did not hear the answers itself: the watch session handed them over in a file. These 88 items are answered under the rule that holds today (Q-5).

## Q-1 · Who classifies an item

asked: 2026-12-12
answer: '"Das Richter-Modell (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - bc7098fb5b147d7fc9c729076df8b4ad/H-1
  - bc7098fb5b147d7fc9c729076df8b4ad/H-2
  - bc7098fb5b147d7fc9c729076df8b4ad/H-5
  - bc7098fb5b147d7fc9c729076df8b4ad/H-15
  - bc7098fb5b147d7fc9c729076df8b4ad/H-18
  - bc7098fb5b147d7fc9c729076df8b4ad/H-21
  - bc7098fb5b147d7fc9c729076df8b4ad/H-22
  - bc7098fb5b147d7fc9c729076df8b4ad/H-26
  - bc7098fb5b147d7fc9c729076df8b4ad/H-29
  - bc7098fb5b147d7fc9c729076df8b4ad/H-35
  - bc7098fb5b147d7fc9c729076df8b4ad/H-39
  - bc7098fb5b147d7fc9c729076df8b4ad/H-40
  - bc7098fb5b147d7fc9c729076df8b4ad/H-41
  - bc7098fb5b147d7fc9c729076df8b4ad/H-48
  - bc7098fb5b147d7fc9c729076df8b4ad/H-51
  - bc7098fb5b147d7fc9c729076df8b4ad/H-57
  - bc7098fb5b147d7fc9c729076df8b4ad/H-58
  - bc7098fb5b147d7fc9c729076df8b4ad/H-64
  - bc7098fb5b147d7fc9c729076df8b4ad/H-68
  - bc7098fb5b147d7fc9c729076df8b4ad/H-71
  - bc7098fb5b147d7fc9c729076df8b4ad/H-73
  - bc7098fb5b147d7fc9c729076df8b4ad/H-76
context: |
  Topic: who decides whether an open item blocks, and whether a model may.
  Intention: only items that block reach the maintainer (bead coding-harness-6swr).
  Today: every item blocks until the maintainer answers; ADR 0020 decision 7 lets no agent waive one.
  Repository change: the judge model rates each item `blocks` or `with recommendation` through the shared derivation, so runner and gate see the same; the maintainer can raise an item to `blocks` in the review.
  Architecture change: who may release an item from an answer.

In the context of an interview flooded with items, facing a choice between a judge model, a fixed rule and the maintainer, we decided that the judge model rates each item (maintainer, relayed by the watch session), to ask him only what blocks, accepting that a model decides what he need not answer. — 2026-12-12

## Q-2 · What happens to an item with a recommendation

asked: 2026-12-12
answer: '"Gate bleibt grün, Punkt in Durchsichtsliste (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - bc7098fb5b147d7fc9c729076df8b4ad/H-7
  - bc7098fb5b147d7fc9c729076df8b4ad/H-16
  - bc7098fb5b147d7fc9c729076df8b4ad/H-19
  - bc7098fb5b147d7fc9c729076df8b4ad/H-31
  - bc7098fb5b147d7fc9c729076df8b4ad/H-38
  - bc7098fb5b147d7fc9c729076df8b4ad/H-60
  - bc7098fb5b147d7fc9c729076df8b4ad/H-65
  - bc7098fb5b147d7fc9c729076df8b4ad/H-70
  - bc7098fb5b147d7fc9c729076df8b4ad/H-72
context: |
  Topic: what an item rated `with recommendation` does to the gate.
  Intention: only items that block reach the maintainer (bead coding-harness-6swr).
  Today: without a linked answer the gate turns red once a spec exists.
  Repository change: the gate stays green for it; it stands with its recommendation in the report and in the handoff's review list, not among the open asks; a no from the maintainer closes it as today.
  Architecture change: none.

In the context of items that need no decision, facing a list he reads or a collective answer that still blocks, we decided that the gate stays green and the item stands in the review list (maintainer, relayed by the watch session), to stop blocking on them, accepting that he sees them only if he reads the list. — 2026-12-12

## Q-3 · Where the changed rule is recorded

asked: 2026-12-12
answer: '"Nachtrag in ADR 0020 (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - bc7098fb5b147d7fc9c729076df8b4ad/H-4
  - bc7098fb5b147d7fc9c729076df8b4ad/H-17
  - bc7098fb5b147d7fc9c729076df8b4ad/H-20
  - bc7098fb5b147d7fc9c729076df8b4ad/H-23
  - bc7098fb5b147d7fc9c729076df8b4ad/H-24
  - bc7098fb5b147d7fc9c729076df8b4ad/H-25
  - bc7098fb5b147d7fc9c729076df8b4ad/H-28
  - bc7098fb5b147d7fc9c729076df8b4ad/H-32
  - bc7098fb5b147d7fc9c729076df8b4ad/H-33
  - bc7098fb5b147d7fc9c729076df8b4ad/H-36
  - bc7098fb5b147d7fc9c729076df8b4ad/H-37
  - bc7098fb5b147d7fc9c729076df8b4ad/H-42
  - bc7098fb5b147d7fc9c729076df8b4ad/H-43
  - bc7098fb5b147d7fc9c729076df8b4ad/H-46
  - bc7098fb5b147d7fc9c729076df8b4ad/H-50
  - bc7098fb5b147d7fc9c729076df8b4ad/H-52
  - bc7098fb5b147d7fc9c729076df8b4ad/H-55
  - bc7098fb5b147d7fc9c729076df8b4ad/H-61
  - bc7098fb5b147d7fc9c729076df8b4ad/H-62
  - bc7098fb5b147d7fc9c729076df8b4ad/H-79
  - bc7098fb5b147d7fc9c729076df8b4ad/H-80
  - bc7098fb5b147d7fc9c729076df8b4ad/H-81
  - bc7098fb5b147d7fc9c729076df8b4ad/H-82
context: |
  Topic: how the change of the rule is recorded; he asked first which change this is.
  Intention: only items that block reach the maintainer (bead coding-harness-6swr).
  Today: ADR 0020 decisions 7 and 8, the gate entry `research-handoff` and the prompts all say every item needs his answer.
  Repository change: one decision pull request with a dated amendment in ADR 0020, the gate entry, the regenerated gate catalogue and the prompts; the archived criteria 31 and 32 stay as old text with a pointer.
  Architecture change: ADR 0020 is amended; no new ADR number.

In the context of a rule written in an accepted ADR, facing an amendment or a new ADR, we decided to amend ADR 0020 in one decision pull request (maintainer, relayed by the watch session), to keep the rule in one place, accepting one larger pull request for him to merge. — 2026-12-12

## Q-4 · The class of the change

asked: 2026-12-12
answer: '"architectural"'
answered_by: maintainer
status: answered
research_items:
  - bc7098fb5b147d7fc9c729076df8b4ad/H-27
  - bc7098fb5b147d7fc9c729076df8b4ad/H-30
  - bc7098fb5b147d7fc9c729076df8b4ad/H-34
context: |
  Topic: whether the change stays `feature` or becomes `architectural`.
  Intention: only items that block reach the maintainer (bead coding-harness-6swr).
  Today: declared `feature`; it changes the rule of a gate and an accepted ADR.
  Repository change: the change becomes class `architectural`, against the night session's recommendation to stay `feature`.
  Architecture change: the change carries the obligations of the architectural class.

In the context of a change to a gate rule and an accepted ADR, facing the declared class or the higher one, we decided on `architectural` (maintainer, relayed by the watch session), against the recommendation, accepting more required parts for the same content. — 2026-12-12

## Q-5 · Old research runs

asked: 2026-12-12
answer: '"Stichtag, keine Migration (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - bc7098fb5b147d7fc9c729076df8b4ad/H-3
  - bc7098fb5b147d7fc9c729076df8b4ad/H-47
  - bc7098fb5b147d7fc9c729076df8b4ad/H-49
  - bc7098fb5b147d7fc9c729076df8b4ad/H-66
  - bc7098fb5b147d7fc9c729076df8b4ad/H-67
context: |
  Topic: what happens to runs published before the change.
  Intention: only items that block reach the maintainer (bead coding-harness-6swr).
  Today: the gate compares each stored item list exactly with a new derivation.
  Repository change: a cut-off day: earlier runs stay unrated and block as today, with no migration; this change's own run is answered under the old rule.
  Architecture change: none.

In the context of published evidence bound to its checksum, facing a cut-off day or a later rating of old runs, we decided on a cut-off day with no migration (maintainer, relayed by the watch session), to leave old evidence untouched, accepting that open old runs gain nothing. — 2026-12-12

## Q-6 · Folding duplicate items

asked: 2026-12-12
answer: '"Innerhalb eines Laufs (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - bc7098fb5b147d7fc9c729076df8b4ad/H-6
  - bc7098fb5b147d7fc9c729076df8b4ad/H-59
  - bc7098fb5b147d7fc9c729076df8b4ad/H-69
  - bc7098fb5b147d7fc9c729076df8b4ad/H-74
  - bc7098fb5b147d7fc9c729076df8b4ad/H-75
context: |
  Topic: how far duplicate items are folded together.
  Intention: only items that block reach the maintainer (bead coding-harness-6swr).
  Today: only word-equal decision questions are folded; answers point at item numbers.
  Repository change: the judge folds only within one run; the folded item names its sources; a disagreement between models is never folded silently; existing numbers stay valid.
  Architecture change: none.

In the context of one question asked many times over, facing folding within a run or across runs, we decided on within one run (maintainer, relayed by the watch session), to keep every number an answer points at, accepting duplicates across runs. — 2026-12-12

## Q-7 · The remaining 21 items, confirmed together

asked: 2026-12-12
answer: '"Gesammelt bestätigen (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - bc7098fb5b147d7fc9c729076df8b4ad/H-56
  - bc7098fb5b147d7fc9c729076df8b4ad/H-63
  - bc7098fb5b147d7fc9c729076df8b4ad/H-44
  - bc7098fb5b147d7fc9c729076df8b4ad/H-45
  - bc7098fb5b147d7fc9c729076df8b4ad/H-84
  - bc7098fb5b147d7fc9c729076df8b4ad/H-87
  - bc7098fb5b147d7fc9c729076df8b4ad/H-88
  - bc7098fb5b147d7fc9c729076df8b4ad/H-8
  - bc7098fb5b147d7fc9c729076df8b4ad/H-9
  - bc7098fb5b147d7fc9c729076df8b4ad/H-10
  - bc7098fb5b147d7fc9c729076df8b4ad/H-11
  - bc7098fb5b147d7fc9c729076df8b4ad/H-12
  - bc7098fb5b147d7fc9c729076df8b4ad/H-13
  - bc7098fb5b147d7fc9c729076df8b4ad/H-14
  - bc7098fb5b147d7fc9c729076df8b4ad/H-54
  - bc7098fb5b147d7fc9c729076df8b4ad/H-77
  - bc7098fb5b147d7fc9c729076df8b4ad/H-53
  - bc7098fb5b147d7fc9c729076df8b4ad/H-78
  - bc7098fb5b147d7fc9c729076df8b4ad/H-83
  - bc7098fb5b147d7fc9c729076df8b4ad/H-85
  - bc7098fb5b147d7fc9c729076df8b4ad/H-86
research_neighbours:
  keep:
    - plans/changes/archive/2026-11-06-research-swarm/spec.md
  drop:
    - plans/changes/advance-verb/spec.md
context: |
  Topic: tests, neighbours, what is not part of the change and the disagreements the report itself settles.
  Intention: only items that block reach the maintainer (bead coding-harness-6swr).
  Today: each group carried one reading in the night session's paper.
  Repository change: (G) existing red tests stay and their examples count as blocking, new tests cover the other rating; (H) the spec of advance-verb is dropped as a neighbour and the spec of the research swarm is kept; (I) web research, error formats, libraries and outside comparisons are not built here, and the missing change-log line of ADR 0020 is corrected in the same decision pull request; (J) H-78 is measured once by the plan, H-83 is refuted, H-85 counted 36 links and not 90, H-86 is moot.
  Architecture change: none beyond Q-3.

In the context of 21 items with one proposed reading each, facing single questions or one collective confirmation, we decided to confirm them together (maintainer, relayed by the watch session), to spend his time on the six real questions, accepting that each was not put to him on its own. — 2026-12-12

## Flash spec round — settled by the orchestrator (2026-12-12)

46 rows, all taken; nothing here was run. Where two readings stood, the stricter one was taken. FS-1 narrows which items a rating can release, and the maintainer sees it in the ADR amendment.

- **FS-1 · which items may be released:** only items of reason `decision` may be rated `recommended`. Class mismatches, neighbour contradictions, judge disagreements and the gate's cross-run items always block, as ADR 0020 decision 7 keeps them human decisions.
- **FS-2 · who writes rating and recommendation:** the judge, inside its one existing reconciliation answer, with no further model call. A recommendation is non-empty text that names one option and differs from the item's question; the check is of presence and shape, its quality is the final review's.
- **FS-3 · malformed or missing:** the runner publishes no run with a missing or malformed rating, recommendation or fold; a stored record that has one anyway makes the gate unable to measure (exit 3), as for other unreadable evidence.
- **FS-4 · derivation and folding:** the shared derivation takes the judge's ratings and fold groups as inputs, so runner and gate derive alike and the exact comparison stays. A folded item keeps every member's sources, claim identifiers and summaries; disagreement, class and neighbour items are never folded into a decision item; nothing is folded across runs.
- **FS-5 · which run is old:** no date is compared. A run started by the runner that carries the rule records that fact in its own evidence; a run without the record keeps the old contract, which is the stricter side.
- **FS-6 · raising an item:** a decision record may name items under `research_raise`; a raised item blocks until a maintainer-answered record links it.
- **FS-7 · where recommended items are shown:** the report is the runner-rendered open-items section of the research file, which lists blocking items and, apart from them, recommended ones with their recommendation; the handover's review list is copied from it, and no gate reads a handover. Before a spec exists only blocking items are asks.
- **FS-8 · documents and tests:** ADR 0020 gets a dated amendment with the pointer to the archived criteria, which stay untouched, as do decisions 7 and 8 as text; the draft file numbered 0031 is removed before merge. The gate catalogue, the interview, spec, explore and judge prompts, the spec template, the workflow text and the handover skill state the same obligations. The existing red examples carry no rating, so they stay under the old contract and stay red.

## Opus round 1 — settled by the orchestrator (2026-12-12)

Eleven rows, four of them MAJOR, all taken; nothing here was run. Each concerns only this change, can be undone before the merge, and the maintainer merges the ADR amendment.

- **FS-9 · the unit that is rated and folded (SR-1, MAJOR; SR-10):** a source is the id of one `[DECISION]` question of the run, and every such id is covered exactly once. Questions with the same text after the derivation's normalisation are one unit before the judge's folds apply; if any member of a unit or fold is rated blocking, the item is blocking. A recommendation differs, after the same normalisation, from every member question.
- **FS-10 · what a check can see of a recommendation (SR-2, MAJOR; SR-9):** it is non-empty and differs from the question. That it names an option is asked by the judge prompt and judged by the final review, not by a test. A blocking item may carry one; it is then shown and never required.
- **FS-11 · disagreements and refusals (SR-3, SR-4):** the open-items inventory of a run under the new rule keeps every disagreement summary; a run without the rule derives as before. An invalid rating, recommendation or fold ends the run as incomplete, as other judge faults do, and the rejected answer stays as partial evidence; no complete run holds one.
- **FS-12 · raising an item (SR-5, MAJOR):** `research_raise` counts only in a maintainer-answered record, and that same record may link the item. A raise that names an unknown item or an item of a run without the rule makes the gate unable to measure, like an unknown `research_items` link; raising an item that already blocks changes nothing.
- **FS-13 · pointer, examples, change log, draft ADR (SR-6, SR-7, SR-8 MAJOR, SR-11):** the pointer to the archived criteria stands in the ADR 0020 amendment and the archive is not edited; the existing red tests stay unchanged and new tests cover both ratings under the new rule; the decision pull request also adds the missing change-log line of ADR 0020, as Q-7 decided, and that is a criterion; the header of the spec names only ADR 0020, and the draft numbered 0031 is removed before the final review.

## Opus re-check of round 2 — settled by the orchestrator (2026-12-12)

Six rows, two of them MAJOR, all taken; nothing here was run. FS-15 decides what the maintainer is still asked: it is the orchestrator's wording, not his answer, and the pull request names it so that he can change it.

- **FS-14 · rating attaches to the item (SR-16, MAJOR):** equal-text grouping comes first, then the judge's folds, and the judge gives one rating and at most one recommendation to each resulting item; the recommendation differs from every member question. This replaces the sentence of FS-9 about members rated blocking.
- **FS-15 · what makes an item blocking (SR-17, MAJOR):** the judge prompt states it. An item is blocking when its answer changes what the change delivers, a rule or gate, data or money that cannot be taken back, or when no option is clearly better; in doubt it is blocking. It is recommended only when one option is clearly better and a wrong choice is cheap to undo inside the change. A criterion requires this rule in the judge prompt.
- **FS-16 · what silence means, where the amendment stands, the disagreement form, the handover clause (SR-18 to SR-21):** the spec author follows a recommendation or names the departure and its reason under the spec's open decisions, with no new citation form; the dated amendment stands as an indented note under decisions 7 and 8 of ADR 0020, their sentences unchanged; disagreements over the same claims stay one item that lists each different summary once; the handover list is an instruction covered by the documents criterion, and the criterion on presentation speaks of the report only.

## Q-8 · Whether a fourth spec-review round runs

asked: 2026-12-12
answer: '"Runde 4 freigeben (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: three spec-review rounds have run (the last, job 0af79c, found 2 MAJOR, 3 [AMBIGUITY], 1 MINOR; settled as FS-14 to FS-16). The implementation was refused: the final draft after the third round also added `[DETAIL]` lines, which the runner does not admit.
  Intention: implement only a reviewed spec.
  Today: the redrafted spec is committed and unreviewed; rows of the rounds before are all marked.
  Recommendation: authorize round 4. Alternative: cut the change smaller (classification without raising and without folding). FS-15, the orchestrator's wording of what makes an item blocking, is worth a look: an item blocks when its answer changes what the change delivers, a rule or gate, data or money that cannot be taken back, or when no option is clearly better; in doubt it blocks.
  Repository change: none until he answers.
  Architecture change: none.

Answered on 2026-12-12 about 22:30 UTC in the window of the watch session claude-mp (the time is the watch session's statement) and relayed by it; the night session did not hear the answer itself.

In the context of a redrafted spec that three rounds left unreviewed, facing a fourth round or a smaller change, we decided to grant the round (maintainer, relayed by the watch session), to implement only a reviewed spec, accepting one more round. — 2026-12-12

## Q-9 · Further spec-review round 4

asked: 2026-12-12
answer: 'authorized — "Runde 4 freigeben (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: the runner admits a fourth round only with the maintainer's recorded grant.
  Intention: review the final draft of this change.
  Today: the grant was given in the window of the watch session claude-mp on 2026-12-12 and relayed by it; the night session did not hear it itself. MAJOR rows of round 4 go to him.
  Repository change: none; this entry only grants the round.
  Architecture change: none.

In the context of a runner that stops after three rounds, facing the need for one more review of the final draft, we decided to authorize round 4 (maintainer, relayed by the watch session), to review the changed spec, accepting that its MAJOR rows wait for him. — 2026-12-12

## Q-10 · The one MAJOR row of spec-review round 4

asked: 2026-12-12
answer: '"Neues Kriterium + Runde 5"'
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 (job 317be7, Opus, 2026-12-12): 8 rows SR-22 to SR-29, one of them MAJOR (SR-23): no criterion says what the dated amendment of ADR 0020 must state, so a note that only points at the old criteria would pass. The 7 small rows are answered by detail lines.
  Intention: the ADR must state the rule that the gate enforces.
  Today: the runner admits the implementation after three rounds with a MAJOR row; the grant of round 4 sends MAJOR rows to him.
  Recommendation: carry SR-23 into the plan instead of a further round: the amendment states which items may be recommended (FS-1), the blocking rule (FS-15), which runs keep the old contract (FS-5) and how an item is raised (FS-12); the final review checks it and he reads the amendment before merging. Alternative: a new criterion and round 5.
  Repository change: none until he answers.
  Architecture change: none.

Answered on 2026-12-12 shortly before 23:23 UTC in the window of the watch session claude-mp (the time is bounded by the night session's clock reading) and relayed by it; the night session did not hear the answer itself. He took the alternative, not the recommendation.

In the context of an amendment no criterion bound to say anything, facing a plan note or a checkable criterion, we decided on a criterion and a further round (maintainer, relayed by the watch session), against the recommendation, so that a missing statement in ADR 0020 can turn a check red, accepting one more review round. — 2026-12-12

## Q-11 · Further spec-review round 5

asked: 2026-12-12
answer: 'authorized — "Neues Kriterium + Runde 5"'
answered_by: maintainer
status: answered
context: |
  Topic: the spec gains criterion 20 on what the ADR 0020 amendment states; a further round runs only with the maintainer's grant.
  Intention: review the spec with the new criterion.
  Today: the grant was given in the window of the watch session claude-mp and relayed by it; the night session did not hear it itself. MAJOR rows of round 5 go to him.
  Repository change: none; this entry only grants the round.
  Architecture change: none.

In the context of a spec changed by his answer to Q-10, facing the rule that a further round needs his grant, we decided to authorize round 5 (maintainer, relayed by the watch session), to review the new criterion, accepting that its MAJOR rows wait for him. — 2026-12-12

