---
title: "Spec — model-registry-admission"
status: accepted
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: plans/changes/archive/2026-12-08-model-registry-core/spec.md
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: glm-5.4, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, model-routing]
class: architectural
appetite: 16
adr_files: [docs/adr/0027-one-model-registry.md]
neighbours: []
---

# Spec — model-registry-admission

A validated model registry reader, one shared fail-closed admission boundary and one central endpoint purpose list govern provider admission without changing active runner routes (bead `coding-harness-wq1m`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- Model choices, efforts and admission checks are spread across runner constants (`scripts/stage2.py`), endpoint declarations (`model-endpoints.yaml`), research and swarm helpers (`scripts/stage2_availability.py`, `scripts/stage2_swarm.py`, `scripts/stage2_session.py`), prompts and `.claude/agents/`, so adding a provider or changing a model can leave admission inconsistent (`research.md`, Topic, measured on `origin/main` 2026-10-31; `plans/changes/archive/2026-12-08-one-model-registry/research.md`, run `15b5502a`, 2026-12-02).
- `opencode-go` admission and membership are read from separate sources (`modelle`, `modelle_terms`, `flash_swarm`, `free_stage.exclude`, `research_swarm.online_free.exclude` and `spec_review`), allowing review, Flash, research, fallback and session callers to drift (`decisions.md#Q-40`, `decisions.md#Q-41`, 2026-12-08).
- Failure-pattern declarations need retained observed evidence rather than guesswork: `opencode-go` recorded `pi call failed: exit 1 (429: Upstream request failed: Endpoint is unavailable.)` on 2026-10-24 (change `review-verdict-validated`, round 1, `longcat-2.5-preview-free`), while `openai-codex` and `claude-code-plan` have no retained failing log line and must keep empty lists (`research.md`, Evidence for the `opencode-go` failure pattern, 2026-12-08; `plans/changes/archive/2026-12-08-model-registry-core/research.md`, 2026-12-08).

## Acceptance criteria

1. While `model-registry.yaml` exists, its path is reserved exclusively for `human-decided` changes in `provenance.yaml`.
   *Refuted by:* `provenance.yaml` omits `model-registry.yaml` or allows an agent-editable provenance class for it.
   *Basis:* `decisions.md#Q-1`.

2. When `scripts/model_registry.py` loads `model-registry.yaml`, it validates `schema_version`, `steps` (including `explore.by_class`, `bounded_explore`, `draft`, `spec_review` with optional reserved `first_round`, `implement`, `repair`, `review_loop` with `reviewer_timeout_seconds`, and `review`), `stage1` (`explore`, `implement`, `repair`), `availability_probes` (`paid` and `free` timeouts and retry timeouts), `research_swarm` (`roles`: `topic_author`, `finder_merge`, `judge`; `seats`: `repository`, `online`), `manual` (`interview`, `verify`, `commit`, `spike_spec_review`, `spike_review`, none carrying a time limit or attempt count), `agents`, and `failure_patterns` (each entry a mapping `{pattern, exit_status?, evidence: {run OR change/round/model, date, line, time?}}` with a valid non-empty case-insensitive regular expression over standard output and standard error together; an optional integer `exit_status` list narrows a pattern match and never matches alone), refusing any absent or malformed section or record with an error naming it.
   *Refuted by:* Any one of these: (a) a registry with a missing required section, a manual phase carrying a timeout or attempt count, a malformed route, an invalid regex or an `exit_status`-only pattern loads; (b) a registry is refused although its `spec_review.first_round` is absent or is a mapping; (c) a registry loads although its `spec_review.first_round` is present and is not a mapping; (d) a refusal omits the offending section or record name.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-11`, `decisions.md#Q-22`, `decisions.md#Q-42`.

   A route requires `endpoint`, `model`, `effort`, `timeout_seconds` and `attempts`, and permits only those keys plus `when` and `retry_pause_seconds`; effort is null or `low`, `medium`, `high`, `xhigh`, or `max`, attempts is a whole number at least 1, timeout is null or a positive whole number, and retry pause is non-negative. Every route after the first has a non-empty `when`; its endpoint and model must be declared in `model-endpoints.yaml`. On `opencode-go`, declaration means a key of `modelle_terms`, regardless of purpose, skip or expiry; admission checks those at call time. A policy record requires `policy`, `endpoint` and `data_class`, permits `preferred`, and names declared endpoints and models; `review_loop` also requires `reviewer_timeout_seconds` and no other policy record permits it. An agent entry is a non-empty declared model name. The reserved `spec_review.first_round` is optional and opaque: any mapping loads, any non-mapping is refused.

   Every step except `steps.explore`, and every `stage1` entry, research role and seat, requires `data_class`, naming a `datenklassen` key in `model-endpoints.yaml`; `steps.explore` is a class dispatch that carries exactly `by_class` and no `data_class` (S-24). A research role has exactly `data_class`, `endpoint`, `model`, `effort`, with declared endpoint and model and the route effort values. `availability_probes` has exactly `paid` and `free`, each with exactly positive whole-number `timeout_seconds` and `retry_timeout_seconds`, the latter no smaller than the former. `explore.by_class` has exactly `spike`, `bounded`, `feature`, `architectural`, each targeting a declared step or `research_swarm`. Each manual entry has exactly non-empty string `phase` and `model`. Each `failure_patterns` endpoint is declared and has only `limit_or_unreachable`. Evidence has either non-empty `run` or all of `change`, `round`, `model`, plus ISO date `date` and matched `line`; optional `time` is free text. Unknown keys in these closed records are refused.
   *Refuted by:* An unknown data class, missing role field, undeclared role model, invalid probe or retry, missing class or unknown target, malformed manual entry, undeclared failure endpoint, unknown failure key, incomplete run context or non-ISO date loads; a correctly structured committed record is refused.

3. When a caller resolves a declared step, `stage1` route, availability probe, research-swarm role or seat, manual phase, agent or endpoint failure pattern through `scripts/model_registry.py`, the reader returns the exact declared record, route list or policy without dispatching a call, and refuses any unknown name.
   *Refuted by:* A changed value in `model-registry.yaml` is not returned, an unknown key silently defaults, or resolution dispatches a model call.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-10`, `decisions.md#Q-19`.

4. When any existing model-call admission path in `scripts/stage2.py`, `scripts/stage2_availability.py`, `scripts/stage2_swarm.py`, `scripts/stage2_session.py`, `scripts/stage2_runs.py` or `scripts/stage2_research_run.py` evaluates a call, it delegates the admission decision to `scripts/model_admission.py` while keeping single-fault refusal texts and route selection unchanged; caller-kept role, data-class, launcher, Opus-only role, online endpoint, free suffix and frozen free-selection checks run before the shared decision; within it multi-fault inputs receive the first refusal in the fixed order: endpoint, exclusion, membership, terms, data-class clearance, residency.
   *Refuted by:* Any primary, retry, fallback, probe, review-loop, research-swarm, session or runs admission path makes an independent decision bypassing `scripts/model_admission.py` or changes an existing verb's selected route or a single-fault refusal text; an unknown role on an undeclared endpoint is not refused for the role first, or an excluded model in the judge role on `opencode-go` is not refused for the judge restriction first.
   *Basis:* `decisions.md#Q-3`.

5. When `scripts/model_admission.py` evaluates a call, it enforces endpoint existence, private-data clearance for `framework` and stated non-`nicht-erklaert` residency for every data class, `ausgeschlossen` exclusions for the call's data class, purpose or free-selection membership, and applicable terms rules.
   *Refuted by:* An undeclared endpoint, disallowed private data class, missing residency on a framework or public-web call, excluded model or model outside the requested purpose is admitted.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-23`, `decisions.md#Q-40`.

6. If an endpoint declaration or an applicable model terms record (`opencode-go` retention, training, expiry or `uebersprungen` skip; subscription-endpoint `glm-coding-plan` dated source and UTC `valid_until`) is missing, unreadable, invalid, skipped or expired (`valid_until < UTC today`), `scripts/model_admission.py` refuses the call before dispatch, including when a model exempt elsewhere (such as `claude-haiku-5-5`) is called through `opencode-go`.
   *Refuted by:* A call dispatches with a missing, malformed, skipped or expired applicable record, inherits a terms exemption from another endpoint, or an endpoint without a named terms, subscription or no-terms rule is admitted.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-27`.

7. When `scripts/model_admission.py` evaluates a call on `openai-codex` or `claude-code-plan`, it requires no per-model `modelle_terms` reading.
   *Refuted by:* A declared call on `openai-codex` or `claude-code-plan` is refused solely because no `modelle_terms` record exists.
   *Basis:* `decisions.md#Q-16`.

8. When `scripts/model_admission.py` evaluates an eligible free review model (`free_stage`) or free research model (`online_free`), it preserves the terms-reading exemption.
   *Refuted by:* An eligible free review or free research model in the run's fresh selection is refused solely for missing `modelle_terms`.
   *Basis:* `decisions.md#Q-17`, `decisions.md#Q-26`.

9. When `scripts/model_admission.py` evaluates an online public-data research call (`online` or `online_free`), it preserves its exemption from the `framework` data-class allowlist without requiring `public-web` in `darf_sehen`, while enforcing `public-web` exclusions and stated residency.
   *Refuted by:* An otherwise eligible online public-data research call is refused solely because `framework` is absent from `darf_sehen`, or a `public-web` exclusion is bypassed.
   *Basis:* `decisions.md#Q-23`.

10. When any existing model call starts, the runner's existing leak check runs before dispatch; switching models inside an interactive session after launch retains its documented limitation.
    *Refuted by:* A primary, retry, fallback, probe, swarm or session launch dispatches without its existing leak check.
    *Basis:* `decisions.md#Q-3`, `decisions.md#Q-12`.

11. When admitted paid models are ordered for the review ladder, Flash round or cost-filled research pool, their order remains derived from `anfragen_5h` descending, ties by model id, and unvalued models last.
    *Refuted by:* Declaration order or a fixed list overrides the `anfragen_5h` ordering.
    *Basis:* `decisions.md#Q-8`.

12. When `.claude/agents/*.md` files declare agent models, `model-registry.yaml` lists every agent under `agents:` and a blocking test compares each file's frontmatter `model:` against the registry.
    *Refuted by:* An unlisted agent file, a stale extra registry entry or a mutated frontmatter `model:` passes the test.
    *Basis:* `decisions.md#Q-31`.

13. When `opencode-go` models are read for `research`, `review_ladder` or `spec_review_fallback`, membership derives exclusively from `opencode-go.modelle_terms` and each record's `purposes` list (retaining records marked `uebersprungen` for membership, reporting and their existing terms refusal, but excluding them from selection), and no code reads `opencode-go.modelle` or `spec_review.fallback_model` as a membership list; endpoints without `purposes` (`claude-code-plan`, `openai-codex`, `glm-coding-plan`) continue to use their declared `modelle` list.
    *Refuted by:* Any `opencode-go` reader still depends on `opencode-go.modelle` for membership, selects a `uebersprungen` record, loses its reporting or refusal reason, or includes a wrong-purpose model, omits an admitted listed member, or breaks non-`opencode-go` endpoints.
    *Basis:* `decisions.md#Q-19`, `decisions.md#Q-25`, `decisions.md#Q-40`.

   Only `opencode-go` uses purpose-based membership. Its purpose reader refuses a missing, empty, non-list or unknown `purposes` value, and refuses `purposes` on another endpoint's record, naming the record and value; the allowed names are `research`, `review_ladder`, `flash` and `spec_review_fallback`.

14. When free review or free research candidates are selected, all free-selection readers, including `scripts/research_capture.py`, read `opencode-go.free_stage` for live `-free` suffix discovery, one shared adding `include` list and one shared `exclude` list, treating every key of `opencode-go.modelle_terms` (regardless of `purposes` or `uebersprungen`) as paid; no code reads `research_swarm.online_free`.
    *Refuted by:* Code still reads `research_swarm.online_free`, free discovery stops being live, a shared `include` fails to add or a shared `exclude` is ignored by either caller, or any `opencode-go.modelle_terms` key (such as `beam-free`) is selected as free.
    *Basis:* `decisions.md#Q-40`.

15. When Flash membership is read from `opencode-go.modelle_terms`, it derives from the admitted `review_ladder` subgroup, and every record's `flash` and `review_ladder` purpose tags are checked for equality so that any mismatch is refused when a Go purpose-subgroup reader reads the declaration; unrelated Codex or Claude calls remain usable.
    *Refuted by:* A record carrying `flash` without `review_ladder` or `review_ladder` without `flash` loads without refusal, or an admitted paid ladder model is omitted from Flash eligibility.
    *Basis:* `decisions.md#Q-40`.

16. When the Flash stage selects candidates from the admitted Flash subgroup, a prepared run (`prepare-loop`) selects up to `flash_size` (three) cheapest reachable models and an unprepared run (`new_state`), when `availability_preflight` is absent, selects the first three admitted models in `anfragen_5h` cost order.
    *Refuted by:* A declaration without `availability_preflight` does not yield three candidates when available, or either path selects from a fixed legacy list or violates its reachability or cost-order rule.
    *Basis:* `decisions.md#Q-8`, `decisions.md#Q-40`.

17. While the legacy `flash_swarm` block remains in `model-endpoints.yaml`, no code in `scripts/` reads it.
    *Refuted by:* Removing or mutating `flash_swarm` affects loop initialization (`new_state`), `skipped_models` or any other runner behavior.
    *Basis:* `decisions.md#Q-41`.

18. When `scripts/stage2_session.py` checks model membership, membership in any active purpose of `opencode-go.modelle_terms` (or in `openai-codex.modelle`) is sufficient without reading `opencode-go.modelle`.
    *Refuted by:* An admitted `opencode-go` model carrying a purpose in `modelle_terms` (such as `longcat-2.0` with `research`) is refused solely because it is absent from `opencode-go.modelle`, or a `uebersprungen` or expired record is admitted.
    *Basis:* `decisions.md#Q-40`.

19. When `model-registry.yaml` declares any `failure_patterns.<endpoint>.limit_or_unreachable` entry, its observed run context (run identifier, or change, round and model when no run identifier was recorded), date and matched log line appear in its required `evidence` mapping in `model-registry.yaml` and its excerpt appears in `research.md`; endpoints without a retained observed failure (`openai-codex`, `claude-code-plan`) keep `limit_or_unreachable: []` and are reported in `research.md`.
    *Refuted by:* A declared pattern lacks its run context, date or matched log line in its own evidence mapping in `model-registry.yaml` or its excerpt in `research.md`, fails to match its recorded log line, or an endpoint without observed evidence has a non-empty list or is unreported in `research.md`.
    *Basis:* `decisions.md#Q-43`.

20. While runner constants remain active in this slice, a test compares `model-registry.yaml`'s every registry value with a runner counterpart, including routes, efforts, timeouts, attempts, data classes, retry pauses, `explore.by_class`, `stage1`, probe limits, research roles, seat policies and preferred models, and the `opencode-go` failure pattern; `when` is compared for presence, and failure patterns are compared by case-insensitive verdict on sample lines `429 Too Many Requests`, `Rate limit` and `Unavailable` against the runner's active values, allowing only explicitly declared deferred differences (`steps.draft` route 3: Sonnet at medium effort in the registry vs `GLM` in `scripts/stage2.py`, deferred to `model-registry-routes`).
    *Refuted by:* Any undeclared divergence between `model-registry.yaml` and the active runner constants or `spec_review`/`research_swarm` declaration values passes the comparison.
    *Basis:* `decisions.md#Q-6`, `decisions.md#Q-9`, `decisions.md#Q-21`, `decisions.md#Q-28`, `decisions.md#Q-42`.

## Non-goals

- Wiring runner verbs, research-swarm roles or cost-filled seats to read their routes, efforts, time limits, attempt counts or retry pauses from `model-registry.yaml`, changing fallback order (including activating the Sonnet draft fallback and editing the three draft prompts), skipping later endpoint routes on a recognized usage limit or unreachable provider, announcing a refused route to advance, and enforcing the one-run `--seats` override belong to the second slice (`model-registry-routes`).
- Blocking runner and documentation drift gates, the kit registry skeleton, deleting `flash_swarm` from `model-endpoints.yaml`, and amending ADRs 0007, 0011, 0016, 0017, 0020 and 0021 belong to part 2 (bead `coding-harness-1nuy`).
- Updating model-bearing exemption keys in `scripts/kit/probe.py` belongs to `catalog-sync` (bead `coding-harness-zypf`, `decisions.md#Q-34`).
- `hermes-runner` configuration, automatic routing services, prompt generation, rewriting historical ADR model names, first-round spec-review routing (bead `coding-harness-1ajx`), and altering post-launch interactive-session limits stay out of scope.

## Protected areas

- Customer instances and customer data remain outside the framework boundary.
- Existing provider data terms, data-class restrictions and leak-check policy remain in force.
- Held paths (`model-registry.yaml`, `model-endpoints.yaml`, `provenance.yaml`, `prompts/`) are never edited by Stage-2 implement or repair attempts; post-acceptance cleanup of obsolete membership entries in `model-endpoints.yaml` belongs to the orchestrator.

## Definition of Done

- `make verify` is green on the final head; planted-fault tests verify registry validation and resolution, shared admission across every existing caller, exemptions, purpose subgroups, unified free selection, Flash derivation and unused `flash_swarm`, agent frontmatter matching, failure-pattern evidence, and registry-vs-runner parity.
- Moved in the same pull request: `docs/adr/0027-one-model-registry.md` (amended decision draft), the orchestrator's pre-attempt structured failure-pattern evidence in `model-registry.yaml`, and after the accepted implement attempt the orchestrator's held cleanup removing `opencode-go.modelle` and `research_swarm.online_free` from `model-endpoints.yaml` (`flash_swarm` stays until part 2; `spec_review` and `research_swarm` route blocks stay until `model-registry-routes`).
- Protected areas untouched and non-goals unbuilt, shown by the pull request file list; if added plus deleted lines in `scripts/` exceed 800, the measured excess is reported in the pull request without splitting again (`decisions.md`, slice detail S-1).
- Bead: the pull request closes `coding-harness-wq1m`, and its last commit carries `Closes-Bead: coding-harness-wq1m`.
- Special runs: none.

## Open decisions

- [DETAIL] Separate `model-registry.yaml`: kept as its own maintainer-held file rather than a section of `model-endpoints.yaml` because separating workflow route choices from provider terms keeps ownership explicit and was delegated to the spec (`decisions.md#Q-1`).
- [DETAIL] Failure-pattern entries require their own structured evidence mapping, so validation associates every observed line with its pattern (`decisions.md`, slice review S-17).
- [DETAIL] Observed run context for failure evidence: when no run identifier was recorded at the time of an observed failure (2026-10-24 `opencode-go`), identifying the change, round and model beside the date and matched log line satisfies the evidence rule without inventing a run id.
- [DETAIL] Scope of post-attempt `model-endpoints.yaml` cleanup: the orchestrator removes only the membership entries made unread by this slice (`opencode-go.modelle` and `research_swarm.online_free`), keeping `flash_swarm` until part 2 (`decisions.md#Q-41`) and keeping the `spec_review` and `research_swarm` route/limit keys until `model-registry-routes` switches route selection to `model-registry.yaml`.

[DETAIL] S-24: `steps.explore` is a class dispatch, not a route step: it carries exactly `by_class` and needs no `data_class`; any other key on it (a planted `data_class` or `routes`) is refused.

[DETAIL] S-25: `phase` is a non-empty string, as criterion 2 says; a whole number is refused, and the committed registry quotes its manual phases (amended 2026-12-09 after phase-6 rows F-2, decisions.md). The other values are normalised as `yaml.safe_load` gives them: `date` may be a YAML date or a `YYYY-MM-DD` string; `round` is a positive whole number. A malformed manual entry is one that lacks `phase` or `model`, has an empty one, or carries another key.

[DETAIL] S-26: the remaining mappings are closed too: a route step holds exactly `data_class` and a non-empty `routes` list (`spec_review` may also hold `first_round`); `reviewer_timeout_seconds` is refused on a route step; step names and `stage1` names are the committed ones; the top level holds exactly `schema_version` and the eight sections. An unknown step, key or top-level name is refused.

[DETAIL] S-27: an agent model is declared when `claude-code-plan` lists it, the endpoint that runs `.claude/agents/`; a model only another endpoint declares is refused.

[DETAIL] S-28: `policy` takes the one value `cost_filled`; `preferred`, when present, is a list of mappings with exactly `endpoint` and `model`, both declared; a bare string or an item with another key is refused.

[DETAIL] S-29: reading B: after this slice no code reads `opencode-go.modelle` in any form, including the structural check of `entry_problem`, which reads `modelle_terms` for that endpoint. One test runs the Go paths (`review-loop`, `prepare-loop`, research, session) against a declaration without the key.

[DETAIL] S-30: the standing check is the evidence mapping in the registry; the excerpt in this change's `research.md` and the report of the two empty endpoints are checked once, at phase 6, and no standing test reads a change folder. A later pattern is admitted on its evidence mapping in its decision pull request.
