---
title: "Plan — drift-superseded"
category: plan
created: 2026-12-13
updated: 2026-12-13
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-0vzd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, plans-registry]
---

# Plan — drift-superseded

```text
For you:     A replaced change with an existing named successor no longer produces closed-bead drift for its folder.
Done when:   Tests cover valid, absent and missing successors and preserve the other lifecycle findings; make verify passes.
Appetite:    2 hours of phase 4 including repair; stop at the limit.
Not now:     Rewriting historical records, changing archiving or relaxing other drift rules.
Pre-mortem:  suppose it failed: most likely because the exemption hides unrelated lifecycle findings.
Starts unless you say stop.
```

## Files and steps

1. `scripts/plans_registry.py`: in the closed-bead coupling (and, per `spec.md` S8, a type guard in the shared `superseded_by` check, so a pointer that is not one string is reported instead of raising), use the change folder's readable `spec.md` with `status: superseded` and a nonempty `superseded_by` resolved through the existing `by_name` registry; apply the result to that folder's artefacts, including archived folders, without bypassing other checks.
2. `tests/test_plans_registry_branches.py`: add isolated closed-bead fixtures and the criterion-ledger cases, covering sibling artefacts, absent and invalid pointers, non-superseded and missing specs, archived done records and independent findings.
3. `plans/_README.md`: describe the exception to the closed-bead rule and retain the other lifecycle requirements.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_plans_registry_branches.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached verification job's exit with `python3 scripts/jobs.py list` before phase 6.

## Criterion ledger

- 1: tests/test_plans_registry_branches.py::test_superseded_folder_with_existing_successor_is_settled — a sibling or spec still receives the closed-bead finding.
- 2: tests/test_plans_registry_branches.py::test_superseded_folder_without_pointer_remains_drift — a missing pointer suppresses the closed-bead finding or a done archived artefact is reported.
- 3: tests/test_plans_registry_branches.py::test_superseded_folder_with_missing_successor_remains_drift — an unresolved target suppresses the closed-bead finding.
- 4: tests/test_plans_registry_branches.py::test_only_superseded_spec_qualifies_folder — a draft, accepted or missing spec suppresses the closed-bead finding.
- 5: tests/test_plans_registry_branches.py::test_superseded_folder_preserves_other_findings — a pointer, built-and-unarchived or done-with-open-bead finding disappears.

## What stays untouched

Archive tooling, historical change folders, tracker state, unrelated registry rules remain unchanged; the existing pointer validation changes only by the S8 type guard. The folder's exemption also needs the spec's own bead closed (criterion 4).

## Explore route

On 2026-12-13 exploration used the Stage-1 route `haiku`, model `claude-haiku-5-5`; the reason for the route is not recorded in `research.md`.

## Time used

2026-12-13 00:02:49–00:06:14 UTC, 205 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-13 02:02:27–02:17:41 UTC, 914 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_agent_policy.py`, `tests/test_archive_closed_changes.py`, `tests/test_bead_render.py`, `tests/test_enqueue_pr.py`, `tests/test_gate_machinery.py`, `tests/test_merge_guard.py`, `tests/test_model_registry_admission.py`, `tests/test_pi_contract.py`, `tests/test_plans_registry_branches.py`, `tests/test_pr_sync.py`, `tests/test_pr_templates.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-13 04:33:15–04:54:36 UTC, 1280 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_agent_policy.py`, `tests/test_archive_closed_changes.py`, `tests/test_bead_render.py`, `tests/test_enqueue_pr.py`, `tests/test_gate_machinery.py`, `tests/test_merge_guard.py`, `tests/test_model_registry_admission.py`, `tests/test_pi_contract.py`, `tests/test_plans_registry_branches.py`, `tests/test_pr_sync.py`, `tests/test_pr_templates.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
