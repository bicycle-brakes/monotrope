---
title: "Spec — one-model-registry"
status: superseded
implementation_status: none
date: 2026-12-03
last_reviewed: 2026-12-03
updated: 2026-12-13
supersedes: null
superseded_by: plans/changes/archive/2026-12-08-model-registry-core/spec.md
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-03"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, model-routing]
class: architectural
appetite: 16
adr_files: [docs/adr/0007-stage-2-reviews-by-codex-and-glm.md, docs/adr/0011-stage-2-reviews-through-opencode-go.md, docs/adr/0016-codex-drafts-and-opus-reviews-the-spec.md, docs/adr/0017-codex-repairs-taken-findings.md, docs/adr/0020-phase-1-research-swarm.md, docs/adr/0021-review-swarms-until-clean.md, docs/adr/0027-one-model-registry.md]
neighbours: [plans/changes/archive/2026-11-06-go-access-point/spec.md, plans/changes/archive/2026-11-06-kimi-admission/spec.md, plans/changes/stage2-off-reason/spec.md]
---

# Spec — one model registry

The workflow has one maintainer-held source for model routes and one admission decision for calls (bead `coding-harness-wq1m`). Research: `research.md`; decisions: `decisions.md`.

## Problem

- At baseline `bf52f67f702b`, runner constants, prompts, endpoint declarations, the research judge and kit probe repeat model choices and effort, so a change can leave them inconsistent (`research.md`, Topic and complete swarm of 2026-12-02).
- Admission and terms checks are spread across runner modules; a route can escape a check when another provider or fallback is added (`decisions.md` Q-3, 2026-12-03).
- At research baseline `bf52f67f702b`, implement could reach Z.ai, whose recorded terms expire on 2026-12-08; repair already used Codex then Sonnet (`research.md`, 2026-12-02; spec-review S-11).

## Acceptance criteria

1. While a runner step, manual phase or research-swarm seat has a declared route, its route policy, ordered fallbacks, effort and data class are specified in one checked-in registry; manual phases are marked manual without time limits or attempt counts, research roles including topic author, finders, finder merge and judge use `research-swarm-limits.yaml` for their limits, and other existing limits and attempts retain their current values, including an explicit unlimited value where no timeout exists.
   *Refuted by:* A step, judge or spec-review fallback still selects one of those values from an independent declaration.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-11`, `decisions.md#Q-19`, `decisions.md#Q-22`.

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
   *Refuted by:* Either work verb uses a different route order or count, or dispatches an unconfined OpenCode Go write route.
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

10. Moved to part 2 (bead `coding-harness-1nuy`, `decisions.md#Q-35`): When a runner resolves a route, a blocking test detects a model-id literal declared in the registry and planted under `scripts/` outside its reader, or a failure to follow a changed registry value; tests, kit-probe test identifiers maintained by catalog-sync, and dated history are excluded. This change does not prove it.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-20`, `decisions.md#Q-35`.

11. Moved to part 2 (bead `coding-harness-1nuy`, `decisions.md#Q-35`): When a prompt Model line, current routing table or current effort clause states an in-scope model or effort, a blocking check detects disagreement with the registry, including statements for manual phases. This change does not prove it.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-22`, `decisions.md#Q-29`, `decisions.md#Q-35`.

12. While the registry is used, it remains a fixed version-controlled file without a new routing service or automatic routing beyond the existing cost- and availability-filled research and review seats declared there, subject to the per-run override in criterion 22.
   *Refuted by:* A new automatic router selects a model, or existing cost-filled seats ignore the registry policy.
   *Basis:* `decisions.md#Q-10`, `decisions.md#Q-19`, `decisions.md#Q-25`.

13. Moved to part 2 (bead `coding-harness-1nuy`, `decisions.md#Q-35`): When the architecture decision is proposed, one new decision record and amendments to the six existing routing records describe the new authority without rewriting historical model names. This change does not prove it.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-13`, `decisions.md#Q-35`.

14. If the implementation diff exceeds 800 added plus deleted lines excluding tests and generated files, the work is split into two pull requests.
   *Refuted by:* A single implementation pull request carries the entire larger diff.
   *Basis:* `decisions.md#Q-14`.

15. When admission refuses a route, the runner announces the refusal and tries the next declared route.
   *Refuted by:* A refused route dispatches, or the next route is skipped without a notice.
   *Basis:* `decisions.md#Q-18`.

16. If a call fails from a usage limit or an unreachable provider, the runner tries the next declared route, while existing retries and fallback triggers remain in force; endpoint-specific declared exit-status and output patterns identify these failures, and an unmatched failure follows the existing retry rules.
   *Refuted by:* A recognized limit or unreachable failure stops despite an available next route, or an unmatched failure bypasses existing retry rules.
   *Basis:* `decisions.md#Q-18`, `decisions.md#Q-24`.

17. When bounded or spike exploration runs, it uses Haiku.
   *Refuted by:* Such exploration uses any model other than Haiku.
   *Basis:* `decisions.md#Q-21`.

18. When the final draft fallback runs, it uses Sonnet at medium effort.
   *Refuted by:* The final draft fallback uses another model or effort.
   *Basis:* `decisions.md#Q-21`.

19. When Codex implements, its declared effort is medium.
   *Refuted by:* Implement dispatches Codex at another effort.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`.

20. Moved to part 2 (bead `coding-harness-1nuy`, `decisions.md#Q-35`): When the kit is installed in an empty repository, the kit supplies a registry skeleton for that repository to fill, and its manifest and probe cover the local declarations without a model name or home path fixed in code. This change does not prove it.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-30`, `decisions.md#Q-35`.

21. When an agent under `.claude/agents/` declares a model, the registry lists that agent and a blocking test compares its frontmatter model to the registry.
   *Refuted by:* An agent is missing from the registry or a changed frontmatter model passes the test.
   *Basis:* `decisions.md#Q-31`.

22. When `prepare-explore --seats` overrides research seats, the selection applies to one run, is recorded in its run record, and accepts only registry-declared models with read and valid terms.
   *Refuted by:* The selection persists to another run, is missing from the run record, or an undeclared model or one without read and valid terms is accepted.
   *Basis:* `decisions.md#Q-33`.

23. Moved to the catalog-sync change (bead `coding-harness-zypf`): when catalog-sync changes model identifiers, it updates the model-bearing kit-probe exemption keys and their cap in the same catalog pull request. This change does not prove it.
   *Basis:* `decisions.md#Q-32`, `decisions.md#Q-34`.

24. While research and review seats are cost-filled, their candidate set is the endpoint's admitted models under the registry policy.
   *Refuted by:* A cost-filled seat includes an unadmitted candidate or omits an admitted candidate from its candidate set.
   *Basis:* `decisions.md#Q-19`, `decisions.md#Q-25`.

25. Moved to part 2 (bead `coding-harness-1nuy`, `decisions.md#Q-35`): When the registry replaces the legacy Flash swarm declaration, the `flash_swarm` block is removed. This change does not prove it.
   *Basis:* `decisions.md#Q-25`, `decisions.md#Q-35`.

## Non-goals

- Hermes runner configuration, graphical editing, automatic model selection, per-project model choice and a central configuration system remain separate follow-up work.
- Generating prompts or rewriting historical model names is out of scope; interactive-session limitations remain as documented.
- Building a confined write-capable OpenCode Go route is deferred until that route exists; manual model use cannot be enforced. Interactive model switches retain their documented leak-check limitation.
- The unsuccessful vulnerability search is not evidence that vulnerabilities are absent.

## Protected areas

- Customer instances and their data remain outside the framework change.
- Existing provider terms, data-class restrictions, leak-check policy and historical decision text are preserved; amendments record the changed routing authority.

## Definition of Done

- Pull request #504 supplies the independently delivered implement, repair and exploration routes; the registry adopts its values unchanged. This change builds the Sonnet draft fallback (decisions Q-28 and round-3 S-29).
- `make verify` is green on the final head; planted-fault tests demonstrate drift and admission failures.
- The registry, affected prompts and workflow documents, the new ADR and the six amended ADRs move with the implementation, subject to the two-PR split if triggered.
- Protected areas and non-goals are checked against the pull request file lists.
- The final pull request closes `coding-harness-wq1m` (one model registry) and its last commit carries `Closes-Bead: coding-harness-wq1m`.
- Special runs: none beyond the listed checks.

## Open decisions

[DETAIL] The review resolutions choose Codex medium for implement and preserve the existing repair route; these are reversible routing details recorded in `decisions.md` (round 1).

[DETAIL] Use a separate `model-registry.yaml`: the maintainer explicitly left the file placement to the spec, and separating workflow routes from provider terms makes the human-held boundary clear and remains reversible.

[DETAIL] Existing reviewer, availability-probe and spec-review limits and retry intervals retain their values when declared; research limits remain in their current file. Endpoint-specific failure patterns use exit status and output; unmatched failures retain existing retries. Manual phases have no execution limits, swarm limits stay in `research-swarm-limits.yaml`, and the drift check excludes tests and dated history. Diff size counts additions plus deletions excluding tests and generated files; above 800 the work is split, as corrected in `decisions.md` (round 3).

[DETAIL] The Sonnet draft fallback uses the existing Sonnet work route at `medium` effort, a reversible choice that avoids inventing another Sonnet setting (round-3 S-29).
