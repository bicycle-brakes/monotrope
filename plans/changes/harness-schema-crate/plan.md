---
title: "Plan — harness-schema-crate"
category: plan
status: draft
implementation_status: none
date: 2026-12-21
created: 2026-12-21
last_reviewed: 2026-12-21
updated: 2026-12-21
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-21", model: "claude-opus-5-6"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, rust, findings]
---

# Plan — harness-schema-crate

```text
For you:     The first real Rust code of the harness: the shape of a review finding as types that refuse wrong answers, ready to read and learn from, and not yet used by the runner.
Done when:   The tests of the criterion ledger pass and both Rust gates are green on macOS, Linux and Windows.
Appetite:    4 hours of phase 4, repairs included; stop at the limit.
Not now:     The command-line program, the findings store, the delivery into other repositories, the switch of the runner.
Pre-mortem:  suppose it failed: most likely because the exported schema and the Rust reader disagree on a rule that only one of them can state.
Starts unless you say stop.
```

Read `spec.md` first; it is the yardstick (13 criteria).

## Design in five sentences

1. Each text with a rule is a newtype with a private field and one constructor that returns a `Result`; `serde` reads it through that constructor (`try_from = "String"`), so no other way creates one.
2. `ReviewerOutput`, `Finding` and `TriageDecision` are internally tagged enums whose variants all have a body, `NoFinding {}` included, because serde refuses unknown fields only there; optional fields are `Option` and are left out when written.
3. `Location` is read through a plain helper struct and checked as a whole (`try_from`), because the end line depends on the line.
4. Lists that must not be empty are a newtype `NonEmpty<T>`; the duplicate list is a newtype that refuses a repeated id.
5. The schema comes from the same types through `schemars`, with the lengths and patterns stated beside each newtype and held to its constructor by the fixtures.

## Files

1. `tools/harness/Cargo.toml` (new): the workspace, resolver 2, the lints `unsafe_code` for Rust and `unwrap_used`, `expect_used`, `panic`, `todo`, `unimplemented` for clippy, all at the level `forbid`.
2. `tools/harness/rust-toolchain.toml` (new): a copy of the supervisor's pin.
3. `tools/harness/Cargo.lock` (new): written by cargo, committed.
4. `tools/harness/clippy.toml` (new): allows `unwrap`, `expect` and `panic` in tests only.
5. `tools/harness/crates/harness-schema/Cargo.toml` (new): the crate, `lints.workspace = true`, the three dependencies.
6. `tools/harness/crates/harness-schema/src/lib.rs` (new): the crate's documentation with the rules the schema cannot state, the modules, and the two functions that return the schemas.
7. `tools/harness/crates/harness-schema/src/text.rs` (new): `RepoPath`, `Summary`, `MechanismName`, `ChokePoint`, `Reason`, `FindingId`, and the one error type.
8. `tools/harness/crates/harness-schema/src/list.rs` (new): `NonEmpty<T>` and the duplicate list.
9. `tools/harness/crates/harness-schema/src/finding.rs` (new): `ReviewerOutput`, `Finding`, `Severity`, `Dimension`, `Location`.
10. `tools/harness/crates/harness-schema/src/decision.rs` (new): `Origin`, `TriageDecision`.
11. `tools/harness/crates/harness-schema/fixtures/` (new): `reviewer-output/accept`, `reviewer-output/refuse`, `triage-decision/accept`, `triage-decision/refuse`; one JSON file per case, named after the rule it shows.
12. `tools/harness/crates/harness-schema/schema/` (new): `reviewer-output.schema.json`, `triage-decision.schema.json`, generated.
13. `tools/harness/crates/harness-schema/tests/contract.rs` (new): the tests of the ledger over the fixtures and the schema files.
14. `.gitignore`: one line for `tools/harness/target/`.
15. `scripts/supervisor_leg.py`: `cargo fmt --check` and `cargo clippy --locked --all-targets -- -D warnings` before the build; the module text names both crates.
16. `tests/test_supervisor_skeleton.py`: the leg's command list and order; the list of platform gates becomes the two ids.
17. `tests/test_harness_schema_crate.py` (new): the checks that need no Rust, on the pins, the lock, the lints, the gate and the presence of the Rust tests.
18. `docs/governance/gate-catalog.md`: the row of the new gate, generated or written as its test asks.
19. Held path, by the orchestrating session: `decisions/gates.yaml`, the gate `harness-platforms` (as `supervisor-platforms`, with `workdir: tools/harness`), then `.github/workflows/ci.yml` through `scripts/ci_gates.py`.

The Rust types are written with a comment at each step that shows a Rust idea for the first time (newtype, `try_from`, tagged enum), because the maintainer learns Rust with this code.

## Verification

```sh
cd tools/harness && cargo fmt --check && cargo clippy --locked --all-targets -- -D warnings && cargo build --release --locked && cargo test --locked
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_harness_schema_crate.py tests/test_supervisor_skeleton.py tests/test_ci.py tests/test_gate_catalog.py
```

## Criterion ledger

- 1: not yet written tests/test_harness_schema_crate.py::test_contract_tests_exist_and_run — a Rust test for the verdict cases missing or ignored; the cases themselves go red in `contract.rs`
- 2: not yet written tests/test_harness_schema_crate.py::test_every_refusal_has_a_fixture — no refuse fixture for a defect without a mechanism or an ambiguity with one
- 3: not yet written tests/test_harness_schema_crate.py::test_runner_owned_fields_have_refuse_fixtures — one of the six field names without a refuse fixture
- 4: not yet written tests/test_harness_schema_crate.py::test_path_rule_equals_the_python_reader — a character `LOCATION` excludes that the committed path pattern allows
- 5: not yet written tests/test_harness_schema_crate.py::test_mechanism_rule_equals_the_python_reader — `MECHANISM_NAME` in `scripts/stage2.py` and the committed pattern differ
- 6: not yet written tests/test_harness_schema_crate.py::test_origin_rule_equals_the_python_reader — `ORIGIN_VALUE` in `scripts/stage2.py` and the committed pattern accept different values from a fixed list
- 7: not yet written tests/test_harness_schema_crate.py::test_decisions_cover_the_triage_statuses — a value of `TRIAGE_STATUSES` without its decision in the schema
- 8: not yet written tests/test_harness_schema_crate.py::test_every_named_case_has_a_fixture — a case or a form of the spec without its fixture, or an empty fixture folder
- 9: not yet written tests/test_harness_schema_crate.py::test_contract_tests_exist_and_run — the schema comparison test missing or ignored
- 10: not yet written tests/test_harness_schema_crate.py::test_schema_states_lists_patterns_and_no_unknown_fields — an object without `additionalProperties: false`, a plain string where a list or pattern belongs, a missing greatest length, or `duplicate_of` without `uniqueItems`
- 11: not yet written tests/test_harness_schema_crate.py::test_workspace_pins_and_dependencies — another channel, a fourth dependency, a locked package without a checksum or from another source
- 12: not yet written tests/test_supervisor_skeleton.py::test_leg_runs_format_lint_build_and_test — a leg without the format or the lint command, or one that goes on after either failed
- 13: not yet written tests/test_harness_schema_crate.py::test_committed_gate_builds_on_three_platforms — a dropped platform, a command that does nothing, or a `verify` job that does not need the new job

## What stays untouched

`scripts/stage2*.py`, `scripts/findings_reader.py`, `tools/supervisor/`, `prompts/`, `scripts/kit/`, `docs/adr/`, `tests/test_ci.py` unless a test there counts the platform gates.

## Time used
