---
title: "Spec — model-catalog-catch-up"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-xzjs
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, model-catalog]
class: bounded
adr_files: []
---

# Spec — model-catalog-catch-up

Bring the OpenCode Go model declarations and probe description into line with measured availability and current terms (bead `coding-harness-xzjs`). Research: `research.md`; decision: `decisions.md` Q-1.

## Problem

- Research records 410 ModelDeprecated for `mimo-v2.5` and `mimo-v2.5-pro` on 2026-11-12, and reports disabled access for several models; the declarations can therefore retain models that cannot serve this account.
- On 2026-12-05 research found both longcat spellings in the exclusions, but did not check their current catalog identity; it also found terms readings valid only until 2026-12-14 for most relevant models.
- At commit `668f989f0`, `probe` says it writes no record, although its free path writes call lines to findings and its paid path invokes `begin_call`.

## Acceptance criteria

1. When the declared OpenCode Go models `glm-5.3`, `grok-4.7`, `qwen3.8-max`, `kimi-k3`, `glm-5.2` and `deepseek-v4-pro` are re-measured, the evidence identifies the provider, model, date and result for each.
   *Refuted by:* a named model lacks an attributable fresh result.
2. When one of those models still returns access disabled, its OpenCode Go model and terms declarations are removed.
   *Refuted by:* a freshly confirmed disabled model remains in either declaration.
3. When one of those models answers or returns a failure other than confirmed disabled access, it is not removed on the basis of that failure.
   *Refuted by:* a timeout or other inconclusive failure is treated as disabled access.
4. When `mimo-v2.5` or `mimo-v2.5-pro` is confirmed deprecated by a fresh OpenCode Go measurement, its model and terms declarations are removed.
   *Refuted by:* a freshly confirmed deprecated model remains declared.
5. When a model is removed, references in OpenCode Go selection declarations and associated explanatory text do not continue to present it as selectable.
   *Refuted by:* a removed model remains selectable through a list or is described as available.
6. When the current live catalog is checked, the evidence identifies the longcat IDs it contains and whether each matching excluded ID is denied by the free rule.
   *Refuted by:* the evidence omits a matching longcat ID or an excluded matching ID is admitted.
7. When a model among `longcat-2.0`, `glm-5.3-flash`, `qwen3.8-flash`, `gpt-6-luna`, `claude-haiku-5-5` and `minimax-m3` remains declared, its terms reading is valid at verification or is re-read and recorded from its source.
   *Refuted by:* a retained model has expired terms at verification without a newly recorded reading.
8. When the compatibility probe records calls in findings, its docstring describes that recording.
   *Refuted by:* the docstring still claims no record is written or omits the findings record.

## Non-goals

- Enabling provider access, changing the model-selection architecture, or changing Z.ai declarations based on an OpenCode Go measurement.
- Removing models on ambiguous failures or changing provider terms without reading their source.
- Changing probe recording behaviour or broadening the free exclusion policy beyond the catalog check.

## Protected areas

Customer data and customer-instance content remain outside this framework change. Other providers' declarations are not inferred from OpenCode Go results.

## Definition of Done

- `make verify` green; the decision pull request includes `model-endpoints.yaml` and the changed tests and probe description.
- The pull request records dated, provider-specific measurements, catalog and terms evidence, and special-run commit; failed or inconclusive measurements remain visible and prevent an unsupported removal.
- The protected areas and non-goals are respected; the pull request closes `coding-harness-xzjs` and its last commit carries `Closes-Bead: coding-harness-xzjs`.

## Open decisions

[DETAIL] Use fresh provider-specific results for the two historically deprecated IDs as well as disabled IDs: this is reversible and avoids treating an old measurement as current. An inconclusive result is reported rather than reclassified as disabled or deprecated.
