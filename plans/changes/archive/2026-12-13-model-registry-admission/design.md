---
title: "Design — model-registry-admission"
category: design
created: 2026-12-08
updated: 2026-12-13
status: accepted
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: glm-5.4, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, model-routing]
---

# Design — model-registry-admission

How the registry reader, shared admission boundary and central endpoint purpose readers are shaped for `spec.md`, without changing active runner routes.

## Alternatives

- **Shared admission module plus validated registry reader (`scripts/model_admission.py`, `scripts/model_registry.py`) consumed by existing adapters.** Consequences: one fail-closed policy and one purpose-subgroup reader are tested across every caller (runner, probes, review loop, research swarm, interactive session); existing callers keep their single-fault refusal texts, leak checks and route constants until `model-registry-routes`, at the cost of adapting each caller's context translation in this slice.
- **In-place edits to each runner module's own checks (`stage2.py`, `stage2_availability.py`, `stage2_swarm.py`, `stage2_session.py`).** Consequences: fewer new modules and smaller local edits, but admission rules, terms exemptions and purpose-subgroup parsing stay duplicated across four modules and can diverge whenever a provider or purpose changes.

Chosen: the shared admission module and validated registry reader, because one fail-closed boundary can be proved across every caller and cleanly separates admission from the route-wiring slice (`model-registry-routes`). The choice is a proposal; the merge of the pull request decides it.

## Interfaces

- **`scripts/model_registry.py` (`load_registry`, `resolve_step`, `resolve_stage1`, `resolve_availability_probe`, `resolve_research_role`, `resolve_research_seat`, `resolve_manual_phase`, `resolve_agent`, `resolve_failure_patterns`).** Reads and validates `model-registry.yaml` using `yaml.safe_load`, returning immutable/structured records and refusing any missing or malformed section or record by name. Requires `{pattern, exit_status?, evidence: {run OR change/round/model, date, line, time?}}` mappings with case-insensitive matching under `failure_patterns.<endpoint>.limit_or_unreachable` (refusing `exit_status` without a valid regex) and allows optional `steps.spec_review.first_round`. Performs no provider I/O and dispatches nothing.
- **`scripts/model_admission.py` (central membership & fail-closed admission).** Reads `model-endpoints.yaml` (or an already-loaded declaration mapping) and provides:
  - Purpose-subgroup queries for `opencode-go` from `modelle_terms` (`research`, `review_ladder`, `flash`, `spec_review_fallback`, and `any` for `session`), retaining `uebersprungen` entries for reporting and refusal, excluding them from selection, enforcing valid purposes and `flash`/`review_ladder` tag equality in Go subgroup readers, and deriving Flash from admitted `review_ladder` ordered by `anfragen_5h` descending, ties by id, unvalued last. For endpoints without `purposes` (`claude-code-plan`, `openai-codex`, `glm-coding-plan`), declared models come from the endpoint's `modelle` list.
  - Shared free-policy extraction from `opencode-go.free_stage` (live `-free` suffix, adding `include`, shared `exclude`) and paid-set extraction (all keys of `opencode-go.modelle_terms`, regardless of `purposes` or `uebersprungen`) for both free review and free research.
  - Single fail-closed call admission decision over `(endpoint, model, purpose, data_class, today_utc, selected_free?)` enforcing endpoint existence, data-class allowlist (with the online public-data exemption), residency for all data classes, `ausgeschlossen` exclusions, purpose/free membership, and applicable terms readings (`opencode-go` full terms, `glm-coding-plan` subscription expiry, no per-model terms reading for `openai-codex` and `claude-code-plan`, terms exemption for eligible free review/research, endpoint-scoped exemption so `claude-haiku-5-5` on `opencode-go` still requires Go terms).
- **Existing runner and swarm adapters (`scripts/stage2.py`, `scripts/stage2_availability.py`, `scripts/stage2_swarm.py`, `scripts/stage2_free.py`, `scripts/stage2_session.py`, `scripts/stage2_research_run.py`, `scripts/research_capture.py`, `scripts/stage2_runs.py`).** Delegate admission and purpose-set reads to `scripts/model_admission.py` with caller-kept role, launcher and free-selection constraints checked first, while preserving single-fault refusal wording, `terms_today()` test seam, leak checks before every dispatch, and current route constants.

## Data model

- **`model-registry.yaml`** (maintainer-held, `provenance.yaml`: `human-decided`; already committed on this branch): `schema_version: 1`, `steps`, `stage1`, `availability_probes`, `research_swarm`, `manual`, `agents`, and `failure_patterns` with structured evidence for each declared pattern. The orchestrator has converted the existing bare pattern before implementation; implement and repair attempts only read it.
- **`model-endpoints.yaml`** (maintainer-held; central `opencode-go.modelle_terms` with `purposes` already committed on this branch): authoritative provider terms, `darf_sehen`, `residenz`, `ausgeschlossen`, central `opencode-go.modelle_terms` with `purposes`, and unified `opencode-go.free_stage`. During implementation, obsolete entries stay untouched in the held file while no code reads `opencode-go.modelle`, `flash_swarm`, `research_swarm.online_free` or `spec_review.fallback_model` as a membership list; after the accepted attempt, the orchestrator removes `opencode-go.modelle` and `research_swarm.online_free` (retaining `flash_swarm` for part 2 and route/limit keys for `model-registry-routes`).

## ADR draft

This change writes no new ADR file (`decisions.md`, slice detail S-3). Its architectural decision — one shared fail-closed admission boundary in front of every model call, paired with one central endpoint purpose list and a validated registry reader — amends `docs/adr/0027-one-model-registry.md`, which already lies on this branch and is listed under `adr_files` in `spec.md`. Acceptance is the merge of the decision pull request (ADR 0008); the six routing-ADR amendments belong to part 2 (`coding-harness-1nuy`).

## Architecture delta

```mermaid
flowchart LR
    maintainer["Person: maintainer"] --> registry["Container: model-registry.yaml"]
    maintainer --> endpoints["Container: model-endpoints.yaml"]
    reader["Component: model_registry.py"] --> registry
    adapters["Component: stage2 runner, availability, swarm and session adapters"] --> admission["Component: model_admission.py"]
    admission --> endpoints
    adapters --> leak["Component: leak check and existing route dispatch"]
```

**Added**

- `scripts/model_registry.py`: validated reader and resolver for `model-registry.yaml` (not yet connected to route dispatch).
- `scripts/model_admission.py`: single fail-closed admission decision and central endpoint purpose/free-policy reader.

**Changed**

- Existing runner, availability, research-swarm, free-selection and session adapters delegate admission and membership derivation to `scripts/model_admission.py` while keeping active routes, single-fault refusal texts and leak checks unchanged.
- `docs/adr/0027-one-model-registry.md` is amended to record the shared admission boundary, central purpose-subgroup model and phased delivery slices.

**Removed**

- Duplicated admission logic across runner modules and all code reads of `opencode-go.modelle`, `flash_swarm`, `research_swarm.online_free` and `spec_review.fallback_model` as membership lists (route selection constants remain until `model-registry-routes`).
