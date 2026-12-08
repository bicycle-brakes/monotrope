---
title: "Design — kit-into-instance"
category: design
created: 2026-12-08
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-2uk
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, kit]
---

# Design — kit-into-instance

## Alternatives

- Copy into general project folders: simpler source paths, but collisions require project-specific handling.
- Put kit-owned files under `monotrope/kit/`, with project-owned `config/` and `work/` alongside it and root integrations project-owned: isolation costs path adaptation but protects existing projects.

Chosen: the isolated folder, with a pinned three-way update, following decisions Q-9 and Q-11. Merge decides the ADR.

## Interfaces

The harness command receives a target and a locally available pinned source revision; it reports changes, conflicts and verification results. The installed runner reads the project's model registry and kit-format gate list under `monotrope/config/`; the project supplies their contents. No provider is contacted by installation. Missing templates are reported by update and explicitly created only when never recorded; empty gates leave an unverified lock state.

## Data model

The unified manifest classifies source paths and write-once templates. `monotrope/harness.lock.yaml`, written by install and update, records the source commit, kit-base checksums, template flags and old bases and incoming digests for pending conflicts; old source contents must be available locally for three-way update. The project owns its gate and model declarations and root templates after creation.

## ADR draft

Proposed in `docs/adr/0028-kit-instance-boundary.md`; acceptance occurs on merge.

## Architecture delta

```mermaid
flowchart LR
    person["Person: maintainer"] --> harness["Component: harness command"]
    harness --> kit["Container: monotrope/kit mechanics"]
    kit --> config["Component: project config"]
    kit --> work["Component: project work"]
    kit --> gates["Component: target gate list"]
    gates --> verify["System: project verification"]
```

**Added**

- A pinned kit, project-owned config and work areas, and three-way update in the target.
- A repeatable home and open-branch migration to the same layout.

**Changed**

- One manifest supplies kit classifications; the unused export manifest is removed; runner paths distinguish kit and project roots.

**Removed**

- The independent export manifest.
