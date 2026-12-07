---
title: "Design — flash-spec-round"
category: design
created: 2026-12-07
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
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

The existing `spec-review` runner sends the complete spec and one configured role per pass to OpenCode Go through Pi, after the common leak check; it returns attributed SPEC findings for triage and redrafting before Opus.

## Data model

`model-endpoints.yaml` declares the model and role prompts in one place; the runner writes the model, roles, outcome, spec fingerprint and attributed findings or skip reason in the change's findings record. Existing Opus review blocks remain separately counted.

## ADR draft

Q-5 directs amendments to ADR 0007 decision 6 and ADR 0016 without a new ADR number. Proposed amendment: before the first Opus phase-2a review, `spec-review` runs the centrally configured OpenCode Go model in four configured roles and one unassigned pass over the whole spec. Triage and redraft precede Opus; the pre-round does not count toward the three-round limit. An unavailable model is recorded as a skip. Stage-2-off and substitute-reviewer routes do not start a pre-round. This proposal takes effect only when the maintainer merges the decision pull request.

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
