---
title: "Decisions — flash-spec-round"
class: architectural
status: accepted
implementation_status: done
date: 2026-12-06
created: 2026-12-06
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1ajx
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-06", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# flash spec round — Decisions

Phase 1a for `flash-spec-round` (bead `coding-harness-1ajx`). This file holds twelve answered questions of the maintainer, Q-1 to Q-12, recorded from 2026-12-06 to 2026-12-08. Q-1 to Q-7 link the items of the complete research run `b653b9a65e1e94e2e1ad11742622cccc` their answers close; the four neighbour items are answered in Q-7, so none is waiting. Where a later answer differs from an earlier one, the later one holds. Criterion numbers in the detail lines of the spec review rounds refer to the draft reviewed in that round; the current numbering is the one in `spec.md`, which the plan's criterion ledger follows.

## Q-1 · Whether the Flash round counts toward the three spec-review rounds

asked: 2026-12-06
answer: "Ja — No: the Flash pre-round does not count; it writes its own heading that the round counter (qualifying_reviews) passes over."
answered_by: maintainer
status: answered
research_items:
  - b653b9a65e1e94e2e1ad11742622cccc/H-1
  - b653b9a65e1e94e2e1ad11742622cccc/H-4
  - b653b9a65e1e94e2e1ad11742622cccc/H-8
  - b653b9a65e1e94e2e1ad11742622cccc/H-15
  - b653b9a65e1e94e2e1ad11742622cccc/H-17
  - b653b9a65e1e94e2e1ad11742622cccc/H-21
  - b653b9a65e1e94e2e1ad11742622cccc/H-30
  - b653b9a65e1e94e2e1ad11742622cccc/H-32
  - b653b9a65e1e94e2e1ad11742622cccc/H-35
  - b653b9a65e1e94e2e1ad11742622cccc/H-37
  - b653b9a65e1e94e2e1ad11742622cccc/H-38
  - b653b9a65e1e94e2e1ad11742622cccc/H-40
  - b653b9a65e1e94e2e1ad11742622cccc/H-45
  - b653b9a65e1e94e2e1ad11742622cccc/H-48
  - b653b9a65e1e94e2e1ad11742622cccc/H-52
  - b653b9a65e1e94e2e1ad11742622cccc/H-54
  - b653b9a65e1e94e2e1ad11742622cccc/H-56
  - b653b9a65e1e94e2e1ad11742622cccc/H-57
  - b653b9a65e1e94e2e1ad11742622cccc/H-60
  - b653b9a65e1e94e2e1ad11742622cccc/H-63
  - b653b9a65e1e94e2e1ad11742622cccc/H-64
  - b653b9a65e1e94e2e1ad11742622cccc/H-67
  - b653b9a65e1e94e2e1ad11742622cccc/H-68
  - b653b9a65e1e94e2e1ad11742622cccc/H-69
  - b653b9a65e1e94e2e1ad11742622cccc/H-71
  - b653b9a65e1e94e2e1ad11742622cccc/H-76
  - b653b9a65e1e94e2e1ad11742622cccc/H-83
  - b653b9a65e1e94e2e1ad11742622cccc/H-92
context: |
  Topic: the three-round limit of phase 2a.
  Intention: the cheap round must not use up a paid Opus round.
  Today: review_rounds counts every qualifying `## Phase 2a` block.
  Repository change: a separate heading for the Flash block, skipped by the counter.
  Architecture change: none.

In the context of the Flash pre-round, facing the question "whether the flash round counts toward the three spec-review rounds", we decided: no: the Flash pre-round does not count; it writes its own heading that the round counter (qualifying_reviews) passes over. — 2026-12-06

## Q-2 · Fewer than three reachable Flash models

asked: 2026-12-06
answer: "Ja — The round runs with the reachable models; with none reachable it is skipped with a recorded reason and Opus starts."
answered_by: maintainer
status: answered
research_items:
  - b653b9a65e1e94e2e1ad11742622cccc/H-2
  - b653b9a65e1e94e2e1ad11742622cccc/H-5
  - b653b9a65e1e94e2e1ad11742622cccc/H-7
  - b653b9a65e1e94e2e1ad11742622cccc/H-9
  - b653b9a65e1e94e2e1ad11742622cccc/H-19
  - b653b9a65e1e94e2e1ad11742622cccc/H-20
  - b653b9a65e1e94e2e1ad11742622cccc/H-22
  - b653b9a65e1e94e2e1ad11742622cccc/H-23
  - b653b9a65e1e94e2e1ad11742622cccc/H-31
  - b653b9a65e1e94e2e1ad11742622cccc/H-41
  - b653b9a65e1e94e2e1ad11742622cccc/H-44
  - b653b9a65e1e94e2e1ad11742622cccc/H-65
  - b653b9a65e1e94e2e1ad11742622cccc/H-72
  - b653b9a65e1e94e2e1ad11742622cccc/H-74
context: |
  Topic: availability of the Flash models.
  Intention: a missing model never stops a lane.
  Today: prepare-loop selects up to three reachable Flash models.
  Repository change: spec-review consumes an availability receipt and records a skip.
  Architecture change: none.

In the context of the Flash pre-round, facing the question "fewer than three reachable flash models", we decided: the round runs with the reachable models; with none reachable it is skipped with a recorded reason and Opus starts. — 2026-12-06

## Q-3 · The Flash round under --stage2-off or an Opus fallback

asked: 2026-12-06
answer: "Ja — No Flash round under --stage2-off and none when Opus falls back to a substitute reviewer."
answered_by: maintainer
status: answered
research_items:
  - b653b9a65e1e94e2e1ad11742622cccc/H-3
  - b653b9a65e1e94e2e1ad11742622cccc/H-6
  - b653b9a65e1e94e2e1ad11742622cccc/H-10
  - b653b9a65e1e94e2e1ad11742622cccc/H-16
  - b653b9a65e1e94e2e1ad11742622cccc/H-42
  - b653b9a65e1e94e2e1ad11742622cccc/H-46
  - b653b9a65e1e94e2e1ad11742622cccc/H-50
  - b653b9a65e1e94e2e1ad11742622cccc/H-53
  - b653b9a65e1e94e2e1ad11742622cccc/H-55
  - b653b9a65e1e94e2e1ad11742622cccc/H-58
  - b653b9a65e1e94e2e1ad11742622cccc/H-66
  - b653b9a65e1e94e2e1ad11742622cccc/H-70
  - b653b9a65e1e94e2e1ad11742622cccc/H-73
  - b653b9a65e1e94e2e1ad11742622cccc/H-75
  - b653b9a65e1e94e2e1ad11742622cccc/H-77
context: |
  Topic: when the Flash round runs.
  Intention: --stage2-off keeps meaning no stage-2 call.
  Today: spec-review refuses --stage2-off; a failed Opus call falls back to a Pi review.
  Repository change: the Flash round runs only before a real Opus round.
  Architecture change: none.

In the context of the Flash pre-round, facing the question "the flash round under --stage2-off or an opus fallback", we decided: no Flash round under --stage2-off and none when Opus falls back to a substitute reviewer. — 2026-12-06

## Q-4 · Whether the Flash round blocks

asked: 2026-12-06
answer: "Ja — Yes: Opus starts only after the Flash rows are triaged and the draft repaired."
answered_by: maintainer
status: answered
research_items:
  - b653b9a65e1e94e2e1ad11742622cccc/H-11
  - b653b9a65e1e94e2e1ad11742622cccc/H-12
  - b653b9a65e1e94e2e1ad11742622cccc/H-13
  - b653b9a65e1e94e2e1ad11742622cccc/H-14
  - b653b9a65e1e94e2e1ad11742622cccc/H-78
  - b653b9a65e1e94e2e1ad11742622cccc/H-79
  - b653b9a65e1e94e2e1ad11742622cccc/H-80
  - b653b9a65e1e94e2e1ad11742622cccc/H-81
  - b653b9a65e1e94e2e1ad11742622cccc/H-84
context: |
  Topic: order of the Flash and Opus rounds.
  Intention: the paid round sees a cleaner spec.
  Today: no Flash round exists before Opus.
  Repository change: spec-review refuses the Opus round while Flash rows are open.
  Architecture change: none.

In the context of the Flash pre-round, facing the question "whether the flash round blocks", we decided: yes: Opus starts only after the Flash rows are triaged and the draft repaired. — 2026-12-06

## Q-5 · Class and decision record

asked: 2026-12-06
answer: "Ja — The class stays architectural; ADR 0016 and ADR 0007 decision 6 get an amendment in a decision pull request, no new ADR number."
answered_by: maintainer
status: answered
research_items:
  - b653b9a65e1e94e2e1ad11742622cccc/H-24
  - b653b9a65e1e94e2e1ad11742622cccc/H-25
  - b653b9a65e1e94e2e1ad11742622cccc/H-26
  - b653b9a65e1e94e2e1ad11742622cccc/H-27
  - b653b9a65e1e94e2e1ad11742622cccc/H-28
  - b653b9a65e1e94e2e1ad11742622cccc/H-29
  - b653b9a65e1e94e2e1ad11742622cccc/H-33
  - b653b9a65e1e94e2e1ad11742622cccc/H-34
  - b653b9a65e1e94e2e1ad11742622cccc/H-36
  - b653b9a65e1e94e2e1ad11742622cccc/H-39
  - b653b9a65e1e94e2e1ad11742622cccc/H-43
  - b653b9a65e1e94e2e1ad11742622cccc/H-51
  - b653b9a65e1e94e2e1ad11742622cccc/H-59
  - b653b9a65e1e94e2e1ad11742622cccc/H-82
  - b653b9a65e1e94e2e1ad11742622cccc/H-86
  - b653b9a65e1e94e2e1ad11742622cccc/H-87
  - b653b9a65e1e94e2e1ad11742622cccc/H-88
  - b653b9a65e1e94e2e1ad11742622cccc/H-89
  - b653b9a65e1e94e2e1ad11742622cccc/H-90
context: |
  Topic: how the change is decided.
  Intention: the Flash models take a new role in phase 2a.
  Today: ADR 0016 names Opus 5.5 as the 2a reviewer; ADR 0007 decision 6 limits new models to the review ladder.
  Repository change: amendments to ADR 0016 and ADR 0007.
  Architecture change: phase 2a gains a pre-round.

In the context of the Flash pre-round, facing the question "class and decision record", we decided: the class stays architectural; ADR 0016 and ADR 0007 decision 6 get an amendment in a decision pull request, no new ADR number. — 2026-12-06

## Q-6 · Which models run the Flash round

asked: 2026-12-06
answer: "Ja — The review loop's declared Flash swarm selection; the round is called 'Flash spec round'."
answered_by: maintainer
status: answered
research_items:
  - b653b9a65e1e94e2e1ad11742622cccc/H-18
  - b653b9a65e1e94e2e1ad11742622cccc/H-47
  - b653b9a65e1e94e2e1ad11742622cccc/H-49
  - b653b9a65e1e94e2e1ad11742622cccc/H-61
  - b653b9a65e1e94e2e1ad11742622cccc/H-62
  - b653b9a65e1e94e2e1ad11742622cccc/H-85
  - b653b9a65e1e94e2e1ad11742622cccc/H-91
context: |
  Topic: the models of the pre-round.
  Intention: one declared selection, no second list.
  Today: model-endpoints.yaml declares the review loop's Flash swarm.
  Repository change: the pre-round reads that declaration.
  Architecture change: none.

In the context of the Flash pre-round, facing the question "which models run the flash round", we decided: the review loop's declared Flash swarm selection; the round is called 'Flash spec round'. — 2026-12-06

## Q-7 · Which neighbour specs the change keeps

asked: 2026-12-06
answer: "Ja to each, asked one by one on 2026-12-06 (chat): keep mandatory-spec-review (its three-round rule gains the Flash exception of Q-1), keep adr-0021-consumed-ladder (the Flash round does not use up the review loop's ladder), keep review-diff-4000 (the Flash round is not the Flash swarm over the diff; the maintainer added: the Flash round reads the whole spec, unbounded), drop stage2-session (no interactive start is involved)."
answered_by: maintainer
status: answered
research_items:
  - b653b9a65e1e94e2e1ad11742622cccc/H-93
  - b653b9a65e1e94e2e1ad11742622cccc/H-94
  - b653b9a65e1e94e2e1ad11742622cccc/H-95
  - b653b9a65e1e94e2e1ad11742622cccc/H-96
research_neighbours: {keep: [plans/changes/archive/2026-11-26-mandatory-spec-review/spec.md, plans/changes/adr-0021-consumed-ladder/spec.md, plans/changes/review-diff-4000/spec.md], drop: [plans/changes/stage2-session/spec.md], add: []}
context: |
  Topic: the neighbours: list of the future spec.md.
  Intention: the spec agrees with every change it touches.
  Today: run b653b9a6 labels mandatory-spec-review as contradicting and the other three as split.
  Repository change: three paths in the spec header.
  Architecture change: none.

In the context of four neighbour specs, facing a keep or drop for each, we decided to keep three and drop stage2-session, to state the Flash round's boundaries against the round limit, the ladder and the diff bound — 2026-12-06

## Q-8 · Review aspects of the Flash round

asked: 2026-12-06
answer: "Ja — maintainer answered on 2026-12-06 (chat): each Flash model reviews the spec under its own aspect: (1) contradictions and gaps between the criteria, (2) testability, whether every Refuted-by can go red, (3) agreement with decisions.md, the ADRs and the neighbour specs. The round reads the whole spec, without a line bound."
answered_by: maintainer
status: answered
context: |
  Topic: what each Flash model looks for.
  Intention: three cheap models find different problems instead of the same one.
  Today: the review loop uses focused lenses for code; phase 2a has no aspects.
  Repository change: three aspect prompts for the Flash spec round.
  Architecture change: none.

In the context of a three-model Flash spec round, facing a choice between one aspect per model and the same review three times, we decided on one aspect per model, to widen what the cheap round finds — 2026-12-06

## Q-9 · One specified model in reviewer roles, plus one pass without a role

asked: 2026-12-08
answer: "Ja, und lasse einen fünften ohne Rolle mitlaufen, dass Modell und die Rollen müssen nachträglich einfach und zentral änderbar sein — to the proposal: DeepSeek v4.1 Flash reads the spec in four roles (ambiguity, testability, contradiction, gap). Before it, on 2026-12-07: 'ich möchte dass es bei spec Prüfungen auch erstmal eine Runde mit einem festgelegten Modell von opencode Go gibt das verschiedene reviewer Rollen annimmt'."
answered_by: maintainer
status: answered
context: |
  Topic: the new first round of the spec review — one specified OpenCode Go model reads the spec several times, each time in another reviewer role, before Opus.
  Intention: this change's interview of November planned three different Flash models, each reading once; on 2026-12-07 the maintainer asked for one specified model in several roles. In the night run of 2026-12-07 a seven-line fix took three Opus rounds and 19 rows (bead coding-harness-mwzv.7).
  Today: Opus reviews alone, up to three rounds.
  Repository change: before the Opus round the runner runs five passes of one Go model — four with a role (ambiguity: where a sentence reads two ways; testability: whether each criterion can go red; contradiction: against an earlier decision, an ADR or itself; gap: which case is not ruled) and a fifth without a role. The model and the roles are declared centrally (the model registry) and can be changed there without code.
  Architecture change: who reviews phase 2a first changes — an amendment to the ADR that names Opus as the spec reviewer.

In the context of a spec review that costs several Opus rounds, facing an earlier plan of three models reading once each, we decided on one specified Go model in four roles plus one pass without a role, declared centrally and changeable there, to catch most rows cheaply before Opus reads, accepting that a Flash model misses finer points, which the Opus round after it still reads — 2026-12-08

This record replaces the three-model Flash swarm of the earlier answers of this file where they differ.

## Spec review round 1 — settled as details by the orchestrator (2026-12-08); the plan card names them for the maintainer's veto

- **[DETAIL] S-1:** the Flash round runs once per change, before the first Opus review. A recorded skip (an outage) does not count as a round: the next spec-review call tries the round again. After the first Opus review no Flash round runs again.
- **[DETAIL] S-2:** the half about the fallback is dropped from criterion 9: the fallback concerns the Opus call only; no Flash round starts between an Opus failure and its fallback (the Flash round ran before).
- **[DETAIL] S-3:** reading B, following Q-9 ("Modell und die Rollen müssen nachträglich einfach und zentral änderbar sein"): the four roles are the shipped default. The central declaration lists the roles, each with a name and its role text; roles can be added, removed and renamed there without a code edit. A pass without a role is part of the declaration as an entry without a role text. Criterion 2 checks that the passes follow the declaration, not a fixed set of four.
- **[DETAIL] S-4:** one single-model entry of its own, in the central model declaration (the model registry of coding-harness-wq1m once it lands; until then a `first_round` entry in the `spec_review` block of `model-endpoints.yaml`, moved into the registry by that change). It does not read the review loop's Flash swarm: Q-9 replaces Q-6's three-model selection, and changing the review loop leaves the spec round unchanged.
- **[DETAIL] S-5:** each pass reads what the Opus spec review reads — the spec, `decisions.md`, `research.md`, the ADRs in `adr_files` and the neighbour specs, with read-only tools. Its prompt is `prompts/02a-spec-review.md` followed by its role text; the pass without a role gets the base prompt alone.
- **[DETAIL] S-6:** Flash rows are written to `findings.md` in a block of their own and triaged like Opus spec-review rows: Status `taken`, `rejected — <reason>`, or a `[DETAIL]` answer in `decisions.md`; the orchestrator owns the Flash round's `[AMBIGUITY]` rows and settles them before Opus starts, one whose answer changes the spec included; only what Opus still finds ambiguous goes to the maintainer (amended to Q-10). "Redrafted" is shown by the spec body fingerprint stored with the Flash block differing from the current body.
- **[DETAIL] S-7:** "unreachable" means the call failed after one retry. A single pass that times out, answers in an unreadable form after one format reminder, or fails is recorded as failed with its reason; the round counts when at least one pass answered. When no pass answered, a skip with its reason is recorded and Opus may start (S-1 retries the round on the next call). A leak-check BLOCK stops the whole call without a fallback, as everywhere.
- **[DETAIL] S-8:** row ids carry their pass: `F<pass>-<n>`, pass 1 to 5 in the declaration's order.
- **[DETAIL] S-9:** after a Flash round with rows, spec-review exits 0 and prints `next: decide the Flash rows of <change> in findings.md, then spec-review <change>` (amended to S-14); while a Flash row is untriaged or a taken row is unrepaired, a call that would start Opus refuses with exit 2 and names the rows. A Flash round without rows goes straight on to Opus in the same call.
- **[DETAIL] S-10:** the stage-2-off half of criterion 10 is dropped: spec-review refuses `--stage2-off` on every call, unchanged.

## Q-10 · Who answers the ambiguities the Flash round finds

asked: 2026-12-08
answer: "B — the Flash round is a preliminary stage: the orchestrator settles its [AMBIGUITY] rows itself as details, with reasons; Opus then reads the revised spec, and what Opus still finds ambiguous goes to the maintainer."
answered_by: maintainer
status: answered
context: |
  Topic: the ambiguities (sentences that read two ways) found by the cheap Flash round of five passes.
  Intention: an ambiguity whose answer changes the spec goes to the maintainer today; five passes of a cheap model will likely raise more of them than one Opus round (on 2026-12-07 Opus alone raised 3 to 7 per round on small changes).
  Today: the orchestrator's provisional detail S-6 sent them to the maintainer before Opus starts.
  Repository change: a rule in the runner and in docs/WORKFLOW.md; S-6 is narrowed accordingly.
  Architecture change: none.

In the context of a cheap first round that will raise many ambiguity rows, facing a choice between sending them to the maintainer and settling them as details, we decided that the orchestrator settles the Flash round's ambiguities and Opus reviews the result, to let the cheap round relieve the maintainer instead of adding questions, accepting that a Flash ambiguity is answered by the orchestrator and checked only by the following Opus round — 2026-12-08

## Q-11 · How often the Flash round runs

asked: 2026-12-08
answer: "A, ja — once per change, before the first Opus round."
answered_by: maintainer
status: answered
context: |
  Topic: whether the cheap Flash round of five passes also runs before a second or third Opus round.
  Intention: after each Opus round the spec is redrafted; the question was whether the revised spec is pre-checked cheaply again.
  Today: the orchestrator's provisional detail S-1 ran it once per change.
  Repository change: a rule in the runner.
  Architecture change: none.

In the context of a spec that is redrafted after each Opus round, facing a role-free pass that almost always finds something, we decided that the Flash round runs once per change before the first Opus round, to catch the coarse part cheaply once and keep the rule simple, accepting that later redrafts are read by Opus only — 2026-12-08

## Spec review round 2 — settled as details by the orchestrator (2026-12-08), within Q-9, Q-10 and Q-11

- **[DETAIL] S-11:** the call that records the first skip stops there, exit 0, and prints `next: spec-review <change>`; the next call retries the Flash round. After two skips in a row Opus may start without a Flash round, the second skip says so, and the call that records it starts Opus (amended to S-25) — an outage never blocks the lane for good.
- **[DETAIL] S-12:** any qualifying phase-2a block counts as the Opus review, a declared-fallback block included; no Flash round runs before its re-check.
- **[DETAIL] S-13:** a leak-check BLOCK in any pass refuses the whole spec-review call with exit 2: no further pass runs, no skip is recorded and Opus does not start — the rule that a BLOCK never falls back holds here too.
- **[DETAIL] S-14:** `next:` names the orchestrator's step, not a runner verb: `next: decide the Flash rows of <change> in findings.md, then spec-review <change>`. The triage verb stays as it is (loop rows only); the orchestrator writes the Status cells of Flash rows in `findings.md` by hand.
- **[DETAIL] S-15:** `[DETAIL]` answers to Flash rows go to `decisions.md`, never into the spec body; they do not change the body fingerprint.
- **[DETAIL] S-16:** the orchestrator, as owner of the Flash rows, settles them: any of the three dispositions settles a Flash row (`taken` and redrafted, `rejected — <reason>`, or a `[DETAIL]` answer), following Q-10; only what Opus still finds ambiguous reaches the maintainer. A `[DETAIL]` answer is allowed for Flash rows marked `[AMBIGUITY]` or MINOR; a MAJOR or BLOCKER Flash row is taken and redrafted or rejected with a reason.
- **[DETAIL] S-17:** a role widens its pass: the role text says what to report beyond the base prompt's three questions (for the contradiction role: contradictions with an earlier decision, an ADR or the spec itself). `prompts/02a-spec-review.md` stays unchanged.
- **[DETAIL] S-18:** an unusable declaration refuses the call with exit 2 before any model call and names the problem: a missing or malformed entry, an empty role list, a role without text, more than one role-free entry, a model that is not an OpenCode Go model, or a model the endpoint does not admit on its terms. This follows the registry's rule that a missing or malformed declaration fails closed.
- **[DETAIL] S-19:** the five passes run in parallel; each attempt of a pass has the spec-review call limit of the central declaration (30 minutes today), and a timeout gets one retry (amended to S-27).
- **[DETAIL] S-20:** criterion 16 is folded into criterion 15 (a taken row counts as repaired only after a redraft changed the body fingerprint).
- **[DETAIL] S-21:** the Flash block records each pass's role name beside its row ids, so a renamed role is visible in the record.

## Spec review round 3 (the last) — settled as details for the final draft (orchestrator, 2026-12-08)

- **[DETAIL] S-22:** the declaration is checked only on a call that would start a Flash round; Opus rounds two and three, fallback re-checks and calls after a completed round or two skips do not read it.
- **[DETAIL] S-23:** the role-free pass is marked by an explicit field (`free: true`) and carries no role text; a named role without text is a broken declaration; exactly one free pass is allowed.
- **[DETAIL] S-24:** all five prompts are leak-checked before any pass starts; a BLOCK means no pass ran.
- **[DETAIL] S-25:** the call that records the second skip starts Opus in the same call.
- **[DETAIL] S-26:** criterion 29 is not a runner check: the phase-6 review reads the shipped role texts and confirms each widens its pass as S-17 states; the runner discards nothing by question.
- **[DETAIL] S-27:** a timeout is a failure and gets the single retry; the per-pass call limit bounds each attempt.

## Q-12 · Fourth spec-review round

asked: 2026-12-08
answer: "authorized — Ja: the implementation starts now, in parallel to the model registry, and the yes also covers a fourth spec-review round if the runner demands one."
answered_by: maintainer
status: answered
context: |
  Topic: bead coding-harness-1ajx; the plan card is ready (appetite 8 hours), three spec-review rounds are used.
  Intention: the orchestrator had run a final draft (b4bb2ec96) after the third round; the runner admits detail lines only after that round, so the review is stale and the implement step was refused on 2026-12-08 (job ec8543). The same mistake as in model-registry-core (its Q-46). The maintainer was asked whether the change starts now, beside the model registry, with a fourth round included if needed.
  Today: the spec review begins with Opus; this change puts five cheap passes before the first Opus round.
  Repository change: this record; Opus reviews the spec once more, then the implement step starts. The central declaration of the round goes into the place the model registry reserves (`spec_review.first_round`, model-registry-core detail S-19) or, while that is not merged, into model-endpoints.yaml.
  Architecture change: none.

In the context of a spec review made stale by a final draft after the third round, facing a change the maintainer wants beside the model registry, we decided for one fourth spec-review round and a start in parallel, to have the cheap round sooner, accepting a conflict in scripts/stage2.py for the change that merges second — 2026-12-08

## Spec review round 4 — rows settled by the orchestrator (2026-12-08)

Four rows. S-28, S-30 and S-31 are rows of the Opus review, are detail-eligible and stand as detail lines in the spec; the rule of S-15, that detail answers go to this file and never into the spec body, concerns Flash rows only. No redraft follows. S-29 is a MAJOR row: the spec body stays as reviewed, and its answer binds the implementation from here and from the plan.

- **[DETAIL] S-28:** Reading B: a Flash row is detail-eligible only when its Severity cell is exactly `MINOR` or `[AMBIGUITY]`, as the existing detail rule reads it; a MAJOR or BLOCKER row needs `taken` or a reasoned `rejected` whatever its Finding begins with, and the runner enforces this: while such a row is untriaged, spec-review exits 2 before Opus starts.
- **[DETAIL] S-30:** Reading B: "beyond" lifts the limit to the three questions for the role's own aspect only; a role text that focuses its pass on its aspect satisfies the criterion, and only the contradiction role widens its pass.
- **[DETAIL] S-31:** A retry or a format-reminder prompt is checked when it is sent, so the rule that an admission from before UTC midnight authorizes no later call stays; a BLOCK or lapsed terms at that point records that pass alone as failed under criterion 18 and keeps the rows the other passes returned.
- **S-29 (MAJOR) — the Status values the Flash triage reads:** `open` is untriaged. `taken`, alone or followed by ` — <reason>`, is taken. `rejected — <reason>` is triaged; a bare `rejected` has no reason and is untriaged. Every other value, `in spec` included, is untriaged for a Flash row. A row whose Severity cell is exactly `MINOR` or `[AMBIGUITY]` and whose Status is still `open` counts as triaged when decisions.md holds its detail answer on one line, in either form — `[DETAIL] F<p>-<n>: <answer>` or the bullet `- **[DETAIL] F<p>-<n>:** <answer>` — anywhere in the file. Reason: these are the values the review loop already accepts, and the bullet form is the one this repository's decisions files use.
