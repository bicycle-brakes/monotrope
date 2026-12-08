---
title: "Plan — runner-modules"
category: plan
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-vg9
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, runner]
---

# Plan — runner-modules

```text
For you: The runner is split into independently tested cores, and their costs are measured for a later Rust replacement.  
Done when: Each slice preserves command behavior, passes its checks and records verify timings; the measurement is recorded and the kit carries the modules.  
Appetite: 40 hours for phase 4 including repairs; stop at the limit.  
Not now: Changes to model policy, shared secrets, unrelated behavior or Rust code, its toolchain and delivery path.  
Pre-mortem: suppose it failed: most likely because the extraction changes an admission or rollback path.  
Starts unless you say stop.
```

## Steps

1. Wait until both model-registry-admission and model-registry-routes are merged. At the resulting head, record its commit, runner size, a full `make verify` duration and a profile of candidate side-effect-free computation in tests, using the same machine and test settings for comparisons. Record the most expensive measured core; resolve a tie by name in lexical order and record the measurements. If no eligible core is measurable, stop and report the evidence.
2. Before each extraction, add a failing structural test for that module, capture representative commands and their output and exit codes at the baseline, and identify all external attribute and AST readers. Extract one cohesive core and its test file per slice, keeping effects in shells, registries and clock seam together, and facade names accessible. Keep document-gate `entry_preflight` and model-admission `preflight` separate and preserve both paths.
3. Test the extracted core directly with plain data without git or subprocesses, retain facade end-to-end coverage, and compare the captured commands against the new head. Check imports, passed values and cycles. Measure full verify before and after each slice using identical settings and record both commits and timings in its pull request; report a slowdown as a finding. Review and ship each slice separately, naming moved versus new lines and any neighbouring criterion whose named location changes.
4. Record the measured candidate costs and the highest-cost candidate for the follow-up. Keep one implementation of each core and do not add a Rust toolchain or binary. Test that the kit carries each extracted module as mechanism into a receiving instance.
5. For each extraction, the orchestrator updates `SHARED_INFRASTRUCTURE` and ADR 0025 together only when that module and its tests have their own targeted route; the remaining monolith and its tests retain the full fallback. The orchestrator updates the kit manifest after the accepted implementation attempt. Run targeted checks after repairs and detached full verification before phase 6. Run phase 6 and a decision pull request for each slice; the maintainer merges decision pull requests. Reconcile ADR numbering with merged main before its decision pull request.

## Files

- `scripts/stage2.py`: preserve the facade and extract each selected responsibility, updating the targeted fallback per slice.
- `tests/test_stage2.py`: move redundant cases to their corresponding module tests while preserving facade coverage.
- `scripts/stage2_<core>.py` and `tests/test_stage2_<core>.py`: one named pair per measured or mapped core; name each concrete pair in that slice's plan after profiling and before implementation.
- `docs/adr/0027-runner-module-boundaries.md`: proposed architectural decision; renumber on collision.
- `docs/adr/0025-targeted-check-after-repair.md`: orchestrator amends the fallback for each extracted slice in the same decision pull request.
- `scripts/kit/manifest.yaml`: include extracted modules as mechanism; test the receiving instance. Any additional installer path needed is identified and added to the slice plan after examining the merged registry head.
- `plans/changes/runner-modules/spec.md`, `design.md`, `plan.md`, `findings.md`: maintain specification, design, plan and review evidence.

## Verification

```sh
python3 scripts/jobs.py start -- make verify
```

Run the individual module's test file and the differential checks after each extraction; record commands, inputs, exits and commits in the slice pull request. CI also runs the clean kit delivery check.

## Criterion ledger

- 1: not yet written tests/test_runner_modules_contract.py::test_facade_compatibility — a violation of criterion 1 fails the check.
- 2: not yet written tests/test_runner_modules_contract.py::test_safety_paths_preserved — a violation of criterion 2 fails the check.
- 3: not yet written tests/test_runner_modules_contract.py::test_core_has_no_effects — a violation of criterion 3 fails the check.
- 4: not yet written tests/test_runner_modules_contract.py::test_module_graph_is_acyclic — a violation of criterion 4 fails the check.
- 5: not yet written tests/test_runner_modules_contract.py::test_module_tests_are_isolated — a violation of criterion 5 fails the check.
- 6: not yet written tests/test_runner_modules_contract.py::test_command_differential — a violation of criterion 6 fails the check.
- 7: not a test — phase-6 review checks both dated measurements and any slowdown finding; absence or mismatch fails review.
- 8: not a test — phase-6 review checks merge commits precede the first extraction; absence or mismatch fails review.
- 9: not a test — phase-6 review compares the recorded candidate profile and highest-cost result; missing costs or an inconsistent result fail review.
- 10: not a test — phase-6 review checks each core has one implementation; a second maintained implementation fails review.
- 11: not yet written tests/test_runner_modules_contract.py::test_kit_delivery — a receiving instance lacks a required extracted module.
- 12: not yet written tests/test_runner_modules_contract.py::test_targeted_fallback_boundary — an extracted slice forces full verification or a remaining monolith edit skips it.

## What stays untouched

Shared-secrets design, unrelated model policy and other changes' specifications remain outside these slices. Existing modules that receive the runner are unchanged until their own slice.

## Time used

2026-12-08 21:16:37–21:18:42 UTC, 126 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 21:30:14–21:34:22 UTC, 248 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
