---
title: "Design — runner-modules"
category: design
created: 2026-12-08
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-09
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

The command user and existing readers retain `scripts/stage2.py` and its names. The facade and effectful shells translate filesystem, clock, process and git state into plain inputs for cores, and translate results into the existing refusal and exit vocabulary. The document-gate entry check (`entry_preflight`) remains distinct from model admission (`preflight`); neither gains a duplicate path.

## Data model

No persistent runner state is added by the split; shells supply plain inputs to cores and retain ownership of existing records. The kit carries extracted Python modules as mechanism. A shared effect-helper module owns only helpers needed by the first shell; the facade and shells call it at call time, the facade forwards existing names, and tests patch this single module. No shell receives the runner object.

## ADR draft

`docs/adr/0027-runner-module-boundaries.md` is the proposed draft; the orchestrator checks the free number after both registry merges and renumbers this draft before the decision pull request.

## Architecture delta

```mermaid
flowchart LR
    user["Person: maintainer"] --> facade["Component: stage2 facade"]
    facade --> shell["Component: effectful shells"]
    shell --> core["Component: data-only Python cores"]
```

**Added**

- Data-only cores with language-neutral data contracts.

**Changed**

- The facade delegates extracted computations while retaining command and external-reader compatibility.
- The kit carries the extracted modules as mechanism.

**Removed**

- Extracted computations and their duplicated tests leave the monolith slice by slice; existing runner-parameter modules remain until their own slice.

## Measurement

Phase 4 records the head commit, date, candidate functions or line ranges and cumulative wall times for side-effect-free computation excluding I/O here after both registry slices merge. Time each pure part with `time.perf_counter`, summed over one `tests/test_stage2.py` run at six workers; do not commit timers. Measure the runner row logic, test selection and leak checker; choose the highest-cost candidate inside `scripts/stage2.py` for this slice, with lexical tie-break. Record the updated external-reader inventory here before extraction.

## Later slices

After this pull request, child beads of `coding-harness-vg9` with their own change folders carry the remaining core extractions, including the findings reader and test selection where not selected first, and eventually the existing runner-parameter modules. The parent bead closes only with the last slice; the thin facade is the target, not this pull request’s end state.

The existing mirrors in `scripts/findings_reader.py` and `scripts/enqueue_pr.py` remain pinned by their test; any consolidation belongs to later slices.
