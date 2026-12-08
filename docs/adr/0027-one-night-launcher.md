---
title: "ADR 0027 — One transferable night launcher"
category: adr
status: accepted
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
owner: framework-architect
provenance: human-decided
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, night-launcher]
---

# ADR 0027 — One transferable night launcher

* Status: accepted by the merge of the pull request carrying this file; until then proposed. Amends no decision and supersedes no ADR.
* Review: maintainer selected the direction on 2026-12-05 (decisions.md Q-6); Decider: maintainer; prepared by Codex. The merge records acceptance.
* Date: 2026-12-08; takes effect on merge.

## Context

The research at baseline `76b2b8c5eeda` on 2026-12-04 records separate host-specific launchers and divergent permission mechanisms. The kit must transfer the launcher to other repositories without fixing their models or home paths (night-launcher decisions Q-3 and Q-6).

## Decision Drivers

* One entry point and one shared permission rule list must apply across hosts.
* A host must be denied unattended use until its guard can be verified.
* Adapters must allow hosts to evolve independently and travel with the kit.

## Considered Options

* Shared transferable launcher with modular adapters: common behavior and policy, with host-specific verification and maintenance.
* Independent launchers and policies: locally simpler, but repeated enforcement and drift risk.

## Decision

Chosen option: "Shared transferable launcher with modular adapters", because it makes one policy and one entry point authoritative while isolating host differences. Existing launcher commands delegate to it. Each adapter renders or enforces the shared policy, fails closed when it cannot express a rule, and marks unattended children. Codex and Pi use the existing stage2 session route; OpenCode models use pinned Pi. Host support requires its specified proof.

## Consequences

* Host adapters and their registrations must be kept in step with the shared policy and checked for drift.
* The kit carries the launcher and its dependencies; a host without proof waits for night use.
* The external wake and watchdog remain responsible for recovery.

## Validation

* The policy-drift gate, adapter and kit tests, live guard proof and host checks in the change's spec confirm the decision before merge.
