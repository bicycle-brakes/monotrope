---
title: "Spec — model-registry-core"
status: superseded
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-13
supersedes: plans/changes/archive/2026-12-08-one-model-registry/spec.md
superseded_by: plans/changes/archive/2026-12-13-model-registry-admission/spec.md
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, model-routing]
class: architectural
appetite: 16
adr_files: []
neighbours: [plans/changes/archive/2026-11-06-go-access-point/spec.md, plans/changes/archive/2026-11-06-kimi-admission/spec.md, plans/changes/stage2-off-reason/spec.md]
---

# Spec — model registry core

The workflow has one maintainer-held source for model routes and one admission decision for calls (bead `coding-harness-wq1m`). Research: `research.md`; decisions: `decisions.md`.

## Problem

- At baseline `bf52f67f702b`, runner constants, prompts, endpoint declarations, the research judge and kit probe repeat model choices and effort, so a change can leave them inconsistent (`research.md`, Topic and complete swarm of 2026-12-02).
- Admission and terms checks are spread across runner modules; a route can escape a check when another provider or fallback is added (`decisions.md` Q-3, 2026-12-08).
- At research baseline `bf52f67f702b`, implement could reach Z.ai, whose recorded terms expire on 2026-12-08; repair already used Codex then Sonnet (`research.md`, 2026-12-02; spec-review S-11).

## Acceptance criteria

1. While a runner step, manual phase or research-swarm seat has a declared route, its route policy, ordered fallbacks, effort and data class are specified in one checked-in registry; manual phases (interview, verify, commit, and the hand-run spec-review and review paths for a spike) are marked manual without time limits or attempt counts, research roles including topic author, finders, finder merge and judge use `research-swarm-limits.yaml` for their limits, and other existing limits and attempts retain their current values, including an explicit unlimited value where no timeout exists.
   *Refuted by:* A step, judge or spec-review fallback selects one of those values from an independent declaration; a named manual phase is missing or carries a time limit or attempt count; or a model-call limit, attempt count or retry pause outside research-swarm limits remains outside the registry.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-11`, `decisions.md#Q-19`, `decisions.md#Q-22`, `decisions.md#Q-42`.

2. While the registry is present, its path is reserved for maintainer decisions in the provenance map.
   *Refuted by:* An agent-authored change to the registry is admitted as an ordinary agent-editable change.
   *Basis:* `decisions.md#Q-1`.

3. When a model call is attempted, one shared admission decision applies the endpoint declaration, model exclusion and applicable data-class and terms rules to that call; `openai-codex` and `claude-code-plan` need no per-model terms reading, free review and free research models retain their terms-reading exemption, and online public-data research retains its allowlist exemption.
   *Refuted by:* A call bypasses admission; an eligible exempt call is refused for its exemption; an excluded model or disallowed private data class is admitted; or online public research is refused solely by the data-class allowlist.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-16`, `decisions.md#Q-17`, `decisions.md#Q-23`, `decisions.md#Q-26`, `decisions.md#Q-27`.

4. If an endpoint or applicable model terms record is missing, unreadable, invalid or expired, the call is refused before dispatch.
   *Refuted by:* A primary or fallback call dispatches using a missing or expired record.
   *Basis:* `decisions.md#Q-3`.

5. When the runner starts a model call, the existing leak check runs before that call; a model switched inside an interactive session retains its documented limitation.
   *Refuted by:* A retry, fallback, probe or swarm call reaches its provider without the leak check.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-12`.

6. When implement or repair selects its work route, implement uses Sonnet then Codex, and repair uses Codex twice then Sonnet, as delivered by pull request #504; OpenCode Go joins only once a confined write-capable route exists.
   *Refuted by:* Either work verb uses a different route order or count, or dispatches an unconfined OpenCode Go write route. A recognized usage limit skips all later routes on that endpoint (decisions.md#Q-37).
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-18`, `decisions.md#Q-28`.

7. When Codex drafts or reviews, its declared effort is high.
   *Refuted by:* Either action dispatches Codex with a different effort.
   *Basis:* `decisions.md#Q-9`.

8. When Codex repairs, its declared effort is medium.
   *Refuted by:* Repair dispatches Codex with a different effort.
   *Basis:* `decisions.md#Q-9`.

9. When the review ladder orders admitted paid models, it derives their order from declared cost as before.
   *Refuted by:* A fixed registry list overrides the cost-derived order.
   *Basis:* `decisions.md#Q-8`.

12. While the registry is used, it remains a fixed version-controlled file without a new routing service or automatic routing beyond the existing cost- and availability-filled research and review seats declared there, subject to the per-run override in criterion 22.
   *Refuted by:* A new automatic router selects a model, or existing cost-filled seats ignore the registry policy.
   *Basis:* `decisions.md#Q-10`, `decisions.md#Q-19`, `decisions.md#Q-25`, `decisions.md#Q-40`.

14. If the implementation diff in `scripts/` exceeds 800 added plus deleted lines excluding tests and generated files, the work is split into two pull requests.
   *Refuted by:* A single implementation pull request carries the entire larger diff.
   *Basis:* `decisions.md#Q-14`, `decisions.md#Q-44`.

15. When admission refuses a route, the runner announces the refusal and tries the next declared route.
   *Refuted by:* A refused route dispatches, or the next route is skipped without a notice.
   *Basis:* `decisions.md#Q-18`.

16. If a call on a declared route list fails from a usage limit or an unreachable provider, the runner cancels remaining attempts on that route and skips later routes on that endpoint using declared exit-status and output patterns, while unmatched failures retain existing retries; cost-filled review and research stages instead retain per-member dropping and replacement without skipping the endpoint.
   *Refuted by:* A recognized route-list failure retries the same endpoint or stops despite an available next endpoint; an unmatched failure bypasses existing retries; or a cost-filled stage skips the endpoint instead of applying its per-member rules.
   *Basis:* `decisions.md#Q-18`, `decisions.md#Q-24`, `decisions.md#Q-37`.

17. When bounded or spike exploration runs, it uses Haiku.
   *Refuted by:* Such exploration uses any model other than Haiku.
   *Basis:* `decisions.md#Q-21`.

18. When the final draft fallback runs, it uses Sonnet at medium effort.
   *Refuted by:* The final draft fallback uses another model or effort.
   *Basis:* `decisions.md#Q-21`.

19. When Codex implements, its declared effort is medium.
   *Refuted by:* Implement dispatches Codex at another effort.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`.

21. When an agent under `.claude/agents/` declares a model, the registry lists that agent and a blocking test compares its frontmatter model to the registry.
   *Refuted by:* An agent is missing from the registry or a changed frontmatter model passes the test.
   *Basis:* `decisions.md#Q-31`.

22. When `prepare-explore --seats` overrides research seats, the selection applies to one run, is recorded in its run record, and accepts only models admitted for research by the endpoint with read and valid terms, including the existing free-research exemption.
   *Refuted by:* The selection persists to another run, is missing from the run record, or a model not admitted for research or lacking applicable valid terms is accepted, or an eligible free model is refused solely for missing terms.
   *Basis:* `decisions.md#Q-33`, `decisions.md#Q-38`, `decisions.md#Q-39`.

24. While research and review seats are cost-filled, their candidate set is the endpoint's models admitted for the relevant purpose under the registry policy.
   *Refuted by:* A cost-filled seat includes an unadmitted candidate or omits an admitted candidate from its candidate set.
   *Basis:* `decisions.md#Q-19`, `decisions.md#Q-25`, `decisions.md#Q-40`.

26. When a provider's models are admitted for research, review ladder, free or Flash rounds, their purpose memberships come from one central endpoint list with purpose subgroups; the free subgroup keeps live `-free` discovery and one shared exclusion list, and the Flash subgroup contains every admitted paid ladder model and supplies the three cheapest reachable models in a prepared run or the first three by cost otherwise.
   *Refuted by:* Independent purpose lists determine membership, free discovery stops being live or retains separate exclusions, or a Flash run uses a fixed legacy list or selects outside the specified subgroup and cost order.
   *Basis:* `decisions.md#Q-40`.

27. While the legacy `flash_swarm` block remains, no code reads it.
   *Refuted by:* A loop initialization or skipped-model calculation depends on the block.
   *Basis:* `decisions.md#Q-41`.

28. When limit or unreachable-failure patterns for Codex and Claude are declared, each pattern has its run identifier, date and matched log line recorded beside it in the registry and a log excerpt copied to this change’s research; an endpoint with no observed failure has an empty list and is reported in that research.
   *Refuted by:* A limit or unreachable pattern lacks its run identifier, date or matching log line in the registry or its excerpt in research, or an endpoint without an observed failure has a nonempty list or is not reported in research.
   *Basis:* `decisions.md#Q-43`.

29. When the draft fallback changes to Sonnet, the three phase prompts for spec, design and plan name the new fallback.
   *Refuted by:* Any of the three still names GLM as the draft fallback.
   *Basis:* `decisions.md#Q-45`.

## Non-goals

- Hermes runner configuration, graphical editing and a new automatic routing service remain separate follow-up work. The kit registry skeleton and per-repository configuration are in part 2.
- Generating prompts or rewriting historical model names is out of scope; interactive-session limitations remain as documented.
- Building a confined write-capable OpenCode Go route is deferred until that route exists; manual model use cannot be enforced. Interactive model switches retain their documented leak-check limitation.
- Runner and documentation drift gates, the kit skeleton, removal of the legacy Flash block, and the registry ADR and six routing ADR amendments belong to part 2 (decisions.md#Q-35). Catalog-sync probe updates belong to its own change (decisions.md#Q-34).
- The unsuccessful vulnerability search is not evidence that vulnerabilities are absent.

## Protected areas

- Customer instances and their data remain outside the framework change.
- Existing provider terms, data-class restrictions, leak-check policy and historical decision text are preserved; amendments record the changed routing authority.

## Definition of Done

- Pull request #504 supplies the independently delivered implement, repair and exploration routes; the registry adopts its values unchanged. This change builds the Sonnet draft fallback (decisions Q-28 and round-3 S-29).
- `make verify` is green on the final head; planted-fault tests demonstrate route resolution and admission failures; the agent-frontmatter comparison covers criterion 21.
- The registry, endpoint declaration and three corrected phase prompts move with the implementation, subject to the two-PR split if triggered; the ADR and amendments are deferred to part 2.
- Protected areas and non-goals are checked against the pull request file lists.
- The final pull request closes `coding-harness-wq1m` (model registry core) and its last commit carries `Closes-Bead: coding-harness-wq1m`.
- Special runs: none beyond the listed checks.

## Open decisions

[DETAIL] The review resolutions choose Codex medium for implement and preserve the existing repair route; these are reversible routing details recorded in `decisions.md` (round 1).

[DETAIL] Use a separate `model-registry.yaml`: the maintainer explicitly left the file placement to the spec, and separating workflow routes from provider terms makes the human-held boundary clear and remains reversible.

[DETAIL] Existing reviewer, availability-probe and spec-review limits and retry intervals retain their values when declared; research limits remain in their current file. Endpoint-specific failure patterns use exit status and output; unmatched failures retain existing retries. Manual phases have no execution limits, swarm limits stay in `research-swarm-limits.yaml`, and the drift check excludes tests and dated history. Diff size counts additions plus deletions in `scripts/` only, excluding tests and generated files; above 800 the first pull request includes the restructured endpoint declaration, registry reader, shared admission and adapted declaration readers, while the second integrates runner routes (decisions.md#Q-44).

[DETAIL] The Sonnet draft fallback uses the existing Sonnet work route at `medium` effort, a reversible choice that avoids inventing another Sonnet setting (round-3 S-29).

[DETAIL] S-11: Endpoint-wide skipping applies to declared route lists; cost-filled stages retain per-member substitution so one unavailable model does not discard the endpoint.

[DETAIL] S-12: The moved limits are those bounding model calls: reviewer, availability probes and waits, spec review and work calls. Tool, git, verify, red-first and kill-drain limits remain runner constants because they do not bound model calls.

[DETAIL] S-13: The orchestrator prepares held registry and endpoint edits before implementation; duplicate research model fields and the spec-review block are removed when their readers migrate, while the explicitly deferred `flash_swarm` block remains unread. This avoids two authoritative declarations.

[DETAIL] S-14: Flash includes every admitted paid ladder model; an unprepared run can consequently select different members from the legacy fixed list, while prepared selection retains its candidate set.

[DETAIL] S-15: Both limit and unreachable patterns need retained observed evidence; absent evidence leaves the list empty rather than guessing a failure signature.

[DETAIL] S-16: The `stage1` route set declares Sonnet for implement and repair and Haiku for explore, preserving the existing off-switch behavior.

[DETAIL] S-17: Both recognized failure classes skip later routes on the endpoint, consistently with criterion 16.

[DETAIL] S-18: The spec-review fallback uses the `spec_review_fallback` purpose; `session` uses membership in any purpose of its endpoint, avoiding an independent model list.

[DETAIL] S-19: The registry reserves `spec_review.first_round` for the separate first-round spec-review change, so this slice does not decide its routes or roles.

[DETAIL] S-20: Reading A for this part: code checks that limit which model a role may name (the Opus-only roles, online seats on `opencode-go`, the spec-review fallback endpoint, the judge's capacity sizing) stay; they select nothing, and a registry value outside one of them is refused at run time with a message that names the check. Whether they become registry-declared constraints is a question for part 2 (bead `coding-harness-1nuy`).

[DETAIL] S-21: A failure pattern is a regular expression matched against the failed call's standard output and standard error together; an optional `exit_status` list beside it narrows the match and never matches alone, because exit 1 alone does not identify a limit.

[DETAIL] S-22: One shared `include` list under `free_stage`, with the adding meaning for both free selections; the research swarm's limiting include goes with its separate list, both are empty today, and a run narrows its free seats through the shared exclusion list or `--seats`.

[DETAIL] S-23: Reading A: every record of the central list counts as paid for the free selections, whatever its purposes or its `uebersprungen` mark, so `beam-free` stays out of both free rounds as it does today.

[DETAIL] S-24: Reading B: Flash membership is derived from the admitted `review_ladder` subgroup, as criterion 26 states; the `flash` tag is only checked for agreement, and a record whose `flash` and `review_ladder` tags differ is refused when the declaration is read.
