---
title: "ADR 0027 — One model registry"
category: adr
status: accepted
created: 2026-12-03
last_reviewed: 2026-12-08
updated: 2026-12-09
owner: framework-architect
provenance: human-decided
produced_by: {kind: llm-session, name: glm-5.4, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, model-routing]
---

# ADR 0027 — One model registry

* Status: accepted by the merge of the pull request that carries this file; until then the decision is proposed. Decisions 1 to 3 take effect with the first slice (bead coding-harness-wq1m), which carries this file; decision 4, and the reading of routes, limits and attempt counts from the registry, take effect with the second slice (bead coding-harness-psfl) and part 2 (bead coding-harness-1nuy), and until those merge the runner's own constants stay active. Amends ADRs 0007, 0011, 0016, 0017, 0020 and 0021; supersedes none.
* Review: maintainer chose the direction on 2026-12-03 and refined admission, purpose subgroups and limits on 2026-12-06 and 2026-12-07; Decider: maintainer; prepared by Codex and amended by GLM 5.4. Approval is the merge, not a header entry.
* Date: 2026-12-03 (amended 2026-12-08); takes effect on merge.

## Context

At baseline `bf52f67f702b`, workflow model choices and admission checks are distributed among runner code, prompts and endpoint declarations (`plans/changes/archive/2026-12-08-one-model-registry/research.md`, 2026-12-02). Within `model-endpoints.yaml`, `opencode-go` membership was further split across separate lists (`modelle`, `modelle_terms`, `flash_swarm`, `free_stage.exclude`, `research_swarm.online_free.exclude`, and `spec_review.fallback_model`), so callers could enforce different membership or terms rules (`plans/changes/model-registry-admission/decisions.md` Q-1 to Q-5, Q-40 to Q-43). The maintainer chose one human-held registry, one central endpoint admission list with purpose subgroups, and one shared fail-closed admission boundary in front of every model call.

## Decision Drivers

* A model change has one accountable source and cannot silently bypass data terms or data-class restrictions.
* Every model-call admission path enforces one consistent boundary without duplicating policy across runner modules.
* Workflow routing and historical decisions remain understandable, testable and reviewable within pull-request size limits.

## Considered Options

* Separate human-held workflow registry (`model-registry.yaml`) paired with one shared fail-closed admission boundary (`scripts/model_admission.py`) reading one central endpoint model list with purpose subgroups (`model-endpoints.yaml`): clear separation between workflow choices and provider terms, with one tested admission boundary and coordinated updates across two human-held declarations.
* Extend `model-endpoints.yaml` with workflow routes and keep module-local admission checks: fewer files and smaller local edits, with coupled provider and workflow ownership and duplicated admission policy that can drift when a provider is added.

## Decision

Chosen option: "Separate human-held workflow registry paired with one shared fail-closed admission boundary".

1. **One maintainer-held workflow registry.** `model-registry.yaml` (reserved as `human-decided` in `provenance.yaml`) declares the routes, efforts, data classes, model-call time limits, attempt counts, retry pauses, `stage1` off-switch routes, availability-probe limits, research-swarm roles and seats, manual phases (including spike spec review and spike review, without time limits or attempt counts), `.claude/agents/` frontmatter models, and observed endpoint failure patterns (each carrying its observed run context, date and matched log line; endpoints without a retained failure log keep an empty list). The schema reserves `steps.spec_review.first_round` for the separate first-round spec-review change. Research-swarm time limits remain in `research-swarm-limits.yaml`, and non-model runner limits (tool, git, verify, red-first, kill-drain) stay in code. `scripts/model_registry.py` validates every required section and resolves declared entries without dispatching calls.
2. **One shared fail-closed admission boundary.** Every model-call admission path across the runner, probes, review loop, research swarm and interactive session delegates to `scripts/model_admission.py`, while existing leak checks continue to run before dispatch and interactive sessions retain their documented post-launch limitation. Missing, unreadable, invalid, skipped (`uebersprungen`) or expired (UTC `valid_until`) applicable records refuse the call before dispatch. Exemptions follow the endpoint or call class, never the model id alone: `openai-codex` and `claude-code-plan` need no per-model `modelle_terms` reading (whereas `claude-haiku-5-5` on `opencode-go` requires valid Go terms), free review and free research models retain their terms-reading exemption, and online public-data research retains its `framework` allowlist exemption while enforcing `public-web` exclusions.
3. **One central endpoint list with purpose subgroups.** For `opencode-go`, `modelle_terms` is the one central admission list; each record declares its `purposes` (`research`, `review_ladder`, `flash`, `spec_review_fallback`), and a record marked `uebersprungen` stays a member of its subgroups, so that its skip is reported and its refusal names the skip, but is never selected while the mark stands. Review-ladder, Flash and cost-filled research candidates keep cost-derived ordering (`anfragen_5h` descending, ties by id, unvalued last). Flash membership derives from the admitted `review_ladder` subgroup with `flash`/`review_ladder` tag equality enforced whenever the purpose reader reads the list, before an `opencode-go` call is admitted (the registry's own load checks every route's endpoint, model and data class against the endpoint declaration, but not this tag equality); prepared runs select up to three cheapest reachable models, unprepared runs the first three by cost, and no code reads `flash_swarm`. Both free review and free research use `opencode-go.free_stage` for live `-free` discovery with one shared adding `include` list and one shared `exclude` list, treating every key of `opencode-go.modelle_terms` as paid. Spec-review fallback checks the `spec_review_fallback` purpose, and `session` accepts membership in any active purpose of its endpoint.
4. **Routing and phased delivery.** Implement uses Sonnet then Codex, repair uses Codex twice then Sonnet, bounded and spike exploration use Haiku, and the final draft fallback uses Sonnet at medium effort; OpenCode Go joins write verbs only once a confined write-capable route exists. A refused route is announced and advances; usage-limit and unreachable-provider failures on route lists cancel remaining attempts and skip later routes on that endpoint, while cost-filled stages retain per-member replacement. Prompts, current documentation and agent frontmatter models are checked against the registry; the kit ships a registry skeleton; one-run `--seats` overrides are recorded and checked against research admission and applicable terms (including the free exemption); catalog-sync updates model-bearing kit-probe keys. Delivery is sliced along the 800-line review border: `model-registry-admission` delivers the registry reader, shared admission boundary, purpose-subgroup readers and agent check without altering active runner routes; `model-registry-routes` switches runner verbs, limits, fallback skips and `--seats` to the registry; part 2 delivers drift checks, the kit skeleton, `flash_swarm` deletion and the six routing-ADR amendments.

## Consequences

* The maintainer approves registry and endpoint edits; agents propose them in decision pull requests. Changes can wait for that approval.
* A missing, malformed, skipped or expired admission record stops a call before dispatch across every caller, including retries, probes and fallbacks.
* Callers adapt their context to one shared boundary and derive purpose sets from one endpoint list, eliminating independent membership lists and duplicate admission logic.
* Routing amendments in the six earlier ADRs preserve their historical statements and land in part 2.

## Validation

* In `model-registry-admission`, planted-fault tests verify registry validation and resolution, shared admission across every existing caller, fail-closed terms and exemptions, central purpose subgroups, unified free selection, Flash derivation and unused `flash_swarm`, agent frontmatter equality, failure-pattern evidence, and registry-vs-runner value parity; `make verify` runs before phase 6.
* Subsequent slices verify registry-driven route dispatch, limit/unreachable skipping, `--seats`, drift checks and the kit skeleton before their merges.
