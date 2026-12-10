---
title: "Spec — implement-without-zai"
status: accepted
implementation_status: done
date: 2026-12-04
last_reviewed: 2026-12-07
updated: 2026-12-07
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
8. When an implement attempt produces changes, the existing post-run verification applies before its work is accepted, including full `make verify` when targeted coverage is unsafe.
   *Refuted by:* changes are accepted without a passing targeted check or the admitted full verification.
9. When Codex implements, it may run tests in its sandbox and does not commit.
   *Refuted by:* its instructions forbid tests or allow a commit.
10. When normal implement and small-change explore record their attempts, their route labels are `sonnet`, `codex` and `haiku` respectively, and their explicit `--stage2-off` routes use `stage-1`; implement writes the Stage-1 route block, and explore keeps its audit line in `research.md`.
    *Refuted by:* a normal implement or small-change explore attempt is labelled `stage-1` or writes that block.
11. When the current route documentation named in Definition of Done is read, it describes the implemented explore and implement routes consistently.
    *Refuted by:* a named current route statement prescribes the displaced Z.ai route or a different implement order.

12. When both normal implement attempts fail their post-run checks, implement exits 1 without a checkpoint commit or a third attempt.
    *Refuted by:* a third attempt or checkpoint occurs, or the exit status is not 1.
13. When a normal implement model call (Sonnet or Codex) fails, the runner tells the user to start implement again, whether or not it restored files.
    *Refuted by:* the advice recommends `--stage2-off` or omits restarting implement.

## Non-goals

- Changing the draft fallback, research swarm, review loop, repair routes, subscription declarations or historical run accounting.
- Retiring Z.ai globally, changing other model terms, or implementing the parent model registry.
- Amending ADR 0007 decision 5, ADR 0011 decision 2, ADR 0017 decision 6 and ADR 0020 decision 1; the parent registry change will reconcile their accepted route decisions. This pull request explicitly names all four departures for the maintainer.

## Protected areas

The customer instance is out of bounds. Model endpoint declarations and historical ADRs are outside this change's scope.

## Definition of Done

- `make verify` green.
- The current route documentation in `docs/WORKFLOW.md`, `docs/how-it-works.md`, `prompts/01-explore.md`, `prompts/03-plan.md` and `prompts/04-implement.md` moves with the code, as do criteria 1 and 4 in `plans/specs/implementation-verification/spec.md`: criterion 4 names Sonnet followed by one Codex attempt, and criterion 1 no longer names a Flash attempt.
- `README.md` and `AGENTS.md` are written by the maintainer: the pull request proposes the exact new text for their route statements, and the maintainer applies it.
- The protected areas remain untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-364q`, and its last commit carries `Closes-Bead: coding-harness-364q`.
- The pull request states when Codex implemented work that a fresh Codex session reviews in phase 6.
- Special runs: none.

## Open decisions

[DETAIL] Use one fresh Codex retry after Sonnet at medium effort, matching repair; this reversible choice bounds the route. A failed model call stops; only a failed post-run check advances. Codex may run tests in its sandbox but never commits. A stored Z.ai key is read only to keep it out of files, records and prompts, and its absence blocks nothing; the leak check and secret rules remain. Normal route labels are `sonnet`, `codex` and `haiku`; `stage-1` is reserved for the explicit override within implement and explore; repair retains its existing record. A fresh Codex session reviews Codex implementation, and the pull request discloses it. The draft fallback remains outside this change, preserving the accepted ADR 0016 decision.
