---
title: "Plan — supersedes-guard"
category: plan
created: 2026-12-13
updated: 2026-12-13
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-ets4
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, plans-registry]
---

# Plan — supersedes-guard

```text
For you:     Invalid supersedes pointers produce a registry finding instead of a crash or silent pass.
Done when:   Tests cover invalid, absent, null, existing and missing targets, and make verify passes.
Appetite:    2 hours of phase 4 including repair; stop at the limit.
Not now:     Changes to successor pointers, lifecycle rules or historical records.
Pre-mortem:  suppose it failed: most likely because a falsy invalid value still bypasses the check.
Starts unless you say stop.
```

## Files and steps

1. `scripts/plans_registry.py`: guard `supersedes` before path resolution; preserve the existing missing-target BLOCK and root-relative resolution, while absent and null values remain silent.
2. `tests/test_plans_registry_branches.py`: extend the fixture to express explicit null and invalid YAML values; exercise truthy and falsy invalid types, absent and null pointers, and existing and missing root-relative targets, asserting the relevant verdict and completion.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_plans_registry_branches.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached verification job's exit with `python3 scripts/jobs.py list` before phase 6.

## Criterion ledger

- 1: tests/test_plans_registry_branches.py::test_supersedes_invalid_values_block_without_crashing — a truthy or falsy invalid value crashes or lacks its missing-target BLOCK.
- 2: tests/test_plans_registry_branches.py::test_supersedes_absent_and_null_are_silent — either value produces a missing-target BLOCK.
- 3: tests/test_plans_registry_branches.py::test_supersedes_paths_resolve_from_repository_root — an existing target outside plans is rejected or a missing target is accepted.

## What stays untouched

Successor validation, mutuality, lifecycle checks, historical artefacts and tracker state stay unchanged.

## Explore route

On 2026-12-13 exploration used the Stage-1 route `haiku`, model `claude-haiku-5-5`; the reason for the route is not recorded in `research.md`.

## Time used

2026-12-13 07:49:09–07:51:47 UTC, 158 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-13 08:16:39–08:30:58 UTC, 858 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_agent_policy.py`, `tests/test_archive_closed_changes.py`, `tests/test_bead_render.py`, `tests/test_enqueue_pr.py`, `tests/test_gate_machinery.py`, `tests/test_merge_guard.py`, `tests/test_model_registry_admission.py`, `tests/test_pi_contract.py`, `tests/test_plans_registry_branches.py`, `tests/test_pr_sync.py`, `tests/test_pr_templates.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-13 10:09:37–10:16:27 UTC, 410 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_agent_policy.py`, `tests/test_archive_closed_changes.py`, `tests/test_bead_render.py`, `tests/test_enqueue_pr.py`, `tests/test_gate_machinery.py`, `tests/test_merge_guard.py`, `tests/test_model_registry_admission.py`, `tests/test_pi_contract.py`, `tests/test_plans_registry_branches.py`, `tests/test_pr_sync.py`, `tests/test_pr_templates.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
