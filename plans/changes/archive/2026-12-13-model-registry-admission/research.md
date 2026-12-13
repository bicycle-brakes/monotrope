---
title: "Research — model-registry-admission"
status: accepted
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
class: architectural
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# model registry admission — Research

This change is the first slice of `plans/changes/archive/2026-12-08-model-registry-core/`, which itself re-sliced `plans/changes/archive/2026-12-08-one-model-registry/` (part 1). An implement attempt there stopped twice on 2026-12-08: the part is too large for one attempt, and the folder has used its four spec-review rounds (its decisions.md, "Re-slice along the 800-line border"). Phase 1 ran in the first folder and is not repeated here (orchestrator, 2026-12-08).

- Research: `plans/changes/archive/2026-12-08-one-model-registry/research.md` (four swarm runs of 2026-12-02, run `15b5502a` complete) and the evidence search for failure patterns in `plans/changes/archive/2026-12-08-model-registry-core/research.md`.
- Decisions: every answered record and detail of `plans/changes/archive/2026-12-08-model-registry-core/decisions.md`, carried into this folder's `decisions.md`, with the slice of this change at its end.
- Held inputs already on this branch: `model-registry.yaml` with its `provenance.yaml` entry, and the central model list with purposes in `model-endpoints.yaml` (commits `9f71b42a5`, `ee3d6aee0`, `32a7ec894`, `914ce6392`).
- The second slice, `model-registry-routes`, follows this one; part 2 (bead `coding-harness-1nuy`) follows both.

## Topic (bead coding-harness-wq1m)

> Class: architectural (amends the stage-2 routing ADRs 0007, 0011, 0016, 0017, 0020, 0021; touches model-endpoints.yaml, which is human-held; decision PR, the maintainer merges). Phase 1 through the research swarm once coding-harness-4tr4 has unblocked it.
>
> Maintainer, 2026-10-31 ~13:45 UTC: every model choice for every phase is to be governed centrally from now on, and other providers must be selectable too.
>
> Today (measured on origin/main, 2026-10-31): the routes are Python constants in scripts/stage2.py lines ~186-200 (GLM_FLASH, GLM, HAIKU, SONNET, CODEX, OPUS as endpoint/model/effort tuples) and fallback orders in the verbs; the phase prompts (prompts/02a, 02b, 03, 04, 06) name their models in prose; model-endpoints.yaml declares endpoints, data classes, terms and the review ladder, but not which model a phase uses; the research judge (scripts/stage2_research_judge.py) and the kit probe (scripts/kit/probe.py) carry their own ids; effort per verb lives partly in the runner and partly in session memory. Changing the implement model or adding a provider therefore means editing code, prompts and docs in step.
>
> What a design must settle (phase 1 and the interview): one record per phase/verb (primary model, fallbacks in order, effort, data class) that the runner, the prompts' Model lines and the docs are generated from or checked against; how a new provider is added (endpoint, transport such as Pi/Codex/Claude Code/HTTP, data-terms reading, leak-check data class) without code change; how the existing admission rules (allowlist by data class, terms expiry ADR 0022, leak check before every call) apply unchanged to every provider; who may change a phase's model (maintainer decision vs agent within declared bounds); a gate that refuses drift between the record and the runner. The OpenCode Go access point (coding-harness-4tr4) is the first slice and must fit this registry.

## Evidence for the `opencode-go` failure pattern (orchestrator, 2026-12-08; criterion 19)

The registry declares one pattern for `opencode-go`, the runner's `_RATE_LIMITED` expression. Its observed failure, copied from `plans/changes/archive/2026-11-06-free-member-rate-limit/research.md` (bead `coding-harness-pj98`):

> Measured 2026-10-24 about 02:40–02:50 UTC on change review-verdict-validated: `prepare-loop` selected `longcat-2.5-preview-free` (its static probe passed), and `review-loop` round 1 failed twice with `pi call failed: exit 1 (429: Upstream request failed: Endpoint is unavailable.)`.

The line matches the pattern twice (`429` and `unavailable`). No run identifier was recorded then; the registry names the change, the round and the model instead. For `openai-codex` and `claude-code-plan` no failure with a retained log line was found; their lists stay empty (`plans/changes/archive/2026-12-08-model-registry-core/research.md`, "Limit and unreachable-failure evidence for Codex and Claude").

