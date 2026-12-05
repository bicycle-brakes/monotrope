---
title: "Decisions — model-catalog-catch-up"
category: decisions
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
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
