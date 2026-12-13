---
title: "Spec — supervisor-skeleton"
status: accepted
implementation_status: done
date: 2026-12-10
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.10
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, supervisor, rust]
class: bounded
appetite: 3
adr_files: []
neighbours: []
---

# Spec — supervisor-skeleton

A pinned, dependency-free Rust binary skeleton builds and is tested across three operating systems (bead coding-harness-a6ns.10). Research: `research.md`; decisions: `decisions.md`.

## Problem

- On 2026-12-10 research found no Rust toolchain file, supervisor crate or lockfile in this worktree, so there is no buildable starting point for the supervisor.
- The generated CI workflow has no Rust build or test matrix, so it cannot establish that the skeleton builds across the three target systems (research, 2026-12-10).

## Acceptance criteria

1. The supervisor crate pins Rust to exactly `1.100.1` with `rustfmt` and `clippy` in `tools/supervisor/rust-toolchain.toml`.
   *Refuted by:* a missing component or a different or moving toolchain version.
2. The crate declares one binary named `harness-supervisor` and no dependencies, and includes its lockfile.
   *Refuted by:* a missing lockfile, another binary or a dependency.
3. When invoked with only `--version`, the binary prints its name and version and exits 0.
   *Refuted by:* a different name or version, missing output, or a nonzero exit.
4. When invoked with any other argument list, including no arguments, the binary exits 2 and prints a one-line refusal.
   *Refuted by:* an accepted invocation, a different exit status, or a missing or multiline refusal.
5. When CI runs on a push, pull request or merge group, it builds the crate with `cargo build --release --locked` and tests it with `cargo test --locked` on each of macOS, Linux and Windows.
   *Refuted by:* a missing platform, event, command or a skipped build or test.
6. If any platform's build or test fails, the required `verify` check fails.
   *Refuted by:* a failed, cancelled or skipped platform leg and a successful `verify` check.
7. When local `make verify` runs without Rust installed, the supervisor matrix does not require Rust locally.
   *Refuted by:* a supervisor build or test requiring cargo in the local verify run.
8. When the kit is generated without the supervisor crate, its generated CI does not require that absent crate.
   *Refuted by:* a kit CI job attempting to build or test the absent crate.

## Non-goals

Supervisor orchestration, process containment, host adapters and runtime policy belong to later slices. Prebuilt release binaries belong to the versioned tool package follow-up (bead coding-harness-9ehx). The supervisor crate does not travel in the kit in this slice.

## Protected areas

The Python agent policy and existing job containment remain unchanged; they belong to later slices.

## Definition of Done

- `make verify` green, and the three hosted platform legs pass on the change's commit.
- The generated CI workflow and its gate declaration move with the generator and crate; no ADR changes.
- Protected areas and non-goals remain untouched, shown by the pull request file list.
- The pull request closes bead coding-harness-a6ns.10 and its last commit carries `Closes-Bead: coding-harness-a6ns.10`.
- Local locked release build and tests are recorded with their commit; hosted runs supply the other platforms.

## Open decisions

[DETAIL] The implementation appetite is three hours including repairs: this is a reversible planning limit and no prior appetite is recorded.

[DETAIL] An empty argument list is refused like any list other than `--version`, so the skeleton cannot be mistaken for an operating supervisor.

The Flash spec round of 2026-12-10 (deepseek-v4.1-flash, 27 rows) asked six questions. The orchestrator answered the four below during night run 2026-12-10-a. The two about how the three platform legs enter CI and stay out of the kit are open for the maintainer (bead coding-harness-a6ns.10 notes).

[DETAIL] F1-2: **The printed version is the crate's own**, `0.1.0` in `tools/supervisor/Cargo.toml`, read through `env!("CARGO_PKG_VERSION")`. The binary writes exactly `harness-supervisor 0.1.0` and one newline to standard output, writes nothing to standard error and exits 0. Reason: the toolchain version belongs to `rust-toolchain.toml`, and a tool reports its own version. That is also how `tools/pi/pi --version` works: it reports the pinned tool, not the interpreter.

[DETAIL] F1-3: **The refusal goes to standard error**, as exactly one line ending in a newline that names the refused argument list, or says that none was given. Standard output stays empty and the exit code is 2. Reason: the harness's refusals go to standard error (`scripts/_verdict.py`), so a piped standard output never hides them.

[DETAIL] F1-4: **"No dependencies" covers every table**: `[dependencies]`, `[dev-dependencies]` and `[build-dependencies]` are all absent. `Cargo.lock` therefore lists the package alone. Reason: the slice opens no supply-chain question, and the platform legs build offline.

[DETAIL] F4-4: **Criteria 3 and 4 are observed on the built binary.** An integration test, `tools/supervisor/tests/cli.rs`, starts it through `env!("CARGO_BIN_EXE_harness-supervisor")` and `std::process::Command`. It checks the exact bytes on both streams and the exit code for `--version`, for no argument, and for `--bogus`. A `main` that ignores its arguments makes those cases red under `cargo test --locked` (answers F5-3).
- In addition, a repository test, `tests/test_supervisor_skeleton.py`, parses `rust-toolchain.toml`, `Cargo.toml` and `Cargo.lock` without Rust:
  - the channel must be exactly `1.100.1`, with the two components;
  - there must be one `[[bin]]` named `harness-supervisor`;
  - no dependency table may exist;
  - the lock must list the package alone.
- That makes criteria 1 and 2 red in the local suite (answers F4-6).
- Reason: "one unit test each" in `decisions.md` meant one case per behaviour, not in-process unit tests.

[DETAIL] F1-5: **The platform legs use the workflow's existing triggers unchanged**: pushes to `main`, pull requests and merge groups. A push to a change branch is measured through its pull request. Reason: a trigger shared by the whole workflow is not this slice's to change.

[DETAIL] F4-5: **Every cargo command of a leg runs with `tools/supervisor` as its working directory**, never with `--manifest-path` from the root. The leg first prints `rustc --version`, and must fail unless the output starts with `rustc <channel>`, the channel read from `<workdir>/rust-toolchain.toml` (S2-4). Reason: rustup reads `rust-toolchain.toml` from the working directory, so the pin only governs a command started there. The printed version makes a leg that ran another toolchain red (answers F1-6).
- The hosted images' preinstalled rustup fetches the pinned toolchain from that file, so no separate install step is added.
- The `rustfmt` and `clippy` components serve the orchestrator's local `cargo fmt` and `cargo clippy` runs in this slice. No CI step consumes them yet.

[DETAIL] F3-4: **The local locked release build and tests are recorded in `plan.md`**, as one line naming the commit, the commands `cargo build --release --locked` and `cargo test --locked`, both run in `tools/supervisor/`, and their exit codes. The phase-6 review checks that line against the reviewed head.

[DETAIL] F1-1: **A crate-absent kit keeps its CI green through a step condition** (decisions.md Q-1; form fixed by S2-5): the platform job's one leg step carries the condition of S2-5 as revised by S3-1, so where the crate is absent the step is skipped and the job succeeds without running cargo, and the `verify` summary accepts that success; nothing is regenerated in the kit.

[DETAIL] F2-3: **The gate list names the platforms** (Q-1): `decisions/gates.yaml` moves to `schema_version: 4` with an optional `runners` list (`macos-latest`, `ubuntu-latest`, `windows-latest`) and an optional `workdir`; `generate_ci` emits one job with that runner matrix per such gate, and the `verify` summary job needs it next to `gates`.

[DETAIL] F2-4: **The gate travels into every kit and is inert there** (Q-1): `decisions/` and `ci.yml` keep travelling as a pair; the job's presence guard on `tools/supervisor/Cargo.toml` replaces any new placement value, and the placement vocabulary stays `hosted`, `writer`, `both`.

[DETAIL] F3-2: **Reading (b)** (Q-1): the job is declared in every copy and guards itself on `tools/supervisor/Cargo.toml`; the generator never omits it, so a kit's ci-drift gate stays green.

[DETAIL] F3-3: **The schema version moves to 4** (Q-1, the maintainer's governance act): `scripts/ci_gates.py` validates `runners` and `workdir` as known keys, refuses a schema_version 3 file that uses them, and the `verify` summary learns the aggregate by needing the new job.

[DETAIL] F4-1: **Reading A** (Q-1): a new gate field and a second generated job; `schema_version`, the gate catalogue, the `gate-schema` validator's field list and the summary job's `needs` all move in this change.

[DETAIL] F4-2: **A condition on the generated leg step** (Q-1; S2-5): the job skips its one leg step where `<workdir>/Cargo.toml` is absent; no kit-only generation path and no manifest filter.

[DETAIL] F4-7: **The new gate is `supervisor-platforms`** with `cost: minutes`, `enforcement: block` and `floor: false`; it gets a catalogue row in `docs/governance/gate-catalog.md` and a mutation test `test_supervisor_platforms_goes_red_when_a_platform_leg_fails` in `tests/test_supervisor_skeleton.py`, a file that does not travel (S2-2).

[DETAIL] F5-4: **Reading A** (Q-1): the three legs are declared in `decisions/gates.yaml` as one gate with `runners`, so `--list`, the committed catalogue, `--check-schema` and the generator all carry it; AC7's local suppression uses `placement: hosted`.

[DETAIL] F5-5: **Reading B** (Q-1): the travelled workflow keeps the job; its steps do not run where `tools/supervisor/Cargo.toml` is absent, and no kit step regenerates `ci.yml`.

[DETAIL] S1-1: **(c)**, decided by the orchestrator: the gate's one `command` is `python3 scripts/supervisor_leg.py`, to which the generator appends the gate's `workdir` as the one argument (S2-3), and which runs the three actions in that directory; `pruefling` finds that script, its mutation test reaches it, no exemption is added and `scripts/mutation_evidence.py` is unchanged (GitHub's three images ship Python 3).

[DETAIL] S1-2: the test keeps its name `test_repository_gate_schema_is_v3`, because the archived verify-cheap-first ledger names it, and asserts `schema_version == 4` with `supervisor-platforms` added beside `pytest` and `leerprobe` as gates allowed `cost: minutes`; its docstring says the name is kept for that ledger, and no archived plan is edited.

[DETAIL] S1-3: **Reading A**: the validator accepts versions 3 and 4 and refuses `runners` and `workdir` only under 3; the schema-3 fixtures stay unchanged.

[DETAIL] S1-4: **Reading A with a repository check** (revised for S2-1): the generated job skips its leg step only where `<workdir>/Cargo.toml` is absent (F5-5, a receiving repository); `generate_ci` and `--check-schema` do not look at the file system, and the non-travelling repository test `tests/test_supervisor_skeleton.py` fails in this repository when a `runners` gate's `<workdir>/Cargo.toml` does not exist, so a typo is red here and never a silent green leg.

[DETAIL] S1-5: `scripts/supervisor_leg.py` (S1-1) runs `rustc --version` (and compares it, S2-4), `cargo build --release --locked` and `cargo test --locked` one after another with argument lists, no shell, and stops with the first non-zero exit as its own exit; the generated step's shell does not matter, and a test covers a failing build followed by a passing test as red.

[DETAIL] S1-6: a gate with `runners` leaves the local `verify_all.sh --ci` selection and the ubuntu `gates` job; it runs only in its own generated job; `--list` and the unfiltered human `--commands` listing show it with its runners and its `workdir`, while `--commands` with `--placement` or `--tsv` drops it exactly as `selection_at` does (S2-8).

[DETAIL] S1-7: `runners` is the closed vocabulary `ubuntu-latest`, `macos-latest`, `windows-latest`, non-empty and without repeats; `workdir` is allowed only together with `runners`; `runners` only on a command gate with `placement: hosted`, never on `job: drift` or an `action` gate; the committed catalogue gains a `runners` column.

[DETAIL] S1-8: **Reading B, narrowed by S2-7**: the named commit is an ancestor of the reviewed head, and the tree of `tools/supervisor/` at the reviewed head equals its tree at the named commit; any difference makes phase 6 refuse. `decisions/gates.yaml` and `.github/workflows/ci.yml` do not affect a local cargo build and are not compared.

[DETAIL] S1-9: the binary reads `std::env::args_os()`, and the refusal renders the argument list on one line with Rust's `{:?}` escaping; the tests add an argument with a newline and, on Unix, the non-UTF-8 argument `\xff`, both refused with exit 2 and one line.

[DETAIL] S1-10: `tools/supervisor/Cargo.toml` sets `autobins = false`, and the repository test also asserts that `tools/supervisor/src/bin/` does not exist.

[DETAIL] S2-1: **No file-system check in the generator or the validator**: `generate_ci` and `--check-schema` stay pure functions of `decisions/gates.yaml`, so a kit copy, the probe copy and the travelled `tests/test_ci.py` behave as before; the workdir typo check moves into the non-travelling repository test (S1-4 as revised), which runs only here.

[DETAIL] S2-2: **`scripts/supervisor_leg.py` does not travel, and nothing that travels reaches it**: it stays under the `bestand` catch-all `scripts/`, every test of the script, the mutation test of F4-7 included, lives in the non-travelling `tests/test_supervisor_skeleton.py` (catch-all `tests/` is `bestand`, scripts/kit/manifest.yaml:419-421), `tests/test_ci.py` gains no case that imports or runs it, and no `mechanismus` or `REIST_NICHT` entry is added; in a kit the leg step is skipped by its condition (S2-5) before the missing script could be called.

[DETAIL] S2-3: **The workdir is the script's one argument**: the generator emits the step as `run: python3 scripts/supervisor_leg.py <workdir>` with no `working-directory`, so the relative script path resolves from the checkout root; the script runs every command with `cwd=<workdir>` and exits 2 with a one-line refusal on standard error when the argument is missing, repeated, or names a directory without `Cargo.toml`; the generator test asserts the exact `run:` line built from the gate.

[DETAIL] S2-4: **Reading B, the channel from the pin file**: the script reads `channel` from `<workdir>/rust-toolchain.toml` with `tomllib`, and exits 1 before any cargo command when the `rustc --version` output does not start with `rustc <channel>`; a test with a stub `rustc` on `PATH` printing `rustc 1.99.0` and passing `cargo` stubs expects a non-zero exit and no cargo call.

[DETAIL] S2-5: **The guard is one step condition built from the gate, and it is tested**: the job has checkout, setup-python (S2-9) and one leg step whose `if:` is exactly `${{ !cancelled() && hashFiles('<workdir>/Cargo.toml') != '' }}` (S3-1; no step output, so no misspelled id can make it empty); a generator test asserts that string for the generated job and that no cargo command appears in any other step, and the repository test asserts that `<workdir>/Cargo.toml` exists here, so a guard that evaluates false in this repository is impossible without one of those tests going red; AC8's crate-absent branch is covered by a generator test on a fixture gate whose workdir has no `Cargo.toml`, run with the hashFiles semantics stated in that test's docstring, not by a hosted run.

[DETAIL] S2-6: **A named summary test that reads the step**: `tests/test_ci.py` gains `test_verify_summary_checks_every_needed_job`, which parses the generated `verify` job and asserts that its summary step tests `needs.<id>.result` for every job id in its `needs`, and runs the step with `supervisor-platforms` set to `failure` and every other job `success`, expecting a non-zero exit; the test is generic over job ids, so it travels without naming the supervisor.

[DETAIL] S2-7: **Only `tools/supervisor/` is compared** (S1-8 as revised): main-side changes to `decisions/gates.yaml` or `ci.yml` brought in by a merge do not make phase 6 refuse and need no new local cargo record.

[DETAIL] S2-8: **Reading B** (S1-6 as revised): filtered and TSV `--commands` output drops the runners gate exactly as `selection_at` does and keeps three fields; only `--list` and the unfiltered human listing show runners and workdir.

[DETAIL] S2-9: **Checkout and setup-python only**: the generated runners job does not reuse `_toolchain`; it runs `actions/checkout` and `actions/setup-python` with Python 3.12 and no package install, because `scripts/supervisor_leg.py` uses the standard library only (`subprocess`, `tomllib`, `sys`, `pathlib`); no Node, Pi or lock install runs on the platform legs.

[DETAIL] S3-1: **The travelling step test learns the runners job, and the gates count follows the CI selection**: `test_every_gate_step_runs_even_after_a_failing_gate` counts for the `gates` job only the gates `selection_at(ci=True)` selects, which drops a runners gate (S1-6, S2-8), and gains one generic assertion for every generated runners job: it holds exactly one step whose id is the gate's id and whose `if` is exactly `${{ !cancelled() && hashFiles('<workdir>/Cargo.toml') != '' }}`; the test names no supervisor id, so it travels unchanged in meaning.

[DETAIL] S3-2: **Cargo's output is ignored**: `.gitignore` gains `tools/supervisor/target/`, and the repository test `tests/test_supervisor_skeleton.py` asserts with `git check-ignore` that `tools/supervisor/target/x` is ignored, so a local build or a cargo run in an attempt leaves no untracked file and no checkpoint stages build artefacts.

[DETAIL] S3-3: **The runners job copies the gates job's job-level keys**: the same event `if` as the `gates` job (no nightly `schedule`, no `workflow_dispatch`), `strategy.fail-fast: false`, and Python 3.12 from S2-9; the generator test asserts all three for the generated runners job.

[DETAIL] S4-1: **Three more travelling CI tests learn the runners job, generically, and `misst_in` stays one rule**: (1) `test_every_declared_interpreter_gets_a_leg` expects as steps of the `gates` job every `job: verify` gate for which `misst_in(g, "ci")` holds except the gates with `runners`, and each `runners` gate as a job of its own with its declared runner matrix; `misst_in` itself is unchanged, so `selection_at`, `generate_ci` and the bl2 test keep sharing it; (2) the summary test asserts that `verify.needs` equals `gates` followed by the ids of the generated runners jobs in gate-file order; (3) both summary tests replace every `${{ needs.<id>.result }}` placeholder of the step, not only the one for `gates`: the success case sets every id to `success`, and the failure case runs once per id as S4-3 states; none of the three tests names a supervisor id.

[DETAIL] S4-2: **Reading B**: the count of S3-1 for the `gates` job is every `job: verify` gate for which `misst_in(g, "ci")` holds, minus the gates with `runners` — what the test checks today minus runners gates —, so the action steps `markdownlint` and `lychee` stay checked for `if: ${{ !cancelled() }}`; the words "the gates `selection_at(ci=True)` selects" in S3-1 mean this set.

[DETAIL] S4-3: **Reading B**: the new summary test is generic over job ids: for each id in the summary job's `needs` it sets that id to `failure` and every other id to `success` and expects a non-zero exit, and it names no job id literally; "with `supervisor-platforms` set to `failure`" in S2-6 describes one case of that loop.

[DETAIL] S4-4: **Reading A**: the generator test compares the exact generated `if` string of a fixture runners gate and states in its docstring, citing GitHub's documentation, that `hashFiles` returns `''` when no file matches; it builds no fixture tree and no expression evaluator, so AC8's local evidence is the exact string and the crate-absent branch itself is shown by GitHub at run time.

[DETAIL] S4-5: **`workdir` is required together with `runners`**: S1-7 holds in both directions, so a gate with `runners` and no `workdir` is a schema error: `--check-schema` is red and `--generate-ci` refuses the gate list before it emits anything; the schema test gains this case.
