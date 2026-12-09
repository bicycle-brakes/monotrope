---
title: "ADR 0027 — Runner cores exchange data"
category: adr
status: accepted
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-09
owner: Data Architect
provenance: human-decided
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, runner]
---

# ADR 0027 — Runner cores exchange data

* Status: proposed until the pull request merges. Amends no decision and supersedes no accepted ADR.
* Review: maintainer chose the direction on 2026-12-08; Decider: maintainer; prepared by Codex. Acceptance is the merge.
* Date: 2026-12-08; takes effect on merge.

## Context

At research baseline `835074edf603` on 2026-12-07 the runner combined dispatch, admission, execution and review in one large module. Its tests dominate verification time and runner-dependent modules are difficult to replace (`plans/changes/runner-modules/research.md`, `decisions.md#Q-2` and `#Q-3`).

## Decision Drivers

* Preserve the command surface and safety behavior while allowing isolated tests and later replacement.
* Reduce verification cost without weakening coverage or maintaining two implementations.

## Considered Options

* Pass the runner into modules: easy extraction, but retains coupling to Python runner state.
* Retain a facade over data-only cores: adapter work is greater, but cores can be tested and replaced independently.

## Decision

Chosen option: retain a facade over data-only cores. New cores exchange JSON-representable values without callables; effects belong in shells. New modules neither import nor receive the runner and their dependency graph is acyclic. Existing runner-parameter modules stay until their own slices. Each extracted core has one implementation. A Rust replacement follows only after its delivery path exists, removing the Python implementation in the same step (`decisions.md#Q-8`).

A slice moves a core and its tests while retaining command and safety behavior. A module with its own tests follows targeted verification without reaching the full fallback through the facade; remaining facade and original runner-test changes keep that fallback. The first relaxation amends ADR 0025 in the same decision pull request.

## Consequences

* Each core needs a data contract and direct tests; shells retain effects and facade coverage remains.
* The first slice records a profile for a later replacement and verify timings; Rust and its delivery path are separate work.
* The orchestrator maintains the kit manifest and the fallback decision as slices ship.

## Validation

* Architecture tests reject forbidden dependencies, effects and cycles; corpus parity and retained end-to-end command tests detect behavior changes.
* Each slice records full verify timing evidence; phase 6 checks the fallback boundary and the decision pull request carries the ADR.
