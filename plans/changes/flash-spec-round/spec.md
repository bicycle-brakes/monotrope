---
title: "Spec — flash-spec-round"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-08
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

1. When a change has no completed Flash round and no Opus review, spec-review starts a Flash round before the first Opus attempt.
   *Refuted by:* Opus starts first.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`

2. When a Flash round has at least one successful pass, subsequent spec-review calls for the change do not start another Flash round.
   *Refuted by:* A second round starts.
   *Basis:* `decisions.md#Q-9`

3. When an unavailable round was skipped and no Opus review has completed, the next spec-review call retries the Flash round.
   *Refuted by:* The skip prevents a retry.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-9`

4. When an Opus review has completed, later spec-review calls do not start a Flash round.
   *Refuted by:* A later Opus round starts a Flash round.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-9`

5. When a Flash round runs, it uses the centrally declared OpenCode Go model for each declared pass.
   *Refuted by:* A pass uses a different model.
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

12. When a pass returns findings, each is recorded as a SPEC row with a unique ID identifying the pass and row.
   *Refuted by:* Two passes produce the same ID or a finding is lost.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`

13. When Flash findings require triage, the orchestrator settles their ambiguities as details with reasons before Opus starts.
   *Refuted by:* Opus starts with an unresolved Flash ambiguity.
   *Basis:* `decisions.md#Q-10`

14. While a Flash finding is untriaged, spec-review refuses to start Opus, exits 2 and identifies the outstanding rows.
   *Refuted by:* Opus starts or the refusal omits an outstanding row.
   *Basis:* `decisions.md#Q-4`

15. While a taken Flash finding is unrepaired, spec-review refuses to start Opus, exits 2 and identifies the outstanding rows.
   *Refuted by:* Opus starts or the refusal omits an outstanding row.
   *Basis:* `decisions.md#Q-4`

16. When a taken Flash finding is redrafted, the current spec body fingerprint differs from the fingerprint recorded for the Flash round.
   *Refuted by:* Opus starts after a taken finding with the same body fingerprint.
   *Basis:* `decisions.md#Q-4`

17. When a Flash round returns findings, spec-review exits 0 and prints `next: triage <change>`.
   *Refuted by:* The call reports another exit code or omits the next step.
   *Basis:* `decisions.md#Q-4`

18. When a Flash round completes without findings, the first Opus review starts in the same call.
   *Refuted by:* The call stops before Opus.
   *Basis:* `decisions.md#Q-4`

19. When a pass fails after one retry, times out, or remains unreadable after one format reminder, its failure and reason are recorded.
   *Refuted by:* The failure is silent.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-9`

20. When no pass answers, the round is recorded as skipped with a reason and Opus may start.
   *Refuted by:* The missing answers block Opus or the skip has no reason.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-9`

21. When at least one pass answers, the round counts as completed even if other passes fail.
   *Refuted by:* A partial successful round is treated as a skip.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-9`

22. When an Opus attempt falls back to a substitute reviewer, no Flash round starts between the failed Opus attempt and that fallback.
   *Refuted by:* A Flash pass starts between them.
   *Basis:* `decisions.md#Q-3`

23. When the Flash round is recorded, it does not consume any of the three Opus spec-review rounds.
   *Refuted by:* The Opus counter includes the Flash record.
   *Basis:* `decisions.md#Q-1`

24. When the Flash round runs, it does not consume the implementation review loop ladder.
   *Refuted by:* The implementation review ladder advances.
   *Basis:* `decisions.md#Q-7`

25. When any Flash model call is made, the leak check runs first and a BLOCK prevents the call and fallback.
   *Refuted by:* A model call or fallback runs after a BLOCK.
   *Basis:* `decisions.md#Q-9`

26. When the decision pull request is prepared, it amends ADR 0007 decision 6 and ADR 0016 to describe the pre-round.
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

[DETAIL] A Flash row is triaged when its status is `taken`, `rejected — <reason>`, or it has a reasoned `[DETAIL]` answer; the orchestrator records the disposition in the findings or decisions. The Flash block records the reviewed body fingerprint and uses IDs `F<pass>-<n>`; these make repairs and independent pass findings traceable (S-6, S-8).

[DETAIL] A clean round proceeds in the same call; findings pause for triage, while an unsuccessful round is retried on a later call. This avoids repeating a completed round and makes the next action explicit (S-1, S-7, S-9).

[DETAIL] The central declaration lists named roles and their text, plus a role-free pass. It is independent of the implementation review swarm because the later single-model decision replaces that selection (S-3, S-4).

[DETAIL] The existing rejection of `--stage2-off` stays in place, so it is not a new acceptance criterion (S-10).
