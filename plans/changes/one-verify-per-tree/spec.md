---
title: "Spec — one-verify-per-tree"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-8etv
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, verification]
class: feature
appetite: 8
change: one-verify-per-tree
adr_question: {proposed: "yes", reason: "The change amends existing accepted architecture decisions about full verification."}
adr_files: [docs/adr/0017-codex-repairs-taken-findings.md, docs/adr/0021-review-swarms-until-clean.md, docs/adr/0025-targeted-check-after-repair.md]
neighbours: [plans/changes/review-scoped-recheck/spec.md, plans/changes/archive/2026-12-07-enqueue-pr/spec.md, plans/changes/archive/2026-12-07-ladder-next-step/spec.md, plans/changes/phase6-mark-meaning/spec.md]
---

# Spec — one-verify-per-tree

A matching green full verification can be reused across the three callers that require it (bead `coding-harness-8etv`). Research: `research.md`. Decisions: `decisions.md`. This is a draft pending the research handoff.

## Problem

At research baseline `47afaf70383b` on 2026-12-10, phase 6 ran a fresh full verification on every invocation, including re-checks, without retaining a proof; implementation and repair could also run it (`research.md`, supported claim `273fae9ab64781fe697f569ebbdc4cd0/1/opencode-go:deepseek-v4.1-flash/C4`). The research records 129 of 151 full runs with uncommitted changes from 2026-11-04 through 2026-11-09, so commit identity alone misses many checked trees. The three-re-check limit and progress condition are not enforced by the runner (`decisions.md#Q-5`).

## Terms

**Proof:** evidence of a successful complete verification and the inputs it checked. **Re-check:** a phase-6 review following an earlier phase-6 review. **Open finding:** a finding still requiring disposition or repair. The existing meaning of `fix-r` applies.

## Acceptance criteria

1. When a full verification succeeds, its proof identifies the checked tree content, gate list, CI requirements and Python version.
   *Refuted by:* A green result has no identity for one of these inputs.
   *Basis:* `decisions.md#Q-1`.
2. When a proof matches all four inputs, it remains usable regardless of age.
   *Refuted by:* A matching proof is refused solely because time passed.
   *Basis:* `decisions.md#Q-1`.
3. When any proof input differs or cannot be measured, the earlier proof is not used.
   *Refuted by:* An unknown or changed input matches an earlier proof.
   *Basis:* `decisions.md#Q-1`.
4. When a full verification fails, times out or cannot start, it produces no green proof.
   *Refuted by:* A later caller reuses its failed result as green.
   *Basis:* `decisions.md#Q-1`.
5. When implementation attempt verification, repair fallback or phase 6 requires full verification, it uses an existing matching green proof.
   *Refuted by:* Any of the three starts another full run despite a matching proof.
   *Basis:* `decisions.md#Q-3`.
6. When any of these three callers requires full verification and no matching proof exists, it may start a full run to obtain one.
   *Refuted by:* A caller treats the absence of a proof as green.
   *Basis:* `decisions.md#Q-3`.
7. When CI has passed the full required verification on a pushed commit with matching proof inputs, its result can prove the matching local tree.
   *Refuted by:* Review repeats a local full run despite a matching CI proof.
   *Basis:* `decisions.md#Q-2`.
8. When a lane uses CI as proof before phase 6, its pull request is opened as a draft before that review.
   *Refuted by:* The review uses CI proof without the draft pull request.
   *Basis:* `decisions.md#Q-2`.
9. When a draft pull request is submitted to the merge queue, it is refused until marked ready.
   *Refuted by:* The queue accepts the draft.
   *Basis:* `decisions.md#Q-2`.
10. When a phase-6 call uses a proof, its call record identifies that proof.
   *Refuted by:* The call record omits the proof used.
   *Basis:* `decisions.md#Q-3`.
11. When three phase-6 re-checks have been performed for a change, the runner stops before a fourth and refers the change to the maintainer.
   *Refuted by:* A fourth re-check starts without a maintainer decision.
   *Basis:* `decisions.md#Q-5`.
12. When the runner evaluates re-check progress, it requires strictly fewer open findings than in the preceding round.
   *Refuted by:* Progress is accepted when the open count stays equal or rises.
   *Basis:* `decisions.md#Q-5`.
13. When the runner evaluates re-check progress, it requires no new fix-r finding caused by the lane’s own repair.
   *Refuted by:* Progress is accepted despite a new such finding.
   *Basis:* `decisions.md#Q-5`.
14. When the runner reads review results for the cap and progress check, it validates them against a declared machine-readable schema.
   *Refuted by:* Malformed or missing required result data is accepted as valid.
   *Basis:* `decisions.md#Q-5`.

The three callers retain their distinct duties: implementation checks its attempt, repair checks its fallback, and phase 6 checks the reviewed tree. Each may start a full run only when no matching proof is available; none needs a separate run merely because it is a different caller.

## Non-goals

Changing the CI run after a queue merge on main, changing review-loop round limits or model routing, and replacing full verification with a partial test run are outside this change.

## Protected areas

The customer instance and tracker internals are outside this change. Held paths are edited only by the orchestrator.

## Definition of Done

- `make verify` green, including the interview and research-handoff gates.
- The three ADR amendments in the header, affected workflow and prompt text, and neighbouring specification move with the code.
- Protected areas and non-goals remain untouched.
- The pull request closes `coding-harness-8etv`, with its `Closes-Bead` trailer.
- Special runs: none.

## Open decisions

[DETAIL] Eight hours including repair is the phase-4 stop because this changes shared verification and review boundaries.

[DETAIL] A missing or unmeasurable proof cannot match; this avoids treating uncertainty as a green result.

[DETAIL] The proof identifies actual checked content rather than a commit alone, so uncommitted content can be represented.

The research handoff remains unresolved: its items need maintainer-answered records. The ADR draft instruction also requires a new ADR when the proposal is yes, while `decisions.md#Q-4` explicitly chooses amendments and no new ADR; neither instruction is silently overridden here.
