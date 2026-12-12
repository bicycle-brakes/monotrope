---
title: "ADR 0031 — Draft amendment for research handoff obligations"
category: adr
status: proposed
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, research]
---

# ADR 0031 — Draft amendment for research handoff obligations

* Status: proposed draft for the amendment of ADR 0020; transfer into that ADR and remove this draft before merge, in accordance with the maintainer's decision Q-3.
* Review: maintainer decisions Q-1–Q-7, 2026-12-12; acceptance is the merge of the decision pull request. Decider: maintainer; prepared by Codex.
* Date: 2026-12-12; takes effect on merge.

## Context

The research handoff requires a maintainer answer for every item, including repeated or peripheral items. The research run at baseline 02ce5ab325f4 and interview of 2026-12-12 document the burden and the chosen change.

## Decision Drivers

* Reduce unnecessary blocking while preserving review visibility and traceability.
* Preserve published research evidence and old answer obligations.

## Considered Options

* Judge rates and groups items, with recommendations for those that do not block; this trusts the judge while retaining human review.
* Require an answer for every item; this preserves the current control but retains the burden.

## Decision

Propose amending ADR 0020: the judge classifies new-run decision items as blocking or recommended in its existing reconciliation answer, folds equivalents only within a run with source traceability, and makes disagreements visible. Blocking and maintainer-raised items require a linked answer; recommended items carry recommendations in the report and handover review list. Invalid or incomplete coverage cannot release an item. Class, neighbour, disagreement and cross-run items remain blocking. A runner records the new contract at run start; runs without that marker keep their existing evidence, identifiers and answer requirements. Malformed results prevent publication or make the gate unable to measure.

## Consequences

* A model decides which items need no answer; the maintainer may raise an item, but must read the review list to see recommendations.
* The gate, runner, shared reader and instructions must agree; the old contract remains available without migration.

## Validation

* Mutation tests for source coverage and answer requirements, historical fixtures, presentation tests and `make verify` before phase 6.
