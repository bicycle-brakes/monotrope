---
title: "Decisions — model-registry-admission"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions, interview]
---

# Decisions — model-registry-admission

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

This folder is the first of the two slices named in "Re-slice along the 800-line border" above. Every record and detail above stays in force; the criterion numbers they cite are those of `plans/changes/model-registry-core/spec.md`.

**In this change** — nothing a verb does changes its route:

- `scripts/model_registry.py` (new): reads and validates `model-registry.yaml` completely — steps, the `stage1` route set, availability probes, research-swarm roles and seats, manual phases, agents, failure patterns — and refuses a missing or malformed record by name. It resolves a step, role or seat to its declared routes; no caller uses the result yet.
- `scripts/model_admission.py` (new): the one admission decision for a call — endpoint, data class, purpose membership, exclusion, terms reading and expiry, the free-class and public-web exemptions — fail closed. The existing admission checks of the runner and its modules call it instead of keeping their own logic; their callers and their refusal texts stay as they are.
- The readers of `model-endpoints.yaml` derive the purpose sets (research, review ladder, Flash, spec-review fallback, free) from the one central list and the one shared exclusion and include list; no code reads `modelle`, `flash_swarm`, `research_swarm.online_free` or the `spec_review` fallback model as a membership list any more.
- The blocking test that compares every `.claude/agents/` model with the registry.
- The former criteria this slice proves (model-registry-core numbering): 2, 3 (every existing admission path goes through the shared decision), 4, 5, 9, 21, 24, 26, 27 and 28.

**Not in this change** (the second slice, `model-registry-routes`): a verb, swarm role or seat taking its route, effort, limits, attempts or pauses from the registry; fallback order; the skip of later routes after a recognized limit or unreachable failure; the notice on a refused route; the one-run seat override. Former criteria 1, 6, 7, 8, 15, 16, 17, 18, 19, 22. The runner's constants stay in use until then, and a test of this change states that the registry's values equal them, so the second slice starts from a proven equality.

**Held inputs** are on this branch already (commits 32a7ec894 and 914ce6392 of the branch this one starts from). Before the first draft the orchestrator settles the evidence of the `opencode-go` failure pattern (criterion 28).

- **[DETAIL] S-1:** the 800-line count of Q-44 applies to this slice alone; if its implementation exceeds it, the excess is named in the pull request and not split again.
- **[DETAIL] S-2:** the obsolete entries of `model-endpoints.yaml` stay during the implement attempt and are removed by the orchestrator in a held edit after the accepted attempt, except `flash_swarm` (Q-41, part 2).

- **[DETAIL] S-3:** this change writes no new ADR file. Its decision — one shared admission boundary in front of every model call — is recorded in `docs/adr/0027-one-model-registry.md`, the registry's one ADR, which lies on this branch already; the draft amends that file and names it under `adr_files`. A first draft (2026-12-08, three attempts) was rejected by the runner because it added `docs/adr/0028-model-admission-boundary.md` beside it; 0028 is the kit change's number.
- **[DETAIL] S-4:** the two superseded folders are archived on this branch as `plans/changes/archive/2026-12-08-one-model-registry` and `plans/changes/archive/2026-12-08-model-registry-core` (2026-12-08). They will not be built, and as active folders one of them claimed ADR 0027 beside this change, which the interview-minimums gate refuses in one diff. Their plans' unwritten ledger entries now read "not a test — re-sliced"; their records are otherwise unchanged. Paths in the records above that name `plans/changes/one-model-registry/` or `plans/changes/model-registry-core/` mean these archived folders.

## Spec review round 1 of this slice — settled by the orchestrator (2026-12-08)

Thirteen rows (S-5 to S-17). Where a row offers readings, the one that keeps today's behaviour or fails closed (Q-3) is taken. The redraft writes each answer into the criteria it names.

- **[DETAIL] S-5:** a registry failure pattern is matched without regard to case, like the runner's `_RATE_LIMITED` today. The parity test of criterion 20 feeds both sides sample lines (`429 Too Many Requests`, `Rate limit`, `Unavailable`) and compares the verdicts, not the pattern text.
- **[DETAIL] S-6 (MAJOR, settled here and in the plan):** a route is malformed when it lacks `endpoint`, `model`, `effort`, `timeout_seconds` or `attempts`; carries a key outside `endpoint`, `model`, `effort`, `timeout_seconds`, `attempts`, `when`, `retry_pause_seconds`; has an `effort` outside null, `low`, `medium`, `high`, `xhigh`, `max`; has `attempts` that is not a whole number of at least 1, a `timeout_seconds` that is neither null nor a positive whole number, or a `retry_pause_seconds` below zero; is any route after the first without a non-empty `when`; or names an endpoint or model that `model-endpoints.yaml` does not declare. A policy record (`review_loop`, seats) is malformed when it lacks `policy` or `endpoint`, carries another key than `policy`, `endpoint`, `preferred`, or names an undeclared endpoint or model. An agent entry is a non-empty string naming a declared model. Each kind gets one planted refuting input per rule.
- **[DETAIL] S-7:** `spec_review.first_round` is reserved and opaque in this slice: absent is fine, a mapping of any content loads, anything that is not a mapping is refused. Its validation belongs to bead `coding-harness-1ajx`.
- **[DETAIL] S-8 (MAJOR, settled here and in the plan):** both files are in scope. `scripts/stage2_research_run.py` takes the free-class exemption and the substitute admission from `model_admission.py` and decides neither itself; `scripts/research_capture.py` reads paid and free membership through the purpose-subgroup reader, not `opencode-go.modelle`. Criterion 4's file list and criterion 14's callers grow by these two.
- **[DETAIL] S-9:** one fixed check order in the shared decision; every single-fault refusal keeps today's text, proved by one test per fault and caller. A multi-fault input gets the first refusal of the fixed order, which the spec names; such wording may change.
- **[DETAIL] S-10:** records marked `uebersprungen` stay declared members for reporting and refusal; they are taken out of selection only. The terms check refuses them with today's text, and `review-loop` keeps listing them under "paid models skipped:".
- **[DETAIL] S-11:** a stated residency binds every call, framework and public-web alike, as the availability probe does today; the launch check gains that refusal. Public-web clearance does not require `public-web` in `darf_sehen`: the public-web exemption of criterion 9 stays, public-web exclusions still apply.
- **[DETAIL] S-12:** the boundary fails closed. An endpoint without a named terms, subscription or no-terms rule is refused for every call until the spec names its rule; criterion 7's two endpoints are the complete list of exemptions. No script calls `anthropic-api` or `bedrock-claude` today (grep of `scripts/`, 2026-12-08), so nothing in use is refused.
- **[DETAIL] S-13 (MAJOR, settled here and in the plan):** only the endpoint `opencode-go` builds membership from `purposes`. On an `opencode-go` record a missing `purposes` key, an empty list, a value that is not a list, or a name outside `research`, `review_ladder`, `flash`, `spec_review_fallback` is refused when a purpose reader reads the declaration, naming record and value. `purposes` on any other endpoint's record is refused the same way.
- **[DETAIL] S-14:** only the readers that derive Go purpose subgroups refuse a mismatch of `flash` and `review_ladder` — the review loop and its preparation, research, the spec-review fallback and session. A Codex or Claude verb that never reads those subgroups still runs.
- **[DETAIL] S-15:** when the `opencode-go` entry has no `availability_preflight` block, the unprepared run uses three, the runner's constant; the parity test of criterion 20 pins that value, and criterion 16's refuting input is a declaration with the block removed.
- **[DETAIL] S-16:** the parity test compares every registry value that has a runner counterpart, including `attempts`, `data_class`, `explore.by_class` against `SWARM_CLASSES`, seat `policy` and `preferred` against `repository_seats`, and the `stage1` set. A `when` text is descriptive and compared only for presence.
- **[DETAIL] S-17:** the failure-pattern entry gains required evidence fields instead of comments: `{pattern, exit_status?, evidence: {run, date, line}}`. A bare string is no longer accepted. Each pattern carries its own evidence, so two patterns under one endpoint stay apart; a planted entry without `evidence.date` is refused.

## Spec review round 2 of this slice — settled by the orchestrator (2026-12-08)

Six rows (S-18 to S-23). One round remains after this redraft; after it only detail lines.

- **[DETAIL] S-18 (BLOCKER, settled here and in the plan):** the evidence mapping of S-17 is a held input, written by the orchestrator before the attempt: the `opencode-go` pattern in `model-registry.yaml` is now `{pattern, evidence: {change, round, model, date, time, line}}` (this commit). The Definition of Done names this held edit beside the later `model-endpoints.yaml` cleanup; the maintainer approves both at the merge. No code read the failure patterns before this edit (grep of `scripts/` and `tests/`, 2026-12-08).
- **[DETAIL] S-19:** reading B. `data_class` is a step-level key, required on every step, on `stage1`, on every research role and seat, and on `review_loop`; `reviewer_timeout_seconds` is a step-level key allowed on `review_loop` only and required there. Any other key outside the record's closed set is refused, so a planted `reviewer_timout_seconds` is refused.
- **[DETAIL] S-20 (MAJOR, settled here and in the plan):** (1) a research role requires exactly `data_class`, `endpoint`, `model`, `effort`, with the route's effort values and declared endpoint and model; (2) `data_class` must name a key of `datenklassen` in `model-endpoints.yaml`; (3) `availability_probes` has exactly `paid` and `free`, each with exactly `timeout_seconds` and `retry_timeout_seconds`, positive whole numbers, retry not below the first; (4) `explore.by_class` names exactly the four classes `spike`, `bounded`, `feature`, `architectural`, each with a target that is a step name of the registry or `research_swarm`; (5) a `manual` entry has exactly `phase` and `model`, both non-empty strings, and no time limit or attempt count; (6) a `failure_patterns` key must be a declared endpoint, and `limit_or_unreachable` is its only sub-key. Each rule gets one planted refuting input.
- **[DETAIL] S-21:** reading B. `evidence` carries either `run` or all three of `change`, `round`, `model`, plus `date` and `line`; `date` is an ISO date (`YYYY-MM-DD`); an optional `time` holds free text. The committed entry uses `change`, `round`, `model`.
- **[DETAIL] S-22:** reading B. At load, a route's model on `opencode-go` is declared when it is a key of `opencode-go.modelle_terms`, whatever its purposes, skip mark or expiry; purpose membership, skips and terms are the admission decision's work at call time. The registry therefore keeps loading when a reading expires.
- **[DETAIL] S-23:** reading A. The checks a caller keeps (role and its data class, launcher, Opus-only roles, online seats on `opencode-go`, the `-free` suffix, the frozen free selection) run before the shared decision. Single-fault refusals keep today's text; a multi-fault input may get another first refusal, as S-9 allows, and the spec names the order.

## Spec review round 3 (the last) of this slice — detail lines only (orchestrator, 2026-12-08)

Seven rows (S-24 to S-30), six `[AMBIGUITY]` and one MINOR; each is answered by a `[DETAIL]` line in the spec's "Open decisions" section and no other change of the spec body. No redraft follows. Where a row offers readings, the one under which the committed registry loads and a planted fault is refused is taken.

- **[DETAIL] S-24:** `steps.explore` is a class dispatch, not a route step: it carries exactly `by_class` and needs no `data_class`; any other key on it (a planted `data_class` or `routes`) is refused.
- **[DETAIL] S-25:** values are normalised as `yaml.safe_load` gives them: `phase` may be a string or a whole number and is read as text; `date` may be a YAML date or a `YYYY-MM-DD` string; `round` is a positive whole number. A malformed manual entry is one that lacks `phase` or `model`, has an empty one, or carries another key.
- **[DETAIL] S-26:** the remaining mappings are closed too: a route step holds exactly `data_class` and a non-empty `routes` list (`spec_review` may also hold `first_round`); `reviewer_timeout_seconds` is refused on a route step; step names and `stage1` names are the committed ones; the top level holds exactly `schema_version` and the eight sections. An unknown step, key or top-level name is refused.
- **[DETAIL] S-27:** an agent model is declared when `claude-code-plan` lists it, the endpoint that runs `.claude/agents/`; a model only another endpoint declares is refused.
- **[DETAIL] S-28:** `policy` takes the one value `cost_filled`; `preferred`, when present, is a list of mappings with exactly `endpoint` and `model`, both declared; a bare string or an item with another key is refused.
- **[DETAIL] S-29:** reading B: after this slice no code reads `opencode-go.modelle` in any form, including the structural check of `entry_problem`, which reads `modelle_terms` for that endpoint. One test runs the Go paths (`review-loop`, `prepare-loop`, research, session) against a declaration without the key.
- **[DETAIL] S-30:** the standing check is the evidence mapping in the registry; the excerpt in this change's `research.md` and the report of the two empty endpoints are checked once, at phase 6, and no standing test reads a change folder. A later pattern is admitted on its evidence mapping in its decision pull request.

Amendment to S-25 (orchestrator, 2026-12-09, phase-6 rows F-2 of the second and third verdict): `phase` is a non-empty string, as criterion 2 and S-20 (5) say, and a whole number is refused. S-25 let a whole number through only because the committed registry held `phase: 5`, `6` and `7` and the attempt could not edit that held file; the orchestrator has since quoted them (commit c8ccf070b), so the reason is gone and the contradiction with criterion 2 ends on the criterion's side. The `date` and `round` parts of S-25 stand.

## Loop round 4 — notes by the orchestrator (2026-12-09)

- **L4-4 (reading of spec detail S-22, which stays as written):** S-22's "limiting include … with its separate list" is superseded by criterion 14: no code reads `research_swarm.online_free`, and the block is removed. The research swarm takes the shared `free_stage` rule, whose `include` adds and whose `exclude` removes; narrowing the free seats to a named set is done per run with `--seats` (second slice, bead coding-harness-psfl).
- **L4-1, L4-2, L4-3 (rejected here, carried to the second slice):** the `flash` tag is an equality check and not a selector; the Flash size has a declared value for prepared runs and a constant for unprepared ones; the research swarm checks the free rule against the literals `opencode-go` and `-free`. All three are settings the second slice moves into the registry; they are noted on bead coding-harness-psfl.

## Q-50 · ADR 0027 travels with the first slice

asked: 2026-12-09
answer: "Ja, bleibt in Scheibe 1"
answered_by: maintainer
status: answered
context: |
  Topic: which pull request carries ADR 0027.
  Intention: the placement the maintainer gave on 2026-12-07 (Q-35: ADR 0027 in part 2) and the file's actual place agree.
  Today: orchestrator details S-3/S-4 moved the ADR into this slice; loop row L2-1 reported the contradiction with Q-35. The ADR's status line says which decisions take effect with which slice. Offered: it stays in the first slice (the orchestrator's recommendation); it moves back into part 2.
  Repository change: none; ADR 0027 stays in this pull request, which is a decision pull request the maintainer merges.
  Architecture change: none beyond ADR 0027 itself.

In the context of an ADR whose first three decisions this slice already builds on, facing a choice between keeping it here and moving it to part 2, we decided that ADR 0027 travels with the first slice, to keep the reader, the admission boundary and their decision record in one pull request, accepting that decision 4 is recorded before the slices that carry it out. This supersedes the placement in Q-35. — 2026-12-09
