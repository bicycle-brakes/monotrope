---
title: "Spec — flash-spec-round"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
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

1. When the first eligible Opus spec review is requested, the existing spec-review entry point runs one Flash spec round before that review.
   *Refuted by:* Opus starts first or a second verb is required.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`

2. When the Flash spec round runs, the configured OpenCode Go model is called in four distinct roles: ambiguity, testability, contradiction and gaps.
   *Refuted by:* A role is missing or uses another model.
   *Basis:* `decisions.md#Q-9`

3. When the Flash spec round runs, the same model makes a fifth pass without a reviewer role.
   *Refuted by:* The fifth pass has a role or uses another model.
   *Basis:* `decisions.md#Q-9`

4. When the model or roles are changed centrally, the next Flash spec round uses the changed configuration without a code edit.
   *Refuted by:* A configuration-only change is ignored.
   *Basis:* `decisions.md#Q-9`

5. When a Flash pass reviews the spec, it receives the entire spec without a line limit.
   *Refuted by:* A suffix of a long spec is omitted.
   *Basis:* `decisions.md#Q-7`, `decisions.md#Q-9`

6. When the Flash round produces findings, each finding is recorded as a SPEC row with its originating pass identifiable.
   *Refuted by:* A finding is lost or its pass cannot be identified.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`

7. While Flash findings remain untriaged, the first Opus review does not start.
   *Refuted by:* Opus starts with an open Flash finding.
   *Basis:* `decisions.md#Q-4`

8. When a Flash finding is taken, the spec is redrafted before the first Opus review.
   *Refuted by:* Opus reviews the unrepaired spec after a finding was taken.
   *Basis:* `decisions.md#Q-4`

9. When the configured model is unreachable, the Flash round is skipped with a recorded reason and the Opus review can proceed.
   *Refuted by:* Unavailability blocks Opus or the skip has no reason.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-9`

10. When stage 2 is off or the substitute reviewer is used, no Flash round is started for that route.
   *Refuted by:* That route starts a Flash round.
   *Basis:* `decisions.md#Q-3`

11. When the Flash round is recorded, it does not consume any of the three Opus spec-review rounds.
   *Refuted by:* The counter includes the Flash record.
   *Basis:* `decisions.md#Q-1`

12. When the Flash spec round runs, it does not consume the implementation review loop ladder.
   *Refuted by:* The next implementation review has a consumed ladder stage.
   *Basis:* `decisions.md#Q-7`

13. When any Flash model call is made, the existing leak check runs before that call and a BLOCK prevents it.
   *Refuted by:* A call runs after a leak-check BLOCK.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-9`

14. When the decision pull request is prepared, it amends ADR 0007 decision 6 and ADR 0016 to describe the pre-round.
   *Refuted by:* Either amendment is missing or a new ADR number is adopted.
   *Basis:* `decisions.md#Q-5`

## Non-goals

- Replacing Opus, changing its three-round limit or changing the implementation review loop's ladder or diff bound.
- Adopting a new ADR number; the two existing records are amended (Q-5).
- Measuring or promising a reduction in Opus findings or cost.

## Protected areas

The model's provider terms and the customer instance are outside this change.

## Definition of Done

- `make verify` green; spec-review and phase-6 review complete.
- The same pull request carries the two ADR amendments, `docs/WORKFLOW.md`, `prompts/02a-spec-review.md`, `AGENTS.md` and the model configuration with the code.
- Protected areas and non-goals are checked against the pull request file list.
- The pull request closes `coding-harness-1ajx`; its last commit carries `Closes-Bead: coding-harness-1ajx`.
- Special runs: none.

## Open decisions

[DETAIL] The Flash record uses its own heading and identifies each pass, so it remains distinguishable from the Opus round counter and makes triage traceable (Q-1 and Q-9).
