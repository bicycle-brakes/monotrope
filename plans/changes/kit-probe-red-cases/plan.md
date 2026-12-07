---
title: "Plan — kit-probe-red-cases"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-f921
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, kit]
---

# Plan — kit-probe-red-cases

```text
For you:     The kit probe accounts for the two runner-list cases while keeping their coverage.
Done when:   Both cases are collected and pass or have justified reasons, and a concealed gate is caught.
Appetite:    2 hours for phase 4, including repairs; stop at the limit.
Not now:     Other probe failures, kit file roles and changes to runner behavior.
Pre-mortem:  suppose it failed: most likely because the real failure was mistaken for a repository-specific assumption.
Starts unless you say stop.
```

## Steps and files

1. Reproduce the two named cases in the probe's actual throwaway tree, inspect their failure output and record the cause and measured commit. Do not infer the cause from the 2026-10-27 result.
2. `tests/test_ci.py`: if the cause is an inventory assumption, adapt the two cases to a controlled gate inventory using the existing copied-runner helpers; retain both case names and verify a deliberately omitted non-local gate makes the relevant checks fail. If the measured cause instead justifies non-travel, retain the tests and their coverage.
3. `scripts/kit/probe.py`: only if the measured cause makes a case legitimately non-travelling, add its exact name and applicable existing reason; adjust the cap only as needed and document the increase with its cause. Keep the existing orphan, expired-reason and cap checks. If no existing reason applies, stop rather than invent one.
4. `tests/test_kit_probe.py`: add the regression tests in the ledger for the chosen path, including a planted missing gate and the probe's rejection of an invalid, expired or orphaned exemption and an exceeded cap. Confirm the file name against the tree before adding tests.
5. `plans/changes/kit-probe-red-cases/spec.md`, `plan.md` and `findings.md`: incorporate spec-review results, keep the ledger aligned with the actual tests, and record phase-4 time. `plans/INDEX.md`: the orchestrator regenerates the index if required after header edits.

The manifest, gate definitions, runner behavior and unrelated failures are outside this change. The bounded class has no design phase. Exploration ran on 2026-12-07 on the Haiku route, model `claude-haiku-5-5`; its fallback reason was not recorded in `research.md`.

Verification: `python3 scripts/kit/probe.py`

Full verification: `python3 scripts/jobs.py start -- make verify`

## Criterion ledger

- 1: not a test — run the actual kit probe and inspect its collected case results; either named case missing or red without an applicable reason refutes it.
- 2: not yet written tests/test_kit_probe.py::test_runner_list_coverage_rejects_a_concealed_gate — a list omitting a non-local gate passes.
- 3: not yet written tests/test_kit_probe.py::test_named_exemptions_obey_probe_rules — an invalid, expired or orphaned reason or an exceeded cap is accepted; review the measured cause against each declared reason.

## Time used

2026-12-07 17:39:58–17:41:58 UTC, 121 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
