---
title: "Spec — implement-without-zai"
status: draft
implementation_status: none
date: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-364q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, runner]
class: bounded
appetite: 4
adr_files: []
---

# Spec — implement-without-zai

The runner continues implementation, small-change exploration and draft fallback without the expiring Z.ai subscription (bead `coding-harness-364q`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- At commit `96496e3c2`, implement checks Z.ai before selecting its routes, so expired subscription terms or a missing key prevent the Sonnet fallback from starting (`research.md`, “The implement routes” and “Why implement refuses”).
- At that commit, bounded and spike exploration starts on the same expiring endpoint, and the final draft fallback also uses it (`research.md`, “The explore route for small changes” and “The draft's last fallback”).

## Acceptance criteria

1. When a normal implement run starts, its first attempt uses Sonnet 5.5.
   *Refuted by:* a different model receives the first attempt.
2. When the first normal implement attempt fails a retryable call or post-run check, the next attempt uses a fresh Codex session.
   *Refuted by:* the retry uses another model or resumes a prior Codex session.
3. When Z.ai terms are expired and its credential is absent, normal implement can reach its Sonnet and Codex attempts subject to their own admission checks.
   *Refuted by:* Z.ai admission or credential lookup prevents either attempt.
4. When implement runs with `--stage2-off` and a reason, it makes only the Sonnet attempt and records that reason.
   *Refuted by:* another attempt runs or the reason is lost.
5. When a bounded change or spike is explored normally, Haiku 5.5 performs the exploration without a Z.ai credential or terms check.
   *Refuted by:* another endpoint is called or Z.ai admission blocks the call.
6. When both Codex draft attempts fail retryably, the final draft attempt uses Opus 5.5 without a Z.ai credential or terms check.
   *Refuted by:* another endpoint receives the final attempt or Z.ai admission blocks it.
7. When any changed route invokes a model, the existing admission, leak checks, attempt records and applicable post-run checks still apply.
   *Refuted by:* a changed route calls a model or accepts its work without one of those checks or records.
8. When the route documentation is read, it describes the implemented explore, implement and draft routes consistently.
   *Refuted by:* a current route statement still prescribes the displaced Z.ai route or a different order.

## Non-goals

- Changing the research swarm, review loop, repair routes, subscription declarations or historical run accounting.
- Retiring Z.ai globally, changing other model terms, or implementing the parent model registry.
- Rewriting historical ADRs; their past decisions remain historical records.

## Protected areas

The customer instance is out of bounds. Model endpoint declarations and historical ADRs are outside this change's scope.

## Definition of Done

- `make verify` green.
- The current route documentation in `docs/WORKFLOW.md`, `docs/how-it-works.md`, `AGENTS.md`, `prompts/01-explore.md`, `prompts/02-spec.md`, `prompts/02b-design.md`, `prompts/03-plan.md` and `prompts/04-implement.md` moves with the code.
- The protected areas remain untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-364q`, and its last commit carries `Closes-Bead: coding-harness-364q`.
- Special runs: none.

## Open decisions

[DETAIL] Use one Codex retry after Sonnet and medium implement effort, matching the existing repair effort: both are reversible implementation choices and keep the stated order bounded. Preserve the explicit Stage-1 override as a single Sonnet attempt so its existing reason contract remains intact.
