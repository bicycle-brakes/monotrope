---
title: "Research — model-registry-core"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
class: architectural
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# model registry core — Research

This change re-slices `plans/changes/one-model-registry/` (part 1). That change ran four spec-review rounds; the runner allows no fifth, and the answers to round four's readings change the spec, so the change is re-sliced into this folder with a fresh spec (orchestrator, 2026-12-08). Phase 1 ran there: its research swarm runs, its research and its decisions are the basis here.

- Research: `plans/changes/one-model-registry/research.md` (four swarm runs of 2026-12-02, run `15b5502a` complete).
- Decisions: every answered record of `plans/changes/one-model-registry/decisions.md`, carried over unchanged into this folder's `decisions.md` (Q-1 to Q-45; Q-34 moved criterion 23 to coding-harness-zypf, Q-35 split part 2 off to coding-harness-1nuy, Q-37 to Q-45 answer round four).
- Held inputs already on this branch: `model-registry.yaml` and its `provenance.yaml` entry (commits `9f71b42a5`, `ee3d6aee0`).
- Added on 2026-12-08 by other changes: the spec review's first-round model and its reviewer roles are declared in the registry (coding-harness-1ajx, flash-spec-round Q-9); the kit lets each repository choose its models (kit-into-instance Q-4, Q-13).

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-wq1m)

> Class: architectural (amends the stage-2 routing ADRs 0007, 0011, 0016, 0017, 0020, 0021; touches model-endpoints.yaml, which is human-held; decision PR, the maintainer merges). Phase 1 through the research swarm once coding-harness-4tr4 has unblocked it.
>
> Maintainer, 2026-10-31 ~13:45 UTC: every model choice for every phase is to be governed centrally from now on, and other providers must be selectable too.
>
> Today (measured on origin/main, 2026-10-31): the routes are Python constants in scripts/stage2.py lines ~186-200 (GLM_FLASH, GLM, HAIKU, SONNET, CODEX, OPUS as endpoint/model/effort tuples) and fallback orders in the verbs; the phase prompts (prompts/02a, 02b, 03, 04, 06) name their models in prose; model-endpoints.yaml declares endpoints, data classes, terms and the review ladder, but not which model a phase uses; the research judge (scripts/stage2_research_judge.py) and the kit probe (scripts/kit/probe.py) carry their own ids; effort per verb lives partly in the runner and partly in session memory. Changing the implement model or adding a provider therefore means editing code, prompts and docs in step.
>
> What a design must settle (phase 1 and the interview): one record per phase/verb (primary model, fallbacks in order, effort, data class) that the runner, the prompts' Model lines and the docs are generated from or checked against; how a new provider is added (endpoint, transport such as Pi/Codex/Claude Code/HTTP, data-terms reading, leak-check data class) without code change; how the existing admission rules (allowlist by data class, terms expiry ADR 0022, leak check before every call) apply unchanged to every provider; who may change a phase's model (maintainer decision vs agent within declared bounds); a gate that refuses drift between the record and the runner. The OpenCode Go access point (coding-harness-4tr4) is the first slice and must fit this registry.
