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

The runner continues implementation and small-change exploration without the expiring Z.ai subscription (bead `coding-harness-364q`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- At commit `96496e3c2`, implement checks Z.ai before selecting its routes, so expired subscription terms or a missing key prevent the Sonnet fallback from starting (`research.md`, “The implement routes” and “Why implement refuses”).
- At that commit, bounded and spike exploration starts on the same expiring endpoint (`research.md`, “The explore route for small changes” and “The draft's last fallback”).

## Acceptance criteria

1. When a normal implement run starts, its first attempt uses Sonnet 5.5.
   *Refuted by:* a different model receives the first attempt.
2. When the first normal implement attempt fails its post-run check, the next attempt uses a fresh Codex session.
   *Refuted by:* the retry uses another model or resumes a prior Codex session.
3. When a normal implement model call fails, the run stops without starting the next route.
   *Refuted by:* Codex starts after a failed Sonnet call.
4. When Z.ai terms are expired and its credential is absent, normal implement can reach its Sonnet and Codex attempts subject to their own admission checks.
   *Refuted by:* Z.ai admission or credential lookup prevents either attempt.
5. When implement runs with `--stage2-off` and a reason, it makes only the Sonnet attempt and records that reason in the plan's Stage-1 route block.
   *Refuted by:* another attempt runs or the plan loses the reason.
6. When a bounded change or spike is explored normally, Haiku 5.5 performs the exploration without a Z.ai credential or terms check.
   *Refuted by:* another endpoint is called or Z.ai admission blocks the call.
7. When a changed route invokes a model, its own admission, leak check, secret rules and attempt record apply.
   *Refuted by:* a model call bypasses any of these safeguards or its attempt record is absent.
8. When an implement attempt produces changes, the targeted post-run checks apply before its work is accepted.
   *Refuted by:* changes are accepted without a passing targeted check.
9. When Codex implements, it may run tests in its sandbox and does not commit.
   *Refuted by:* its instructions forbid tests or allow a commit.
10. When normal implement and small-change explore record their attempts, their route labels are `sonnet`, `codex` and `haiku` respectively, and only the explicit `--stage2-off` route uses `stage-1` and writes the Stage-1 route block.
    *Refuted by:* a normal attempt is labelled `stage-1` or writes that block.
11. When the current route documentation named in Definition of Done is read, it describes the implemented explore and implement routes consistently.
    *Refuted by:* a named current route statement prescribes the displaced Z.ai route or a different implement order.

## Non-goals

- Changing the draft fallback, research swarm, review loop, repair routes, subscription declarations or historical run accounting.
- Retiring Z.ai globally, changing other model terms, or implementing the parent model registry.
- Rewriting historical ADRs; their past decisions remain historical records.

## Protected areas

The customer instance is out of bounds. Model endpoint declarations and historical ADRs are outside this change's scope.

## Definition of Done

- `make verify` green.
- The current route documentation in `docs/WORKFLOW.md`, `docs/how-it-works.md`, `README.md`, `AGENTS.md`, `prompts/01-explore.md`, `prompts/02-spec.md`, `prompts/02b-design.md`, `prompts/03-plan.md` and `prompts/04-implement.md` moves with the code.
- The protected areas remain untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-364q`, and its last commit carries `Closes-Bead: coding-harness-364q`.
- The pull request states when Codex implemented work that a fresh Codex session reviews in phase 6.
- Special runs: none.

## Open decisions

[DETAIL] Use one fresh Codex retry after Sonnet at medium effort, matching repair; this reversible choice bounds the route. A failed model call stops; only a failed post-run check advances. Codex may run tests in its sandbox but never commits. The Z.ai key is not read or scanned on these routes; the leak check and secret rules remain. Normal route labels are `sonnet`, `codex` and `haiku`; `stage-1` remains exclusive to the explicit override. A fresh Codex session reviews Codex implementation, and the pull request discloses it. The draft fallback remains outside this change, preserving the accepted ADR 0016 decision.
