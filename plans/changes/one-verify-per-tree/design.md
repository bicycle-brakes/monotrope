---
title: "Design — one-verify-per-tree"
category: design
created: 2026-12-10
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-8etv
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, verification]
---

# Design — one-verify-per-tree

This draft is subject to the research handoff and the ADR draft conflict in the spec.

## Alternatives

- A shared proof store serves all three callers: it avoids repeated matching runs but requires reliable input identity and concurrent access.
- Each caller keeps its own proof: isolation is simpler, but matching work is repeated and the maintainer's shared-store decision is not met.

Chosen: a shared store, as decided in `decisions.md#Q-3`; the merge decides the proposal.

## Interfaces

The full verification boundary supplies measured inputs and its outcome to the proof store; the three callers request a matching green proof. CI supplies a verified check result and its commit and environment identity. The review boundary supplies validated review results to the progress and count checks; a missing or invalid record cannot establish progress.

## Data model

The proof record carries tree identity, gate-list identity, CI requirements identity, Python version, source and successful outcome; the verification boundary writes it only after a stable successful run. A versioned review result records the change, review identity, open findings and repair-origin classification; the runner validates it before using it. Storage format and migration are subject to the unresolved research handoff.

## ADR draft

The maintainer chose dated amendments and no new ADR (`decisions.md#Q-4`), but the draft prompt requires one new ADR for the yes proposal. The conflict is unresolved; no ADR has been invented.

## Architecture delta

```mermaid
flowchart LR
    caller["Component: verification caller"] --> proof["Component: shared proof boundary"]
    proof --> store["Container: proof store"]
    proof --> verify["Component: full verification"]
    ci["System: CI"] --> proof
    review["Component: phase-6 review"] --> results["Container: validated review results"]
```

**Added**

- A shared proof boundary and validated review-result representation.

**Changed**

- The three full-verification callers reuse matching evidence.

**Removed**

- The unconditional fresh full run for each phase-6 invocation.
