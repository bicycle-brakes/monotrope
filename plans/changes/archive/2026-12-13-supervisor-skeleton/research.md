---
title: "Research — supervisor-skeleton"
status: accepted
implementation_status: done
date: 2026-12-10
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.10
class: bounded
neighbours: []
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-10", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# supervisor skeleton — Research

## Topic (bead coding-harness-a6ns.10)

> Class: bounded. Cut 1 of 4 towards the first usable headless night (maintainer decisions D3a and D9, 2026-12-09, taken in a read-only Antigravity /grill-me session checked against origin/main e3dcb4a58 and handed to the tracker-writing session). Scope: a pinned Rust toolchain (rust-toolchain.toml), a crate skeleton under tools/supervisor/ (Cargo.toml, Cargo.lock) and a CI build and test matrix for macOS, Linux and Windows that runs cargo build --release --locked. No supervisor behaviour yet. Prebuilt release binaries are out of scope; they follow in coding-harness-9ehx (harness tools as a versioned package).

> **Known on 2026-12-10 (bead notes).** The maintainer installed rustup on his Mac on 2026-12-09: stable toolchain, rustc 1.100.1 (2026-11-25), cargo 1.100.1, host aarch64-apple-darwin, under `~/.cargo` and `~/.rustup`. cargo may run at night for the supervisor beads; the night allow list admits `cargo build`, `cargo check`, `cargo clippy`, `cargo fmt` and `cargo test` only (no `cargo new`, `init`, `add`, `install`, `run`). CI is generated from `decisions/gates.yaml` (a hand edit of `.github/workflows/ci.yml` fails the `ci-drift` gate), so a new CI job belongs in the gate file and its generator. The kit probe (`scripts/kit/probe.py`) and the kit manifest (`scripts/kit/manifest.yaml`) decide what travels into other repositories. Blocks coding-harness-a6ns.11 and coding-harness-a6ns.13.

Stage-2 call, 2026-12-10: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1533 files, 7463 commits, 12 rules.

## Runner exploration — 2026-12-10

I could not run the runner steps. My tools are Read, Grep and Glob only, so `prepare-explore supervisor-skeleton` and `explore supervisor-skeleton` have to be run from the main conversation with Bash. Below is the research as prose for `research.md`. I did not write the file.

## Research notes for `research.md` (supervisor-skeleton, bounded, bead coding-harness-a6ns.10)

**Neighbours I know of**
- `plans/changes/night-allow-list/spec.md`: active change, the night allow list for `cargo` commands.
- `plans/changes/archive/2026-12-07-agent-policy-list/spec.md`: archived; the central permission rule list that stays in Python (`scripts/agent_policy.py`).
- `plans/changes/archive/2026-11-26-detached-job-launcher/spec.md`: archived; the detached job launcher (`scripts/jobs.py`) that later containment work would redirect.
- `plans/changes/night-allow-list/decisions.md` and `findings.md` also mention night supervision; I did not open them.

**What exists today (what I read)**
- The change folder holds only `plans/changes/supervisor-skeleton/research.md`, an empty skeleton with a Topic section. The Topic section carries the bounded scope from the handover of 2026-12-09 and a note that rustup is installed on the maintainer's Mac (stable toolchain 1.100.1, aarch64-apple-darwin), as of 2026-12-10. That note is the maintainer's bead note as quoted in the file.
- `docs/journal/handover/2026-12-09-late-evening-night-supervisor-grill-me.md` records decisions D1–D9 and the four-slice plan. Slice 1 is this change: a pinned Rust toolchain, a crate skeleton under `tools/supervisor/` and a CI build matrix for macOS, Linux and Windows running `cargo build --release --locked`. No supervisor behaviour. The handover is `review.status: pending`, so its decisions are not yet persisted in the tracker or code.
- `tools/supervisor/`, `rust-toolchain.toml`, `Cargo.toml` and `Cargo.lock` do not exist in this worktree (Glob found none). Nothing Rust exists yet.
- CI is generated: `.github/workflows/ci.yml` is produced from `decisions/gates.yaml` by `scripts/ci_gates.py`. A grep of `scripts/ci_gates.py` for `cargo` or `rust` returned no matches, so the generator does not know Rust today. The handover says a hand edit of `ci.yml` fails the `ci-drift` gate.
- `scripts/kit/manifest.yaml` decides what travels into other repositories; the handover names it, and grep finds the word `ci.yml` in it. I did not read it in full.
- Runner call sites the handover names: `scripts/stage2.py` has `launch()` at line 1203 with an optional `timeout` parameter, `run_codex()` at line 3539 and `run_work_model()` at line 8899. The handover says `run_codex()` and `run_work_model()` pass no timeout. I did not open those two function bodies, so that claim is unverified here. Slice 2 is not this change.
- `scripts/job_containment.py` (line 22) is the existing SIGTERM→SIGKILL containment module, with a follow-up bead to adopt it. Not touched by slice 1.

**What is unclear**
- Whether `rust-toolchain.toml` and the crate are meant to sit at the repository root or only under `tools/supervisor/`. The handover writes `rust-toolchain.toml` without a path.
- Whether the kit probe (`scripts/kit/probe.py`) and the kit manifest need a Rust entry in this slice or only once the crate has behaviour.
- Whether the CI matrix belongs in `decisions/gates.yaml` as a new gate, and which generator change that needs. Not read.
- The handover's "not read" list (`claude --help`, `codex --help`, `session-scan.sh`) does not affect slice 1.
- The research file has no `neighbours:` header and no class declaration in its header yet (it says `bounded` only in the Topic text). The runner needs both before `explore` runs.

**Which files a change would have to touch (from what I read)**
- New: `rust-toolchain.toml`, `tools/supervisor/Cargo.toml`, `tools/supervisor/Cargo.lock`, a minimal `src/` in the crate.
- `decisions/gates.yaml` and `scripts/ci_gates.py` (new CI build and test job), then the regenerated `.github/workflows/ci.yml`.
- Possibly `scripts/kit/manifest.yaml` and `scripts/kit/probe.py`, depending on the open question above.
- `plans/changes/supervisor-skeleton/research.md` (this file) and its provenance update: the frontmatter says `human-written`; a model-filled file sets `ai-drafted-reviewed` with `produced_by:` and `review:`.

## Steps still to run from the main conversation

1. Add the `neighbours:` list and the class header to `plans/changes/supervisor-skeleton/research.md`, then run `python3 scripts/stage2.py prepare-explore supervisor-skeleton --class bounded`.
2. Show the selection report to the maintainer unchanged, then run `python3 scripts/stage2.py explore supervisor-skeleton --availability-reported <receipt-id>`.

A `bounded` change goes to the single Haiku explorer, so no research swarm runs. Once the runner writes `research.md`, its synthesis goes into the file and the evidence goes to `research-evidence/`; edit neither.
