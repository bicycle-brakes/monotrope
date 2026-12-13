---
title: "Decisions — supervisor-skeleton"
category: decisions
class: bounded
status: accepted
implementation_status: done
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.10
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview, supervisor, rust, night-run]
---

# supervisor-skeleton — Decisions

Class: bounded (bead coding-harness-a6ns.10; one answered question or a
reasoned skip is owed — a skip below, written during night run 2026-12-10-a).

## SKIP · interview

status: skipped
reason: The maintainer decided the slice on 2026-12-09 (decisions D3a and D9, handover `docs/journal/handover/2026-12-09-late-evening-night-supervisor-grill-me.md`, recorded in bead coding-harness-a6ns.10): a pinned Rust toolchain, a crate skeleton under `tools/supervisor/`, and a CI build and test matrix for macOS, Linux and Windows running `cargo build --release --locked`, with no supervisor behaviour and no prebuilt binaries. On 2026-12-10 he allowed cargo at night for this bead. What the exploration left open is placement and mechanics, decided below with reasons.

## Decided by the agent

[DETAIL] **Everything Rust lives under `tools/supervisor/`**, including
`rust-toolchain.toml`: rustup reads the toolchain file from the directory a
cargo command runs in and its parents, and every cargo call of this change
runs there. Reason: the repository root stays free of Rust files that the
Python tooling and the kit would have to learn about.

[DETAIL] **The toolchain is pinned to an exact version, `1.100.1`**, with the
components `rustfmt` and `clippy`. Reason: the version the maintainer
installed on 2026-12-09; a channel name such as `stable` moves under the
lock.

[DETAIL] **The crate has no dependencies**: one binary, `harness-supervisor`,
that prints its name and version for `--version` and exits 0, and refuses any
other argument with exit 2 and a one-line message; one unit test each.
`Cargo.lock` is committed. Reason: the slice proves the toolchain and the CI
matrix, not behaviour; no dependency means no supply-chain question yet.

[DETAIL] **The CI matrix is a gate in `decisions/gates.yaml`**, generated into
`.github/workflows/ci.yml` by `scripts/ci_gates.py` (a hand edit of the
workflow fails `ci-drift`), running `cargo build --release --locked` and
`cargo test --locked` in `tools/supervisor/` on `macos-latest`,
`ubuntu-latest` and `windows-latest`. It runs in CI only, like the external
link check: the local `make verify` does not need Rust. Reason: runner
attempts, other machines and kit instances must not go red for a missing
toolchain; the maintainer's machine checks the crate through the orchestrator's
own `cargo build` and `cargo test`.

[DETAIL] **The kit carries nothing of the supervisor in this slice.** The
crate gets no entry in `scripts/kit/manifest.yaml`; if a kit gate needs every
new file declared, it is declared as not travelling with the reason that the
supervisor has no behaviour yet. Reason: what travels is decided with the
supervisor core (bead coding-harness-a6ns.11), not with an empty crate.

[DETAIL] **No `cargo new`, `cargo init` or `cargo add`.** The files are
written directly. Reason: the night allow list admits only `cargo build`,
`check`, `clippy`, `fmt` and `test`.

## Q-1 · How the three platform legs enter CI and stay out of a kit without the crate

asked: 2026-12-10, night run 2026-12-10-a, through the watch session
answer: "Neue Gate-Felder, sofort — option (a): the operating systems and the working directory become new fields of the gate list (schema_version 4), a kit without the Rust project skips the job; merge as soon as it is ready (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
context: |
  Topic: the mechanism by which the cargo legs for macOS, Linux and Windows enter CI and stay out of a kit that lacks tools/supervisor.
  Intention: one gate list stays the single source of CI (D-10), and a kit instance without the crate keeps a green CI.
  Today: decisions/gates.yaml (schema_version 3) has no runner or operating-system field; generate_ci emits one ubuntu job per Python version; gates.yaml and ci.yml travel into the kit verbatim (scripts/kit/manifest.yaml). Ten Flash rows (F1-1, F2-3, F2-4, F3-2, F3-3, F4-1, F4-2, F4-7, F5-4, F5-5) wait on this. Options put: (a, recommended) new gate fields with schema_version 4, a generated job per such gate that verify needs, and a job-level presence guard on tools/supervisor/Cargo.toml; (b) a hard-coded special job in scripts/ci_gates.py; (c) a separate hand-written workflow with its own required check. The watch session had recommended merging only after the kit proof of 2026-12-21 (bead 04fj.1) and named the risk of a schema change shortly before it; the maintainer chose "sofort".
  Repository change: decisions/gates.yaml schema_version 4 with a runners list and a working directory; scripts/ci_gates.py validates and generates them; the summary job `verify` needs the new job; the job skips itself where tools/supervisor/Cargo.toml is absent.
  Architecture change: the gate schema gains an operating-system axis.

In the context of a gate list that cannot name an operating system, facing three platform legs that must gate CI here and stay inert in a kit, we decided on new gate fields with schema_version 4 and a presence guard on the crate, merged as soon as ready, to achieve one list for all CI, accepting a schema change before the kit proof of 2026-12-21. — 2026-12-10

## Q-2 · Fourth spec-review round

asked: 2026-12-11, night run 2026-12-10-a, morning list item 4, through the watch session
answer: "authorized — Freigeben (Empfohlen): the fourth spec-review round is granted (maintainer, relayed by the watch session, 2026-12-11)"
answered_by: maintainer
status: answered
context: |
  Round 3 (2026-12-11, job 8c898f) gave two MAJOR rows (S3-1: a travelling CI test needs another step condition; S3-2: tools/supervisor/target/ is not ignored) and one MINOR (S3-3). The night session answered all three in spec.md and committed them. Options put: (a, recommended by both sessions) grant round 4, then implement; (b) re-slice the change; (c) the maintainer reads and decides himself. The exception "yes, with a note" did not apply because two MAJOR answers are content.

In the context of three spec-review rounds already run and two MAJOR answers that change the spec's content, facing the three-round limit, we decided to grant a fourth round, to achieve a reviewed spec before implement, accepting one more Codex round. — 2026-12-11

