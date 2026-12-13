---
title: "Design — flash-spec-round"
category: design
created: 2026-12-07
status: accepted
implementation_status: done
date: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1ajx
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, stage-2]
---

# Design — `flash-spec-round`

## Alternatives

- One configured model, five passes: centrally changeable roles and model; correlated model blind spots remain.
- Three different Flash models: broader model diversity but conflicts with the later maintainer decision and needs separate selection.

Chosen: one configured model and five passes, as decided in Q-9; Opus remains the subsequent independent review.

## Interfaces

The existing `spec-review` runner sends the whole spec and base review prompt, followed by any role text, to the configured OpenCode Go model through Pi after the leak check. Read-only access includes decisions, research, claimed ADRs and neighbours. Attributed SPEC findings return to the orchestrator for triage and redrafting before Opus.

## Data model

`model-endpoints.yaml` declares a separate `spec_review.first_round` model and named role texts, including exactly one role-free entry marked `free: true` without role text; the runner writes the model, per-pass role names, outcome, spec fingerprint and attributed findings or skip reason in the change's findings record. Existing Opus review blocks remain separately counted.

## ADR draft

Q-5 directs amendments to ADR 0007 decision 6 and ADR 0016, without a new ADR number. This draft proposes their amendment; the maintainer's merge decides it.

### Context

At research baseline `0108217db175`, Opus alone reviews the spec in phase 2a, and shallow findings can consume its limited rounds. The maintainer chose one configurable model in four roles and one role-free pass before Opus (Q-9).

### Decision Drivers

- Reduce shallow findings reaching Opus while retaining its independent review and round limit.
- Keep the model and roles centrally changeable and respect leak admission and provider terms.

### Considered Options

- Add a centrally configured preliminary review: cheap passes can find issues first, but share model blind spots.
- Keep Opus alone: no new orchestration, but shallow findings still use its review rounds.

### Decision

Propose the preliminary review through the existing spec-review entry point, with the defaults and admission, triage, retry and skip rules in the spec. The preliminary round does not consume an Opus round or the implementation review ladder. The existing stage-2-off refusal and fallback remain.

### Consequences

The orchestrator settles preliminary findings and redrafts taken ones before Opus; correlated blind spots remain for Opus to check. Configuration and run records require upkeep, and two consecutive unavailable rounds permit Opus to proceed.

### Validation

The criterion ledger's tests and phase-6 review check the behavior and both ADR amendments before the decision pull request is merged.

## Architecture delta

```mermaid
flowchart LR
    person["Person: orchestrator"] --> runner["Component: spec-review runner"]
    runner --> flash["System: OpenCode Go via Pi"]
    runner --> opus["System: Opus spec reviewer"]
    flash --> runner
```

**Added**

- Five configured pre-review passes and their attributed findings.

**Changed**

- The spec-review runner holds the first Opus review until pre-round triage and redraft.

**Removed**

- The direct first-Opus path when a pre-round is eligible and available.
