---
title: "Spec — one-model-registry"
status: draft
implementation_status: none
date: 2026-12-03
last_reviewed: 2026-12-03
updated: 2026-12-03
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-03"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, model-routing]
class: architectural
appetite: 16
adr_files: [docs/adr/0007-stage-2-reviews-by-codex-and-glm.md, docs/adr/0011-stage-2-reviews-through-opencode-go.md, docs/adr/0016-codex-drafts-and-opus-reviews-the-spec.md, docs/adr/0017-codex-repairs-taken-findings.md, docs/adr/0020-phase-1-research-swarm.md, docs/adr/0021-review-swarms-until-clean.md, docs/adr/0027-one-model-registry.md]
neighbours: [plans/changes/archive/2026-11-06-go-access-point/spec.md, plans/changes/archive/2026-11-06-kimi-admission/spec.md, plans/changes/stage2-off-reason/spec.md]
---

# Spec — one model registry

The workflow has one maintainer-held source for model routes and one admission decision for calls (bead `coding-harness-wq1m`). Research: `research.md`; decisions: `decisions.md`.

## Problem

- At baseline `bf52f67f702b`, runner constants, prompts, endpoint declarations, the research judge and kit probe repeat model choices and effort, so a change can leave them inconsistent (`research.md`, Topic and complete swarm of 2026-12-02).
- Admission and terms checks are spread across runner modules; a route can escape a check when another provider or fallback is added (`decisions.md` Q-3, 2026-12-03).
- Implement and repair can reach Z.ai, whose recorded terms expire on 2026-12-08 (`decisions.md` Q-4, 2026-12-03).

## Acceptance criteria

1. While a workflow step or research-swarm seat selects a model, its primary route, ordered fallbacks, effort, data class, time limit and attempt count are read from one checked-in registry.
   *Refuted by:* A step, judge or spec-review fallback still selects one of those values from an independent declaration.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-11`.

2. While the registry is present, its path is reserved for maintainer decisions in the provenance map.
   *Refuted by:* An agent-authored change to the registry is admitted as an ordinary agent-editable change.
   *Basis:* `decisions.md#Q-1`.

3. When a model call is attempted, one shared admission decision applies the endpoint declaration, data-class allowlist, model exclusion, terms reading and validity to that call.
   *Refuted by:* A runner, research seat, availability probe or fallback calls a provider without the shared admission decision.
   *Basis:* `decisions.md#Q-3`.

4. If an endpoint or applicable model terms record is missing, unreadable, invalid or expired, the call is refused before dispatch.
   *Refuted by:* A primary or fallback call dispatches using a missing or expired record.
   *Basis:* `decisions.md#Q-3`.

5. When a model call is attempted, the existing leak check runs before that call.
   *Refuted by:* A retry, fallback, probe or swarm call reaches its provider without the leak check.
   *Basis:* `decisions.md#Q-3`.

6. When implement or repair selects its work route, the ordered alternatives are OpenCode Go, Codex and Sonnet, without Z.ai.
   *Refuted by:* Either work verb attempts Z.ai or tries Codex before OpenCode Go.
   *Basis:* `decisions.md#Q-4`.

7. When Codex drafts or reviews, its declared effort is high.
   *Refuted by:* Either action dispatches Codex with a different effort.
   *Basis:* `decisions.md#Q-9`.

8. When Codex repairs, its declared effort is medium.
   *Refuted by:* Repair dispatches Codex with a different effort.
   *Basis:* `decisions.md#Q-9`.

9. When the review ladder orders admitted paid models, it derives their order from declared cost as before.
   *Refuted by:* A fixed registry list overrides the cost-derived order.
   *Basis:* `decisions.md#Q-8`.

10. When a runner model declaration disagrees with the registry, a blocking test detects the disagreement.
   *Refuted by:* A deliberately planted disagreement passes the blocking test.
   *Basis:* `decisions.md#Q-6`.

11. When a maintained prompt or current workflow document states an in-scope model or effort, a blocking check detects disagreement with the registry.
   *Refuted by:* A deliberately changed current model line in a prompt or workflow document passes the check.
   *Basis:* `decisions.md#Q-2`.

12. While the registry is used, it remains a fixed version-controlled file without automatic routing or a routing service.
   *Refuted by:* A service or automatic model selector decides the step model.
   *Basis:* `decisions.md#Q-10`.

13. When the architecture decision is proposed, one new decision record and amendments to the six existing routing records describe the new authority without rewriting historical model names.
   *Refuted by:* An affected record omits the amendment, or its historical model names are replaced.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-13`.

14. If the implementation diff exceeds approximately 800 lines, the work is split into two pull requests.
   *Refuted by:* A single implementation pull request carries the entire larger diff.
   *Basis:* `decisions.md#Q-14`.

## Non-goals

- Hermes runner configuration, graphical editing, automatic model selection, per-project model choice and a central configuration system remain separate follow-up work.
- Generating prompts or rewriting historical model names is out of scope; interactive-session limitations remain as documented.
- The unsuccessful vulnerability search is not evidence that vulnerabilities are absent.

## Protected areas

- Customer instances and their data remain outside the framework change.
- Existing provider terms, data-class restrictions, leak-check policy and historical decision text are preserved; amendments record the changed routing authority.

## Definition of Done

- `make verify` is green on the final head; planted-fault tests demonstrate drift and admission failures.
- The registry, affected prompts and workflow documents, the new ADR and the six amended ADRs move with the implementation, subject to the two-PR split if triggered.
- Protected areas and non-goals are checked against the pull request file lists.
- The final pull request closes `coding-harness-wq1m` (one model registry) and its last commit carries `Closes-Bead: coding-harness-wq1m`.
- Special runs: none beyond the listed checks.

## Open decisions

[DETAIL] Use a separate `model-registry.yaml`: the maintainer explicitly left the file placement to the spec, and separating workflow routes from provider terms makes the human-held boundary clear and remains reversible.
