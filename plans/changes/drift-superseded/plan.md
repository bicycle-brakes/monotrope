---
title: "Plan — drift-superseded"
category: plan
created: 2026-12-13
updated: 2026-12-13
status: draft
implementation_status: none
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

1. `scripts/plans_registry.py`: in the closed-bead coupling only, use the change folder's readable `spec.md` with `status: superseded` and a nonempty `superseded_by` resolved through the existing `by_name` registry; apply the result to that folder's artefacts, including archived folders, without bypassing other checks.
2. `tests/test_plans_registry_branches.py`: add isolated closed-bead fixtures and the criterion-ledger cases, covering sibling artefacts, absent and invalid pointers, non-superseded and missing specs, archived done records and independent findings.
3. `plans/_README.md`: describe the exception to the closed-bead rule and retain the other lifecycle requirements.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_plans_registry_branches.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached verification job's exit with `python3 scripts/jobs.py list` before phase 6.

## Criterion ledger

- 1: not yet written tests/test_plans_registry_branches.py::test_superseded_folder_with_existing_successor_is_settled — a sibling or spec still receives the closed-bead finding.
- 2: not yet written tests/test_plans_registry_branches.py::test_superseded_folder_without_pointer_remains_drift — a missing pointer suppresses the closed-bead finding or a done archived artefact is reported.
- 3: not yet written tests/test_plans_registry_branches.py::test_superseded_folder_with_missing_successor_remains_drift — an unresolved target suppresses the closed-bead finding.
- 4: not yet written tests/test_plans_registry_branches.py::test_only_superseded_spec_qualifies_folder — a draft, accepted or missing spec suppresses the closed-bead finding.
- 5: not yet written tests/test_plans_registry_branches.py::test_superseded_folder_preserves_other_findings — a pointer, built-and-unarchived or done-with-open-bead finding disappears.

## What stays untouched

Archive tooling, historical change folders, tracker state, existing pointer validation and unrelated registry rules remain unchanged.

## Explore route

On 2026-12-13 exploration used the Stage-1 route `haiku`, model `claude-haiku-5-5`; the reason for the route is not recorded in `research.md`.

## Time used

2026-12-13 00:02:49–00:06:14 UTC, 205 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
