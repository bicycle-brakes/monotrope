---
title: "Plan — supervisor-skeleton"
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
tags: [plan, supervisor, rust]
---

# Plan — supervisor-skeleton

```text
For you:     A pinned supervisor skeleton builds and is tested on macOS, Linux and Windows.
Done when:   Locked builds and tests pass on all three systems and the required CI check detects failures.
Appetite:    3 hours for phase 4, including repairs; stop at the limit.
Not now:     Supervisor behavior, host adapters, kit distribution and prebuilt binaries.
Pre-mortem:  suppose it failed: most likely because the generated CI omits or skips a platform leg.
Starts unless you say stop.
```

## Steps and files

1. Create `tools/supervisor/rust-toolchain.toml` with the exact version and components, `tools/supervisor/Cargo.toml` with one dependency-free binary, `tools/supervisor/Cargo.lock` with its lock, and `tools/supervisor/src/main.rs` with the version and refusal contract and unit tests for both. Write files directly; do not use cargo new, init or add.
2. Update `scripts/ci_gates.py` to derive a separate three-OS Rust matrix from the hosted gate declaration, run both locked commands in the crate directory for push, pull request and merge group, and require its aggregate success in the existing `verify` summary even on failure, cancellation or skip. Suppress this job and dependency when the crate is absent in a kit copy. Preserve the existing Python matrix and drift job.
3. Update `tests/test_ci.py` with generated-workflow tests for the three platforms, both commands and events, required-summary failure behavior, local exclusion and the crate-absent kit case. Add `tests/test_supervisor_skeleton.py` to check the pinned files, manifest and lock, and to test the binary's argument contract without requiring Rust in local `make verify` by inspecting the Rust unit tests and hosted commands; the Rust unit tests exercise the actual behavior in CI.
4. After the accepted implementation attempt, the **orchestrator** edits held `decisions/gates.yaml` to declare the hosted-only blocking supervisor gate and generates held `.github/workflows/ci.yml` with `python3 scripts/ci_gates.py --generate-ci > .github/workflows/ci.yml`. The generator and tests must support this declaration before that bootstrap edit. The existing `tools/` kit catch-all keeps the crate out; change `scripts/kit/manifest.yaml` only if verification demonstrates a specific missing declaration, and keep it out of the kit.
5. Update `plans/changes/supervisor-skeleton/plan.md` with phase-4 time and actual ledger names; retain the reviewed `spec.md` and `findings.md`. If header edits require it, the orchestrator regenerates `plans/INDEX.md`.

Exploration used the Stage-2-off Haiku route, model `claude-haiku-5-5`, on 2026-12-10; `research.md` records no reason for the fallback.

Targeted verification: `.venv/bin/python -m pytest tests/test_ci.py tests/test_supervisor_skeleton.py -q`

Local Rust verification: `cd tools/supervisor && cargo build --release --locked && cargo test --locked`

Full verification: `python3 scripts/jobs.py start -- make verify`

Local cargo record ([DETAIL] F3-4): commit `291a8e8c5`, 2026-12-11, in `tools/supervisor/` with rustc 1.100.1 on macOS (aarch64): `cargo build --release --locked` exit 0, `cargo test --locked` exit 0 (2 unit tests, 6 integration tests). The tree of `tools/supervisor/` at the reviewed head must equal its tree at this commit ([DETAIL] S1-8).

Do not change the Python policy, containment, runtime behavior or release distribution. Hosted CI must also demonstrate all three platform legs on the final commit.

## Criterion ledger

- 1: tests/test_supervisor_skeleton.py::test_toolchain_is_pinned — a changed version or missing component goes undetected.
- 2: tests/test_supervisor_skeleton.py::test_crate_manifest_and_lock — a dependency, additional binary or missing lock is accepted.
- 3: tests/test_supervisor_skeleton.py::test_version_contract_is_run_in_ci — the Rust version test or its hosted execution is missing; the Rust unit test fails on wrong output or status.
- 4: tests/test_supervisor_skeleton.py::test_refusal_contract_is_run_in_ci — the Rust refusal test or its hosted execution is missing; the Rust unit test fails on wrong status or output.
- 5: tests/test_ci.py::test_supervisor_matrix_covers_platforms_and_events — a platform, event or locked command is absent or skipped.
- 6: tests/test_ci.py::test_verify_requires_supervisor_matrix_success — a failed, cancelled or skipped matrix can produce a successful summary.
- 7: tests/test_ci.py::test_supervisor_gate_is_hosted_only — local verify selects the Rust commands.
- 8: tests/test_ci.py::test_supervisor_matrix_absent_from_kit — the generated kit workflow requires the absent crate.

## Time used

2026-12-10 15:46:01–15:48:28 UTC, 147 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-11 12:34:51–12:40:18 UTC, 326 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-11 12:40:42–13:05:08 UTC, 1466 s — implement · attempt 2 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `.gitignore` is an input kind the targeted selector does not cover · measured by the runner
2026-12-11 17:18:25–17:53:35 UTC, 2110 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-11 17:54:03–18:26:41 UTC, 1959 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/ci_gates.py` is shared execution infrastructure · measured by the runner
2026-12-11 19:35:30–19:35:55 UTC, 25 s — repair · attempt 1 · route hand-off · model none · accepted · hand-off only, no model call, nothing repaired; document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
