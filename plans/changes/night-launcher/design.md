---
title: "Design — night-launcher"
category: design
created: 2026-12-08
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.5
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, night-launcher]
---

# Design — night-launcher

## Alternatives

- A single transferable launcher with host adapters and a shared policy: one entry point and drift gate, but each host needs a verified adapter.
- Independent launchers and policy copies: local changes are simpler, but permissions and behavior can drift and each kit recipient must reconcile them.

Chosen: the shared launcher and modular adapters, as proposed by the maintainer; the decision takes effect on merge.

## Interfaces

The maintainer passes a host and arguments to the launcher. Each adapter translates those arguments and the shared policy into the host's supported launch and hook protocol, marks the child unattended, and reports its result. Codex and Pi use the existing stage2 session boundary. The host hook returns a policy verdict; a host that cannot enforce it is not admitted.

## Data model

The shared policy remains the source of rules. Generated host configurations and temporary overlays are derived data; existing unrelated settings are preserved and temporary overlays are removed. A documented host support table records checks and limitations; no Markdown is read as program state. Models and routes remain repository declarations.

## ADR draft

The proposed decision is `docs/adr/0027-one-night-launcher.md`; its acceptance is the decision pull request's merge.

## Architecture delta

```mermaid
flowchart LR
    person["Person: maintainer"] --> launcher["Component: night launcher"]
    launcher --> adapters["Component: host adapters"]
    adapters --> policy["Component: shared agent policy"]
    adapters --> runner["Component: stage2 session"]
    adapters --> host["System: agent host"]
```

**Added**

- A shared launcher and one modular adapter per host.

**Changed**

- Existing launcher commands delegate to the shared entry point; the policy drift gate measures all generated host configuration.

**Removed**

- Independent launcher decision paths; the external wake and watchdog remain.
