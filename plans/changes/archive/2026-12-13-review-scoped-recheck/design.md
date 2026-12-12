---
title: "Design — review-scoped-recheck"
category: design
created: 2026-12-08
updated: 2026-12-13
status: accepted
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-har2
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, review]
---

# Design — review-scoped-recheck

## Alternatives

- Compose a single scope instruction from the latest valid phase-6 record in the existing review entry point. The reviewer keeps its existing read-only boundary, and one decision point covers all review calls; uncertain records fall back to a whole-change review.
- Duplicate scope selection in prompts and review routes. This avoids a central selector but risks contradictory instructions and requires each route to keep pace.

Chosen: the single scope instruction, because the maintainer requested one scope function with one caller (`decisions.md`). The merge decides this proposal.

## Interfaces

The review runner supplies the independent read-only reviewer with the chosen scope and, for a scoped re-check, the repair commit range, changed files and addressed rows from the preceding block. By-hand paths receive the same scope from the orchestrator. Full verification and existing guard evidence remain separate prerequisites.

## Data model

No new persisted machine state: the existing phase-6 block supplies severity and reviewed commit; the runner falls back to a whole-change review when evidence is missing or unreadable. Findings and the collecting bead retain their existing formats and writers.

## ADR draft

The maintainer chose an amendment to ADR 0017 rather than a new ADR (`decisions.md` Q-3); the associated consumed-ladder sentence in ADR 0021 is amended as well. Proposed amendment: retain full review after a MAJOR or BLOCKER, scope a MINOR-only re-check to its repair and shared mechanisms, retain fresh full verification and the independent reviewer, and handle eligible side findings as specified. This proposal takes effect only on merge.

## Architecture delta

No component or trust boundary changes: the existing runner chooses the reviewer's instruction from existing findings, and the reviewer retains its read-only boundary.
