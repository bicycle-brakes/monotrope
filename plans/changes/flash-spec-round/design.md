---
title: "Design — flash-spec-round"
category: design
created: 2026-12-07
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-08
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

`model-endpoints.yaml` declares a separate `spec_review.first_round` model and named role texts, including a role-free entry; the runner writes the model, per-pass role names, outcome, spec fingerprint and attributed findings or skip reason in the change's findings record. Existing Opus review blocks remain separately counted.

## ADR draft

Q-5 directs amendments to ADR 0007 decision 6 and ADR 0016 without a new ADR number. Proposed amendment: before the first Opus phase-2a review, `spec-review` runs the centrally configured OpenCode Go model in four configured roles and one unassigned pass over the whole spec. Triage and redraft precede Opus; the pre-round does not count toward the three-round limit. A round with no successful pass is recorded as a skip; the first skip stops and the next call retries, while the second consecutive skip permits Opus. One successful pass completes it. A qualifying fallback block prevents a later Flash round. No additional pre-round runs between an Opus failure and its substitute reviewer. The passes run in parallel using the configured spec-review call limit; malformed or inadmissible configuration and leak-check BLOCK refuse the call. The existing stage-2-off refusal remains. This proposal takes effect only when the maintainer merges the decision pull request.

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
