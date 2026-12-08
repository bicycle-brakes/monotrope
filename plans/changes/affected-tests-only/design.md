---
title: "Design — affected-tests-only"
category: design
created: 2026-12-08
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-s3kf
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, verification]
---

# Design — affected-tests-only

## Alternatives

- Add coverage as a second input to the existing selector: preserves static selection and fallbacks, but can add work and requires fresh local data.
- Replace static links with coverage: could select less, but loses the safeguards the maintainer chose to retain.

Chosen: the union, as decided in `decisions.md#Q-2`. It cannot reduce today's whole-file selection on its own; its runtime benefit is unmeasured. The amendment is proposed until merge.

## Interfaces

The full verification runner supplies complete per-test coverage observations and the measured snapshot to local storage; the targeted selector consumes only a complete compatible map for its baseline, unions the surviving test files with the independent static closures, and otherwise uses today's selection. The kit supplies the runner and its locked coverage.py dependency to a receiving repository. The slip report consumes recorded run evidence, distinguishing uncountable runs.

## Data model

Coverage.py's native database stores per-test contexts and executed paths. Store it under the shared state root in a checkout-specific namespace and snapshot key; a code-written, validated completeness record binds the data, collection configuration and snapshot, published atomically only after a stable successful full run. Failed or partial collection never replaces a valid map. No repository-tracked coverage data is added.

## ADR draft

The proposed amendment is to `docs/adr/0025-targeted-check-after-repair.md` (decision Q-3); it keeps targeted-red and full-verification doctrine and adds the coverage union and safe fallback. The separate numbered draft supplied with this drafting invocation is a draft artifact only, not a proposal to adopt a new ADR number.

## Architecture delta

```mermaid
flowchart LR
    person["Person: maintainer"] --> runner["Component: stage-2 runner"]
    runner --> selector["Component: targeted selection"]
    full["Component: full verification"] --> store["Container: checkout-local coverage state"]
    store --> selector
    links["Component: static link inventory"] --> selector
```

**Added**

- Full verification publishes a complete coverage map; the selector reads it.

**Changed**

- The existing targeted selection unions measured and static test files; the kit delivers the dependency with the runner.

**Removed**

- None: static selection and full verification remain.
