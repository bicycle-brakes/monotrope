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
