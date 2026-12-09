---
title: "Design — model-registry-routes"
category: design
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-psfl
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, model-routing]
---

# Design — model registry routes

The existing validated registry supplies route configuration; the runner remains responsible for execution, admission, leak checks and recording.

## Alternatives

- Resolve the registry at each existing call boundary and pass resolved settings into the existing dispatchers. This preserves current call boundaries and makes each one accountable, but migration must cover every caller.
- Add a new routing service between all callers and providers. This centralizes dispatch but adds an operational component and contradicts the maintainer's fixed-file decision.

Chosen: resolve through the existing registry reader and execution paths; the merge decides this proposal.

## Interfaces

The runner and swarm components receive validated route records from `scripts/model_registry.py`; dispatchers apply shared admission and the existing leak check before provider calls. Research preparation passes one-run seat overrides to the run identity line in the slim swarm envelope; research call limits continue to come from `research-swarm-limits.yaml`.

## Data model

Each new spec-review block records the model declared at call time; research run identity lines durably record seat overrides. `model-registry.yaml` remains maintainer-held and declares ordered routes, closed `on` events, trio counts and pinned seats, route labels, call settings, roles and failure patterns; the existing research run record stores a selected override for that run.

## ADR draft

The proposed decision is to have existing runner and research components resolve route policies and model-call settings from the validated, maintainer-held registry while retaining the existing admission and leak-check boundaries. The alternative of an automatic routing service adds operational machinery and conflicts with the fixed-file decision. Consequences are one maintained source for routes and migration and tests for each call path. The registry decision is drafted in `docs/adr/0027-one-model-registry.md`; this slice explicitly excludes a new ADR file (decisions.md, slice detail S-2).

The shared pure fallback decision module evaluates the declared routes and latest event, renders event descriptions, and advances to another endpoint after a refusal or recognized limit. The registry reader rejects unknown events and invalid role declarations for the affected step before dispatch. Terminal outcomes produce `stop`; non-zero exits alone are matched against failure patterns. The same function selects repeats; the verb applies their pause. During migration the reader accepts legacy `when` alone with a notice and rejects `when` together with `on`. A trio without a declared count temporarily uses the existing endpoint layout with a notice; a declared count takes precedence (decisions.md Q-48). A one-run override may replace any seat, including a pinned seat; admission resolves each model to its declaring endpoint and rejects absent or ambiguous declarations unless an endpoint is named (decisions.md Q-50).

## Architecture delta

```mermaid
flowchart LR
    maintainer["Person: maintainer"] --> registry["Component: model registry reader"]
    runner["Component: stage 2 runner"] --> registry
    swarm["Component: research swarm"] --> registry
    runner --> admission["Component: shared admission"]
    swarm --> admission
    admission --> provider["System: model provider"]
```

**Added**

- Runner and swarm relationships to the registry reader for route and call settings.

**Changed**

- Existing dispatch paths use resolved settings and shared admission, preserving their leak checks.

**Removed**

- Independent runner route constants and verb-specific fallback orders as authorities.
