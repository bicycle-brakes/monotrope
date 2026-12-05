---
title: "Findings — one-model-registry"
category: findings
status: draft
implementation_status: none
date: 2026-12-03
created: 2026-12-03
last_reviewed: 2026-12-03
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-03"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — one-model-registry

Stage-2 call, 2026-12-03: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1397 files, 6543 commits, 12 rules.

Stage-2 call, 2026-12-03: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1402 files, 6547 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-03

Spec fingerprint: sha256:3c2fb20c2caa72645154e8523158f2910b810a406e4fdb120fa03f590a56f346

Spec review commit: 372d69d9dd7f7d0f7327e9f68ff701c484bd3be8

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC3, AC4 ("applicable model terms record") | `openai-codex` and `claude-code-plan` carry no `modelle_terms` in `model-endpoints.yaml`; today only `opencode-go` and `glm-coding-plan` models need one (`scripts/stage2.py:1880-1887`). Reading A: a record is "applicable" only where one is required today, so Codex, Opus, Sonnet and Haiku keep running without one. Reading B: Q-3 ("every provider; a missing or expired record is refused") binds them too, so draft, spec review, phase 6 and two of the three AC6 routes are refused from the merge until the maintainer records readings. | Opus | answered — maintainer, decisions.md#Q-16 | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC3, AC4; Protected areas | The free review swarm runs on models whose terms are deliberately unread (ADR 0021, decision 3; `free_stage.hinweis` in `model-endpoints.yaml`; `free_admission_problem`, `scripts/stage2.py:2618`). Reading A: AC4 refuses every free-model call, which ends round 1 of the review loop and the free research seats. Reading B: the free-class exception survives inside the shared decision, because Protected areas preserves existing provider terms. The spec names no exception. | Opus | answered — maintainer, decisions.md#Q-17 | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC4, AC6 | The spec does not say what a verb does after admission refuses its first route. Reading A: implement moves on to Codex, then Sonnet. Reading B: it stops, as Q-3 suggests ("refusing" over "falling back silently", "a step can stand still"). Most `opencode-go` readings end on 2026-12-14, so the two readings soon differ for implement and repair. | Opus | answered — maintainer, decisions.md#Q-18 | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC9, AC12 | Five of the six research seats are open (`{endpoint: opencode-go}`), and the runner fills each with the cheapest reachable model. The review loop also picks its free and paid models from live availability and cost. AC12 is refuted when an "automatic model selector decides the step model", yet AC9 requires the cost-derived order. Reading A: the registry pins a model per seat and the automatic fill goes. Reading B: the existing selection stays and AC12 bans only new routing, in which case its refutation is already true today. | Opus | answered — maintainer, decisions.md#Q-19 | — |
| S-5 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC10 | Reading A: the runner reads its routes from the registry and the constants go, so no "runner model declaration" is left to disagree and AC10 has no case that turns it red. Reading B: the constants stay and a test compares them, which is the independent declaration AC1 forbids. The readings produce different runners and different tests. | Opus | answered — maintainer, decisions.md#Q-20 | — |
| S-6 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC4, AC6 | Z.ai leaves only implement and repair, but two other routes use it: explore for a `bounded` change or a `spike` (`GLM_FLASH`, `scripts/stage2.py:12019`) and the last draft fallback (`GLM`, `scripts/stage2.py:13878`). Reading A: the registry records these Z.ai routes unchanged, and both are refused after 2026-12-08, leaving that explore with only `--stage2-off`. Reading B: they get replacement models, which no decision names. | Opus | answered — maintainer, decisions.md#Q-21 | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("workflow step"), AC11 ("in-scope model") | Q-2 covers "all runner steps and the research swarm". `prompts/01a-interview.md`, `prompts/07-commit.md` and the by-hand table in `docs/WORKFLOW.md:677-688` name models for phases no runner verb starts. Reading A: these phases get registry entries and are checked. Reading B: they are out of scope and can drift. `docs/WORKFLOW.md` also gives two models for one phase (implement: Sonnet by hand, GLM 5.3 Flash through the runner), so the check needs to know which one the registry governs. | Opus | answered — maintainer, decisions.md#Q-22 | — |
| S-8 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("data-class allowlist") | Online research seats carry `public-web` data on `opencode-go`, whose `darf_sehen` is `[framework]`. No declared endpoint lists `public-web`, and today the allowlist is checked for private roles only (`scripts/stage2_swarm.py:509`). Reading A: the shared decision applies the allowlist to every call and refuses all online seats. Reading B: public roles keep their exemption, and AC3 does not hold for them. | Opus | answered — maintainer, decisions.md#Q-23 | — |
| S-9 | MAJOR | SPEC | base | spec.md, AC6 | "OpenCode Go" is an endpoint with 26 listed models, not a model. The spec and decisions name no model, effort, time limit or attempt count for it in implement or repair, although AC1 requires the registry to hold these values and only the maintainer may set them. They also do not say how Go gets write access: the runner's Pi calls have read tools only (`PI_TOOLS`, `scripts/stage2.py:286`), and file-writing work calls run through Claude Code or Codex. The builder would have to invent the model, its limits and its confinement. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-10 | MAJOR | SPEC | base | spec.md, AC6, AC7, AC8 | AC6 makes Codex the second route for implement, but AC7 and AC8 set its effort only for draft, review and repair. `CODEX_EFFORTS` (`scripts/stage2.py:237`) has no `implement` entry either, and Q-9 does not cover it. The builder would have to choose the value. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-11 | MAJOR | SPEC | base | spec.md, Problem (third bullet), AC6 | Repair cannot reach Z.ai today: its routes are Codex, Codex, Sonnet (`scripts/stage2.py:14282-14288`, ADR 0017). The Problem section and the "Today" line of Q-4 say it can. For repair, AC6 therefore removes nothing and instead puts OpenCode Go ahead of Codex, a change the maintainer was not shown as such when answering Q-4. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-12 | MAJOR | SPEC | base | spec.md, AC14, Definition of Done | The spec does not say which criteria go into the first pull request if the change is split. If AC6 lands in the second and that merges after 2026-12-08, implement stops: its preflight checks the Z.ai route first and refuses before the Sonnet fallback (`scripts/stage2.py:13500-13501`), leaving only `--stage2-off`. The order would be decided while building. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
