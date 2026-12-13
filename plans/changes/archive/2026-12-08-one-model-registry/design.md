---
title: "Design — one-model-registry"
category: design
created: 2026-12-03
status: superseded
implementation_status: none
date: 2026-12-03
last_reviewed: 2026-12-03
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-03"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, model-routing]
---

# Design — one model registry

## Alternatives

- A separate human-held registry references existing provider records. It isolates workflow decisions, but requires coordinated updates with provider metadata.
- Put step routes into `model-endpoints.yaml`. It reduces file count but couples workflow decisions to provider catalog maintenance and blurs their ownership.

Chosen: the separate registry, because the interview permits the choice and its boundary is explicit. The merge decides the proposal.

## Interfaces

The registry reader gives each runner verb, research-swarm dispatcher and judge a validated route; the common admission decision receives the resolved endpoint, model, data class and current time and returns admission or a refusal before the existing leak check and dispatch. The decision preserves the `openai-codex`, `claude-code-plan`, free-review and free-research terms exceptions and the public-research allowlist exception. A refused route is announced and the next route tried; usage-limit or unreachable-provider failures also advance, while unmatched failures follow existing retry and fallback rules. Endpoint-specific exit-status and output patterns identify limit and unreachable failures. Diagnostics identify the refused route and reason. Prompts and current workflow documentation are checked against the same declarations, not generated.

## Data model

`model-registry.yaml`, written only by maintainer decision, holds a schema version and a record per workflow step or named swarm role, including primary and ordered fallback route, endpoint, model, transport, effort, data class, timeout and attempts where applicable; manual phases have neither, and research-seat limits remain in `research-swarm-limits.yaml`. Cost-filled research and review membership remain derived from the endpoint’s admitted candidates and availability under the registry policy; the registry does not freeze their output. Manual phases and agent frontmatter models are declared and checked, though manual use cannot be enforced. A `--seats` override is recorded for one run and only admits registry models with read, valid terms. Catalog-sync maintains model-bearing probe exemptions and their cap in the catalog pull request. The kit supplies a skeleton that each receiving repository fills; its manifest and empty-repository probe consume that local registry without fixed model or home-path values. `model-endpoints.yaml` remains the authority for endpoints, allowed data classes, model exclusions, terms and expiry; `provenance.yaml` maps the new path to `human-decided`. The legacy `flash_swarm` list is removed. Missing, malformed or conflicting declarations fail closed.

## ADR draft

The proposed decision is in `docs/adr/0027-one-model-registry.md`; it amends the six routing ADRs listed in the spec. Its acceptance is the decision pull request's merge.

## Architecture delta

```mermaid
flowchart LR
    maintainer["Person: maintainer"] --> registry["Container: model registry"]
    endpoints["Container: endpoint declarations"] --> admission["Component: shared admission"]
    registry --> runner["Component: Stage-2 runner and research swarm"]
    runner --> admission
    admission --> leak["Component: leak check and dispatch"]
    registry --> checks["Component: drift checks"]
```

**Added**

- A human-held route registry and blocking drift checks.

**Changed**

- Runner and swarm resolve routes from the registry and pass every call through shared admission.

**Removed**

- Independent hard-coded workflow route choices and duplicated admission decisions.
