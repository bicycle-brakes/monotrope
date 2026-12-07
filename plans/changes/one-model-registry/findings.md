---
title: "Findings — one-model-registry"
category: findings
status: draft
implementation_status: none
date: 2026-12-03
created: 2026-12-03
last_reviewed: 2026-12-03
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-03"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — one-model-registry

Stage-2 call, 2026-12-03: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1397 files, 6543 commits, 12 rules.

Stage-2 call, 2026-12-03: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1402 files, 6547 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-03

Spec fingerprint: sha256:3c2fb20c2caa72645154e8523158f2910b810a406e4fdb120fa03f590a56f346

Spec review commit: 372d69d9dd7f7d0f7327e9f68ff701c484bd3be8

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC3, AC4 ("applicable model terms record") | `openai-codex` and `claude-code-plan` carry no `modelle_terms` in `model-endpoints.yaml`; today only `opencode-go` and `glm-coding-plan` models need one (`scripts/stage2.py:1880-1887`). Reading A: a record is "applicable" only where one is required today, so Codex, Opus, Sonnet and Haiku keep running without one. Reading B: Q-3 ("every provider; a missing or expired record is refused") binds them too, so draft, spec review, phase 6 and two of the three AC6 routes are refused from the merge until the maintainer records readings. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC3, AC4; Protected areas | The free review swarm runs on models whose terms are deliberately unread (ADR 0021, decision 3; `free_stage.hinweis` in `model-endpoints.yaml`; `free_admission_problem`, `scripts/stage2.py:2618`). Reading A: AC4 refuses every free-model call, which ends round 1 of the review loop and the free research seats. Reading B: the free-class exception survives inside the shared decision, because Protected areas preserves existing provider terms. The spec names no exception. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC4, AC6 | The spec does not say what a verb does after admission refuses its first route. Reading A: implement moves on to Codex, then Sonnet. Reading B: it stops, as Q-3 suggests ("refusing" over "falling back silently", "a step can stand still"). Most `opencode-go` readings end on 2026-12-14, so the two readings soon differ for implement and repair. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC9, AC12 | Five of the six research seats are open (`{endpoint: opencode-go}`), and the runner fills each with the cheapest reachable model. The review loop also picks its free and paid models from live availability and cost. AC12 is refuted when an "automatic model selector decides the step model", yet AC9 requires the cost-derived order. Reading A: the registry pins a model per seat and the automatic fill goes. Reading B: the existing selection stays and AC12 bans only new routing, in which case its refutation is already true today. | Opus | in spec | — |
| S-5 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC10 | Reading A: the runner reads its routes from the registry and the constants go, so no "runner model declaration" is left to disagree and AC10 has no case that turns it red. Reading B: the constants stay and a test compares them, which is the independent declaration AC1 forbids. The readings produce different runners and different tests. | Opus | in spec | — |
| S-6 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC4, AC6 | Z.ai leaves only implement and repair, but two other routes use it: explore for a `bounded` change or a `spike` (`GLM_FLASH`, `scripts/stage2.py:12019`) and the last draft fallback (`GLM`, `scripts/stage2.py:13878`). Reading A: the registry records these Z.ai routes unchanged, and both are refused after 2026-12-08, leaving that explore with only `--stage2-off`. Reading B: they get replacement models, which no decision names. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("workflow step"), AC11 ("in-scope model") | Q-2 covers "all runner steps and the research swarm". `prompts/01a-interview.md`, `prompts/07-commit.md` and the by-hand table in `docs/WORKFLOW.md:677-688` name models for phases no runner verb starts. Reading A: these phases get registry entries and are checked. Reading B: they are out of scope and can drift. `docs/WORKFLOW.md` also gives two models for one phase (implement: Sonnet by hand, GLM 5.3 Flash through the runner), so the check needs to know which one the registry governs. | Opus | in spec | — |
| S-8 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("data-class allowlist") | Online research seats carry `public-web` data on `opencode-go`, whose `darf_sehen` is `[framework]`. No declared endpoint lists `public-web`, and today the allowlist is checked for private roles only (`scripts/stage2_swarm.py:509`). Reading A: the shared decision applies the allowlist to every call and refuses all online seats. Reading B: public roles keep their exemption, and AC3 does not hold for them. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | base | spec.md, AC6 | "OpenCode Go" is an endpoint with 26 listed models, not a model. The spec and decisions name no model, effort, time limit or attempt count for it in implement or repair, although AC1 requires the registry to hold these values and only the maintainer may set them. They also do not say how Go gets write access: the runner's Pi calls have read tools only (`PI_TOOLS`, `scripts/stage2.py:286`), and file-writing work calls run through Claude Code or Codex. The builder would have to invent the model, its limits and its confinement. | Opus | in spec | — |
| S-10 | MAJOR | SPEC | base | spec.md, AC6, AC7, AC8 | AC6 makes Codex the second route for implement, but AC7 and AC8 set its effort only for draft, review and repair. `CODEX_EFFORTS` (`scripts/stage2.py:237`) has no `implement` entry either, and Q-9 does not cover it. The builder would have to choose the value. | Opus | in spec | — |
| S-11 | MAJOR | SPEC | base | spec.md, Problem (third bullet), AC6 | Repair cannot reach Z.ai today: its routes are Codex, Codex, Sonnet (`scripts/stage2.py:14282-14288`, ADR 0017). The Problem section and the "Today" line of Q-4 say it can. For repair, AC6 therefore removes nothing and instead puts OpenCode Go ahead of Codex, a change the maintainer was not shown as such when answering Q-4. | Opus | in spec | — |
| S-12 | MAJOR | SPEC | base | spec.md, AC14, Definition of Done | The spec does not say which criteria go into the first pull request if the change is split. If AC6 lands in the second and that merges after 2026-12-08, implement stops: its preflight checks the Z.ai route first and refuses before the Sonnet fallback (`scripts/stage2.py:13500-13501`), leaving only `--stage2-off`. The order would be decided while building. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1416 files, 6685 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1416 files, 6686 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:974b3e38ad214a709485d4ca833cb160fbf1f4e9c9ab9a4f80a00e7af0ec1d64

Spec review commit: 56ab88adca396cce3aeef7e7e356bfc7ba6a6f85

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-13 | [AMBIGUITY] | SPEC | base | spec.md, AC16 (with AC7, AC18; decisions Q-18) | Today the runner moves on after failures that are neither a usage limit nor an unreachable provider. Draft goes Codex, then Codex, then the fallback after "the first draft attempt failed" (`scripts/stage2.py:14560-14564`). Repair goes Codex, then Codex, then Sonnet after failed post-run checks (`scripts/stage2.py:14990-14994`). Spec review retries Opus and then runs its fallback after a nonzero exit, the call limit or an unreadable answer (`model-endpoints.yaml:741-744`). A failed Flash-swarm member is replaced. Reading A: "call failure" means only the provider call itself, so post-run check failures, timeouts and unreadable answers still move on as today. Reading B: every other failure stops, so the second Codex attempt, the Sonnet repair fallback, the final draft fallback of AC18 and the spec-review fallback of Q-11 run only on a usage limit or an outage. Each reading produces a different runner for every verb. | Opus | in spec | — |
| S-14 | MAJOR | SPEC | base | spec.md, AC16 | The runner recognizes a rate limit or an unavailable endpoint only for free review members, by a text pattern (`_RATE_LIMITED`, `scripts/stage2.py:15089-15104`). It has no such check for the Codex CLI or Claude Code. The spec does not say which output, exit status or error marks a usage limit or an unreachable provider for each client, or whether a timeout counts as unreachable. The builder would have to choose these signals. Without a definition, no test can build the "usage-limit failure" that would refute AC16. | Opus | in spec | — |
| S-15 | MAJOR | SPEC | base | spec.md, AC1 | AC1 requires a time limit and an attempt count for every runner step, manual phase and research-swarm seat. (a) A phase done by hand (`prompts/01a-interview.md`, `prompts/07-commit.md`) has neither, and the spec does not say what the registry records for one. (b) Some work calls have no time limit today (`run_work_model` defaults `timeout=None`, `scripts/stage2.py:7684`), so "specified" means either recording "none" or adding a new limit. (c) The spec does not name the existing time-limit sources: `research-swarm-limits.yaml` (run, finders, merge, sentence, topics and judge minutes, mentioned nowhere in spec, decisions or research), `REVIEWER_MINUTES` (`scripts/stage2.py:289`), the probe timeouts and retries (`scripts/stage2_availability.py:50-65`) and `spec_review.call_limit_minutes`/`pause_seconds`. (d) The research roles beyond the six seats (topic author, finders, finder merge) are not named as in or out. The builder would decide which of these move and what a manual phase holds. | Opus | in spec | — |
| S-16 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC2, AC9, AC12 (decisions Q-19) | Q-19 says seats are filled by cost "only from the registry". Today the candidates are `opencode-go.modelle` (review ladder), any Go model with a `modelle_terms` record (research, `model-endpoints.yaml:706-707`), and `flash_swarm`, which is labeled "legacy configuration only" (`model-endpoints.yaml:594`) but is still read (`scripts/stage2.py:2522-2535`). Reading A: the registry declares only each seat's policy (cost-filled on `opencode-go`) and the candidate set stays in `model-endpoints.yaml`. Then adding a model to `modelle` changes review routing without touching the maintainer-reserved registry, because `provenance.yaml` does not reserve `model-endpoints.yaml`. Reading B: the registry lists the candidate models for each seat and ladder, and the endpoint file only admits them; a model in `modelle` but not in the registry never reviews. The spec also does not say whether `flash_swarm` moves, stays or is removed. | Opus | in spec | — |
| S-17 | [AMBIGUITY] | SPEC | base | spec.md, AC3, AC4 | AC3 lists the exemptions: Codex and Claude, free review models, and the data-class allowlist exemption for online public-data research. Today the research swarm's free seats (`online_free`) also skip the terms check (`scripts/stage2_research_run.py:805`, `:816`). Reading A: the list is complete, so AC4 refuses every `online_free` call for a missing terms record and the free research seats end. Reading B: "free review models" means the free class of ADR 0021 decision 3, which includes the free research seats, and they keep running on unread terms. | Opus | in spec | — |
| S-18 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("Codex and Claude need no per-model terms reading") | `claude-haiku-5-5` is also a paid model on `opencode-go`, with a 30-day-retention terms reading (`model-endpoints.yaml:198`, `:654-656`). Reading A: the exemption follows the endpoints `openai-codex` and `claude-code-plan`, so Haiku on Go still needs a current Go terms record. Reading B: the exemption follows the model family, so Haiku on Go, and Claude on `anthropic-api` or `bedrock-claude`, is admitted without a record, even after its reading expires. | Opus | in spec | — |
| S-19 | [AMBIGUITY] | SPEC | base | spec.md, AC6, AC17, AC18, AC19, Definition of Done (first bullet); decisions Q-21, S-10 | At this branch head, implement still starts on GLM Flash (`scripts/stage2.py:13717`), bounded and spike explore on GLM Flash (`:12221`) and the draft fallback on GLM 5.4 (`:14563`), and `CODEX_EFFORTS` has no implement entry (`:237`). The decisions say these routes are "built in coding-harness-364q". Reading A: this change builds none of these routes. It waits for 364q on main, then moves 364q's values into the registry, including time limits and attempt counts the spec does not state, so phase 4 cannot start before 364q merges. Reading B: this change builds the routes itself from the registry, and 364q's code is replaced or conflicts at integration. The two readings differ in diff size (AC14), order of work and which change's tests prove AC6, AC17, AC18 and AC19. | Opus | in spec | — |
| S-20 | MAJOR | SPEC | base | spec.md, AC6, AC17, AC18 | The refutations name only Z.ai, so they are narrower than the claims. AC17 says Haiku explores but is refuted only when exploration uses Z.ai; exploration on Sonnet, Opus or a Go model passes. AC18 says Sonnet and has the same gap. AC6 says "Codex then Sonnet" but is refuted only by Z.ai or an unconfined OpenCode Go write route; Sonnet first, Codex alone or an added third route passes. For a wrong model other than Z.ai, none of the three criteria can go red. | Opus | in spec | — |
| S-21 | MAJOR | SPEC | base | spec.md, AC10 | The test author chooses the "planted independent route", so the test passes by construction. The spec does not define what the detector must catch: a model-id literal under `scripts/` (one already exists: `FIXED_MODELS`, `scripts/research_capture.py:61`), an effort literal, a time-limit constant like `REVIEWER_MINUTES`, a second YAML block, or a prompt line. Without that class, no input can refute the first half of AC10. Only the "changed registry value" half can go red. | Opus | in spec | — |
| S-22 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC11 | Reading A: the check covers only the `**Model:**` header lines of `prompts/*.md` and the by-hand table in `docs/WORKFLOW.md`. Then these lines can drift: `prompts/02a-spec-review.md:6` (effort `xhigh`) and `:16` (phase 6 on Codex), `prompts/04-implement.md:6-7` and `:138-139` (Stage-1 and repair routes), `prompts/01-explore.md:6` (Haiku). Reading B: every model or effort mention is checked. Then historical mentions ("repaired until ADR 0017", "5.3 until 2026-11-23") need an exemption marker the spec does not define. The spec also does not say whether these count as maintained documents or independent declarations: the `model:`/`effort:` frontmatter in `.claude/agents/*.md` (e.g. `reviewer.md:5-6` Opus at `high`, `explorer.md:5` Haiku), which Claude Code uses to select a model; the runner's usage text (`scripts/stage2.py:10-25`, "implement … GLM Flash"); and the `bemerkung` prose in `model-endpoints.yaml`. | Opus | in spec | — |
| S-23 | [AMBIGUITY] | SPEC | base | spec.md, AC20 | In the kit manifest, `model-endpoints.yaml` is `bestand` (stays in this repository; the export manifest carries a skeleton, `scripts/kit/manifest.yaml:384-386`) and `research-swarm-limits.yaml` is `mechanismus` (travels with the kit, `:379-381`). Reading A: the registry is `bestand`. The empty repository gets a skeleton and declares its own routes, and the probe runs against an empty registry on which every verb refuses. Reading B: the registry is `mechanismus` and travels with this repository's routes and model names, which the target then edits. "Using that repository's declarations" fits both readings. The manifest entry, the skeleton and what the probe must find green all differ. | Opus | in spec | — |
| S-24 | MINOR | SPEC | base | spec.md, AC14 | "Approximately 800 lines" does not say how lines are counted: added plus deleted, and whether tests, ADRs, prompts and the registry count. "Approximately" also leaves a band in which a single pull request neither meets nor refutes the criterion. Q-14 says "above 800 lines". | Opus | in spec | — |

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1445 files, 6844 commits, 12 rules.

Stage-2 call, 2026-12-07: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1445 files, 6845 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-07

Spec fingerprint: sha256:22c51eeb875fd7450534e62b089270aecbaccb84c19a194a74e41e9f5f7e8eea

Spec review commit: 3bdf8ff93a4169d90033a49a6f9017625cf23546

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-25 | [AMBIGUITY] | SPEC | base | spec.md, AC14; decisions Q-14, round-2 [DETAIL] S-24 | Q-14 records the maintainer's answer as "above 800 lines the change is split into two pull requests". AC14 splits only above 1,000 and calls 800 a "soft limit", but does not say what happens between 800 and 1,000. Reading A: Q-14 governs, so a diff of 801–1,000 lines is also split and the 1,000 value adds nothing. Reading B: the S-24 detail governs, so such a diff ships as one pull request and the soft limit has no effect. A 900-line diff gives two pull requests under A and one under B. No refutation covers the 800–1,000 band. The 1,000 value comes from an orchestrator [DETAIL], not from a maintainer answer. | Opus | in spec | — |
| S-26 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC11; `.claude/agents/reviewer.md:5-6`, `.claude/agents/explorer.md:5`, `docs/WORKFLOW.md:543` | Claude Code takes the model of the phase-6 fallback reviewer (`claude-opus-5-5`, `effort: high`) and of the stage-2-off explorer (`claude-haiku-5-5`) from agent frontmatter ("model pinned"). Today `test_every_agent_model_resolves_to_a_declared_endpoint` only checks that these resolve to some endpoint. Round 2 raised this in S-22, and Q-29 did not settle it. Reading A: the frontmatter is an independent declaration that selects the model and effort of a declared route. Claude Code cannot read the registry, so the check must cover the frontmatter, and the registry needs a phase-6 fallback entry at effort `high`. Reading B: frontmatter is not a prompt Model line, a routing table or an effort clause, so it is outside AC1 and AC11 and may drift from the registry. The two readings produce different checks and different registry entries. | Opus | in spec | — |
| S-27 | [AMBIGUITY] | SPEC | base | spec.md, AC10, AC20; `scripts/kit/probe.py:208-225`, `:557-566` | The probe's `REIST_NICHT` keys are test ids that contain model ids the registry will declare: `[explorer.md-claude-haiku-5-5]`, `[reviewer.md-claude-opus-5-5]`, `[02-spec.md-gpt-6.1-terra]`. The probe blocks when a listed case is no longer collected, so changing a registry model renames those cases and turns the probe red until its code is edited. Reading A: these keys are test ids, not model names the probe requires. AC20 holds as is, and the AC10 detector treats `probe.py` as test machinery and excludes it. Reading B: they are hard-coded model names the probe requires, and also registry ids under `scripts/` outside the reader. Then AC20 and AC10 are already refuted at head, and the builder must re-parametrize `tests/test_model_endpoints.py` so its test ids carry no model name. The spec also does not say whether new registry-check cases that go red on the unfilled skeleton may grow `REIST_NICHT` past `DECKEL` (48). | Opus | in spec | — |
| S-28 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC12; `scripts/stage2_availability.py:1178`, `model-endpoints.yaml:704-706` | Today the maintainer answers the seat recommendation with `prepare-explore --seats repository=… --seats online=…`, which fills research seats with chosen Go models instead of the cheapest reachable ones. Reading A: `--seats` stays as a run-time maintainer decision that is not a declaration, and the cost fill is only the default. Reading B: AC12 is refuted when cost-filled seats "ignore the registry policy", and AC1 when a value is selected outside the registry, so `--seats` is removed or limited to what the registry admits. One reading keeps an existing maintainer step and the other removes it. Neither Q-19 nor Q-25 mentions the override. | Opus | in spec | — |
| S-29 | MAJOR | SPEC | base | spec.md, AC18, AC1, Definition of Done (first bullet); `scripts/stage2.py:15028-15040`, `:225`, `:232` | Pull request #504 did not deliver the final draft fallback. At this head it is still `GLM` (`glm-5.4`, effort `max`, reads `GLM_KEY`), so this change builds the Sonnet route, while the Definition of Done credits #504 with the routes. The S-12 premise that 364q alone meets the Z.ai deadline therefore does not hold for this route. No decision sets the effort of the Sonnet draft. AC1's "existing limits ... retain their current values" carries over GLM's `max`. The `SONNET` tuple that implement and repair use carries `medium`. Q-9 covers only Codex. The builder would have to choose a maintainer-held value (Q-1). | Opus | in spec | — |
| S-30 | MAJOR | SPEC | base | spec.md, AC3 (with AC4) | AC3 is refuted only by a call that bypasses the shared admission decision. AC4 is refuted only by a dispatch on a missing or expired record. A shared decision that runs on every path but applies the wrong rules passes both. It could refuse free review or free research calls, or `openai-codex` and `claude-code-plan` calls, for lack of a per-model reading. It could refuse online public-data seats on the allowlist. It could admit a model listed in `ausgeschlossen`, or send a private role to an endpoint whose `darf_sehen` excludes its data class. No input is named that would turn the exemptions, the model exclusion or the data-class rule red. | Opus | in spec | — |
| S-31 | MINOR | SPEC | base | spec.md, AC12 (Refuted by) | Two requirements stand in the refutation instead of the claim: removing the legacy `flash_swarm` list, and "candidates are the endpoint's admitted models". Neither has a refuting case. A `flash_swarm` block left unread in `model-endpoints.yaml` does not make cost-filled seats ignore the registry policy, so it satisfies AC12. | Opus | in spec | — |

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1445 files, 6900 commits, 12 rules.

Stage-2 call, 2026-12-07: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1445 files, 6908 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_kit_probe.py::test_catalog_sync_updates_model_keys_and_cap` (not yet written)
> `tests/test_kit_probe.py::test_empty_repository_registry_uses_local_declarations` (not yet written)
> `tests/test_model_registry.py::test_agent_frontmatter_matches_registry` (not yet written)
> `tests/test_model_registry.py::test_all_call_paths_use_shared_admission` (not yet written)
> `tests/test_model_registry.py::test_all_step_and_swarm_routes_resolve_from_registry` (not yet written)
> `tests/test_model_registry.py::test_bounded_and_spike_explore_use_haiku` (not yet written)
> `tests/test_model_registry.py::test_codex_draft_and_review_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_implement_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_repair_effort` (not yet written)
> `tests/test_model_registry.py::test_cost_filled_candidates_match_admitted_endpoint_models` (not yet written)
> `tests/test_model_registry.py::test_every_attempt_runs_leak_check` (not yet written)
> `tests/test_model_registry.py::test_implement_and_repair_fallback_order` (not yet written)
> `tests/test_model_registry.py::test_last_draft_fallback_is_sonnet` (not yet written)
> `tests/test_model_registry.py::test_legacy_flash_swarm_block_removed` (not yet written)
> `tests/test_model_registry.py::test_limit_and_unreachable_failures_advance_preserving_retries` (not yet written)
> `tests/test_model_registry.py::test_missing_invalid_and_expired_terms_refuse_all_routes` (not yet written)
> `tests/test_model_registry.py::test_planted_documentation_drift_blocks` (not yet written)
> `tests/test_model_registry.py::test_planted_runner_drift_blocks` (not yet written)
> `tests/test_model_registry.py::test_refusal_notifies_and_advances` (not yet written)
> `tests/test_model_registry.py::test_registry_is_human_decided` (not yet written)
> `tests/test_model_registry.py::test_review_ladder_uses_declared_cost` (not yet written)
> `tests/test_model_registry.py::test_seat_override_is_recorded_and_admitted` (not yet written)
> ```

Stage-2 call, 2026-12-07: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1445 files, 6908 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_kit_probe.py::test_catalog_sync_updates_model_keys_and_cap` (not yet written)
> `tests/test_kit_probe.py::test_empty_repository_registry_uses_local_declarations` (not yet written)
> `tests/test_model_registry.py::test_agent_frontmatter_matches_registry` (not yet written)
> `tests/test_model_registry.py::test_all_call_paths_use_shared_admission` (not yet written)
> `tests/test_model_registry.py::test_all_step_and_swarm_routes_resolve_from_registry` (not yet written)
> `tests/test_model_registry.py::test_bounded_and_spike_explore_use_haiku` (not yet written)
> `tests/test_model_registry.py::test_codex_draft_and_review_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_implement_effort` (not yet written)
> `tests/test_model_registry.py::test_codex_repair_effort` (not yet written)
> `tests/test_model_registry.py::test_cost_filled_candidates_match_admitted_endpoint_models` (not yet written)
> `tests/test_model_registry.py::test_every_attempt_runs_leak_check` (not yet written)
> `tests/test_model_registry.py::test_implement_and_repair_fallback_order` (not yet written)
> `tests/test_model_registry.py::test_last_draft_fallback_is_sonnet` (not yet written)
> `tests/test_model_registry.py::test_legacy_flash_swarm_block_removed` (not yet written)
> `tests/test_model_registry.py::test_limit_and_unreachable_failures_advance_preserving_retries` (not yet written)
> `tests/test_model_registry.py::test_missing_invalid_and_expired_terms_refuse_all_routes` (not yet written)
> `tests/test_model_registry.py::test_planted_documentation_drift_blocks` (not yet written)
> `tests/test_model_registry.py::test_planted_runner_drift_blocks` (not yet written)
> `tests/test_model_registry.py::test_refusal_notifies_and_advances` (not yet written)
> `tests/test_model_registry.py::test_registry_is_human_decided` (not yet written)
> `tests/test_model_registry.py::test_review_ladder_uses_declared_cost` (not yet written)
> `tests/test_model_registry.py::test_seat_override_is_recorded_and_admitted` (not yet written)
> ```
