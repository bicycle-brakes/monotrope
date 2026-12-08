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
For you: The runner is split into independently tested cores, with one measured core also implemented in Rust.  
Done when: Each slice preserves command behavior, passes its checks and records verify timings; the Rust core and kit pass parity and delivery checks.  
Appetite: 40 hours for phase 4 including repairs; stop at the limit.  
Not now: Changes to model policy, shared secrets, unrelated behavior or conversion of every core to Rust.  
Pre-mortem: suppose it failed: most likely because the extraction changes an admission or rollback path.  
Starts unless you say stop.
```

## Steps

1. Wait until both model-registry-admission and model-registry-routes are merged. At the resulting head, record its commit, runner size, a full `make verify` duration and a profile of candidate side-effect-free computation in tests, using the same machine and test settings for comparisons. Select the most expensive measured core; resolve a tie by name in lexical order and record the measurements. If no eligible core is measurable, stop and report the evidence.
2. Before each extraction, add a failing structural test for that module, capture representative commands and their output and exit codes at the baseline, and identify all external attribute and AST readers. Extract one cohesive core and its test file per slice, keeping effects in shells, registries and clock seam together, and facade names accessible. Keep document-gate `entry_preflight` and model-admission `preflight` separate and preserve both paths.
3. Test the extracted core directly with plain data without git or subprocesses, retain facade end-to-end coverage, and compare the captured commands against the new head. Check imports, passed values and cycles. Measure full verify before and after each slice using identical settings and record both commits and timings in its pull request; report a slowdown as a finding. Review and ship each slice separately, naming moved versus new lines and any neighbouring criterion whose named location changes.
4. Implement the measured core in Rust behind a JSON input/output adapter, retain its Python implementation, and test shared normal, boundary and refusal data for exact parity. The facade selects the implementation in one place; default to Python until parity is established. If the measured core is the leak check, execute both and compare before Rust decides anything; mismatches refuse. CI builds/tests the Rust program; the kit packages a built binary, declares supported targets, and emits a failure for an unavailable target. Exercise a clean receiving instance without a Rust toolchain.
5. For each extraction, the orchestrator updates `SHARED_INFRASTRUCTURE` and ADR 0025 together only when that module and its tests have their own targeted route; the remaining monolith and its tests retain the full fallback. The orchestrator updates the kit manifest and CI configuration after the accepted implementation attempt. Run targeted checks after repairs and detached full verification before phase 6. Run phase 6 and a decision pull request for each slice; the maintainer merges decision pull requests. Reconcile ADR numbering with merged main before its decision pull request.

## Files

- `scripts/stage2.py`: preserve the facade and extract each selected responsibility, updating the targeted fallback per slice.
- `tests/test_stage2.py`: move redundant cases to their corresponding module tests while preserving facade coverage.
- `scripts/stage2_<core>.py` and `tests/test_stage2_<core>.py`: one named pair per measured or mapped core; name each concrete pair in that slice's plan after profiling and before implementation.
- `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`, `rust/runner-core/src/main.rs`: build and run the chosen Rust core and its JSON contract; the exact crate and paths must be confirmed in the slice plan before writing.
- `.github/workflows/ci.yml`: orchestrator provisions and tests the pinned Rust toolchain.
- `docs/adr/0027-runner-module-boundaries.md`: proposed architectural decision; renumber on collision.
- `docs/adr/0025-targeted-check-after-repair.md`: orchestrator amends the fallback for each extracted slice in the same decision pull request.
- `scripts/kit/manifest.yaml`: include extracted modules and the supported binary as mechanism; test the receiving instance. Any additional installer path needed is identified and added to the slice plan after examining the merged registry head.
- `plans/changes/runner-modules/spec.md`, `design.md`, `plan.md`, `findings.md`: maintain specification, design, plan and review evidence.

## Verification

```sh
python3 scripts/jobs.py start -- make verify
```

Run the individual module's test file and the differential and parity checks after each extraction; record commands, inputs, exits and commits in the slice pull request. CI also runs the clean kit delivery check.

## Criterion ledger

- 1: not yet written tests/test_runner_modules_contract.py::test_facade_compatibility — a violation of criterion 1 fails the check.
- 2: not yet written tests/test_runner_modules_contract.py::test_safety_paths_preserved — a violation of criterion 2 fails the check.
- 3: not yet written tests/test_runner_modules_contract.py::test_core_has_no_effects — a violation of criterion 3 fails the check.
- 4: not yet written tests/test_runner_modules_contract.py::test_module_graph_is_acyclic — a violation of criterion 4 fails the check.
- 5: not yet written tests/test_runner_modules_contract.py::test_module_tests_are_isolated — a violation of criterion 5 fails the check.
- 6: not yet written tests/test_runner_modules_contract.py::test_command_differential — a violation of criterion 6 fails the check.
- 7: not a test — phase-6 review checks both dated measurements and any slowdown finding; absence or mismatch fails review.
- 8: not a test — phase-6 review checks merge commits precede the first extraction; absence or mismatch fails review.
- 9: not a test — phase-6 review compares the recorded candidate profile and selection; absence or mismatch fails review.
- 10: not yet written tests/test_runner_modules_contract.py::test_rust_python_parity — a violation of criterion 10 fails the check.
- 11: not yet written tests/test_runner_modules_contract.py::test_implementation_selection — a violation of criterion 11 fails the check.
- 12: not yet written tests/test_runner_modules_contract.py::test_leak_check_shadow_comparison — a violation of criterion 12 fails the check.
- 13: not yet written tests/test_runner_modules_contract.py::test_kit_delivery — a violation of criterion 13 fails the check.
- 14: not yet written tests/test_runner_modules_contract.py::test_targeted_fallback_boundary — a violation of criterion 14 fails the check.
- 15: not a test — CI builds and tests the Rust program from a clean checkout; absence or mismatch fails review.

## What stays untouched

Shared-secrets design, unrelated model policy and other changes' specifications remain outside these slices. Existing modules that receive the runner are unchanged until their own slice.

## Time used

2026-12-08 21:16:37–21:18:42 UTC, 126 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
