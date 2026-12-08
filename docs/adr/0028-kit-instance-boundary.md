---
title: "ADR 0028 — Isolate and pin the kit in each project"
category: adr
status: accepted
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
owner: Data Architect
provenance: human-decided
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, kit]
---

# ADR 0028 — Isolate and pin the kit in each project

* Status: accepted by merge; proposed until then. Amends no decision and supersedes no ADR.
* Review: maintainer, 2026-12-07–08 · Decider: maintainer · prepared by Codex.
* Date: 2026-12-08 · takes effect on merge.

## Context

The kit has no install or update command and its source layout collides with existing project files (research for `kit-into-instance`, 2026-12-07). The maintainer chose an isolated folder and three-way updates (decisions Q-9 and Q-11).

## Decision Drivers

* Preserve project ownership and allow reproducible updates.
* Let each project choose its models and verification commands.

## Considered Options

* Copy into shared project folders: simple paths, but collisions.
* Isolate the kit, pin its source and merge updates: clearer ownership, but path adaptation and conflict resolution are needed.

## Decision

Chosen option: isolate and pin. Kit-owned files reside under `monotrope/`; root integrations are project-owned after initial creation. A lock records the source commit and copied checksums; updates use a three-way merge. One manifest governs kit classification; the unused export manifest is removed. The runner uses the target's model registry and kit-format gate list.

## Consequences

* The runner must distinguish kit and project roots; maintainers resolve conflicts.
* The model registry must land before the runner travels; projects supply their own gates and model choices.

## Validation

* Installation and update fixture tests verify the boundary, pin, merge and target verification before merge.
