---
title: "ADR 0027 — Coverage union draft"
category: adr
status: draft
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, verification]
---

# ADR 0027 — Coverage union draft

* Status: draft for the requested drafting output, not an accepted decision. Decision Q-3 of `affected-tests-only` chooses an amendment to ADR 0025 and no new ADR number; this draft must not be adopted as a new decision in place of that answer.
* Review: maintainer, 2026-12-08; prepared by Codex. Acceptance is by merge, not this draft.
* Date: 2026-12-08.

## Context

The targeted check uses static links and whole test files; it has no persisted runtime coverage input (research `affected-tests-only`, baseline `b6c962452dde`, 2026-12-07). Full verification remains necessary.

## Decision Drivers

* Preserve existing safeguards while adding measured relationships and local, checkout-specific state.

## Considered Options

* Union coverage with static links: preserves the existing selection, at the cost of a potentially larger selection.
* Replace static links with coverage: could select less, but removes existing protection.

## Decision

Proposed amendment to ADR 0025: add coverage as a second input to the existing targeted route; fall back to existing behavior for unusable data. Preserve targeted-red and full-verification rules. This draft does not change the maintainer's choice of an amendment and no new number.

## Consequences

* The local coverage database and one locked dependency need maintenance; the union itself cannot reduce the existing file selection.

## Validation

* Selector, fallback, snapshot isolation and kit-delivery tests, plus full verification before phase 6 and merge.
