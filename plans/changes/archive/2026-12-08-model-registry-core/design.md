---
title: "Design — model-registry-core"
category: design
created: 2026-12-08
status: superseded
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, model-routing]
---

# Design — model registry core

## Alternatives

- A separate human-held registry references existing provider records. It isolates workflow decisions, but requires coordinated updates with provider metadata.
- Put step routes into `model-endpoints.yaml`. It reduces file count but couples workflow decisions to provider catalog maintenance and blurs their ownership.

Chosen: the separate registry, because the interview permits the choice and its boundary is explicit. The merge decides the proposal.

## Interfaces

The registry reader gives each runner verb, research-swarm dispatcher and judge a validated route; the common admission decision receives the resolved endpoint, model, data class and current time and returns admission or a refusal before the existing leak check and dispatch. The decision preserves the `openai-codex`, `claude-code-plan`, free-review and free-research terms exceptions and the public-research allowlist exception. A refused route is announced and the next route tried; usage-limit or unreachable-provider failures also advance, while unmatched failures follow existing retry and fallback rules. On route lists, recognized failures cancel remaining attempts and skip the endpoint’s remaining routes; cost-filled stages retain per-member dropping and replacement. Diagnostics identify the refused route and reason. The three draft prompts are corrected by the orchestrator; the broader drift check is deferred to part 2.

## Data model

The maintainer-held `model-registry.yaml` holds route policies, ordered routes, effort, data class, model-call limits, attempts, retry pauses and endpoint failure patterns. Research time limits remain in `research-swarm-limits.yaml`; manual steps have no execution limits, and non-model runner limits remain in code. `model-endpoints.yaml` holds one central model list per endpoint with terms and purpose memberships, including research, review ladder, free and Flash purposes; Flash includes every admitted paid ladder model, free membership remains live suffix discovery with one shared exclusion list, and applicable exceptions remain intact. Duplicate research model fields and the spec-review block are removed as readers migrate; the deferred `flash_swarm` block remains unread. The `stage1` route set declares Sonnet for implement and repair and Haiku for explore; the schema reserves `spec_review.first_round` for the separate first-round spec-review change. The spec-review fallback reads its own purpose subgroup; `session` accepts membership in any purpose of its endpoint. The run record stores one-run seat overrides. Both limit and unreachable patterns for Codex and Claude carry a run identifier, date and matched log line beside each pattern and a log excerpt in research; empty lists are reported in research when no failure is observed.

## ADR draft

The proposed registry decision already exists as `docs/adr/0027-one-model-registry.md`. Its adoption and the six amendments are assigned to part 2 by the maintainer (decisions.md#Q-35); no second decision is proposed for this slice.

**Draft context and decision:** Model routes and admission checks are distributed across runner code and endpoint declarations (research baseline `bf52f67f702b`). A maintainer-held registry supplies workflow routes and limits; a shared admission boundary applies endpoint purpose memberships, terms and exemptions before dispatch. The separate registry is preferred to adding routes to the endpoint declaration because it keeps workflow choices distinct from provider metadata. The maintainer accepts the cost of coordinated edits and possible refusal when required terms are absent. Tests of route resolution, admission and fallbacks validate this proposal; its decision and the amendments are deferred to part 2.

## Architecture delta

```mermaid
flowchart LR
    maintainer["Person: maintainer"] --> registry["Container: model registry"]
    endpoints["Container: endpoint declarations"] --> admission["Component: shared admission"]
    registry --> runner["Component: Stage-2 runner and research swarm"]
    runner --> admission
    admission --> leak["Component: leak check and dispatch"]
```

**Added**

- A registry reader and shared admission boundary.

**Changed**

- Runner and swarm resolve routes from the registry and pass every call through shared admission.

**Removed**

- Independent hard-coded workflow route choices and duplicated admission decisions.
