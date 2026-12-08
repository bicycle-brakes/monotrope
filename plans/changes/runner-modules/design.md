---
title: "Design — runner-modules"
category: design
created: 2026-12-08
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-vg9
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, runner]
---

# Design — runner-modules

## Alternatives

- Pass the runner into modules: easy extraction, but each module depends on Python runner state and cannot be replaced independently.
- Facade and data-only cores: signatures and adapter tests cost more, but cores can be checked in isolation and replaced behind a contract.

Chosen: facade and data-only cores, as decided in `decisions.md#Q-2`; the ADR remains a proposal until merged.

## Interfaces

The command user and existing readers retain `scripts/stage2.py` and its names. The facade and effectful shells translate filesystem, clock, process and git state into plain inputs for cores, and translate results into the existing refusal and exit vocabulary. The selected Rust core accepts and returns JSON through a process boundary; the adapter handles malformed output or an unavailable binary as a refusal, never as success. The document-gate entry check (`entry_preflight`) remains distinct from model admission (`preflight`); neither gains a duplicate path.

## Data model

The Rust contract consists of JSON input and output records defined with the measured core's slice; both implementations consume the same data and return equivalent results and failures. No new persistent runner state is required. The kit distributes the built program and modules; its build records the supported target and fails clearly on other targets.

## ADR draft

`docs/adr/0027-runner-module-boundaries.md` records the proposed boundaries and staged fallback relaxation.

## Architecture delta

```mermaid
flowchart LR
    user["Person: maintainer"] --> facade["Component: stage2 facade"]
    facade --> shell["Component: effectful shells"]
    shell --> core["Component: data-only Python cores"]
    shell --> rust["Component: Rust core via JSON"]
```

**Added**

- Data-only cores and one Rust implementation with a JSON adapter.

**Changed**

- The facade delegates extracted computations while retaining command and external-reader compatibility.
- The kit carries the modules and executable; CI builds and checks Rust.

**Removed**

- Extracted computations and their duplicated tests leave the monolith slice by slice; existing runner-parameter modules remain until their own slice.
