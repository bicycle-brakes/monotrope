---
title: "Decisions — model-catalog-catch-up"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-xzjs
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, spec-review]
---

# Decisions — model-catalog-catch-up

Phase-1a record for `model-catalog-catch-up` (bead `coding-harness-xzjs`).

## Q-1 · Models whose access is disabled

asked: 2026-12-04
answer: "A — maintainer answered on 2026-12-04 (chat): re-measure the models with disabled access and remove those that are still disabled; changes to model-endpoints.yaml come as a pull request the maintainer merges."
answered_by: maintainer
status: answered
context: |
  Topic: declared models that the provider no longer serves to this account.
  Intention: model selection does not try models that cannot answer.
  Today: on 2026-12-05 prepare-loop measured 403 'Model access is disabled' for glm-5.3, grok-4.7, qwen3.8-max and kimi-k3; mimo-v2.5 and mimo-v2.5-pro answered 410 ModelDeprecated on 2026-11-12.
  Repository change: model-endpoints.yaml without those ids, the free-rule exclusion name checked against the catalog, the probe docstring corrected.
  Architecture change: none.

In the context of declared models that no longer answer, facing a choice between enabling them in the console and removing them, we decided to re-measure and remove those still disabled, to keep model selection on reachable models, accepting a decision pull request for model-endpoints.yaml — 2026-12-04

## Orchestrator `[DETAIL]` resolutions for round-1 spec review (S-1..S-13, 2026-12-05)

The change is `class: bounded`; the orchestrator settles these rows under WORKFLOW §4.

- **[DETAIL] S-1:** kimi-admission Q-3 ("Markieren, behalten") stands. Deprecated models (glm-5.2, mimo-v2.5, mimo-v2.5-pro) stay declared with their mark; Q-1 removes only models whose access is still disabled.
- **[DETAIL] S-2:** reading B. Every opencode-go model recorded as access-disabled is re-measured, gpt-6-luna and gpt-5.6-luna included.
- **[DETAIL] S-3:** reading A. The prepare-loop measurements of 2026-12-05 (jobs `20261205T060144Z-be26a0` and `20261205T061649Z-014d81`: 403 "Model access is disabled" for glm-5.3, grok-4.7, qwen3.8-max and kimi-k3) are the re-measurement Q-1 asked for; `research.md` records them with date and job. Models not in those runs are probed once during implementation, and the date is recorded.
- **[DETAIL] S-4:** disabled access is a 403 whose text contains "Model access is disabled"; deprecation is a 410 `ModelDeprecated`. Any other answer is inconclusive, and the model stays.
- **[DETAIL] S-5:** the measurement is taken before 2026-12-15 (S-3). A model that is removed needs no renewed terms.
- **[DETAIL] S-6:** reading B. Both free rules (`free_stage` and `online_free`) exclude both spellings.
- **[DETAIL] S-7:** the change adds every longcat-2.5 spelling of the live catalog of 2026-12-05 to both exclude lists, and criterion 6 is refuted when a test with such an id finds it admitted by either rule.
- **[DETAIL] S-8:** reading A. Only the six readings of the topic are re-read here. The 2026-12-14 end of the other readings becomes its own bead.
- **[DETAIL] S-9:** reading A. longcat-2.0 is not declared; its terms record lapses.
- **[DETAIL] S-10:** reading A. Criterion 7 covers opencode-go records only; the Z.ai subscription ends on 2026-12-08 (bead `coding-harness-364q`).
- **[DETAIL] S-11:** criterion 7 is measured by a test: each re-read record carries the re-read date and an end date after 2026-12-14.
- **[DETAIL] S-12:** if a re-read finds changed terms (longer retention, training used, or the model no longer listed), the implementer keeps the old record, and the lane stops for the maintainer.
- **[DETAIL] S-13:** reading A. Only present-tense text changes; dated measurement records and quoted sources stay.

## Orchestrator `[DETAIL]` resolutions for round-2 spec review (S-14..S-20, 2026-12-05)

- **[DETAIL] S-14:** the round-1 answer to S-2 is revised to reading A. gpt-6-luna and gpt-5.6-luna keep their dated skips and are not measured in this change; their re-measurement is a named limit.
- **[DETAIL] S-15:** a retained model keeps its records unchanged; only a removal changes the yaml. A 410, a timeout or any other answer keeps the model as it stands.
- **[DETAIL] S-16:** `research.md` now quotes the measured lines of 2026-12-05 with both job ids ("Measurement of 2026-12-05"). That section is the evidence, not the job logs. It also shows 403 "Model access is disabled" for deepseek-v4-pro, hy3 and hy4-preview; these are removed under Q-1 as well. hy4-flash-free and kimi-k2.7-code answered 400 "isn't included in OpenCode Go": the provider no longer offers them, so they are removed too, and the pull request names this extension of Q-1 for the maintainer's merge decision.
- **[DETAIL] S-17:** the implementer reads the live catalog on the implementation day and records its longcat-2.5 ids with the date in `research.md`. If the catalog cannot be read, both known spellings stay excluded, and the gap is a named limit.
- **[DETAIL] S-18:** criterion 4 keeps glm-5.2, mimo-v2.5 and mimo-v2.5-pro with their marks unchanged; "refreshed" is dropped.
- **[DETAIL] S-19:** criterion 5 covers only undated present-tense text; dated sentences and quoted sources stay and do not refute it.
- **[DETAIL] S-20:** criterion 9 is dropped; criterion 2 already requires that a removed model keeps no terms record.

## Q-2 · Ambiguity S-22 (round 3): a special run

asked: 2026-12-05
answer: "Ja — maintainer answered on 2026-12-06 (chat): reading A. No special run; the recorded 2026-12-05 measurement in research.md is the evidence, and the Definition-of-Done line asking for a special-run commit goes."
answered_by: maintainer
status: answered
context: |
  Topic: whether the change measures the models again.
  Intention: no paid run without need.
  Today: research.md records the 2026-12-05 measurement with both job ids.
  Repository change: the Definition of Done loses its special-run line.
  Architecture change: none.

In the context of a recorded measurement, facing a choice between a paid probe and the record, we decided on the record, to avoid a paid run — 2026-12-06

## Q-3 · Ambiguity S-21 (round 3): hy4-flash-free

asked: 2026-12-05
answer: "B — maintainer answered on 2026-12-06 (chat), against the recommendation: hy4-flash-free goes into both free-model exclude lists (free_stage and online_free), so the free rules never admit it again."
answered_by: maintainer
status: answered
context: |
  Topic: a free catalog model the provider no longer includes in OpenCode Go.
  Intention: no run starts on a model that answers 400.
  Today: hy4-flash-free has no declaration; both free rules admit every fresh catalog id ending in -free that no exclude list names.
  Repository change: hy4-flash-free in both exclude lists of model-endpoints.yaml.
  Architecture change: none.

In the context of a round-3 ambiguity of model-catalog-catch-up, facing the reading the maintainer chose, we decided as answered above — 2026-12-06

## Q-4 · Ambiguity S-23 (round 3): longcat spellings

asked: 2026-12-05
answer: "Ja — maintainer answered on 2026-12-06 (chat): reading A. Both spellings (longcat-2.5-free and longcat-2.5-preview-free) go into both free rules, whatever the catalog shows, as the round-1 answer S-6 says."
answered_by: maintainer
status: answered
context: |
  Topic: the longcat exclusions of the two free rules.
  Intention: no spelling drift between the two rules.
  Today: online_free lacks longcat-2.5-preview-free.
  Repository change: both spellings in both exclude lists.
  Architecture change: none.

In the context of a round-3 ambiguity of model-catalog-catch-up, facing the reading the maintainer chose, we decided as answered above — 2026-12-06
