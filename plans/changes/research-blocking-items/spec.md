---
title: "Spec — research-blocking-items"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-6swr
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, research]
class: architectural
appetite: 12
adr_files: [docs/adr/0020-phase-1-research-swarm.md, docs/adr/0031-research-blocking-items-draft.md]
neighbours: [plans/changes/archive/2026-11-06-research-swarm/spec.md, plans/changes/archive/2026-12-07-research-synthesis/spec.md, plans/changes/review-fewer-rounds/spec.md]
---

# Spec — research-blocking-items

Research handoffs distinguish decisions that need an answer from recommendations for review (bead `coding-harness-6swr`). Research: `research.md`; decisions: `decisions.md`.

## Problem

On the baseline 02ce5ab325f4, the shared inventory and gate require an answer to every derived item; the research run produced 88 items for this change, and earlier runs produced many repeated or marginal questions (research topic and synthesis, 2026-12-11; decisions, 2026-12-12). Exact-text grouping alone does not fold equivalent questions; answers refer to positional item identifiers.

## Terms

**Blocking item:** a research handoff item requiring a maintainer answer before the spec proceeds. **Recommended item:** an item presented for review without that requirement.

## Acceptance criteria

1. When a new research run is subject to the changed rule, the judge classifies every derived handoff item as blocking or recommended.
   *Refuted by:* An item is missing a classification or has an unrecognised classification and the run is accepted.
   *Basis:* `decisions.md#Q-1`
2. When a recommended item is published, it carries a concrete recommendation.
   *Refuted by:* A recommended item with an empty recommendation is accepted.
   *Basis:* `decisions.md#Q-2`
3. When a blocking item lacks a linked maintainer answer, the research-handoff gate blocks the spec.
   *Refuted by:* An unanswered blocking item passes the gate.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-7`
4. When a recommended item lacks a linked maintainer answer, that absence alone does not block the spec.
   *Refuted by:* An otherwise valid spec fails solely for an unanswered recommended item.
   *Basis:* `decisions.md#Q-2`
5. When a recommended item is published, the report and handover review list show the item and its recommendation.
   *Refuted by:* Either presentation omits the item or its recommendation.
   *Basis:* `decisions.md#Q-2`
6. When the maintainer raises a recommended item to blocking during review, the item requires a linked maintainer answer before the spec proceeds.
   *Refuted by:* A raised item without an answer passes the gate.
   *Basis:* `decisions.md#Q-1`
7. When equivalent items are folded within a run, the resulting item identifies all its source items.
   *Refuted by:* A folded item omits a source.
   *Basis:* `decisions.md#Q-6`
8. When models disagree, folding does not silently discard the disagreement.
   *Refuted by:* A disagreement disappears from the published handoff without being identified.
   *Basis:* `decisions.md#Q-6`
9. When items come from different runs, they are not folded together.
   *Refuted by:* One folded item combines sources from separate runs.
   *Basis:* `decisions.md#Q-6`
10. When a run predates the changed rule, its stored evidence and identifiers remain unchanged and its items retain the existing answer requirement.
    *Refuted by:* An old run is re-rated, renumbered, rewritten, or an unanswered old item passes.
    *Basis:* `decisions.md#Q-5`, `decisions.md#Q-6`
11. When classification, source coverage, folding or a recommendation is malformed or incomplete, the run cannot release an item from the answer requirement.
    *Refuted by:* A missing, duplicated or unknown source, invalid rating, or absent recommendation passes as a non-blocking item.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-6`
12. When the rule changes, the existing research-swarm decision is amended and its historical criteria remain readable with a pointer to the amendment.
    *Refuted by:* The amendment or pointer is absent, or the old criteria are rewritten.
    *Basis:* `decisions.md#Q-3`
13. When the changed rule is shipped, the gate catalogue, interview and spec instructions describe the same answer and review obligations.
    *Refuted by:* Any of these still requires an answer to every new recommended item or omits blocking items.
    *Basis:* `decisions.md#Q-3`
14. When existing red gate examples are exercised under the new rule, they remain blocking examples.
    *Refuted by:* A previously red example is reclassified to pass without its required answer.
    *Basis:* `decisions.md#Q-7`

## Non-goals

No cross-run deduplication, migration of published runs, web research, new error format, library change or external comparison. The archived research criteria are not rewritten.

## Protected areas

Published research evidence and its checksums remain untouched; unrelated model routing and review loops remain unchanged.

## Definition of Done

- `make verify` green; the decision pull request amends `docs/adr/0020-phase-1-research-swarm.md` and carries the gate, instructions and historical pointer with the code.
- Protected areas and non-goals checked against the pull request file list.
- The pull request closes `coding-harness-6swr` and its last commit carries `Closes-Bead: coding-harness-6swr`.
- Special runs: none required beyond the tests and gates in the plan.

## Open decisions

[DETAIL] The implementation appetite is 12 hours including repair, a reversible stop chosen to bound this architectural change; it is not an estimate.

[DETAIL] Runs already started before the decision takes effect retain the old contract, including those published on the effective day; this preserves frozen inputs and avoids a same-day ambiguity.
