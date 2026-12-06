---
title: "Decisions — flash-spec-round"
class: architectural
status: draft
implementation_status: none
date: 2026-12-06
created: 2026-12-06
last_reviewed: 2026-12-06
updated: 2026-12-06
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

Phase 1a for `flash-spec-round` (bead `coding-harness-1ajx`). The maintainer answered six grouped questions in the conversation on 2026-12-06, in German, each with "Ja" to the stated recommendation. Each record links the items of the complete research run `b653b9a65e1e94e2e1ad11742622cccc` its answer closes. The four neighbour items wait for one more answer.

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
