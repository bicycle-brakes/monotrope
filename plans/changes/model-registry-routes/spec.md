---
title: "Spec — model-registry-routes"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-10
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
2. When a route list advances after an ordinary event, one shared decision function scans later routes in order for the first whose `on` contains the latest event, or ends the step if none matches.
   *Refuted by:* A verb decides independently, an eligible later route is skipped, or a route runs without the latest declared event.
   *Basis:* `decisions.md#Q-46`.
3. When implement or repair selects its work route, implement uses Sonnet then Codex and repair uses Codex twice then Sonnet, subject to declared fallback triggers and endpoint skipping.
   *Refuted by:* The shipped registry selects a different route order or count.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-18`, `decisions.md#Q-28`, `decisions.md#Q-37`.
4. When Codex drafts or reviews, its effort is high.
   *Refuted by:* Either call dispatches at a different effort.
   *Basis:* `decisions.md#Q-9`.
5. When Codex repairs, its effort is medium.
   *Refuted by:* Repair dispatches Codex at another effort.
   *Basis:* `decisions.md#Q-9`.
6. When admission refuses a route, the runner identifies the refused route in a notice and advances to the next declared route on another endpoint regardless of its `on` events.
   *Refuted by:* A refused route dispatches, its notice omits the route, its route label is ambiguous, or a next route on another endpoint is not tried.
   *Basis:* `decisions.md#Q-18`.
7. If a route-list call exits non-zero and matches its endpoint's declared usage-limit or unreachable pattern, remaining attempts on that route and later routes on that endpoint are skipped and the next declared route on another endpoint runs regardless of its `on` events.
   *Refuted by:* A matching failure retries that route or dispatches a later route on the same endpoint or stops despite a next route on another endpoint.
   *Basis:* `decisions.md#Q-24`, `decisions.md#Q-37`.
8. If a route-list failure matches no declared usage-limit or unreachable pattern, existing retry and fallback rules and terminal stops remain in force; moved HEAD, a rolled-back checkpoint, an exposed credential and every other outcome that ends the step today without fallback produce `stop`, which ends the step.
   *Refuted by:* An unmatched failure skips an otherwise eligible retry or fallback, or a terminal stop dispatches a later route.
   *Basis:* `decisions.md#Q-24`, `decisions.md#Q-37`.
9. When a cost-filled review or research member fails with a recognized usage limit or unreachable failure, the stage uses the registry failure patterns and retains its per-member dropping and replacement rules.
   *Refuted by:* The stage uses an independent pattern or skips all remaining members on that endpoint solely because one member failed.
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
13. When `prepare-explore --seats` overrides research seats, any seat including a pinned preferred seat can be replaced, and the selection applies only to that run and is recorded durably in the run identity line in the slim swarm envelope of `research.md` as `seats override: <role>=<model>` for each override.
    *Refuted by:* A pinned seat cannot be replaced, the override persists into another run, or it is absent from that identity line.
    *Basis:* `decisions.md#Q-33`, `decisions.md#Q-38`, `decisions.md#Q-50`.
14. When a research-seat override names a model, it is accepted only if its uniquely determined or explicitly named declaring endpoint admits it for research under the registry policy with applicable read and valid terms, including the free-research exemption.
    *Refuted by:* A model absent from all endpoints, or declared on multiple endpoints without an endpoint named, is accepted; an ineligible model is accepted; or an eligible free model is refused solely for missing terms.
    *Basis:* `decisions.md#Q-33`, `decisions.md#Q-38`, `decisions.md#Q-39`, `decisions.md#Q-50`.
15. When a model call is dispatched, the existing shared admission and leak checks apply before dispatch.
    *Refuted by:* A primary, retry, fallback, probe or swarm call bypasses either applicable check.
    *Basis:* `decisions.md#Q-3`, `decisions.md#Q-12`.
16. When a step’s declaration violates an existing role constraint, that step alone stops before any route with a message naming the constraint.
    *Refuted by:* Any route dispatches for the step or the refusal does not identify its constraint.
    *Basis:* `decisions.md#Q-19`, `decisions.md#Q-25`.

17. When the registry is read, it rejects unknown fallback events and represents route triggers with `on` rather than free-text `when`, subject to the temporary legacy compatibility rule below.
    *Refuted by:* An unknown event is accepted, or a declaration forbidden by the validation rules below is accepted.
    *Basis:* `decisions.md#Q-46`.
18. When fallback notices describe an event, their prose is generated from the shared event vocabulary.
    *Refuted by:* A notice uses independently maintained trigger prose.
    *Basis:* `decisions.md#Q-46`.
19. When research trios are prepared, their declared seat count and pinned preferred seats come from the registry; during transition only, a missing count uses the existing endpoint layout with a notice, while a declared count always wins.
    *Refuted by:* The endpoint layout overrides a declared count, a missing count fails to use the existing layout with a notice, a preferred seat is absent without an override, a code constant overrides a declared preferred seat, or a declared count is not a positive integer or is smaller than the preferred-seat list and is accepted.
    *Basis:* `decisions.md#Q-33`, `decisions.md#Q-46`, `decisions.md#Q-48`, `decisions.md#Q-50`.
20. When a review-loop round runs, its shared deadline derives from the same registry reviewer timeout that bounds each reviewer call.
    *Refuted by:* Changing the timeout changes only one of those limits.
    *Basis:* `decisions.md#Q-42`.
21. When a new spec review is recorded, it records the model declared for the route that actually ran at call time, and its heading shows that model’s id, prefixed with `fallback` for a route after the first.
    *Refuted by:* The review block omits that model, records the current model later instead, or misstates the route position.
    *Basis:* `decisions.md#Q-47`.
22. When a spec-review block is checked for qualification, it is checked against its recorded model at call time; older blocks without that record retain the existing check against `claude-opus-5-5` or the declared fallback.
    *Refuted by:* A later registry change invalidates a qualifying recorded review or an older qualifying block is refused, or a new block qualifies despite disagreement between its recorded model, heading id and audit-line model.
    *Basis:* `decisions.md#Q-47`.
23. When the three draft prompts state the final fallback, each names Sonnet at medium effort.
    *Refuted by:* Any of `prompts/02-spec.md`, `prompts/02b-design.md`, or `prompts/03-plan.md` still names GLM as that fallback or omits the medium effort.
    *Basis:* `decisions.md#Q-21`, `decisions.md#Q-45`.

Route declarations may carry a step-unique `label` of lowercase letters, digits and hyphens; without it the label is `route-<position>`. Notices and existing audit and runner-route records use that label. A reader refuses `on` on the first route, empty `on`, `on` containing `limit`, `refused` or `stop`, and a later route lacking both `on` and legacy `when`. Only non-zero call exits are matched against failure patterns; timeout, failed post-run check and unreadable outcomes retain their own events regardless of output text.

## Non-goals

- Registry reader changes beyond validation of `on` and trio `count`, shared admission and purpose-set readers belong to the first slice; code and document drift gates, kit skeleton, removal of `flash_swarm` and routing ADR amendments belong to part 2 (bead `coding-harness-1nuy`).
- No new automatic routing service, graphical editor, Hermes configuration, confined OpenCode Go write route, or first-round spec-review role is built here.
- Provider terms, data restrictions, leak-check policy, historical decision text and the documented limitation of switching models inside an interactive session remain unchanged.

## Protected areas

- Customer instances and their data remain outside the framework change.
- Maintainer-held declarations are edited only by the orchestrator when needed; implementation and repair attempts do not edit held paths.

## Definition of Done

- Phase 6 reviews the shipped registry against the fixed route and effort values in criteria 3–5 and 10–12; planted-registry tests separately prove dispatch follows declared values, without adding the deferred drift gate.

- `make verify` passes on the final head; planted-fault tests exercise route resolution and endpoint failure handling.
- The implementation and this change's artifacts move together; routing ADR amendments remain in part 2; the orchestrator updates `prompts/02-spec.md`, `prompts/02b-design.md` and `prompts/03-plan.md`.
- The pull request file list confirms protected areas and non-goals; the implementation diff in `scripts/` is measured, and any excess over 800 added plus deleted lines is named in the pull request (decisions.md, slice detail S-1).
- The pull request closes `coding-harness-psfl` (model registry routes), with `Closes-Bead: coding-harness-psfl` in its last commit.
- Special runs: none beyond the checks above.

## Open decisions

[DETAIL] Match each declared regular expression against combined standard output and standard error; an optional exit-status list narrows a match and cannot match alone, preserving the recorded failure classification (decisions.md, round 4 S-21).

[DETAIL] Move only limits bounding model calls; retain tool, git, verify, red-first and kill-drain limits in code, and use the research-swarm limits file for research calls (decisions.md, round 2 S-12).

[DETAIL] Keep role constraints that validate rather than select models; their future declaration is deferred to part 2 (decisions.md, round 4 S-20).

[DETAIL] The shipped registry has no OpenCode Go write route; no additional ban is introduced (slice review S-9).

[DETAIL] S-12: Prove declared settings with planted registries; remove the parity test with the constants it compares, and check that every shipped step resolves to a route without fixing model names.

[DETAIL] S-13: Extend the existing reader and its tests only for `on` and trio `count`; other reader work remains in the first slice.


[DETAIL] S-15: The shared decision function chooses repeats as well as next routes: with attempts left, `call_failed`, `check_failed`, `timed_out`, and `unreadable` repeat the route; `limit` and `refused` never repeat. The verb applies the declared pause.

[DETAIL] S-16: A role constraint stops only the step whose own declaration violates it, leaving unrelated steps runnable.

[DETAIL] S-17: The record and heading identify the route that actually ran; legacy blocks headed `Opus 5.5` retain their existing qualification check.

[DETAIL] S-27: Reading B. Stop outcomes are checked first: a moved HEAD, a rolled-back checkpoint or an exposed credential ends the step with `stop` even when the same call also matches a usage-limit or unreachable pattern; no later route runs on such a state.

[DETAIL] S-28: Reading A. The reader accepts the optional route key `label` and refuses a label that is not lower-case `[a-z0-9-]+` or that repeats within a step; this is the third and last reader change of this slice beside `on` and `count`.

[DETAIL] S-29: Reading B. A `--seats` list as long as the trio's open seats keeps its present meaning and the pinned seat stays; a list as long as the declared `count` replaces every seat in the registry's seat order, the pinned seat first; any other length is refused with both lengths named.

[DETAIL] S-30: A `--seats` item is `<model>` or `<endpoint>:<model>`. A bare model resolves to the one endpoint that declares it in the registry; a model declared on several endpoints is refused unless the item names the endpoint; an endpoint that does not declare the model is refused. A seat may so run on an endpoint other than `opencode-go`.

[DETAIL] L5-1: The transition of criterion 19 ends inside this change: the shipped registry declares `count: 3` for both trios, and the orchestrator removes the endpoint layout (`repository_seats`, `online_seats`) from `model-endpoints.yaml`, as the plan says. The reader for a missing count stays for a declaration that still carries a layout; against the shipped declaration a registry without a count is refused by name ("… must list exactly three seats"), never seated from an empty layout.

[DETAIL] S-31: Reading A. The heading id is the record: a new block is headed with the model id the registry declared for the step, and the check compares that id with the block's audit-line model. No further field is written; the refutation part "recorded model disagrees with heading id" does not apply.


The ordinary events are `call_failed`, `check_failed`, `timed_out` and `unreadable`. Draft routes two and three declare all four; the spec-review fallback declares `call_failed`, `timed_out` and `unreadable`; implement’s Codex route and repair’s second and third routes declare `check_failed`. During migration, legacy `when` without `on` means all four ordinary events and emits a route notice; both together are refused. `limit` and `refused` advance to another endpoint regardless of `on`; `stop` ends the step.
