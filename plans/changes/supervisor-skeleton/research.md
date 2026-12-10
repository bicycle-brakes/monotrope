---
title: "Research — supervisor-skeleton"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.10
owner: Data Architect
provenance: human-written
tags: [research]
---

# supervisor skeleton — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-a6ns.10)

> Class: bounded. Cut 1 of 4 towards the first usable headless night (maintainer decisions D3a and D9, 2026-12-09, taken in a read-only Antigravity /grill-me session checked against origin/main e3dcb4a58 and handed to the tracker-writing session). Scope: a pinned Rust toolchain (rust-toolchain.toml), a crate skeleton under tools/supervisor/ (Cargo.toml, Cargo.lock) and a CI build and test matrix for macOS, Linux and Windows that runs cargo build --release --locked. No supervisor behaviour yet. Prebuilt release binaries are out of scope; they follow in coding-harness-9ehx (harness tools as a versioned package).

> **Known on 2026-12-10 (bead notes).** The maintainer installed rustup on his Mac on 2026-12-09: stable toolchain, rustc 1.100.1 (2026-11-25), cargo 1.100.1, host aarch64-apple-darwin, under `~/.cargo` and `~/.rustup`. cargo may run at night for the supervisor beads; the night allow list admits `cargo build`, `cargo check`, `cargo clippy`, `cargo fmt` and `cargo test` only (no `cargo new`, `init`, `add`, `install`, `run`). CI is generated from `decisions/gates.yaml` (a hand edit of `.github/workflows/ci.yml` fails the `ci-drift` gate), so a new CI job belongs in the gate file and its generator. The kit probe (`scripts/kit/probe.py`) and the kit manifest (`scripts/kit/manifest.yaml`) decide what travels into other repositories. Blocks coding-harness-a6ns.11 and coding-harness-a6ns.13.
