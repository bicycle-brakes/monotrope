---
title: "Spec — model-registry-routes"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-psfl
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, model-routing]
class: architectural
appetite: 16
adr_files: []
neighbours: []
---

# Spec — model registry routes

The runner uses the maintainer-held registry to choose and execute its declared model routes (bead `coding-harness-psfl`, model registry routes). Research: `research.md`; decisions: `decisions.md`.

## Problem

- At baseline `bf52f67f702b`, runner code, prompts and endpoint declarations repeated model choices and effort, allowing them to diverge (research pointer, 2026-12-08).
- At commit `f4fef27e2` the first slice supplied the validated registry and shared admission, but the runner still selected routes from its own constants (research.md, 2026-12-08).
- The stopped implementation report of 2026-12-08 identified the simultaneous migration of all runner and swarm call paths as too large for the first slice (decisions.md, re-slice).

## Acceptance criteria

1. When a runner verb, research role or seat, availability probe or `--stage2-off` route runs, it resolves its route policy, endpoint, model, effort, data class, call limits, attempts and pauses from the registry where declared, with research call limits retained in `research-swarm-limits.yaml`.
   *Refuted by:* Any such call selects a declared value from an independent constant or uses a different value from the registry.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-11`, `decisions.md#Q-19`, `decisions.md#Q-22`, `decisions.md#Q-42`.
2. When a route list advances, it follows registry order and dispatches a later route only when its declared `when` reason holds.
   *Refuted by:* A later route runs out of order or without its trigger.
   *Basis:* `decisions.md#Q-18`, `decisions.md#Q-24`.
3. When implement or repair selects its work route, implement uses Sonnet then Codex and repair uses Codex twice then Sonnet, subject to declared fallback triggers and endpoint skipping.
   *Refuted by:* A different route order or count is selected, or an unconfined OpenCode Go write route is dispatched.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-18`, `decisions.md#Q-28`, `decisions.md#Q-37`.
4. When Codex drafts or reviews, its effort is high.
   *Refuted by:* Either call dispatches at a different effort.
   *Basis:* `decisions.md#Q-9`.
5. When Codex repairs, its effort is medium.
   *Refuted by:* Repair dispatches Codex at another effort.
   *Basis:* `decisions.md#Q-9`.
6. When admission refuses a route, the runner identifies the refused route in a notice and tries the next declared route.
   *Refuted by:* A refused route dispatches, its notice omits the route, or an eligible next route is not tried.
   *Basis:* `decisions.md#Q-18`.
7. If a route-list call matches its endpoint's declared usage-limit or unreachable pattern, remaining attempts on that route and later routes on that endpoint are skipped.
   *Refuted by:* A matching failure retries that route or dispatches a later route on the same endpoint.
   *Basis:* `decisions.md#Q-24`, `decisions.md#Q-37`.
8. If a route-list failure matches no declared usage-limit or unreachable pattern, existing retry and fallback rules remain in force.
   *Refuted by:* An unmatched failure skips an otherwise eligible retry or fallback.
   *Basis:* `decisions.md#Q-24`, `decisions.md#Q-37`.
9. When a cost-filled review or research member fails with a recognized usage limit or unreachable failure, the stage retains its per-member dropping and replacement rules.
   *Refuted by:* The stage skips all remaining members on that endpoint solely because one member failed.
   *Basis:* `decisions.md#Q-19`, `decisions.md#Q-25`, `decisions.md#Q-37`, `decisions.md#Q-40`.
10. When bounded or spike exploration runs, it uses Haiku.
    *Refuted by:* Such exploration uses another model.
    *Basis:* `decisions.md#Q-21`.
11. When the final draft fallback runs, it uses Sonnet at medium effort.
    *Refuted by:* The fallback uses another model or effort.
    *Basis:* `decisions.md#Q-21`.
12. When Codex implements, its effort is medium.
    *Refuted by:* Implement dispatches Codex at another effort.
    *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`.
13. When `prepare-explore --seats` overrides research seats, the selection applies only to that run and is recorded in its run record.
    *Refuted by:* The override persists into another run or is absent from the record.
    *Basis:* `decisions.md#Q-33`, `decisions.md#Q-38`.
14. When a research-seat override names a model, it is accepted only if admitted for research by its endpoint under the registry policy with applicable read and valid terms, including the free-research exemption.
    *Refuted by:* An ineligible model is accepted or an eligible free model is refused solely for missing terms.
    *Basis:* `decisions.md#Q-33`, `decisions.md#Q-38`, `decisions.md#Q-39`.
15. When a model call is dispatched, the existing shared admission and leak checks apply before dispatch.
    *Refuted by:* A primary, retry, fallback, probe or swarm call bypasses either applicable check.
    *Basis:* `decisions.md#Q-3`, `decisions.md#Q-12`.
16. When a declared model violates an existing role constraint, the call is refused with a message naming the constraint.
    *Refuted by:* An invalid role model dispatches or the refusal does not identify its constraint.
    *Basis:* `decisions.md#Q-19`, `decisions.md#Q-25`.

## Non-goals

- Registry reader, shared admission and purpose-set readers belong to the first slice; code and document drift gates, kit skeleton, removal of `flash_swarm` and routing ADR amendments belong to part 2 (bead `coding-harness-1nuy`).
- No new automatic routing service, graphical editor, Hermes configuration, confined OpenCode Go write route, or first-round spec-review role is built here.
- Provider terms, data restrictions, leak-check policy, historical decision text and the documented limitation of switching models inside an interactive session remain unchanged.

## Protected areas

- Customer instances and their data remain outside the framework change.
- Maintainer-held declarations are edited only by the orchestrator when needed; implementation and repair attempts do not edit held paths.

## Definition of Done

- `make verify` passes on the final head; planted-fault tests exercise route resolution and endpoint failure handling.
- The implementation and this change's artifacts move together; routing ADR amendments remain in part 2.
- The pull request file list confirms protected areas and non-goals; the implementation diff in `scripts/` is measured, and any excess over 800 added plus deleted lines is named in the pull request (decisions.md, slice detail S-1).
- The pull request closes `coding-harness-psfl` (model registry routes), with `Closes-Bead: coding-harness-psfl` in its last commit.
- Special runs: none beyond the checks above.

## Open decisions

[DETAIL] Match each declared regular expression against combined standard output and standard error; an optional exit-status list narrows a match and cannot match alone, preserving the recorded failure classification (decisions.md, round 4 S-21).

[DETAIL] Move only limits bounding model calls; retain tool, git, verify, red-first and kill-drain limits in code, and use the research-swarm limits file for research calls (decisions.md, round 2 S-12).

[DETAIL] Keep role constraints that validate rather than select models; their future declaration is deferred to part 2 (decisions.md, round 4 S-20).
