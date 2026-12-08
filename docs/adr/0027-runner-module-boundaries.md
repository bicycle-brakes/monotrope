---
title: "ADR 0027 — Runner cores exchange plain data"
category: adr
status: accepted
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
owner: Data Architect
provenance: human-decided
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, runner]
---

# ADR 0027 — Runner cores exchange plain data

* Status: accepted by the merge of the pull request that carries this file; until then proposed. Amends no decision and supersedes no ADR.
* Review: maintainer chose the direction on 2026-12-08; Decider: maintainer; prepared by Codex. Approval is the merge.
* Date: 2026-12-08; takes effect on merge.

## Context

At research baseline `835074edf603` on 2026-12-07 the runner combined many responsibilities in roughly 16,900 lines. Its tests dominate the measured verify time; modules that receive the runner cannot readily be replaced in another language (`plans/changes/runner-modules/research.md`, `decisions.md#Q-2` and `#Q-3`).

## Decision Drivers

* Preserve the command and safety behavior while making cores independently testable and replaceable.
* Reduce verification cost without weakening coverage.

## Considered Options

* Pass the runner to each module: simpler moves, continued coupling.
* Keep a facade over data-only cores: more adaptation, independent tests and a language-neutral seam.

## Decision

Chosen option: facade over data-only cores. The command entry point and externally read names remain in the facade. New cores accept and return plain data; effects belong in shells. New modules neither import nor receive the runner and their dependency graph is acyclic. One measured core gains a Rust implementation behind a JSON contract, with parity checked against Python. Existing runner-parameter modules remain until their own slices.

A slice extracts one module with its tests and retains behavior. Its targeted checks replace the full fallback for that extracted module and its own test file only; remaining monolithic runner and test edits keep the fallback. The slice relaxing the fallback amends `SHARED_INFRASTRUCTURE` and ADR 0025's wording in the same decision pull request.

## Consequences

* Each core needs a defined data contract and direct tests; existing end-to-end coverage remains at the facade.
* CI needs Rust, and the kit must carry a usable program. Each slice measures verify before and after and compares command behavior.
* Each fallback relaxation requires a decision pull request; merge decides it.

## Validation

* Architecture tests reject runner imports, runner parameters and cycles in new modules; parity and differential tests check the seam and command behavior.
* Each slice records full verify and timing evidence, and its phase-6 review checks the fallback boundary.
