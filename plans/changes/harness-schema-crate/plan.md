---
title: "Plan — harness-schema-crate"
category: plan
status: draft
implementation_status: none
date: 2026-12-21
created: 2026-12-21
last_reviewed: 2026-12-21
updated: 2026-12-22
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

Read `spec.md` first; it is the yardstick (15 criteria).

The orchestrating session builds this change itself (`prompts/04-implement.md`, the ordinary session). The runner's one live implement route has file tools and no command tool, and this change needs cargo: to compile, to write `Cargo.lock` and to generate the schema files. The review loop and phase 6 run through the runner as usual.

## Design in five sentences

1. Each text with a rule is a newtype with a private field and one constructor that returns a `Result`; `serde` reads it through that constructor (`try_from = "String"`), so no other way creates one.
2. `ReviewerOutput`, `Finding` and `TriageDecision` are internally tagged enums whose variants all have a body, `NoFinding {}` included, because serde refuses unknown fields only there; optional fields are `Option` and are left out when written.
3. `Location` is read through a plain helper struct and checked as a whole (`try_from`), because the end line depends on the line.
4. Lists that must not be empty are a newtype `NonEmpty<T>`; the duplicate list is a newtype that refuses a repeated id.
5. The schema comes from the same types through `schemars`, with the lengths and patterns stated beside each newtype; a Python test runs every case through the committed schema, so schema and constructor cannot drift apart.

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
11. `tools/harness/crates/harness-schema/fixtures/` (new): the four case files of the spec's Terms.
12. `tools/harness/crates/harness-schema/schema/` (new): `reviewer-output.schema.json`, `triage-decision.schema.json`, generated.
13. `tools/harness/crates/harness-schema/tests/contract.rs` (new): the tests of the ledger over the fixtures and the schema files.
14. `.gitignore`: one line for `tools/harness/target/`.
15. `scripts/supervisor_leg.py`: `cargo fmt --check` and `cargo clippy --locked --all-targets -- -D warnings` before the build; the module text names both crates.
16. `tests/test_supervisor_skeleton.py`: the leg's command list and order; the list of platform gates becomes the two ids.
17. `tests/test_ci.py`: `test_repository_gate_schema_is_v3` counts `harness-platforms` among the gates that cost minutes, and `_runners_gate_file` takes out every gate with `runners`.
18. `tests/test_harness_schema_crate.py` (new): the checks that need no Rust: every case against the committed schema, the pins, the lock, the lints, the gate and the presence of the Rust tests. Its schema reader follows criterion 10; it reads numbers through the `parse_int` and `parse_float` hooks of `json.loads`, so `-0` and `1e0` keep their spelling.
19. `docs/governance/gate-catalog.md`: the row of the new gate, generated or written as its test asks.
20. Held path, by the orchestrating session: `decisions/gates.yaml`, the gate `harness-platforms` (as `supervisor-platforms`, with `workdir: tools/harness`), then `.github/workflows/ci.yml` through `scripts/ci_gates.py`.

The Rust types are written with a comment at each step that shows a Rust idea for the first time (newtype, `try_from`, tagged enum), because the maintainer learns Rust with this code.

## Verification

```sh
cd tools/harness && cargo fmt --check && cargo clippy --locked --all-targets -- -D warnings && cargo build --release --locked && cargo test --locked
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_harness_schema_crate.py tests/test_supervisor_skeleton.py tests/test_ci.py tests/test_gate_catalog.py
```

## Criterion ledger

- 1: tests/test_harness_schema_crate.py::test_every_case_agrees_with_the_committed_schema — the schema accepts `no_finding` with findings, an empty findings list or an unknown verdict; the Rust side goes red in `contract.rs`
- 2: tests/test_harness_schema_crate.py::test_the_cases_cover_every_named_value — no case for a defect without a mechanism, an ambiguity with one, or a missing and an empty `locations`
- 3: tests/test_harness_schema_crate.py::test_the_cases_cover_every_named_value — one of the 18 combinations of field and level without a refuse case
- 4: tests/test_harness_schema_crate.py::test_path_rule_equals_the_python_reader — a character `LOCATION` excludes that the committed path pattern allows
- 5: tests/test_harness_schema_crate.py::test_mechanism_rule_equals_the_python_reader — `MECHANISM_NAME` in `scripts/stage2.py` and the committed pattern differ
- 6: tests/test_harness_schema_crate.py::test_origin_rule_equals_the_python_reader — `ORIGIN_VALUE` in `scripts/stage2.py` and the committed pattern accept different values from a fixed list
- 7: tests/test_harness_schema_crate.py::test_decisions_cover_the_triage_statuses — a value of `TRIAGE_STATUSES` without its decision in the schema
- 8: tests/test_harness_schema_crate.py::test_every_named_value_has_a_case — a named value or combination without a case
- 8: tests/test_harness_schema_crate.py::test_contract_tests_exist_and_run — the Rust test over the accept or the refuse cases missing or ignored
- 9: tests/test_harness_schema_crate.py::test_contract_tests_exist_and_run — the Rust test that compares the schema files missing or ignored
- 10: tests/test_harness_schema_crate.py::test_a_wrong_schema_is_seen_even_behind_a_mark — a looser schema stays green once the case is marked `code_only`
- 10: tests/test_harness_schema_crate.py::test_every_case_agrees_with_the_committed_schema — an origin pattern that admits `fix-r0`, a greatest length of 65, a `code_only` mark on a case that does not break the named rule, or an unknown keyword or escape passed over
- 11: tests/test_harness_schema_crate.py::test_workspace_pins_and_dependencies — another channel, a fourth dependency, a locked package without a checksum or from another source
- 12: tests/test_supervisor_skeleton.py::test_leg_runs_format_lint_build_and_test — a leg without the format or the lint command, a lint without `--locked`, or a leg that goes on after either failed
- 13: tests/test_harness_schema_crate.py::test_committed_gate_builds_on_three_platforms — a dropped platform, a command that does nothing, or a `verify` job that does not need the new job
- 14: tests/test_harness_schema_crate.py::test_no_construction_gets_around_the_checks — a public field, or a `compile_fail` example of the three named constructions missing from the crate
- 15: tests/test_harness_schema_crate.py::test_contract_tests_exist_and_run — the Rust test on repeated keys and unpaired surrogates missing or ignored

## What stays untouched

`scripts/stage2*.py`, `scripts/findings_reader.py`, `tools/supervisor/`, `prompts/`, `scripts/kit/`, `docs/adr/`, every other part of `tests/test_ci.py`.

## Time used

2026-12-21 22:27:18–22:34:29 UTC, 431 s — session · attempt 1 · route orchestrator · model claude-opus-5-6 · accepted · measured by the runner
2026-12-21 22:55:09–22:56:20 UTC, 71 s — session · attempt 2 · route orchestrator · model claude-opus-5-6 · accepted · measured by the runner
2026-12-22 07:04:49–07:06:44 UTC, 115 s — session · attempt 3 · route orchestrator · model claude-opus-5-6 · accepted · measured by the runner
2026-12-22 07:17:48–07:19:14 UTC, 86 s — session · attempt 4 · route orchestrator · model claude-opus-5-6 · accepted · measured by the runner
2026-12-22 08:02:13–08:06:00 UTC, 227 s — session · attempt 5 · route orchestrator · model claude-opus-5-6 · accepted · measured by the runner
2026-12-22 08:36:26–08:37:52 UTC, 86 s — session · attempt 6 · route orchestrator · model claude-opus-5-6 · accepted · measured by the runner
2026-12-22 09:15:21–09:15:38 UTC, 17 s — session · attempt 7 · route orchestrator · model claude-opus-5-6 · accepted · measured by the runner
2026-12-22 10:58:26–10:59:24 UTC, 58 s — session · attempt 8 · route orchestrator · model claude-opus-5-6 · accepted · measured by the runner
2026-12-22 11:01:11–11:03:12 UTC, 121 s — session · attempt 9 · route orchestrator · model claude-opus-5-6 · accepted · measured by the runner
