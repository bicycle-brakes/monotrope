---
title: "Decisions — model-registry-routes"
category: decisions
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-psfl
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions, interview]
---

# Decisions — model-registry-routes

Carried over from `plans/changes/model-registry-core/decisions.md` (second re-slice, 2026-12-08), which had carried them over from `plans/changes/one-model-registry/decisions.md`. One record is not carried: Q-46 of model-registry-core released a fourth spec-review round for that folder only and releases nothing here. For the same reason the heading of Q-36 is reworded: it released the fourth round of one-model-registry, and under its original heading the runner would read it as a release for this folder. The numbering is kept, so the earlier change's findings rows and notes still point to the right record.

## Q-1 · One registry file that only the maintainer changes

asked: 2026-12-03
answer: "Yes: one registry file, reserved as human-decided in provenance.yaml. provenance.yaml stays the path-to-class map. Whether the registry is a file of its own or a section of model-endpoints.yaml is left to the spec. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-2
  - 15b5502a0248b6dd28b20240d1544e00/H-3
  - 15b5502a0248b6dd28b20240d1544e00/H-5
  - 15b5502a0248b6dd28b20240d1544e00/H-12
  - 15b5502a0248b6dd28b20240d1544e00/H-15
  - 15b5502a0248b6dd28b20240d1544e00/H-20
  - 15b5502a0248b6dd28b20240d1544e00/H-25
  - 15b5502a0248b6dd28b20240d1544e00/H-28
  - 15b5502a0248b6dd28b20240d1544e00/H-31
  - 15b5502a0248b6dd28b20240d1544e00/H-32
  - 15b5502a0248b6dd28b20240d1544e00/H-35
  - 15b5502a0248b6dd28b20240d1544e00/H-38
  - 15b5502a0248b6dd28b20240d1544e00/H-43
  - 15b5502a0248b6dd28b20240d1544e00/H-45
  - 15b5502a0248b6dd28b20240d1544e00/H-58
  - 15b5502a0248b6dd28b20240d1544e00/H-63
  - 15b5502a0248b6dd28b20240d1544e00/H-69
  - 15b5502a0248b6dd28b20240d1544e00/H-70
  - 15b5502a0248b6dd28b20240d1544e00/H-72
  - 15b5502a0248b6dd28b20240d1544e00/H-73
  - 15b5502a0248b6dd28b20240d1544e00/H-82
context: |
  Topic: which file declares the model of each step and who may change it.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: model choices stand in runner code, prompts and model-endpoints.yaml.
  Repository change: one registry file and its provenance.yaml entry.
  Architecture change: one human-held declaration.

In the context of model choices spread over code, prompts and configuration, facing a choice between agents changing models and only the maintainer doing so, we decided one registry file that only the maintainer changes, to achieve one place to read and change a model, accepting that every model change waits for the maintainer. — 2026-12-03

## Q-2 · Scope of the registry and of the prompts

asked: 2026-12-03
answer: "Yes: the registry covers all runner steps and the research swarm; prompts and docs are checked against it, not generated. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-16
  - 15b5502a0248b6dd28b20240d1544e00/H-17
  - 15b5502a0248b6dd28b20240d1544e00/H-18
  - 15b5502a0248b6dd28b20240d1544e00/H-19
  - 15b5502a0248b6dd28b20240d1544e00/H-23
  - 15b5502a0248b6dd28b20240d1544e00/H-33
  - 15b5502a0248b6dd28b20240d1544e00/H-40
  - 15b5502a0248b6dd28b20240d1544e00/H-60
  - 15b5502a0248b6dd28b20240d1544e00/H-65
  - 15b5502a0248b6dd28b20240d1544e00/H-67
  - 15b5502a0248b6dd28b20240d1544e00/H-77
  - 15b5502a0248b6dd28b20240d1544e00/H-81
context: |
  Topic: which steps the registry covers and how prompts follow it.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: ten prompt files carry model or effort lines of their own.
  Repository change: registry, runner and the checks over prompts and docs.
  Architecture change: one source for the model of each step.

In the context of prompts that repeat model names, facing a choice between generating and checking them, we decided checking them against the registry, to achieve prompts that stay readable and cannot drift unnoticed, accepting that a model change also edits the prompts. — 2026-12-03

## Q-3 · One admission check that refuses missing or expired records

asked: 2026-12-03
answer: "Yes: one shared admission check for every provider; a missing or expired record is refused. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-1
  - 15b5502a0248b6dd28b20240d1544e00/H-7
  - 15b5502a0248b6dd28b20240d1544e00/H-9
  - 15b5502a0248b6dd28b20240d1544e00/H-39
  - 15b5502a0248b6dd28b20240d1544e00/H-49
  - 15b5502a0248b6dd28b20240d1544e00/H-53
  - 15b5502a0248b6dd28b20240d1544e00/H-54
  - 15b5502a0248b6dd28b20240d1544e00/H-68
  - 15b5502a0248b6dd28b20240d1544e00/H-78
context: |
  Topic: how a provider is admitted.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: admission checks stand in three runner modules.
  Repository change: one admission function that reads the existing endpoint list.
  Architecture change: one fail-closed admission point.

In the context of admission rules spread over three modules, facing a choice between refusing and falling back silently, we decided one shared check that refuses, to achieve no call under unread or expired terms, accepting that a step can stand still because of it. — 2026-12-03

## Q-4 · Implement and repair leave Z.ai

asked: 2026-12-03
answer: "Yes: implement and repair no longer run through Z.ai, but through OpenCode Go, then Codex, then Sonnet. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-50
  - 15b5502a0248b6dd28b20240d1544e00/H-52
  - 15b5502a0248b6dd28b20240d1544e00/H-55
  - 15b5502a0248b6dd28b20240d1544e00/H-66
context: |
  Topic: the routes for implement and repair.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: both can still reach Z.ai, whose terms expire on 2026-12-08.
  Repository change: initial registry values and the endpoint tests.
  Architecture change: Z.ai leaves these two steps.

In the context of Z.ai terms that expire on 2026-12-08, facing a choice between renewing and leaving, we decided OpenCode Go, then Codex, then Sonnet, to achieve routes that keep working after that date, accepting more load on the OpenCode Go, Codex and Claude quotas. — 2026-12-03

## Q-5 · One new ADR and six amendments

asked: 2026-12-03
answer: "Yes: class architectural, one new ADR with the next free number at merge, and short amendments to ADRs 0007, 0011, 0016, 0017, 0020 and 0021. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-21
  - 15b5502a0248b6dd28b20240d1544e00/H-22
  - 15b5502a0248b6dd28b20240d1544e00/H-27
  - 15b5502a0248b6dd28b20240d1544e00/H-29
  - 15b5502a0248b6dd28b20240d1544e00/H-30
  - 15b5502a0248b6dd28b20240d1544e00/H-36
  - 15b5502a0248b6dd28b20240d1544e00/H-51
  - 15b5502a0248b6dd28b20240d1544e00/H-57
  - 15b5502a0248b6dd28b20240d1544e00/H-80
context: |
  Topic: how the decision is recorded.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: six ADRs carry routing rules.
  Repository change: docs/adr/, one new file and six amendments.
  Architecture change: the registry becomes an accepted decision.

In the context of routing rules in six ADRs, facing a choice between one new ADR with amendments and a declaration change only, we decided one new ADR and six short amendments, to achieve one decision the old ones point to, accepting a large pull request that takes the maintainer more time. — 2026-12-03

## Q-6 · A test refuses drift between registry and runner

asked: 2026-12-03
answer: "Yes: a test reports when registry and runner disagree, proven by a planted fault. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-4
  - 15b5502a0248b6dd28b20240d1544e00/H-59
  - 15b5502a0248b6dd28b20240d1544e00/H-61
  - 15b5502a0248b6dd28b20240d1544e00/H-64
context: |
  Topic: what notices a disagreement between registry and runner.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: several tests each check a part.
  Repository change: the existing model tests are extended.
  Architecture change: one blocking drift check.

In the context of a declaration and a runner that can disagree, facing a choice between a report and a blocking test, we decided a blocking test, to achieve no silent drift, accepting that every disagreement turns CI red. — 2026-12-03

## Q-7 · hermes-runner stays outside

asked: 2026-12-03
answer: "Yes: the configuration of hermes-runner stays outside the registry. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-41
  - 15b5502a0248b6dd28b20240d1544e00/H-42
  - 15b5502a0248b6dd28b20240d1544e00/H-46
  - 15b5502a0248b6dd28b20240d1544e00/H-47
  - 15b5502a0248b6dd28b20240d1544e00/H-48
  - 15b5502a0248b6dd28b20240d1544e00/H-83
research_neighbours: {keep: [], drop: [plans/changes/hermes-runner/spec.md], add: []}
context: |
  Topic: whether the separate agent hermes-runner is governed too.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: it has its own model setting and an unfinished spec.
  Repository change: none for hermes-runner.
  Architecture change: none.

In the context of a separate agent with its own model setting, facing a choice between including it and leaving it out, we decided leaving it out, to achieve a smaller change that does not wait for it, accepting that its model is maintained separately. — 2026-12-03

## Q-8 · The review models stay ordered by cost

asked: 2026-12-03
answer: "Yes: the order of the review models stays derived from their cost. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-13
  - 15b5502a0248b6dd28b20240d1544e00/H-44
  - 15b5502a0248b6dd28b20240d1544e00/H-71
context: |
  Topic: who orders the review-loop models.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: the runner orders them by the declared cost value.
  Repository change: none to the order.
  Architecture change: none.

In the context of a ladder derived from declared cost, facing a choice between that order and a declared list, we decided keeping the derived order, to achieve no second order to maintain, accepting that the order cannot be set freely. — 2026-12-03

## Q-9 · Codex effort stays as in the code

asked: 2026-12-03
answer: "Yes: draft and review high, repair medium; the values in the code hold, and they move into the registry. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-24
  - 15b5502a0248b6dd28b20240d1544e00/H-62
context: |
  Topic: which effort Codex uses per step.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: the comment and the values in the code disagree.
  Repository change: the comment is corrected and the values move into the registry.
  Architecture change: none.

In the context of a comment and values that disagree, facing a choice between the two, we decided the values in the code, to achieve unchanged behavior, accepting that repairs are thought through less thoroughly. — 2026-12-03

## Q-10 · A fixed file, no routing service

asked: 2026-12-03
answer: "Yes: a fixed, checked-in file instead of automatic model routing. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-6
  - 15b5502a0248b6dd28b20240d1544e00/H-8
  - 15b5502a0248b6dd28b20240d1544e00/H-75
  - 15b5502a0248b6dd28b20240d1544e00/H-76
context: |
  Topic: whether models are chosen from a file or at run time.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: the runner reads fixed routes.
  Repository change: a static registry file.
  Architecture change: no routing service.

In the context of fixed routes today, facing a choice between a static file and a routing service, we decided a static file, to achieve choices that can be read and reviewed, accepting no spontaneous adaptation beyond the declared fallbacks. — 2026-12-03

## Q-11 · Research judge and spec-review fallback move in

asked: 2026-12-03
answer: "Yes: the models of the research judge and the spec review move into the registry. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-14
  - 15b5502a0248b6dd28b20240d1544e00/H-34
context: |
  Topic: where the research and spec-review models are declared.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: they stand in blocks of model-endpoints.yaml and in code.
  Repository change: both move into the registry.
  Architecture change: the registry becomes their only owner.

In the context of two declarations beside the registry, facing a choice between moving and keeping them, we decided moving them, to achieve one owner for every model choice, accepting a larger rebuild. — 2026-12-03

## Q-12 · Known limits of interactive sessions stay

asked: 2026-12-03
answer: "Yes: the documented limits of interactive sessions stay accepted. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-74
context: |
  Topic: the limits of the interactive session verb.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: a model switched inside a session gets no new leak check.
  Repository change: none.
  Architecture change: none.

In the context of documented limits of interactive sessions, facing a choice between accepting them and building a new boundary, we decided accepting them, to achieve a bounded change, accepting that a model switched there gets no new leak check. — 2026-12-03

## Q-13 · Old model names stay as history

asked: 2026-12-03
answer: "Yes: old model names in ADRs stay as history. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-56
context: |
  Topic: what happens to old model names in ADRs.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: ADRs 0016 and 0017 still name an earlier model.
  Repository change: none to the old names.
  Architecture change: none.

In the context of ADRs that name earlier models, facing a choice between rewriting and keeping them, we decided keeping them, to achieve an unchanged record of past decisions, accepting that a reader may take them for current. — 2026-12-03

## Q-14 · Two pull requests above 800 lines

asked: 2026-12-03
answer: "Yes: above 800 lines the change is split into two pull requests. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-26
  - 15b5502a0248b6dd28b20240d1544e00/H-37
context: |
  Topic: how the change is delivered.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: pull requests above 800 lines are hard to review.
  Repository change: one or two pull requests.
  Architecture change: none.

In the context of a change that may grow large, facing a choice between one and two pull requests, we decided two above 800 lines, to achieve pull requests that can be reviewed, accepting that the maintainer merges twice. — 2026-12-03

## Q-15 · The failed vulnerability search is no evidence

asked: 2026-12-03
answer: "Yes: the failed search for vulnerabilities does not count as evidence. (maintainer answered on 2026-12-03 (AskUserQuestion), shown with its downside)"
answered_by: maintainer
status: answered
research_items:
  - 15b5502a0248b6dd28b20240d1544e00/H-10
  - 15b5502a0248b6dd28b20240d1544e00/H-11
  - 15b5502a0248b6dd28b20240d1544e00/H-79
context: |
  Topic: whether the failed vulnerability lookup supports a conclusion.
  Intention: the spec of the model registry needs this answer, and the Z.ai terms expire on 2026-12-08.
  Today: the lookup returned empty pages.
  Repository change: none.
  Architecture change: none.

In the context of a lookup that returned empty pages, facing a choice between using and discarding it, we decided discarding it as evidence, to achieve no conclusion from an unread source, accepting that known incidents stay unknown. — 2026-12-03

## Q-16 · Ambiguity S-1

asked: 2026-12-03
answer: "Reading A — maintainer answered on 2026-12-04 (chat, question 3 of 12): the exceptions of the terms check stay and are named in the spec; Codex and Claude need no model reading."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry.
  Intention: the redraft needs them.
  Today: the spec allows two readings each (spec-review round 1).
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-1 of the first spec review, facing two readings, we decided on the exceptions stay, to settle the spec, accepting a check that differs by call — 2026-12-04

## Q-17 · Ambiguity S-2

asked: 2026-12-03
answer: "Reading B — maintainer answered on 2026-12-04 (chat, question 3 of 12): the free review models stay exempt from the terms reading, as named in ADR 0021."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry.
  Intention: the redraft needs them.
  Today: the spec allows two readings each (spec-review round 1).
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-2 of the first spec review, facing two readings, we decided on the free models stay exempt, to settle the spec, accepting a check that differs by call — 2026-12-04

## Q-18 · Ambiguity S-3

asked: 2026-12-03
answer: "Reading A — maintainer answered on 2026-12-04 (chat, question 4 of 12): when admission refuses a route, the runner goes on to the next declared route with a notice. Added the same day: a model call that fails because a usage limit is reached or the provider cannot be reached also goes on to the next route; any other failure stops."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry.
  Intention: the redraft needs them.
  Today: the spec allows two readings each (spec-review round 1).
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-3 of the first spec review, facing two readings, we decided on go on with a notice, to settle the spec, accepting a replacement may run where a stop was expected — 2026-12-04

## Q-19 · Ambiguity S-4

asked: 2026-12-03
answer: "Seats filled by cost stay — maintainer answered on 2026-12-04 (chat, question 5 of 12): research seats and review models are still filled by cost, only from the registry."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry.
  Intention: the redraft needs them.
  Today: the spec allows two readings each (spec-review round 1).
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-4 of the first spec review, facing two readings, we decided on cost-filled seats from the registry, to settle the spec, accepting the model of those seats is not fixed in advance — 2026-12-04

## Q-20 · Ambiguity S-5

asked: 2026-12-03
answer: "Reading A — maintainer answered on 2026-12-04 (chat, question 5 of 12): the runner reads its routes from the registry and keeps no second list."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry.
  Intention: the redraft needs them.
  Today: the spec allows two readings each (spec-review round 1).
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-5 of the first spec review, facing two readings, we decided on one list, to settle the spec, accepting no independent second declaration to compare — 2026-12-04

## Q-21 · Ambiguity S-6

asked: 2026-12-03
answer: "Maintainer answered on 2026-12-04 (chat, questions 1 and 13): explore for bounded changes and spikes runs on Haiku (built in coding-harness-364q); the last draft fallback is Sonnet, Opus reviews the spec; ADR 0016 decision 4 is amended with the registry ADR."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry.
  Intention: the redraft needs them.
  Today: the spec allows two readings each (spec-review round 1).
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-6 of the first spec review, facing two readings, we decided on Haiku explores, Sonnet drafts as fallback, to settle the spec, accepting more Claude quota — 2026-12-04

## Q-22 · Ambiguity S-7

asked: 2026-12-03
answer: "Reading A — maintainer answered on 2026-12-04 (chat, question 6 of 12), against the recommendation: the registry also covers phases done by hand; their model names in the guides are kept in step by a check against the registry."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry.
  Intention: the redraft needs them.
  Today: the spec allows two readings each (spec-review round 1).
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-7 of the first spec review, facing two readings, we decided on hand steps are covered, to settle the spec, accepting nothing can enforce the model of a step done by hand — 2026-12-04

## Q-23 · Ambiguity S-8

asked: 2026-12-03
answer: "The exception stays — maintainer answered on 2026-12-04 (chat, question 3 of 12): online research carries public data and keeps its exception from the allowlist, named in the spec."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry.
  Intention: the redraft needs them.
  Today: the spec allows two readings each (spec-review round 1).
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-8 of the first spec review, facing two readings, we decided on the public-data exception stays, to settle the spec, accepting a check that differs by call — 2026-12-04

## Q-24 · Ambiguity S-13 (round 2): failures that are neither a limit nor an unreachable provider

asked: 2026-12-05
answer: "Ja (A) — maintainer answered on 2026-12-06 (chat): the existing retries stay (draft Codex, Codex, fallback; repair Codex, Codex, Sonnet); the new rule only adds moving on after a limit or an unreachable provider."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry (spec-review round 2).
  Intention: round 3 is the last spec review; the redraft needs them.
  Today: the spec allows two readings each.
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-13 of the second spec review, facing two readings, we decided that the existing retries stay and the new rule only adds moving on after a limit, to keeps what works tonight, accepting two kinds of moving on — 2026-12-06

## Q-25 · Ambiguity S-16 (round 2): where cost-filled seats come from

asked: 2026-12-05
answer: "Ja (A) — maintainer answered on 2026-12-06 (chat): the registry names the policy per seat (cost-filled on opencode-go); the candidates are that endpoint's admitted models; the legacy flash_swarm list goes."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry (spec-review round 2).
  Intention: round 3 is the last spec review; the redraft needs them.
  Today: the spec allows two readings each.
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-16 of the second spec review, facing two readings, we decided that the registry names the policy per seat and the candidates are the endpoint's admitted models, to one list less to keep in step, accepting a seat follows the catalog — 2026-12-06

## Q-26 · Ambiguity S-17 (round 2): free research seats

asked: 2026-12-05
answer: "Ja (A) — maintainer answered on 2026-12-06 (chat): free research seats belong to the free class like the free review models and keep its exemption."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry (spec-review round 2).
  Intention: round 3 is the last spec review; the redraft needs them.
  Today: the spec allows two readings each.
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-17 of the second spec review, facing two readings, we decided that free research seats keep the free class exemption, to keep the public seats running, accepting an unread terms record for public data — 2026-12-06

## Q-27 · Ambiguity S-18 (round 2): Haiku on OpenCode Go

asked: 2026-12-05
answer: "Ja (A) — maintainer answered on 2026-12-06 (chat): the exemption follows the endpoint, so Haiku on Go needs a Go terms record."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry (spec-review round 2).
  Intention: round 3 is the last spec review; the redraft needs them.
  Today: the spec allows two readings each.
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-18 of the second spec review, facing two readings, we decided that the exemption follows the endpoint, to the operator decides what happens to the data, accepting a terms record per route — 2026-12-06

## Q-28 · Ambiguity S-19 (round 2): routes coding-harness-364q builds

asked: 2026-12-05
answer: "Ja (A) — maintainer answered on 2026-12-06 (chat): #504 has merged; the registry takes over its route values unchanged."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry (spec-review round 2).
  Intention: round 3 is the last spec review; the redraft needs them.
  Today: the spec allows two readings each.
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-19 of the second spec review, facing two readings, we decided that the registry takes over the #504 route values unchanged, to one source and nothing built twice, accepting the values move once — 2026-12-06

## Q-29 · Ambiguity S-22 (round 2): what the guide check covers

asked: 2026-12-05
answer: "Ja (A) — maintainer answered on 2026-12-06 (chat): the Model lines of the prompts, the routing tables and current effort clauses; dated history stays out."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry (spec-review round 2).
  Intention: round 3 is the last spec review; the redraft needs them.
  Today: the spec allows two readings each.
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-22 of the second spec review, facing two readings, we decided that the guide check covers Model lines, routing tables and current effort clauses, to catch what misleads without false alarms on history, accepting old names stay in dated records — 2026-12-06

## Q-30 · Ambiguity S-23 (round 2): the registry and the kit

asked: 2026-12-05
answer: "Settled by the maintainer's kit rule of 2026-12-06 (chat, coding-harness-coaa: every central YAML travels into a receiving repository and is defined there), proposed for S-23 and not objected: the registry travels with the kit as a skeleton each repository fills."
answered_by: maintainer
status: answered
context: |
  Topic: open readings in the spec of the model registry (spec-review round 2).
  Intention: round 3 is the last spec review; the redraft needs them.
  Today: the spec allows two readings each.
  Repository change: spec.md, then model-registry.yaml and the runner.
  Architecture change: the registry decided on 2026-12-03, nothing beyond it.

In the context of S-23 of the second spec review, facing two readings, we decided that the registry travels with the kit as a skeleton each repository fills, to follow the rule for every central YAML, accepting a receiving repository must fill it — 2026-12-06

## Q-31 · Reading S-26 (round 3): the models of the agents under .claude/agents/

asked: 2026-12-07
answer: "A — maintainer answered on 2026-12-07 12:40 UTC (chat): the registry also lists the models of the agents under .claude/agents/; a test fails when an agent's frontmatter model differs from the registry. Accepted downside: adding an agent means adding its registry entry."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review row S-26 of `one-model-registry` — agent frontmatter models.
  Intention: every model choice is to live in one registry; agent files name their model in their own frontmatter.
  Today: each file under `.claude/agents/` declares its model; no check ties it to a central place.
  Repository change: registry entries for the agents and a test that compares frontmatter with the registry.
  Architecture change: the registry becomes the source for agent models too.

In the context of agent files that name their model in frontmatter, facing a second place for model choices beside the registry, we decided that the registry lists the agents' models and a test holds the frontmatter equal, to keep one source of model choices, accepting that a new agent needs its registry entry — 2026-12-07

## Q-32 · Reading S-27 (round 3): kit-probe entries that carry a model id

asked: 2026-12-07
answer: "A — maintainer answered on 2026-12-07 12:41 UTC (chat): catalog-sync also rewrites the kit-probe entries (REIST_NICHT keys, cap) that carry a model id, in the same lean catalog pull request. Accepted downside: catalog-sync writes into scripts/kit/probe.py; a mistake there shows only in that PR's tests."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review row S-27 of `one-model-registry` — kit-probe exemption keys with model ids.
  Intention: a model change must not leave stale model ids in the kit probe.
  Today: `scripts/kit/probe.py` holds keys and a cap that name model ids by hand.
  Repository change: `catalog-sync` rewrites those entries in the same lean catalog pull request.
  Architecture change: none beyond the catalog-sync verb's write set.

In the context of kit-probe keys that name model ids, facing stale ids after a catalog change, we decided that catalog-sync rewrites them in the same lean catalog pull request, to keep the probe current with the registry, accepting that catalog-sync writes into scripts/kit/probe.py — 2026-12-07

## Q-33 · Reading S-28 (round 3): the --seats override of prepare-explore

asked: 2026-12-07
answer: "A (revised) — maintainer answered on 2026-12-07 12:44 UTC (chat): --seats holds for that one run only and is recorded in the run record; it accepts only models declared in the registry whose terms are read and valid; a lasting change goes through the lean catalog PR. Accepted downside: a model not yet in the registry cannot be used in an emergency before its PR merges."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review row S-28 of `one-model-registry` — the `--seats` override.
  Intention: a per-run seat choice must not become a second model registry.
  Today: `prepare-explore --seats TRIO=MODELS` accepts any model for a run.
  Repository change: `--seats` is checked against the registry (declared, terms read and valid) and recorded in the run record.
  Architecture change: none — the registry gives the default; the override is per run.

In the context of the per-run seat override, facing models chosen outside the registry, we decided that --seats holds for one run, is recorded, and accepts only registry models with valid terms, to keep the registry the only lasting source, accepting that an unregistered model waits for its catalog PR — 2026-12-07

## Q-34 · Criterion 23 moves to the catalog-sync change

asked: 2026-12-07
answer: "Ja — maintainer answered on 2026-12-07 (chat): criterion 23 (catalog-sync updates the model-bearing kit-probe exemption keys and their cap) and its test move to the change that builds catalog-sync (bead coding-harness-zypf). Accepted downside: a model id that changes before that change lands can leave a stale kit-probe entry."
answered_by: maintainer
status: answered
context: |
  Topic: criterion 23 of `one-model-registry` — keeping the kit probe's model-bearing exemption keys current.
  Intention: two implement attempts on 2026-12-07 stopped without work; one reason (measured by a reproduction that kept Sonnet's answer) was that the ledger owes a test for `catalog-sync`, which does not exist at this head.
  Today: the spec assigns the update to `catalog-sync`; the command is built by bead coding-harness-zypf.
  Repository change: criterion 23 and `tests/test_kit_probe.py::test_catalog_sync_updates_model_keys_and_cap` leave this change; bead coding-harness-zypf carries them.
  Architecture change: none — one writer for those entries stays.

In the context of an implement attempt that owes a test for a command no change has built yet, facing a blocked lane, we decided that criterion 23 and its test move to the catalog-sync change, to let the registry be built now, accepting that a kit-probe entry can go stale until catalog-sync lands — 2026-12-07

## Q-35 · The change is split in two

asked: 2026-12-07
answer: "Ja — maintainer answered on 2026-12-07 (chat): one-model-registry is split. Part 1 (this change, bead coding-harness-wq1m): registry reader, shared admission, every runner and swarm route resolved from the registry, fallback orders, agent and --seats checks (criteria 1-9, 12, 14-19, 21, 22, 24). Part 2 (bead coding-harness-1nuy): runner and documentation drift checks, ADR 0027 and the routing-ADR amendments, the kit registry skeleton, the flash_swarm removal (criteria 10, 11, 13, 20, 25). Accepted downside: a second change folder with its own spec."
answered_by: maintainer
status: answered
context: |
  Topic: the size of `one-model-registry` for one implement attempt.
  Intention: two attempts stopped without work on 2026-12-07; one attempt owed 24 ledger tests, some of which need held edits (flash_swarm removal, held prompt and AGENTS.md lines) that an attempt may not make, and the ledger has no form for a second-PR slice.
  Today: one change folder with 24 open criteria; plan step 8 already foresaw two pull requests above 800 lines.
  Repository change: criteria 10, 11, 13, 20 and 25 move to bead coding-harness-1nuy; plan steps 4, 6 and 7 move with them.
  Architecture change: none — the target stays; only the order changes.

In the context of an implement attempt that owes more tests than one attempt can honestly prove, facing a blocked lane and a Z.ai fallback that ends on 2026-12-08, we decided to split the change into a part 1 that builds the registry, shared admission and route resolution and a part 2 that adds drift checks, the kit skeleton, the flash_swarm removal and the ADRs, to let part 1 run now, accepting a second change folder with its own spec — 2026-12-07

## Q-36 · The fourth spec-review round of one-model-registry (carried for the record; it releases no round in this folder)

asked: 2026-12-07
answer: "authorized — maintainer answered on 2026-12-07 (chat): Ja. Opus 5.5 reviews the part-1 spec once more after the split (Q-35) and the move of criterion 23 (Q-34); after this round the change is re-sliced, never reviewed a fifth time."
answered_by: maintainer
status: answered
context: |
  Topic: the spec review of `one-model-registry` part 1.
  Intention: the spec body changed after round three (criterion 23 moved, criteria 10, 11, 13, 20 and 25 moved to part 2); the runner refuses implement on a spec its newest review did not read, and three rounds are the limit without the maintainer's grant.
  Today: three spec-review rounds have run; implement was refused before any model call on 2026-12-07.
  Repository change: one more `spec-review` run and its rows in `findings.md`.
  Architecture change: none.

In the context of a part-1 spec that changed after the third review round, facing a runner that will not implement an unreviewed spec, we decided to authorize one fourth spec-review round, to let implement start on a reviewed spec, accepting about half an hour of review before implementation — 2026-12-07

## Q-37 · Reading S-32 (round 4): a recognized usage limit on the first of two routes of one endpoint

asked: 2026-12-07
answer: "B (Empfehlung): Anbieter am Limit überspringen. Nach 'Limit erreicht' geht es direkt zu Sonnet. — after a recognized limit the runner skips the remaining entries of the same endpoint and goes to the next endpoint. (The orchestrator first recorded A from a bare 'A' sent before an interruption; the maintainer corrected it the same evening.)"
answered_by: maintainer
status: answered
context: |
  Topic: the fallback order when a provider reports that its limit is reached.
  Intention: for draft and repair the declared order is Codex, Codex again, then Sonnet; the second Codex attempt is meant for a first attempt that fails in substance. The spec did not say what happens when Codex is at its limit on the first attempt, which happened several times in recent nights.
  Today: the runner follows the list; Sonnet comes after the second failed Codex attempt.
  Repository change: after a recognized limit the runner skips every further entry of the same endpoint and takes the next endpoint's route; criterion 6's order gains this stated exception, criterion 16's "next declared route" is the next entry of another endpoint.
  Architecture change: none — a rule inside route selection.

In the context of a recognized usage limit on the first of two routes of the same endpoint, facing a choice between working the list through and skipping the limited endpoint, we decided that a recognized limit skips the remaining entries of that endpoint, to keep a night run from waiting on an exhausted quota, accepting a stated exception to the order rule — 2026-12-07

## Q-38 · Reading S-33 (round 4): which models `--seats` accepts

asked: 2026-12-07
answer: "B — every model the endpoint admits in model-endpoints.yaml whose data terms are read and valid; not only ids written in model-registry.yaml."
answered_by: maintainer
status: answered
context: |
  Topic: the switch --seats, with which the maintainer sets the models of the research seats for one run.
  Intention: Q-33 said --seats accepts only "registry-declared models with valid terms"; the registry names almost no Go model, because the cost-filled seats are filled per run from the endpoint's list — read literally, --seats could choose almost nothing.
  Today: --seats accepts any model.
  Repository change: --seats is checked against model-endpoints.yaml (admitted models with read data terms and their expiry); criterion 22's "registry-declared" reads "admitted by the endpoint under the registry's policy".
  Architecture change: none — the registry holds the rule, the endpoint list holds which models are admitted.

In the context of a per-run seat override, facing a registry that names no Go model for the cost-filled seats, we decided that --seats accepts every model the endpoint admits with read, valid terms, to keep the override usable and safe, accepting that the check reads the endpoint list beside the registry — 2026-12-07

## Q-39 · Reading S-34 (round 4): free models and `--seats`

asked: 2026-12-07
answer: "B — the existing exemption holds here too: a free model the preparation admits for research may also be chosen by hand with --seats."
answered_by: maintainer
status: answered
context: |
  Topic: the free models of the Go catalog (ids ending in -free).
  Intention: two rules contradicted each other — free research models are exempt from terms reading (criterion 3, Q-26), while --seats requires read and valid terms (criterion 22, Q-38); read literally, --seats would refuse every free model, also one the preparation itself offers.
  Today: --seats accepts any model.
  Repository change: the free-class exemption of criterion 3 counts as meeting criterion 22's terms condition; its extent stays as today.
  Architecture change: none.

In the context of a seat override that asks for read terms, facing free research models that are exempt from terms reading, we decided that the existing exemption holds for --seats too, to apply one rule whether the system or the maintainer picks the model, accepting that a free model without a terms record can be chosen by hand within today's exemption — 2026-12-07

## Q-40 · Reading S-35 (round 4): one admission list or one per purpose

asked: 2026-12-07
answer: "Ich hätte gerne eine zentrale Liste, in der sollen aber die unterschiedlichen Zwecke als Untergruppen möglich sein — a third way beside the two offered: one central list of admitted models, with the purposes as subgroups."
answered_by: maintainer
status: answered
context: |
  Topic: which Go models come into question for which task.
  Intention: the spec speaks of "the endpoint's admitted models" as one set, while opencode-go has three today — the review ladder (the list modelle with a terms reading), research (any model with a modelle_terms record) and the free round (ids ending in -free minus exclusions); the free and Flash rounds are deliberate subsets (ADR 0021). Offered: A one shared set for everything, B one set per purpose as today (recommended).
  Today: three lists in different places of model-endpoints.yaml, read by different code.
  Repository change (the orchestrator's reading of the answer, to confirm in the draft): one list per endpoint in the endpoint declaration, each model once with its data terms and the purposes it is admitted for (review ladder, research, free round, Flash round); the purpose sets are derived from that one list, and the registry names purposes, not models, for its cost-filled seats. Which models serve which purpose does not change.
  Architecture change: one declared source for admission per endpoint instead of three; its readers (ladder, research admission, free stage) read the purposes.

In the context of three admission lists for one endpoint, facing a criterion that assumed one, we decided on one central list with the purposes as subgroups, to have one place where a model is admitted and still keep purpose-specific sets, accepting that the endpoint declaration and its three readers are restructured — 2026-12-07

## Q-41 · Reading S-36 (round 4): the code that still reads the `flash_swarm` block

asked: 2026-12-07
answer: "A — part 1 removes every code read of the flash_swarm block; the block stays as dead lines until part 2 deletes it."
answered_by: maintainer
status: answered
context: |
  Topic: the legacy flash_swarm entry of the endpoint declaration, three fixed models for the second review round.
  Intention: the split (Q-35) moved the block's removal to part 2, but two places in the runner still read it (new_state, which refuses without it, and skipped_models); part 1's spec did not say what happens to them.
  Today: the block exists and the runner refuses to start a loop without it.
  Repository change: part 1 moves both reads to the central admission list (Q-40, the Flash round as a purpose); the old block is no longer read; part 2 deletes it.
  Architecture change: none beyond Q-40.

In the context of a legacy block whose removal moved to part 2, facing runner code that still reads it, we decided that part 1 removes every read and leaves the dead block for part 2, to let part 1 meet its own criterion and keep part 2 from breaking the runner, accepting dead lines in the declaration for a short time — 2026-12-07

## Q-42 · Reading S-37 (round 4): whether limits, attempts and pauses are read from the registry

asked: 2026-12-07
answer: "A, ich möchte zentrale Lösungen — the registry governs: the runner reads time limits, attempt counts and retry pauses from it only."
answered_by: maintainer
status: answered
context: |
  Topic: the values that say how long a model call may take, how often it is repeated and how long the pause between is.
  Intention: the bootstrapped registry holds these values (spec review: 30 minutes, 2 attempts, 30 seconds), and the same values still stand in the spec_review block of model-endpoints.yaml and as constants in the runner; the spec did not say which place governs.
  Today: the old places govern; the registry is not read yet.
  Repository change: the runner reads these values from the registry only; the spec_review block and the constants in code go. The research swarm's time limits stay in research-swarm-limits.yaml, as decided earlier.
  Architecture change: the registry is the one source for limits as well.

In the context of the same limit declared in two places, facing a registry meant to end such drift, we decided that the registry governs limits, attempts and pauses, to have central solutions and let each project set its limits where it sets its models, accepting that part 1 touches more of the runner — 2026-12-07

## Q-43 · Row S-39 (round 4): who supplies the limit patterns for Codex and Claude

asked: 2026-12-07
answer: "A — part 1 delivers measured patterns for openai-codex and claude-code-plan, read from the logs of recent runs, each with the run it was seen in; an endpoint for which no log shows a limit keeps an empty list, and that is reported."
answered_by: maintainer
status: answered
context: |
  Topic: recognizing "limit reached" from a provider's failure text, which Q-37 needs to skip a limited endpoint.
  Intention: only opencode-go has a pattern today; the bootstrapped registry holds empty lists for Codex and Claude, so Q-37's rule would never run on draft, implement and repair — where Codex reaches its limit at night.
  Today: the runner does not recognize a Codex or Claude limit as such.
  Repository change: the registry gains patterns taken from real failure texts in the retained run logs, each with its evidence.
  Architecture change: none — the patterns stand centrally in the registry, per endpoint.

In the context of a skip rule that needs to recognize a limit, facing empty pattern lists for the two endpoints that matter most, we decided that part 1 delivers patterns measured from real logs, to make the rule work from the start without guessing, accepting an empty list where no log shows a limit — 2026-12-07

## Q-44 · Reading S-40 (round 4): the 800-line rule after the split

asked: 2026-12-07
answer: "Ja (A) — the rule applies to each part by itself: a part 1 above 800 added plus deleted lines (without tests and generated files) becomes two pull requests, the first with the registry reader and shared admission, the second with the routes in the runner."
answered_by: maintainer
status: answered
context: |
  Topic: the rule that an implementation above 800 changed lines is split into two pull requests (Q-14).
  Intention: the change is already split into part 1 and part 2 (Q-35), and the answers of 2026-12-07 enlarged part 1 (central admission list with purposes, limits from the registry, limit patterns); the spec did not say whether the rule applies again. The maintainer asked whether the limit is still sensible; the orchestrator's answer: the models can read more, the limit protects the human reader, the cheap reviewers, the cost of a late finding and conflicts in scripts/stage2.py; whether larger diffs get worse reviews here is not measured.
  Today: part 1 is planned as one pull request.
  Repository change: part 1 is cut at a verified border into two pull requests when it exceeds 800 lines.
  Architecture change: none.

In the context of a part 1 that grew past the size one pull request should have, facing a rule whose reach after the split was unclear, we decided that the 800-line rule applies to each part by itself, to keep each pull request readable and separately reviewable, accepting one more pass through review and CI — 2026-12-07

## Q-45 · Row S-41 (round 4): the prompt lines that still name GLM, and part 1's Definition of Done

asked: 2026-12-07
answer: "A — part 1 corrects the three prompt lines (prompts/02-spec.md, 02b-design.md, 03-plan.md: 'GLM 5.3 after two failed attempts') together with the Sonnet draft fallback; the orchestrator edits these held files by hand. The automatic comparison of prompts and registry stays in part 2."
answered_by: maintainer
status: answered
context: |
  Topic: three phase prompts that still name GLM as the draft's fallback.
  Intention: part 1 replaces that fallback by Sonnet (criterion 18); the prompt files are held paths an implement attempt may not edit, and the check that compares prompts with the registry comes in part 2; the spec did not say whether part 1 edits the lines. The Z.ai subscription ends on 2026-12-08, so the lines are wrong from then on.
  Today: the prompts name GLM.
  Repository change: the three lines change in part 1's pull request, by the orchestrator. Part 1's Definition of Done loses what moved to part 2 (drift tests, ADR 0027 and the amendments) — settled by the orchestrator as clean-up, with S-38's wording of criterion 1.
  Architecture change: none.

In the context of prompts that name a fallback part 1 removes, facing held files an attempt may not edit, we decided that part 1 corrects the three lines by the orchestrator's hand, to have code and prompts say the same from the merge on, accepting a hand edit of held files before part 2's automatic check exists — 2026-12-07

## Spec review round 1 — settled as details by the orchestrator (2026-12-08), within Q-37 to Q-45 ("ich möchte zentrale Lösungen")

- **[DETAIL] S-1:** an unreachable provider, recognized by the same declared patterns, is handled like a usage limit: the endpoint's later routes are skipped and the next endpoint runs (Q-37).
- **[DETAIL] S-2:** a recognized limit or unreachable failure also cancels the remaining attempts inside the same route entry; retrying a limited endpoint after a pause gains nothing.
- **[DETAIL] S-3:** reading A (Q-42): every runner limit moves into the registry — among them the review-loop reviewer limit (`REVIEWER_MINUTES`), the availability-probe limits and retry waits (`PROBE_SECONDS`, `PROBE_RETRY_SECONDS`) and the spec-review limit and pause; their constants and the `spec_review` limit keys are removed. The research swarm's limits stay in `research-swarm-limits.yaml` (decided earlier).
- **[DETAIL] S-4:** the manual phases are interview (1a), verify (5) and commit (7), and the hand-run paths of a spike (its spec review and review). A new refuting case: a manual phase missing from the registry, or one carrying a time limit or an attempt count.
- **[DETAIL] S-5:** the Flash round's membership is the `flash` purpose subgroup of the central list (Q-40): a prepared run takes the three cheapest reachable models of that subgroup; a run without availability preparation takes the subgroup's first three in cost order. No fixed list of three remains (Q-41).
- **[DETAIL] S-6:** the free subgroup keeps live discovery by the `-free` suffix as its rule in the central list; the two exclusion lists (`free_stage.exclude` and `research_swarm.online_free.exclude`) become one exclusion list there.
- **[DETAIL] S-7:** each limit pattern's evidence is recorded in the registry beside the pattern (run identifier, date, the matched log line) and copied with its log excerpt into this change's `research.md`, so it outlives the 14-day job logs and phase 6 reads it in the worktree.
- **[DETAIL] S-8:** reading B: part 1 owes planted-fault tests for admission and route resolution; drift tests between registry, runner and documents belong to part 2 (coding-harness-1nuy). The Definition of Done says so.
- **[DETAIL] S-9:** reading B: the 800-line count (Q-44) covers implementation code only — `scripts/` — without tests, generated files, the held declaration files and change-folder documents.
- **[DETAIL] S-10:** the restructured `model-endpoints.yaml` (one list with purpose subgroups) goes into the first pull request together with shared admission and its adapted readers; the second pull request carries the runner's routes.

## Spec review round 2 — settled as details by the orchestrator (2026-12-08)

- **[DETAIL] S-11:** the skip of criterion 16 applies to route lists (draft, implement, repair, spec review, review); cost-filled stages (free round, Flash round, ladder rungs) keep their per-member substitution: a limited or unreachable member is replaced, the endpoint is not skipped.
- **[DETAIL] S-12:** the list is closed to limits that bound a model call: the reviewer limit, the availability-probe limits and waits, the spec-review limit and pause, and the work calls' time limits move into the registry; the runner's own tool, git, verify, red-first and kill-drain limits stay constants.
- **[DETAIL] S-13:** the held edits come first, by the orchestrator, before the implement attempt: the registry's manual entries and the moved limits in `model-registry.yaml`, and the restructured `model-endpoints.yaml`; the plan states this order.
- **[DETAIL] S-14:** the Flash subgroup holds every admitted paid ladder model, so a prepared run is unchanged (the three cheapest reachable); a run without preparation takes the subgroup's first three by cost — an accepted change of that fallback path, which read the fixed legacy list.
- **[DETAIL] S-15:** every pattern, limit and unreachable alike, carries its evidence (run identifier, date, matched log line); an endpoint without an observed failure keeps an empty list.

## Spec review round 3 (the last) — settled as details for the final draft (orchestrator, 2026-12-08)

- **[DETAIL] S-16:** the `--stage2-off` routes are runner steps with declared routes (criterion 1): the registry gains a `stage1` route set (implement and repair on Sonnet, explore on Haiku), a held edit made by the orchestrator before the attempt (round-2 detail S-13).
- **[DETAIL] S-17:** criterion 6's exemption covers both failures criterion 16 names — a recognized usage limit and a recognized unreachable provider.
- **[DETAIL] S-18:** the spec-review fallback and the `session` verb read the central list too: the spec-review fallback by the purpose `spec_review_fallback`, `session` by membership of any purpose of its endpoint. No reader keeps its own copy of `modelle`.
- **[DETAIL] S-19:** the first-round model and roles of the spec review (coding-harness-1ajx, flash-spec-round Q-9) are not part of this change; the registry schema leaves room for them as a `spec_review.first_round` entry, which that change fills when it lands after this one.

## Spec review round 4 — details settled by the orchestrator (2026-12-08)

Five rows, all detail-eligible (four ambiguities, one MINOR); no redraft follows — the answers stand as detail lines in the spec.

- **[DETAIL] S-20:** Reading A for this part: code checks that limit which model a role may name (the Opus-only roles, online seats on `opencode-go`, the spec-review fallback endpoint, the judge's capacity sizing) stay; they select nothing, and a registry value outside one of them is refused at run time with a message that names the check. Whether they become registry-declared constraints is a question for part 2 (bead `coding-harness-1nuy`).
- **[DETAIL] S-21:** A failure pattern is a regular expression matched against the failed call's standard output and standard error together; an optional `exit_status` list beside it narrows the match and never matches alone, because exit 1 alone does not identify a limit.
- **[DETAIL] S-22:** One shared `include` list under `free_stage`, with the adding meaning for both free selections; the research swarm's limiting include goes with its separate list, both are empty today, and a run narrows its free seats through the shared exclusion list or `--seats`.
- **[DETAIL] S-23:** Reading A: every record of the central list counts as paid for the free selections, whatever its purposes or its `uebersprungen` mark, so `beam-free` stays out of both free rounds as it does today.
- **[DETAIL] S-24:** Reading B: Flash membership is derived from the admitted `review_ladder` subgroup, as criterion 26 states; the `flash` tag is only checked for agreement, and a record whose `flash` and `review_ladder` tags differ is refused when the declaration is read.

S-20 is settled for this part only: the direction of 2026-12-07 (every repository chooses its models itself) speaks for registry-declared constraints, which part 2 (bead `coding-harness-1nuy`) puts to the maintainer.

## Held inputs completed after a stopped implement attempt (orchestrator, 2026-12-08)

The implement attempts of 2026-12-08 (job f624c4) changed nothing. A reproduction that kept the model's answer showed why: Sonnet stopped, correctly, because `model-registry.yaml` lacked entries the details S-3, S-4, S-12, S-13 and S-16 promise before the attempt, and the attempt may not edit a held file. The orchestrator had prepared the endpoint list of plan step 9 and omitted these. Now added, with values read from the code at the branch base:

- `stage1` — the `--stage2-off` routes: explore on Haiku, implement and repair on Sonnet at medium effort, one attempt each (S-16).
- `steps.review_loop.reviewer_timeout_seconds: 2700` — was `REVIEWER_MINUTES = 45` (S-3, S-12).
- `availability_probes` — paid 60 s with a 180 s retry, free 120 s with a 360 s retry; were the four probe constants of `scripts/stage2_availability.py` (S-3, S-12).
- `manual.spike_spec_review` (phase 2a) and `manual.spike_review` (phase 6), read by the orchestrating session like the other manual phases (S-4). The key names are the orchestrator's.

The former separate sources in `model-endpoints.yaml` — the lists `modelle` and `flash_swarm`, `research_swarm.online_free.exclude` and the `spec_review` block — stay in the file during the attempt, because the attempt may not edit it. The attempt's code reads none of them, and it moves the tests that depend on them to the central list and the registry. The orchestrator removes the obsolete entries in a held edit after the accepted attempt, except `flash_swarm`, which part 2 removes (Q-41).


## Re-slice along the 800-line border (orchestrator, 2026-12-08)

The implement attempt of job 378404 again changed nothing. Its captured answer (Sonnet, 85 s) is a second stop report: with the held inputs now complete, the model judges that this part cannot be built in one attempt that edits files and runs nothing — every call path of `scripts/stage2.py` (about 16,800 lines) and of the availability, swarm, research and session modules would be rewired at once, nineteen ledger tests are owed in the same attempt, and the old route names occur 214 times in 15 test files. It expects well over 800 changed lines in `scripts/` (its estimate, not measured) and proposes the split Q-44 already rules: first the registry reader, the shared admission and the declaration readers, then the runner's routes. The runner rejects an attempt that lacks any ledger test, so the first of the two pull requests cannot be built alone inside this folder, and this folder has used its four spec-review rounds.

Decision: this change is re-sliced into two change folders, each with its own spec, ledger and pull request.

- `model-registry-admission` (bead `coding-harness-wq1m`, branch from this one, so the held inputs travel): the registry reader and its validation, the one shared admission decision, and the readers of the endpoint list's purpose subgroups. No verb changes its route.
- `model-registry-routes` (a bead of its own, after the first): every runner verb and swarm role resolves its route, limits and fallbacks from the registry; the skip on a recognized limit; the seat override.

Every answered record and detail of this folder stays in force and is carried into both. This folder remains as the record of the four rounds. Part 2 (`coding-harness-1nuy`) follows both.

Also from the stop report, for the first folder: the `opencode-go` failure pattern in `model-registry.yaml` carries no run identifier, date or matched log line, which criterion 28 demands of every declared pattern.

## Slice of this change (orchestrator, 2026-12-08)

This folder is the second of the two slices named in "Re-slice along the 800-line border" above (bead `coding-harness-psfl`). Every record and detail above stays in force; the criterion numbers they cite are those of `plans/changes/archive/2026-12-08-model-registry-core/spec.md`. The details the first slice settled in its own spec reviews stand in `plans/changes/model-registry-admission/decisions.md` (its rounds 1 to 3) and bind this slice where they speak of the registry reader, the shared admission or the registry file.

The branch of this change starts from the first slice's branch (`feat/model-registry-admission`), so the registry reader (`scripts/model_registry.py`), the shared admission (`scripts/model_admission.py`), the held `model-registry.yaml` and the test that the registry's values equal the runner's constants are present. The first slice merges first; this one follows.

**In this change** — every call takes what it runs on from the registry:

- Each runner verb (explore, draft, spec review, implement, repair, review loop, review), each research-swarm role and seat, the availability probes and the `--stage2-off` routes resolve route, effort, time limit, attempts and pauses through `scripts/model_registry.py`; the runner's route constants and the fallback orders written into the verbs are removed.
- Fallback order is the declared order of a step's routes; a later route runs only for the reason its `when` names.
- After a failure that matches a declared `limit_or_unreachable` pattern of an endpoint, the later routes of the same step on that endpoint are skipped; an unmatched failure keeps today's retry and fallback rules.
- A refused route is named in a notice, and the next declared route is tried.
- The one-run seat override (`--seats`) accepts only models the registry declares or the endpoint admits with read, valid terms.
- The former criteria this slice proves (model-registry-core numbering): 1, 6, 7, 8, 15, 16, 17, 18, 19 and 22.

**Not in this change:** the registry reader, the shared admission and the purpose-set readers (first slice); the drift checks for code and documents, the kit skeleton, the removal of `flash_swarm`, and the routing-ADR amendments (part 2, bead `coding-harness-1nuy`).

- **[DETAIL] S-1:** the 800-line count of Q-44 applies to this slice alone; if its implementation exceeds it, the excess is named in the pull request and not split again. The 214 occurrences of the old route names in 15 test files (the stop report's count, not measured again) are test edits and are counted apart from `scripts/`.
- **[DETAIL] S-2:** this change writes no new ADR file. Its decision is part of `docs/adr/0027-one-model-registry.md`, which lies on the branch; the maintainer confirmed on 2026-12-08 that the model registry keeps the number 0027.

## Q-46 · How the runner decides that the next route is due (rows S-1, S-2)

asked: 2026-12-08
answer: "Wie lässt sich das zentral und modular mit Code vor Prosa lösen? […] Ja: Ereignisliste, ein Entscheidungsmodul, erzeugte Prosa"
answered_by: maintainer
status: answered
context: |
  Topic: the meaning of a fallback route's `when` (rows S-1 and S-2 of this slice's first spec review).
  Intention: central, modular, code before prose — the switching behaviour is changed in the registry and cannot drift from a sentence.
  Today: `model-registry.yaml` carries `when:` as free prose ("the first draft attempt failed") and `attempts` as a bare count; which event advances a step is written into each verb. Offered at first: a machine-readable trigger beside the prose (the orchestrator's recommendation); triggers stay in code. The maintainer asked how to solve it centrally and modularly with code before prose; the orchestrator proposed, and the maintainer accepted: a closed event list in code, one decision module, generated prose.
  Repository change: a closed list of events lives in one module: call failed, post-run check failed, timed out, unreadable answer, recognized limit or unreachable, route refused. One side-effect-free function takes a step's declared routes and the events so far and returns the next route or the end; the verbs report events and decide nothing. A fallback route carries `on: <event>` (one or several); an unknown value is refused when the registry is read. The free-text `when:` leaves the registry; the explaining sentence for notices and documents is rendered from the event by the module. A recognized limit or a refused route always advances to the next route on another endpoint, whatever that route's `on` says. A table test states the expected next route for every step and every event.
  Architecture change: the fallback decision moves from the verbs into one module behind a plain-data contract (the seam rule of runner-modules Q-2). The held `model-registry.yaml` changes its format; the orchestrator enters it on the branch, and the first slice's reader validates the new field.

In the context of fallback conditions written as prose, facing a choice between prose with a trigger beside it, triggers in the verbs and one decision module over a closed event list, we decided for the module with generated prose, to have one place that decides and no sentence that can drift, accepting a format change of the held registry. — 2026-12-08

## Q-47 · Which spec reviews stay valid when the registry's spec-review model changes (row S-11)

asked: 2026-12-08
answer: "Gültig bleibt, was beim Schreiben galt"
answered_by: maintainer
status: answered
context: |
  Topic: what the qualifying-review check compares a review block against once the spec-review model comes from the registry (row S-11).
  Intention: a model change in the registry does not void the reviews of open lanes.
  Today: the check compares a block's audit model with the constant `OPUS[1]` and its heading with the literal "Opus 5.5". Offered: valid is what held when the block was written (the orchestrator's recommendation); only the current registry model counts; every model the registry ever held counts.
  Repository change: every new review block records the model the registry declared for the step at the time of the call. The check compares a block with that recorded model, not with today's registry. A block written before this change, without the record, qualifies as it does today, against `claude-opus-5-5` or the declared fallback.
  Architecture change: none.

In the context of a spec-review model that becomes declaration, facing a choice between the model at writing time, the current model and a list of former models, we decided that a review stays valid under the model declared when it was written, to keep open lanes valid across a model change, accepting one more recorded field per review block. — 2026-12-08

## Spec review round 1 of this slice — settled by the orchestrator (2026-12-08)

Eleven rows. S-1 and S-2 are answered by Q-46, S-11 by Q-47.

- **[DETAIL] S-3 (MAJOR, settled here and in the plan):** after a matched limit the step skips the later routes on that endpoint and goes on with the next declared route on another endpoint; ending the step while such a route exists refutes the criterion, as the former criterion 16 said.
- **[DETAIL] S-4 (MAJOR, settled here and in the plan):** the three draft prompts that still say "GLM 5.3 after two failed attempts" are corrected in this pull request (Q-45). They are held paths: a criterion states the corrected wording, the Definition of Done lists the three files, and the plan carries the edit as the orchestrator's own step after the accepted attempt.
- **[DETAIL] S-5:** the registry is the one place for a trio's layout: its seat count and its pinned seat stand there (`count: 3`, the `preferred` list). The orchestrator adds the count to the held `model-registry.yaml` and removes the layout from `model-endpoints.yaml` in a held edit after the accepted attempt; `prepare_research` reads the registry.
- **[DETAIL] S-6:** reading B. A route that breaks a role constraint is a declaration fault: it is found when the registry is read, the step stops before any route, and the message names the constraint. It is not passed over like an admission refusal.
- **[DETAIL] S-7:** reading B. The one-run seat override is recorded durably in the call line of `research.md`; the preparation receipt alone does not count, because explore consumes it.
- **[DETAIL] S-8:** reading A. `reviewer_timeout_seconds` is the one value: it bounds a single reviewer call, and the round's shared deadline is derived from it as today.
- **[DETAIL] S-9:** reading B. No new check: the clause describes the shipped registry, which declares no `opencode-go` route for implement or repair; a registry that declares one is admitted like any route, through the shared admission.
- **[DETAIL] S-10:** reading B. Cost-filled stages read the registry's `failure_patterns` as well; the constant `_RATE_LIMITED` is removed, so one pattern has one home.

## Spec review round 2 of this slice — settled by the orchestrator (2026-12-08)

Seven rows (S-12 to S-18), all inside Q-46 and Q-47.

- **[DETAIL] S-12:** reading B. The criteria are proved with planted registries: the runner dispatches what is declared. The first slice's parity test goes with the constants it compared. One test reads the shipped registry and states only that every step resolves to at least one route; it names no model.
- **[DETAIL] S-13:** reading A. This slice changes `scripts/model_registry.py` and its tests for `on` and `count`; the non-goal that gave the reader to the first slice is narrowed to "no other reader change".
- **[DETAIL] S-14 (MAJOR, settled here and in the plan):** the closed event set is `call_failed`, `check_failed`, `timed_out`, `unreadable`, `limit`, `refused`. A fallback route carries `on: [<event>, …]`; a research trio carries `count: <int>`. The shipped sentences become: draft routes two and three `[call_failed, check_failed, timed_out, unreadable]`; the spec-review fallback `[call_failed, timed_out, unreadable]`; implement's Codex route `[check_failed]`; repair's second and third route `[check_failed]`. `limit` and `refused` are never declared: they always advance (Q-46). Order: the attempt cannot edit the held file and the runner reads it to run at all, so the new reader still reads a fallback route that carries `when` and no `on` — as the four failure events, with a notice naming the route — and refuses a route that carries both. After the accepted attempt the orchestrator converts the shipped file in one held edit (every `when` replaced by `on`, `count: 3` added, the layout removed from `model-endpoints.yaml`) and adds a test that the shipped registry carries no `when`.
- **[DETAIL] S-15:** reading A. The shared function also chooses a repeat: while a route has attempts left and the event is `call_failed`, `timed_out`, `unreadable` or `check_failed`, it returns the same route; `limit` and `refused` never repeat. The pause before a repeat stays with the verb; it is timing, not choice.
- **[DETAIL] S-16:** reading A. Only the step whose own declaration breaks its constraint stops.
- **[DETAIL] S-17:** reading B. A block records the declared model of the route that ran, and its heading shows that model's id. A block written before this change, headed "Opus 5.5", qualifies as it does today (Q-47).
- **[DETAIL] S-18:** reading B. The run-level explore call line in `research.md` gains `seats override: <role>=<model>` for every seat set by `--seats`; the criterion is refuted when an overridden run's explore line lacks it.

## Spec review round 3 of this slice — settled by the orchestrator for the final draft (2026-12-09)

Eight rows (S-19 to S-26), from the Opus re-check of the fallback review. This is the third round; the final draft carries these. The final draft works each answer into the criterion, term, non-goal, Definition-of-Done item or plan step it concerns, and adds no line that begins with the detail mark to the spec's Open decisions: after the third round the admission takes one final draft or detail answers, never both. A line of the spec's Open decisions that already begins with the detail mark either stays word for word or is removed because its content now stands in a criterion; none is reworded or extended.

- **S-19:** reading B, on the latest event only. When the current route has no attempt left, the function scans forward and returns the first later route whose `on` lists the latest event; routes that do not list it are passed over, and with none the step ends.
- **S-20:** reading A. Only a call that exited non-zero is matched against the failure patterns; a match makes the event `limit`. A timeout, a failed post-run check and an unreadable answer stay what they are, whatever their text quotes.
- **S-21 (MAJOR, settled here and in the plan):** the event set gains a seventh, `stop`, that no route may declare: a call that moved HEAD, a checkpoint that was rolled back, an exposed credential, and every other outcome that ends the step today without a fallback. `stop` always ends the step. Criterion 8 is refuted when such an outcome reaches a later route.
- **S-22 (replaces detail S-18):** the swarm path writes no explore call line. The override is recorded on the run's identity line in the slim envelope of `research.md` (`run <id> · class … `), which gains `seats override: <role>=<model>`.
- **S-23:** reading A. The heading keeps the route marker and shows the model: `<model id>` for a step's first route, `fallback <model id>` for any later one. Primary or fallback follows the route's position, never the model id, so the re-check, the inventory and the detail exception work as today.
- **S-24:** the refutation gains the accepting side: a new block whose recorded model, heading id and audit-line model disagree does not qualify.
- **S-25:** a route may carry `label`, lower-case letters, digits and hyphens, unique within its step; it is what audit lines, notices and the plan's runner-route block show. Without one the label is `route-<position>`. The orchestrator's held edit gives the shipped routes today's labels (`codex`, `codex-repair`, `stage-1` and the others the runner prints now), and the shipped-file test expects a label on every route.
- **S-26:** the reader refuses, by name: `on` on a step's first route; `on: []`; `on` that lists `limit`, `refused` or `stop`; and a later route with neither `on` nor the legacy `when` of detail S-14.

## Q-48 · Trio size during the registry transition (review R-2)

asked: 2026-12-09
answer: "A: altes Layout gilt vorübergehend"
answered_by: maintainer
status: answered
context: |
  Topic: which trio size holds while the held `model-registry.yaml` carries no `count` yet.
  Intention: the implementation runs against today's configuration before the orchestrator adds the count to the held file.
  Today: the registry carries no trio size; `model-endpoints.yaml` carries the layout. Offered: A — a missing count uses the existing layout for the transition (the orchestrator's recommendation); B — a missing count is refused at once.
  Repository change: while a research trio in the registry declares no `count`, the runner uses the layout of `model-endpoints.yaml` and says so in a notice; once the orchestrator has added `count` in the held edit after the accepted attempt, the registry alone holds. A declared `count` always wins. The same transition form as legacy `when` (Q-46 details).
  Architecture change: none; the registry stays the one source in the end state, with two sources only until the held edit.

In the context of a registry that cannot be edited by the implementing attempt, facing a choice between a temporary second source and blocked runs, we decided that a missing trio count uses the existing layout until the held edit, to keep the affected runs executable, accepting two sources for that time. — 2026-12-09

## Q-49 · Fourth spec-review round

asked: 2026-12-09
answer: "authorized — the maintainer answered on 2026-12-09 in the Claude Code session (interview, question 2: option A, described as releasing the fourth spec-review round): one fourth spec-review round, because the final draft after round three carried an open decision (Q-48) whose answer changes the spec body."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: three rounds have run; two implement runs stopped on the open decision block of the final draft (Codex asked the question back after 30 seconds, session of 2026-12-09 02:02 UTC).
  Repository change: none beyond this record.
  Architecture change: none.

In the context of a final draft that carried an open decision after round three, facing a choice between a fourth review round and re-slicing the change, we decided to authorize one fourth spec-review round, to have the settled spec reviewed before it is built, accepting one more Opus round. — 2026-12-09

## Redraft after Q-48 — instruction by the orchestrator (2026-12-09)

The draft works Q-48 into the criterion on research trios and into the plan, removes the `[DECISION]` block from the spec's Open decisions, and leaves no open decision: Open decisions holds only settled lines. Existing lines that begin with the detail mark stay word for word.

## Q-50 · Which research seats a one-run `--seats` choice may override (review R-3)

asked: 2026-12-09
answer: "B: alle Plätze"
answered_by: maintainer
status: answered
context: |
  Topic: whether `--seats` may replace the pinned seat of a research trio for one run, or only its open seats.
  Intention: a one-run model choice is checked unambiguously.
  Today: a trio has one pinned seat (the `preferred` entry, on its own endpoint) and open seats filled on the seat's endpoint; Q-33 of 2026-12-07 settled that `--seats` holds for one run, is recorded, and takes only models the registry declares with read, valid terms. Offered: A — only the open seats (the orchestrator's recommendation); B — every seat.
  Repository change: `--seats` may name a model for any seat of a trio, the pinned one included. For each chosen model the check finds the endpoint that declares it in the registry and admits it there under Q-33's conditions; a model declared on no endpoint, or on more than one without the endpoint being named, is refused before any call. A replaced pinned seat is recorded on the run's identity line like every override; without `--seats` the pinned seat stands.
  Architecture change: none; admission stays mandatory for every seat.

In the context of a one-run seat choice, facing a choice between overriding only the open seats and overriding every seat, we decided that `--seats` may replace every seat, the pinned one included, to keep a single run fully steerable, accepting that the check must determine the endpoint of each chosen model and that the pinned seat can be absent from a run. — 2026-12-09

## Redraft after Q-50 — instruction by the orchestrator (2026-12-09)

The draft works Q-50 into the criteria on research seats and into the plan, removes the `[DECISION]` block on seat overrides, and raises no new decision: where a detail is open it takes the reading that changes today's behaviour least and names it as a settled line. Existing lines that begin with the detail mark stay word for word.

## Spec review round 4 — settled by the orchestrator as detail answers (2026-12-09)

Five rows (S-27 to S-31), inside Q-46, Q-47 and Q-50. They go into the spec as detail lines and nothing else in the spec body changes.

- **[DETAIL] S-27:** Reading B. Stop outcomes are checked first: a moved HEAD, a rolled-back checkpoint or an exposed credential ends the step with `stop` even when the same call also matches a usage-limit or unreachable pattern; no later route runs on such a state.
- **[DETAIL] S-28:** Reading A. The reader accepts the optional route key `label` and refuses a label that is not lower-case `[a-z0-9-]+` or that repeats within a step; this is the third and last reader change of this slice beside `on` and `count`.
- **[DETAIL] S-29:** Reading B. A `--seats` list as long as the trio's open seats keeps its present meaning and the pinned seat stays; a list as long as the declared `count` replaces every seat in the registry's seat order, the pinned seat first; any other length is refused with both lengths named.
- **[DETAIL] S-30:** A `--seats` item is `<model>` or `<endpoint>:<model>`. A bare model resolves to the one endpoint that declares it in the registry; a model declared on several endpoints is refused unless the item names the endpoint; an endpoint that does not declare the model is refused. A seat may so run on an endpoint other than `opencode-go`.
- **[DETAIL] S-31:** Reading A. The heading id is the record: a new block is headed with the model id the registry declared for the step, and the check compares that id with the block's audit-line model. No further field is written; the refutation part "recorded model disagrees with heading id" does not apply.

## Q-51 · The one line of AGENTS.md after the merge of main (#540)

asked: 2026-12-10
answer: "Die Lane darf die eine Zeile setzen"
answered_by: maintainer
status: answered
context: |
  Topic: the lane's sentence in AGENTS.md after main rewrote the Stage 2 paragraph (asked in the watch session's dialogue at 2026-12-10T23:54:31Z, per its log; relayed by the watch session to the night session).
  Intention: the paragraph names where the routes live, and nothing else in the maintainer's file changes.
  Today: the merge of origin/main conflicted in the Stage 2 paragraph of AGENTS.md; the night session took main's paragraph. The lane's version had said that Sonnet 5.5 implements and that the routes are declared in `model-registry.yaml`; main's says GLM 5.3 Flash explores and implements. Offered, verbatim from the watch session's dialogue log: "PR ohne die Zeile, Text an mich (Empfohlen)" — the lane goes to its pull request without a change to AGENTS.md, and the exact sentence is put to the maintainer to set himself; "Lane parkt, bis ich den Text setze" — the pull request waits until AGENTS.md and code agree; "Die Lane darf die eine Zeile setzen" — a one-time exception: the night session sets exactly the registry sentence, the implementing model stays as on main.
  Repository change: one line set by the orchestrator on the maintainer's word of 2026-12-11, relayed by the watch session: "(the routes are declared in `model-registry.yaml`)" after main's "and implements"; which model implements stays as on main. Nothing else in AGENTS.md differs from main. The pull request quotes this diff and is read and enqueued by the maintainer himself.
  Architecture change: none.

In the context of a maintainer-written paragraph that main rewrote, facing a choice between dropping the lane's sentence and setting it, we decided to set exactly the registry sentence and keep main's model, to keep the pointer to the routes, accepting that the maintainer reads and enqueues this pull request himself. — 2026-12-10
