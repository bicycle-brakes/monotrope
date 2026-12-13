---
title: "Spec — flash-spec-round"
status: accepted
implementation_status: done
date: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1ajx
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, stage-2]
class: architectural
adr_files: [docs/adr/0007-stage-2-reviews-by-codex-and-glm.md, docs/adr/0016-codex-drafts-and-opus-reviews-the-spec.md]
neighbours: [plans/changes/archive/2026-11-26-mandatory-spec-review/spec.md, plans/changes/adr-0021-consumed-ladder/spec.md, plans/changes/review-diff-4000/spec.md, plans/changes/ladder-next-step/spec.md, plans/changes/stage2-off-reason/spec.md]
---

# Spec — `flash-spec-round`

A centrally configured model reviews the whole spec in five passes before the first eligible Opus review (bead `coding-harness-1ajx`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At research baseline `0108217db175` on 2026-12-05, phase 2a starts with Opus and has no cheap pre-round; repeated shallow findings can consume the three review rounds (research.md, Topic and architecture comparison). The existing implementation review swarm reviews a diff, not the complete spec, and has a separate ladder (research.md, architecture comparison). The maintainer subsequently replaced the proposed three-model swarm with five passes of one model (decisions.md Q-9, recorded 2026-12-08).

## Acceptance criteria

1. When a change has no completed Flash round, no qualifying phase-2a review block and fewer than two consecutive skips, spec-review starts a Flash round before the first Opus attempt.
   *Refuted by:* Opus starts first.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`

2. When a Flash round has at least one successful pass, subsequent spec-review calls for the change do not start another Flash round.
   *Refuted by:* A second round starts.
   *Basis:* `decisions.md#Q-9`

3. When an unavailable round was skipped and no qualifying phase-2a block exists, spec-review retries the Flash round on the next call after the first consecutive skip.
   *Refuted by:* The skip prevents a retry.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-9`

4. When a qualifying phase-2a review block exists, including a declared-fallback block awaiting re-check, later spec-review calls do not start a Flash round.
   *Refuted by:* A later Opus round starts a Flash round.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-9`

5. When a Flash round runs, its passes run in parallel using the centrally declared OpenCode Go model and the configured spec-review call limit for each attempt of each pass.
   *Refuted by:* A pass uses a different model, runs sequentially, or ignores the configured call limit.
   *Basis:* `decisions.md#Q-9`

6. When the configuration ships, its model is DeepSeek v4.1 Flash and its role passes cover ambiguity, testability, contradiction and gaps, plus one pass without a role.
   *Refuted by:* A default role, model or role-free pass is missing.
   *Basis:* `decisions.md#Q-9`

7. When the central declaration changes the model or the named role texts and their set, the next round follows the new declaration without a code edit.
   *Refuted by:* An added, removed, renamed or edited role or changed model is ignored.
   *Basis:* `decisions.md#Q-9`

8. When a pass runs, it receives the entire spec including front matter without a line limit.
   *Refuted by:* Any part of the spec is omitted.
   *Basis:* `decisions.md#Q-7`, `decisions.md#Q-9`

9. When a pass runs, it can read the decisions, research, claimed ADRs and neighbour specs using read-only tools.
   *Refuted by:* A required source is inaccessible.
   *Basis:* `decisions.md#Q-8`, `decisions.md#Q-9`

10. When a role pass runs, its instructions contain the spec-review prompt followed by its declared role text.
   *Refuted by:* The base prompt or role text is absent.
   *Basis:* `decisions.md#Q-9`

11. When the role-free pass runs, its instructions contain the spec-review prompt without an added role text.
   *Refuted by:* A role text is added or the base prompt omitted.
   *Basis:* `decisions.md#Q-9`

12. When a pass returns findings, each is recorded as a SPEC row with a unique ID identifying the pass and row, alongside the declared pass role name, or the label `role-free` for the pass without a role.
   *Refuted by:* Two passes produce the same ID, a finding is lost, or its role name is absent.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`

13. When Flash findings require triage, the orchestrator settles ambiguity rows before Opus starts by taking and redrafting, rejecting with a reason, or recording a reasoned detail for an ambiguity or MINOR row.
   *Refuted by:* Opus starts with an unresolved Flash ambiguity.
   *Basis:* `decisions.md#Q-10`

14. While a Flash finding is untriaged, spec-review refuses to start Opus, exits 2 and identifies the outstanding rows.
   *Refuted by:* Opus starts or the refusal omits an outstanding row.
   *Basis:* `decisions.md#Q-4`

15. While a taken Flash finding is unrepaired, spec-review refuses to start Opus, exits 2 and identifies the outstanding rows; a taken finding counts as repaired only when the spec body fingerprint differs from the fingerprint recorded for the Flash round.
   *Refuted by:* Opus starts or the refusal omits an outstanding row.
   *Basis:* `decisions.md#Q-4`

16. When a Flash round returns findings, spec-review exits 0 and prints `next: decide the Flash rows of <change> in findings.md, then spec-review <change>`.
   *Refuted by:* The call reports another exit code or omits the next step.
   *Basis:* `decisions.md#Q-4`

17. When a Flash round completes without findings, the first Opus review starts in the same call.
   *Refuted by:* The call stops before Opus.
   *Basis:* `decisions.md#Q-4`

18. When a pass fails, including by timeout, after one retry, or remains unreadable after one format reminder, its failure and reason are recorded.
   *Refuted by:* The failure is silent.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-9`

19. When no pass answers, the round is recorded as skipped with a reason.
   *Refuted by:* The skip or its reason is missing.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-9`

20. When at least one pass answers, the round counts as completed even if other passes fail.
   *Refuted by:* A partial successful round is treated as a skip.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-9`

21. When an Opus attempt falls back to a substitute reviewer, no Flash round starts between the failed Opus attempt and that fallback.
   *Refuted by:* A Flash pass starts between them.
   *Basis:* `decisions.md#Q-3`

22. When the Flash round is recorded, it does not consume any of the three Opus spec-review rounds.
   *Refuted by:* The Opus counter includes the Flash record.
   *Basis:* `decisions.md#Q-1`

23. When the Flash round runs, it does not consume the implementation review loop ladder.
   *Refuted by:* The implementation review ladder advances.
   *Basis:* `decisions.md#Q-7`

24. When a leak check returns BLOCK for any pass, spec-review exits 2 without starting any pass, recording a skip or starting Opus; all pass prompts are checked before any pass starts.
   *Refuted by:* The call continues, records a skip, starts Opus or exits with another code.
   *Basis:* `decisions.md#Q-9`

25. When the decision pull request is prepared, it amends ADR 0007 decision 6 and ADR 0016 to describe the pre-round.
   *Refuted by:* Either amendment is missing or a new ADR number is adopted.
   *Basis:* `decisions.md#Q-5`

26. When the first consecutive Flash round is skipped, spec-review exits 0 and prints `next: spec-review <change>` without starting Opus.
   *Refuted by:* Opus starts, the exit code differs, or the next step is absent.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-11`

27. When a second consecutive Flash round is skipped, its record says Opus may start without a Flash round and the same call starts Opus.
   *Refuted by:* The record omits that permission or the call stops before Opus.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-11`

28. When a call would start a Flash round and its central declaration is missing, malformed, has no named roles, a named role without text, anything other than exactly one role-free entry marked `free: true` without role text, a non-OpenCode Go model or a model not admitted on its terms, spec-review exits 2 before any model call and identifies the problem.
   *Refuted by:* A model call starts, the call does not exit 2, or the problem is not identified.
   *Basis:* `decisions.md#Q-9`

29. When the default role texts are reviewed, each explicitly asks for findings beyond the base prompt's three questions in its declared aspect.
   *Refuted by:* A shipped role text fails to widen its pass beyond those questions.
   *Basis:* `decisions.md#Q-9`

## Non-goals

- Replacing Opus, changing its three-round limit or changing the implementation review loop's ladder or diff bound.
- Adopting a new ADR number; the two existing records are amended (Q-5).
- Measuring or promising a reduction in Opus findings or cost.

## Protected areas

The model's provider terms and the customer instance are outside this change.

## Definition of Done

- `make verify` green; spec-review and phase-6 review complete.
- The same pull request carries the two ADR amendments, `docs/WORKFLOW.md`, `AGENTS.md` and the model configuration with the code.
- Protected areas and non-goals are checked against the pull request file list.
- The pull request closes `coding-harness-1ajx`; its last commit carries `Closes-Bead: coding-harness-1ajx`.
- Special runs: none.

## Open decisions

[DETAIL] S-11: The first skip stops the call; a second consecutive skip permits Opus, so an outage cannot hold the lane indefinitely.

[DETAIL] S-12: A qualifying fallback block counts as a phase-2a review, preserving its re-check.

[DETAIL] S-13: A leak-check BLOCK stops the whole call, preserving the existing admission boundary.

[DETAIL] S-14: The `next:` line describes a manual orchestrator action; the existing triage verb remains for loop rows.

[DETAIL] S-15: Reasoned `[DETAIL] F<pass>-<n>: <answer>` dispositions go in `decisions.md`, never the spec body, so triage alone cannot satisfy the redraft fingerprint.

[DETAIL] S-16: The orchestrator may answer Flash ambiguities and MINOR rows as details; MAJOR and BLOCKER rows need a taken or reasoned rejected status, so substantial findings remain visible.

[DETAIL] S-17: Role instructions widen their own pass; the shared base prompt stays unchanged so the Opus scope does not widen.

[DETAIL] S-18: An unusable declaration fails closed before calls, consistent with central configuration admission.

[DETAIL] S-19: Passes run in parallel with the existing configured spec-review call limit (30 minutes at 2026-12-08), bounding a round without introducing another limit.

[DETAIL] S-20: The fingerprint condition is part of criterion 15, where it actually governs admission.

[DETAIL] S-21: Each pass's role name is recorded beside its row IDs, making a role rename observable.

[DETAIL] Flash rows use IDs `F<pass>-<n>` and the existing refusal of `--stage2-off` remains unchanged; both preserve established boundaries.

[DETAIL] S-22: Validate the declaration only when a Flash round would start, so later Opus reviews do not depend on it.

[DETAIL] S-23: Exactly one entry marked `free: true` has no role text; named roles require text, and its findings use the label `role-free`, so the two cases are distinguishable.

[DETAIL] S-24: Check every pass prompt before dispatch, so a leak-check BLOCK precedes all model calls.

[DETAIL] S-25: The second skip starts Opus in that call, avoiding an unnecessary extra invocation.

[DETAIL] S-26: Phase 6 reviews the shipped role texts; the runner does not filter findings by question.

[DETAIL] S-27: A timeout gets the same retry as other failures, with the configured limit applying to each attempt.

[DETAIL] S-28: Reading B: a Flash row is detail-eligible only when its Severity cell is exactly `MINOR` or `[AMBIGUITY]`, as the existing detail rule reads it; a MAJOR or BLOCKER row needs `taken` or a reasoned `rejected` whatever its Finding begins with, and the runner enforces this: while such a row is untriaged, spec-review exits 2 before Opus starts.

[DETAIL] S-30: Reading B: "beyond" lifts the limit to the three questions for the role's own aspect only; a role text that focuses its pass on its aspect satisfies the criterion, and only the contradiction role widens its pass.

[DETAIL] S-31: A retry or a format-reminder prompt is checked when it is sent, so the rule that an admission from before UTC midnight authorizes no later call stays; a BLOCK or lapsed terms at that point records that pass alone as failed under criterion 18 and keeps the rows the other passes returned.
