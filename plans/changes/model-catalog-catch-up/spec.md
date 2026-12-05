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

1. When the OpenCode Go models `glm-5.3`, `grok-4.7`, `qwen3.8-max`, `kimi-k3`, `deepseek-v4-pro`, `gpt-6-luna` and `gpt-5.6-luna` are assessed, dated evidence identifies the provider, model and result for each, using the 2026-12-05 prepare-loop jobs `20261205T060144Z-be26a0` and `20261205T061649Z-014d81` for the first four and one measurement before 2026-12-15 for each remaining model.
   *Refuted by:* a named model lacks attributable evidence or an outstanding measurement is taken after the deadline.
2. When one of those models returns HTTP 403 with text containing `Model access is disabled`, its OpenCode Go model and terms declarations are removed.
   *Refuted by:* a model with that result remains in either declaration.
3. When one of those models answers or returns any result other than that specified 403, it is retained on that evidence.
   *Refuted by:* a timeout, 410 `ModelDeprecated`, or another inconclusive result causes removal.
4. While `glm-5.2`, `mimo-v2.5` and `mimo-v2.5-pro` remain declared, their existing unreachable marks are retained and refreshed if evidence warrants it.
   *Refuted by:* one is removed or its unreachable mark is lost.
5. When a model is removed, OpenCode Go selection declarations and present-tense explanatory text no longer present it as selectable.
   *Refuted by:* a removed model remains selectable or present-tense text describes it as available.
6. When the 2026-12-05 live catalog's `longcat-2.5` spellings are assessed, both `free_stage` and `online_free` exclude every such spelling, including `longcat-2.5-free` and `longcat-2.5-preview-free`.
   *Refuted by:* either rule admits a matching catalog ID or either named spelling.
7. When an OpenCode Go model among `glm-5.3-flash`, `qwen3.8-flash`, `gpt-6-luna`, `claude-haiku-5-5` and `minimax-m3` remains declared, its source is re-read and its record carries the reading date and a validity end after 2026-12-14.
   *Refuted by:* a retained model lacks a sourced re-reading, reading date, or end date after 2026-12-14.
8. When a terms re-reading finds longer retention, training use, or a model absent from the source, the old record is kept and implementation stops for the maintainer.
   *Refuted by:* the changed terms are accepted or the model is dropped without the maintainer's decision.
9. When a model is removed, its terms need not be re-read for this change.
   *Refuted by:* completion requires renewing terms for a removed model.
10. When the compatibility probe records calls in findings, its docstring describes that recording.
    *Refuted by:* the docstring claims no record is written or omits the findings record.

## Non-goals

- Enabling provider access, changing selection architecture or applying OpenCode Go results to Z.ai.
- Re-reading other models' terms, including the lapsed `longcat-2.0` record; the other 2026-12-14 expiries are separate follow-up work.
- Changing probe recording behaviour or rewriting dated measurement history and quoted sources.

## Protected areas

Customer data and customer-instance content remain outside this framework change. Other providers' declarations are not inferred from OpenCode Go results.

## Definition of Done

- `make verify` green; the decision pull request includes `model-endpoints.yaml` and the changed tests and probe description.
- The pull request records dated, provider-specific measurements, catalog and terms evidence, and special-run commit; failed or inconclusive measurements remain visible and prevent an unsupported removal.
- The protected areas and non-goals are respected; the pull request closes `coding-harness-xzjs` and its last commit carries `Closes-Bead: coding-harness-xzjs`.

## Open decisions

None open. The reversible interpretations of the review findings and their reasons are recorded in `decisions.md`, round 1; the existing decision to keep the three marked models remains in force.
