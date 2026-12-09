---
title: "Design — affected-tests-only"
category: design
created: 2026-12-08
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-09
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

The following model is provisional: the identity, format and no-link fallback conflict with the maintainer answers in `decisions.md#Q-2` and `#Q-4` and are open in the spec. Do not implement them until settled.

Coverage.py's native database stores per-test contexts and executed paths. Store it under the shared state root in a checkout-specific namespace and code-snapshot key; a code-written, validated completeness record binds the data, collection configuration and snapshot, published atomically only after a stable successful coverage-enabled full run with all worker data and the data left by measured Python child processes. Data is outside the worktree under the shared state root; retain five code snapshots per checkout. A code snapshot hashes tracked Python contents at a commit, and lookup compares the check’s `against` commit. A pytest plugin is activated by `HARNESS_COVERAGE_MAP=1`; runner-started full checks set the switch, while manual and CI checks opt in. A missing dependency produces a notice and the static fallback. Failed or partial collection never replaces a valid map. No repository-tracked coverage data is added.

## ADR draft

The proposed dated amendment to `docs/adr/0025-targeted-check-after-repair.md` (decision Q-3) records the following draft, subject to the snapshot decision in the spec:

**Context:** Static whole-file closure can miss runtime relationships; coverage adds a persisted local input but may be unavailable or incomplete.

**Decision:** Union valid measured coverage with the existing static selection, retaining all existing refusals and falling back to static selection when coverage is unavailable. A failed targeted check remains failed; targeted green never replaces full verification.

**Consequences:** The union can select more tests and adds a locked dependency and local state; it cannot alone reduce the existing selection. The maintainer decides the amendment by merge; no new ADR file or number is proposed.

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
