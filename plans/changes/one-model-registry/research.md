---
title: "Research — one-model-registry"
status: draft
implementation_status: none
date: 2026-12-02
last_reviewed: 2026-12-02
updated: 2026-12-02
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: human-written
tags: [research]
class: architectural
neighbours: []
---

# one model registry — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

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

## Maintainer decisions already recorded in bead notes (2026-11-30)

- **Governance:** Only the maintainer changes a workflow step's model, via a pull request to a human-held registry file (`provenance.yaml`); agents only propose. The registry format should be clean and structured so a future graphical UI can read and write it (UI itself is out of scope for this slice).
- **Per-step schema:** One entry per workflow step declares primary model, ordered fallbacks, effort, route/harness (Pi, Codex, Claude Code, …), time limit, and attempt count. Provider metadata (data class, endpoints, data terms, `valid_until`) stays with the provider record.
- **Independence:** `coding-harness-wq1m` stands alone and does not wait for `coding-harness-twvx` (central config); it defines its own file and reader now, which `twvx` can later adopt as a section.
- **Folded beads (`coding-harness-363r.3`, `coding-harness-363r.4`, `9ycy`, `aygo`, `ylu`):** Pi on OpenCode Go is the first new provider entry for work verbs; Z.ai is retired for `implement` and `repair`; Codex is selectable as a fallback for `implement`; a model's `valid_until` governs every use, fallbacks included.
- **Related follow-ups:** `coding-harness-atxy` (central model state / missing live catalog model skipped with notice) and `coding-harness-k0ub` (per-project opt-out/opt-in model choice) should build on this registry, not beside it.
