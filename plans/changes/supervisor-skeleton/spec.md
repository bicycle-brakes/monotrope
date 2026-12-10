---
title: "Spec — supervisor-skeleton"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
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
