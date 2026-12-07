---
title: "ADR 0027 — One model registry"
category: adr
status: accepted
created: 2026-12-03
last_reviewed: 2026-12-03
updated: 2026-12-07
owner: Data Architect
provenance: human-decided
produced_by: {kind: llm-session, name: codex, version: "2026-12-03"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, model-routing]
---

# ADR 0027 — One model registry

* Status: accepted by the merge of the pull request that carries this file; until then the decision is proposed. Amends ADRs 0007, 0011, 0016, 0017, 0020 and 0021; supersedes none.
* Review: maintainer chose the direction on 2026-12-03; Decider: maintainer; prepared by Codex. Approval is the merge, not a header entry.
* Date: 2026-12-03; takes effect on merge.

## Context

At baseline `bf52f67f702b`, workflow model choices and admission checks are distributed among runner code, prompts and endpoint declarations (`plans/changes/one-model-registry/research.md`, 2026-12-02). The maintainer chose one human-held registry and shared fail-closed admission (`decisions.md` Q-1 to Q-5, 2026-12-03).

## Decision Drivers

* A model change has one accountable source and cannot silently bypass data terms.
* Workflow routing and historical decisions remain understandable and testable.

## Considered Options

* Separate human-held workflow registry, referring to existing endpoint records: clear ownership, with coordinated updates.
* Extend the endpoint declaration with workflow routes: fewer files, with coupled provider and workflow ownership.

## Decision

Chosen option: "Separate human-held workflow registry". The registry declares the routes and their limits for runner steps and the research swarm; every provider call passes shared fail-closed admission and the existing leak check. Provider terms remain in the endpoint declaration. Implement uses Sonnet then Codex, and repair uses Codex twice then Sonnet, adopting pull request #504 unchanged; OpenCode Go joins only when a confined write-capable route exists. Bounded and spike exploration use Haiku; the last draft fallback uses Sonnet at medium effort, built in this change. Manual phases are declared without time limits or attempt counts and their guides are checked, although manual use cannot be enforced; research-seat limits remain in `research-swarm-limits.yaml`. The kit ships a skeleton for each receiving repository to fill. Existing cost-filled research and review seats remain cost-filled from the endpoint’s admitted models under registry policy; the legacy flash-swarm list is removed. `openai-codex` and `claude-code-plan` have no per-model terms reading, free review and research models retain their terms-reading exemption, and online public-data research retains its allowlist exemption. A refusal is announced and advances to the next route; usage-limit and unreachable-provider failures also advance, while other failures retain existing retries and fallback triggers. Prompts, current documentation and agent frontmatter models are checked against the registry; review models retain cost-derived order. A research-seat override applies to one recorded run and accepts only registry models with read, valid terms. Catalog-sync maintains model-bearing kit-probe exemptions and their cap in the catalog pull request.

## Consequences

* The maintainer approves registry edits; agents propose them. Changes can wait for that approval.
* A missing or expired admission record stops a call, including fallback calls.
* Routing amendments in the six earlier ADRs preserve their historical statements.

## Validation

* Blocking tests plant registry drift and missing or expired terms; integration tests cover all call paths and fallback order. `make verify` runs before phase 6.
