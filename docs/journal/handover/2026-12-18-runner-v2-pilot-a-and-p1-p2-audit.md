---
title: "Session handover — 2026-12-18: Runner v2 architecture, Pilot A Rust CLI/JSON contract, testing diet, and full P1/P2 bead audit"
category: handover
created: 2026-12-18
updated: 2026-12-18
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: antigravity
  version: "2026-12-18"
tags: [handover, runner-v2, rust, pilot-a, testing, beads, antigravity]
target_ref: f41032226
status: pending
session: "antigravity/b6facb87-9ffd-46b6-8585-940163d83c92"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

Measured on `2026-12-18` at `origin/main` `f41032226` (after pull request #591 merged the paid Ember terms and ADR 0030 seat-2 amendment; pull request #593 carrying this session's earlier handover on the `Where`-cell contract and module-split drafts is open with CI green). Through an interactive `/grill-me` architecture session, the maintainer finalized a unified target picture across four areas:

1. **Polyglot standard and guardrails:** Adopt the `Python + Rust` standard subset (no Go, no TypeScript runner), close the Python/Rust/Pi-`.mjs` static-analysis escape hatches, and build Pilot A in pure Rust so the maintainer can audit and learn idiomatic Rust step by step.
2. **Runner v2 architecture and Pilot A contract:** Replace the 34-module Python refactor plan (`PR #555`) with a lean 6-layer Runner v2 built cleanly alongside v1, starting with **Pilot A** — a Rust Cargo workspace (`tools/harness/`) delivering typed JSON findings intake, atomic triage (`loop.json` + rendered `loop.md`), and a fast commit-cached leak checker (`harness-schema`, `harness-triage`, `harness-leakcheck`).
3. **Testing diet and verification speedups:** Profiled 185 full `make verify` runs (median 24.3 min) and all 9,868 pytest items at `origin/main` `a751dbb79`, yielding immediate quick wins (`leerprobe -n auto`, CI text-only fast path and shards, `touch_map.py` tokenization, session-scoped git template) plus targeted amendments to ADR 0025 and ADR 0013.
4. **Full P1 and P2 tracker audit (134 of 134 open/in-progress/deferred beads inspected on `2026-12-18`):** Identified 6 already-merged or finished zombie beads, 6 superseded/duplicate beads, 8 stale `in_progress` claims, a concrete pivot for Cut 1 (bead `coding-harness-vg9.3`) from Python `stage2_findings.py` directly to Pilot A in Rust, and a clean P1 rebalance staying within the cap of 15 non-epic beads (14 of 15 proposed).

This session performed **zero tracker writes** and **zero edits in the main checkout** (parallel Claude Code session holds single-writer tracker ownership). Only this handover document was created in an isolated worktree.

## Next step

In the active Claude Code session (the single tracker writer), present Section D's tracker batch to the maintainer for one consolidated approval, apply the approved closures/re-scopes/reprioritizations in Beads, push `refs/dolt/data`, and start **Phase 0 quick wins** (parallel `leerprobe -n auto` + CI text-only fast path under bead `coding-harness-cqwd`, and the Guideline §5 static-typecheck guardrail under bead `coding-harness-alq2`) as soon as the currently finishing lanes (`routes-without-codex` 1c, `mwzv.14`, `mwzv.19`, `bxxt.25`, `dra6`) free slots.

## Needed from the maintainer

1. **Merge this handover pull request** (and pull request #593 if still open; only the maintainer merges pull requests).
2. **Approve the P1/P2 tracker realignment batch in Section D** with Claude Code (specifically: converting the runner-split bead `coding-harness-vg9` from `task` to `epic`, pivoting Cut 1 `coding-harness-vg9.3` from Python `stage2_findings.py` directly to Pilot A in Rust, closing the 6 finished/merged zombie beads, demoting 41 low-urgency P2 beads to P3, promoting the 6 existing high-leverage beads into P1, and creating the 2 genuinely new beads).
3. **Confirm the ADR-0013 amendment direction** (limiting `criterion-ledger` to active live changes while moving anti-deletion protection to a runner checkpoint check covering 100% of baseline `def test_` functions) when that bounded bead enters its interview.

## Decisions and preferences

All six architectural decisions below were explicitly confirmed by the maintainer during the `2026-12-18` `/grill-me` session (do not re-ask):

1. **Standard language subset (`Python + Rust`):** Follows the maintainer's *Guideline: Sprachwahl & Polyglot-Governance im Agentic SWE* (§3 row 4: Python orchestration layer + Rust deterministic parser/verifier/state core). No Go and no TypeScript runner. The four existing Pi JavaScript extensions (`scripts/stage2_repository_pathlock.mjs`, `scripts/stage2_session_policy.mjs`, `scripts/stage2_research_catalog.mjs`, `scripts/stage2_research_tools.mjs`, 1,021 lines measured at `a751dbb79`) remain an isolated third-party Pi plugin adapter and gain a mandatory `tsc --noEmit` CI check.
2. **Add-a-Language Gate 4.2 passed for Rust:** The maintainer intentionally uses this repository to learn Rust. Therefore **Pilot A starts with pure, easy-to-audit Rust** (`harness-schema` + `harness-triage`, zero `unsafe`, zero OS/async/signal complexity) before OS process containment (`coding-harness-a6ns.13`) and supervisor turn loops (`coding-harness-a6ns.11`).
3. **Close Guideline §5 escape hatches immediately:**
   - **Python:** Pin one mandatory static type checker in CI (`pyright` recommended for Pydantic v2 support; alternative `ty`), and actively use already-pinned `pydantic==2.13.5` (0 imports in `scripts/` at `a751dbb79`) at all external and model I/O boundaries.
   - **Rust:** Enforce workspace-level lints `[workspace.lints.rust] unsafe_code = "forbid"` and `[workspace.lints.clippy] unwrap_used = "deny"`, `expect_used = "deny"`, `panic = "deny"` (exempt only inside `#[cfg(test)]`), extending the existing 3-platform CI leg (`scripts/supervisor_leg.py`).
   - **Pi `.mjs` adapter:** Run `tsc --noEmit` (with JS type-checking or `.d.ts` checks) in CI.
4. **Runner v2 — 6 clean layers built beside v1, with 4 mandatory anti-bloat guardrails:**
   - Strict downward layer dependencies: `core/schema` → `core/policy` → `infra/workspace` & `infra/process` → `adapters/models` (one unified `ModelClient` interface with an in-memory fake for tests) → `workflows` (thin verbs). Switch verb by verb and delete the replaced v1 code plus its legacy `World()` tests in the same step (no permanent dual implementation).
   - **Guardrail 1 (Disposable worktree per attempt):** Replace 1,500+ lines of in-place restore/alias/recovery machinery in `scripts/stage2.py` (`plan_baseline_restore`, `save_attempt`) with a throwaway worktree per writing attempt (`rmtree` on red, clean commit/cherry-pick on green).
   - **Guardrail 2 (JSON-only source of truth, House rule 11):** `loop.json` and `findings.json` are canonical; `loop.md` and `findings.md` blocks are deterministically rendered views. Retires all four competing `Where` regex parsers and all `Origin` prose parsers.
   - **Guardrail 3 (Drop legacy review ladder):** Runner v2 implements only the focused review loop (ADR 0030: lens rounds + at most one free round). Legacy free-swarm, Flash-swarm, and paid-ladder branches are retired rather than ported.
   - **Guardrail 4 (Strip non-core machinery from runner core):** Remove interactive terminal launch (`stage2_session`), calibration exports, and refusal-message sprawl from the runner core into thin optional helpers or separate tools.
5. **Testing diet and pyramid:** Immediate `leerprobe -n auto` + CI text-only fast path and sharding + `touch_map.py` tokenization + session-scoped git fixture template; amend ADR 0025 (`bounded` runs targeted locally, `leerprobe` locally only on kit edits) and ADR 0013 (`criterion-ledger` live-only + runner baseline-test deletion guard); build Runner v2 on an **80/15/5 test pyramid** (target < 10 s unit/workflow loop).
6. **Pilot A Rust CLI & JSON schema contract (Section B below):** Confirmed by the maintainer on `2026-12-18` as the concrete specification for the first Rust core.

## Open work and blockers

Task status stays in Beads. All recommendations in Sections A–D are verified proposals for Claude Code to execute after maintainer confirmation; no bead was modified by this session.

### A. Polyglot-Governance audit and 3-phase target roadmap (measured at `a751dbb79`, `2026-12-18`)

Codebase measurements at `origin/main` `a751dbb79`:

- **Production surface:** ~67,700 lines across `scripts/` and `tools/`. The 24 `scripts/stage2*` files account for 33,265 lines; `scripts/stage2.py` alone is 19,839 lines (600 top-level definitions, 307 `raise Refused` sites, `run_attempts` 1,150 lines, `_review_round` 661 lines).
- **Guideline §5 violations found:**
  1. Zero Python static type checkers (`pyright`, `mypy`, or `ty`) in `pyproject.toml` or `decisions/gates.yaml`.
  2. `pydantic==2.13.5` is pinned in `pyproject.toml` / `requirements-ci.txt` but has **0 imports** across all of `scripts/`.
  3. The four security-critical Pi `.mjs` files (`1,021` lines) have no `tsc --noEmit` check and no JS linter in CI.
  4. `tools/supervisor/Cargo.toml` compiles cleanly on 3 platforms (`scripts/supervisor_leg.py`) but lacks workspace `unsafe_code = "forbid"` and `clippy::{unwrap_used,expect_used,panic} = "deny"` guardrails.
- **3-phase roadmap:**
  - **Phase 0 (Immediate speed & guardrails, ~1–2 weeks):** Finish live lanes (`363r.7` 1c, `mwzv.14`, `mwzv.19`, `bxxt.25`, `dra6`), ship `leerprobe -n auto` + CI text-only fast path (`cqwd`) + `touch_map.py` tokenization + session git template, enable `pyright` + `tsc --noEmit` (`alq2`), generate `plans/INDEX.md` (`hxqm`), and ship ADR-0025 (`2afq`) + ADR-0013 amendments.
  - **Phase 1 (Pilot A in Rust + delivery path):** Establish `tools/harness/` Cargo workspace and CI binary delivery (`yv9i.5`), implement `harness-schema` + `harness-triage` (`vg9.3` pivoted, absorbing `k7tv`/`np8z`/`03ws`/`mwzv.21`) and `harness-leakcheck` (`159n`/`5ane.14`), and wire `stage2.py` to call the `harness` binary over its CLI/JSON contract.
  - **Phase 2 (Runner v2 verb-by-verb + Rust supervisor):** Stand up the 6-layer Python v2 orchestration shell (`core/policy`, `infra/workspace` disposable worktrees from `s9r`, `infra/process`, `adapters/models` from `dra6`/`psfl`), switch verbs one by one while deleting legacy v1 code and `World()` tests, then add `harness-supervisor` (`a6ns.13` + `a6ns.11`) inside the same `tools/harness/` workspace.

### B. Pilot A Rust CLI & JSON schema contract (confirmed `2026-12-18`)

#### Workspace layout (`tools/harness/`, evolving `tools/supervisor/`)

```text
tools/harness/
├── Cargo.toml                 # Workspace with strict lints
└── crates/
    ├── harness-schema/        # Pure types (serde + schemars), zero IO, zero unsafe
    ├── harness-triage/        # Atomic loop.json / findings.json store + deterministic .md renderer
    ├── harness-leakcheck/     # Fast git + tree + prompt scanner (gix + regex::RegexSet + cache)
    └── harness-cli/           # Single binary `harness` (clap), JSON stdout, exit codes 0 / 1 / 2
```

Workspace lints in `tools/harness/Cargo.toml`:

```toml
[workspace.lints.rust]
unsafe_code = "forbid"

[workspace.lints.clippy]
unwrap_used = "deny"
expect_used = "deny"
panic = "deny"
todo = "deny"
unimplemented = "deny"
```

*(Note: test modules `#[cfg(test)]` may opt out locally if convenient; later OS process containment under `coding-harness-a6ns.13` lives in its own isolated crate with safe wrappers or explicit narrowly audited exceptions rather than relaxing workspace defaults.)*

#### Core Rust types (`harness-schema`, single source of truth via `schemars::JsonSchema`)

- **`ReviewerOutput`** (`#[serde(tag = "verdict", rename_all = "snake_case", deny_unknown_fields)]`):
  - `NoFinding` (eliminates prose-after-`No finding.` errors such as bead `coding-harness-363r.13`)
  - `Findings { findings: Vec<RawFinding> }`
  - **Explicitly excluded from LLM output:** `id`, `origin`, `status`, and `decision` — those are 100% runner-owned.
- **`RawFinding`** (`#[serde(deny_unknown_fields)]`):
  - `severity: Severity` (`Blocker` | `Major` | `Minor`)
  - `locations: Vec<Location>` (non-empty for lens/code findings; `Location { path: RepoRelativePath, line: NonZeroU32, end_line: Option<NonZeroU32> }`, validated against the repository's tracked file set and line counts at intake — no regex over free-text `Where` cells!)
  - `summary: String` (bounded length)
  - `choke_point: Option<String>` (bounded length; field-level error naming exact field/index on violation so one bad field never discards the rest without actionable feedback)
  - `broke_test: Option<String>`
- **`Origin`** (`#[serde(tag = "kind", rename_all = "snake_case")]`):
  - `Base`
  - `FixRound { round: NonZeroU32 }`
  - Written exclusively by `harness triage` (never by review models).
- **`TriageDecision`** (`#[serde(tag = "kind", rename_all = "snake_case")]`):
  - `Taken { origin: Origin, reason: String }` — **the ONLY variant** that validates locations against `is_test_only` and requires a repairable repository location.
  - `TakenNotATest { origin: Origin, reason: String }` — skips `is_test_only` / repair-location check.
  - `TakenGuardTest { origin: Origin, reason: String }` — skips `is_test_only` / repair-location check.
  - `Rejected { reason: String, duplicate_of: Option<FindingId> }` — carries **no `origin`** and never fails on `Where`/`is_test_only`; enforces valid duplicate target ID and renders canonical `rejected — duplicate of <ID>: <reason>` automatically (eliminating the `finding-duplicates` mismatch recorded on `coding-harness-mwzv.16`).
- **`LoopStore` (`loop.json` / `findings.json`):** `schema_version: 1`, canonical record list (`FindingRecord` with runner-assigned `id`, `round`, `seat`, `lens`, `raw`, `decision`, `repair_state`), atomic write via temp-file + `fsync` + `rename` + fail-fast lock file, plus deterministic Markdown renderer (`loop.md` / released block) with home-path and temp-path neutralization built into the single writer (resolving `coding-harness-x2r3`).

#### CLI subcommands & exit-code contract (`harness` binary)

Universal exit codes across all subcommands: **`0` = ok**, **`1` = system/IO/internal error**, **`2` = domain refusal / validation error / leak BLOCK**.

1. **`harness findings schema --kind <reviewer-output|loop-store>`**
   Prints the generated JSON Schema to stdout (used directly for Claude `--json-schema`, Pi structured output under `coding-harness-fagu`, and Pydantic cross-checks).
2. **`harness findings intake --store <loop.json> --render <loop.md> --repo <path> --round <N> --seat <model> --lens <name> --input <raw.json> [--json]`**
   Validates `ReviewerOutput`, verifies every `Location.path` against tracked repository paths, neutralizes machine paths, assigns canonical `L<round>-<n>` IDs, atomically updates `<loop.json>` and renders `<loop.md>`. On validation failure exits `2` with structured JSON field errors (enabling one targeted format retry without losing valid context).
3. **`harness triage --store <loop.json> --render <loop.md> --repo <path> --id <ID> --decision <taken|taken-not-a-test|taken-guard-test|rejected> --reason <text> [--origin <base|fix-rN>] [--duplicate-of <ID>] [--phase <4b|6>] [--json]`**
   Single runner-owned writer for both phase-4b loop rows and phase-6 rows (House rule 9). Enforces decision/origin invariants and test-only rules strictly per `TriageDecision`.
4. **`harness leakcheck --name <change> --root <repo> [--denylist <path>] [--prompt-file <path>] [--cache <path>] [--json]`**
   Replaces `scripts/leakcheck.py` (9.85 s at `a751dbb79`, 57% spent rescanning all 8,472 commits in `git log -p`). Uses `gix` + `regex::RegexSet` + cache keyed by `(commit_sha, denylist_sha256)` so incremental runs scan only new commits/working-tree/prompt (< 0.2 s target). **Security invariants:** never prints matched secret text or rule pattern in stdout/stderr/JSON (reports only rule ID, commit/file, and line), and preserves the `secret:` rule exemption under `tests/` (matching existing `scripts/leakcheck.py` contract; verify parity against a full corpus comparison before deleting `scripts/leakcheck.py`).

### C. Testing diet & verification optimization plan (measured at `a751dbb79`, `2026-12-18`)

#### Verified baseline measurements (`~/.local/state/coding-harness/verify-duration.jsonl`, Dec 10–18, 2026, & AST/benchmark run at `a751dbb79`)

- **185 full `make verify` runs = 78.2 hours** (median **24.3 min**, P90 **35.9 min**, max **63.8 min**): `pytest` median **18.6 min (77%)**, `leerprobe` median **5.3 min (22%)**, ~20 other gates **~45 s (< 3%)**. Only 52 targeted runs occurred (median **45.3 s**).
- **Suite composition (116 `test_*.py` files, 141,262 lines, 4,943 `def test_`, 9,868 collected items):**
  - Pure unit tests: **2,773 (56.1%)**; `World()` heavy git/script fixture tests: **1,671 (33.8%)** (1,306 in `tests/test_stage2.py`, running ~6 `git` subprocesses each ≈ 10,000 git calls); Subprocess tests: **254 (5.1%)**; Pi/Swarm: **245 (5.0%)**; Prose/doc checks: **907 (18.3%)**.
  - Permanently pinned by `criterion-ledger` (ADR 0013): **2,386 (48.3%)** in `plans/changes/archive/*/plan.md` + **285 (5.8%)** live = **2,671 (54.0%)**.
- **Verified bottlenecks & real benchmarks (`-n auto`, `a751dbb79`):**
  - `scripts/kit/probe.py:542` (`leerprobe`): invokes `pytest tests/` **without `-n auto`** (single-threaded → **5.3 min**!).
  - `.github/workflows/ci.yml`: PR #593 (1 handover Markdown file) ran **50 min** sequentially (`pytest` 42m07s + `leerprobe` ~5m45s; no text-only fast path, no shards).
  - `scripts/touch_map.py`: **17.45 s** (100% Python CPU: 410× `ast.unparse`, 5.7M `ast.walk` calls) → **< 1 s in pure Python** using `tokenize` + unchanged-file cache (no Rust needed).
  - `scripts/leakcheck.py`: **9.85 s** with 1 rule (5.66 s rescanning all 8,472 commits via `git log -p`, 4.19 s regex) → solved by Pilot A `harness-leakcheck`.
  - Heaviest test files: `test_stage2_swarm.py` **142.26 s** (354 items), `test_ci.py` **37.09 s** (235 items), `test_pi_contract.py` **24.82 s** (42 items), `test_stage2.py -k repair_scope` **24.73 s** (26 items), `test_pi_pin_1_9_0.py` **14.94 s** (only 19 historical one-off items!).

#### Concrete optimization steps

1. **Immediate quick wins (no ADR needed):**
   - Pass `-n auto` to `pytest` inside `scripts/kit/probe.py:542` (cuts `leerprobe` from ~5.3 min to ~1 min).
   - Add text-only CI fast path (`coding-harness-cqwd`) and parallel CI shards (`coding-harness-7so`) + drop redundant `push` run on `main` (`coding-harness-dmmy`).
   - Replace `ast.unparse` in `scripts/touch_map.py` with `tokenize` + base/head identical-hash skip (`17.45 s → < 1 s`).
   - Cache a `scope="session"` initialized git + prompts template directory in `tests/test_stage2.py` (`world`/`sworld`) and copy it per test instead of spawning ~10,000 `git init`/`add`/`commit` processes.
2. **ADR 0025 amendment (`coding-harness-2afq` + `coding-harness-w2ay`):** `bounded` changes run targeted checks locally (CI remains the full merge gate); `leerprobe` runs locally only when kit files changed (always in CI). Fold PR #556's goal into `2afq`.
3. **ADR 0013 amendment (new P1 bead):** Restrict `check_criterion_ledger.py` to active (`live`) change folders (unlocking 2,386 archived tests for consolidation and retirement when Runner v2 replaces v1 verbs), and replace archived-test protection with a **runner checkpoint guard** forbidding any model attempt from deleting baseline `def test_` functions without explicit maintainer/spec scope — covering **100%** of tests instead of 54%.
4. **Runner v2 80/15/5 test pyramid:** 80% pure unit tests (`core/schema`, `core/policy`), 15% workflow tests against an in-memory `FakeModelClient`, 5% real git/process/Pi contract tests.

### D. Complete P1 & P2 bead audit (134 of 134 beads verified on `2026-12-18`, `origin/main` `f41032226`)

Measured via `tools/bd list --limit 0 --json` on `2026-12-18` (428 total non-closed beads: **21 P1** [13 non-epics, 8 epics], **113 P2** [104 non-epics, 9 epics], 285 P3, 9 P4).

#### P1 Cap Summary (cap = 15 non-epic beads, `AGENTS.md`)

- **Today (`2026-12-18`):** **13 / 15** non-epic P1 beads (+ 8 P1 epics).
- **Proposed removals from P1 non-epics (-6):** Close `coding-harness-3q2e` (merged PR #548), close `coding-harness-76os` on `mwzv.19` merge, convert `coding-harness-vg9` from `task` to `epic` (-1 non-epic slot), demote `coding-harness-s3kf` (P1 → P3), demote `coding-harness-xq5p` (P1 → P2), demote `coding-harness-bw73.5` (P1 → P2) → leaves **7** non-epic P1 beads.
- **Proposed additions to P1 non-epics (+7):** Promote `coding-harness-dra6` (P2 → P1, active lane), `coding-harness-cqwd` (P3 → P1, CI text-only fast path + `leerprobe -n auto`), `coding-harness-alq2` (P3 → P1, Guideline §5 guardrails: `pyright` + `pydantic` + `tsc --noEmit`), `coding-harness-yv9i.5` (P3 → P1, Rust binary delivery path + `tools/harness/` workspace), `coding-harness-mwzv.9` (P2 → P1, review stop rule), `coding-harness-hxqm` (P3 → P1, generated `plans/INDEX.md`), plus **1 new P1 bead** (ADR-0013 live-only amendment + baseline-test deletion guard) → **14 / 15 non-epic P1 beads** (1 spare slot, or **15 / 15** if `touch_map` + session git template is added as a separate P1 bead instead of P2).

#### Table D.1 — All 21 P1 beads (13 non-epics + 8 epics)

| Bead | Type / Status | Proposed Action | Rationale (verified `2026-12-18` at `f41032226`) |
|---|---|---|---|
| `coding-harness-3q2e` | task / open | **CLOSE** | Already merged as PR #548 (`1a670f6ca`); `hy4-flash` is admitted in `model-endpoints.yaml`. |
| `coding-harness-76os` | bug / in_progress | **CLOSE on `mwzv.19` merge** | PR #588 landed the prompt fix; remaining format-retry/refusal scope is already inside `coding-harness-mwzv.19`. |
| `coding-harness-vg9` | task / open | **CONVERT `task` → `epic`, RE-SCOPE** | Already has children (`vg9.1`, `vg9.3`). Pivot from 34-module Python map (`PR #555`) to 6-layer Runner v2 (`Python + Rust`) + 4 anti-bloat guardrails. |
| `coding-harness-vg9.3` | task / open | **RE-SCOPE directly to Pilot A (Rust)** | Do **not** cut throwaway Python `scripts/stage2_findings.py`. Wait for `363r.7` 1c, `mwzv.14`, `mwzv.19` to merge, then deliver `tools/harness/` `harness-schema` + `harness-triage` directly. |
| `coding-harness-s3kf` | task / open | **DEMOTE P1 → P3** | Adding a persisted `coverage.py` DB subsystem is unnecessary complexity once `2afq` (ADR 0025), `leerprobe -n auto`, `cqwd`, `7so`, and Runner v2's 80/15/5 pyramid cut verify time. |
| `coding-harness-xq5p` | task / open | **DEMOTE P1 → P2** | High-risk rule exception (repair without review rows) and far less urgent once `plans/INDEX.md` is generated (`hxqm`) and `stage2.py` shrinks. |
| `coding-harness-bw73.5` | task / open | **DEMOTE P1 → P2** | Principle decision P2 still open and overlaps Rust supervisor (`a6ns.11`); `uzos` solves the immediate watch-session enqueue bottleneck. |
| `coding-harness-2afq` | feature / open | **KEEP P1, EXPAND** | ADR 0025 amendment: fold PR #556's goal in and coordinate with `w2ay` (`leerprobe` local skip on non-kit changes). |
| `coding-harness-uzos` | feature / in_progress | **KEEP P1** | Unblocks the #1 night-run bottleneck (waiting 8–30 h for human enqueue); awaits maintainer answers Q-4..Q-8 + `dialog-probe/probe.py`. |
| `coding-harness-mwzv.10` | task / open | **KEEP P1 (small follow-up)** | PR #591 merged terms + ADR 0030 (`f41032226`); only removing `skipped` remains once `dra6` slice 1 lands. |
| `coding-harness-2uk` | feature / in_progress | **KEEP P1, UPDATE DEPS** | Note 2026-12-21 date slipped; include Rust binary delivery (`yv9i.5`) so `lakeswitch-ai` needs no Rust toolchain; re-point `psfl` dependency to `dra6`/Runner v2. |
| `coding-harness-04fj.1` | task / open | **KEEP P1** | LakeSwitch end-to-end proof; follows `2uk` with revised target date after Pilot A / Runner v2 cut 1. |
| `coding-harness-fbv8` | task / in_progress | **KEEP P1 (finish slice 1 quickly)** | Branch `feat/no-work-lost` is already past phase 6 / round 5; close out slice 1 cleanly (or demote to P2 if paused). |
| `coding-harness-iksh` | epic / open | **DEMOTE epic P1 → P2** | Only 3 open children (`k93f` proposed close, `qvf7` P3, `jy1p` P3); zero P1 children remain. |
| `coding-harness-363r`, `coding-harness-73gi`, `coding-harness-a6ns`, `coding-harness-bw73`, `coding-harness-bxxt`, `coding-harness-mwzv`, `coding-harness-yv9i` | 7 epics / open | **KEEP P1 epics** | Active thematic clusters (epics do not count against the 15-bead P1 cap). Raise `coding-harness-04fj` from P2 → P1 epic to match its P1 children (`coding-harness-2uk`, `coding-harness-04fj.1`). |

#### Table D.2 — P2 beads to CLOSE (11 P2 beads + 1 P3 duplicate)

| Bead | Status | Proposed Action | Verified Evidence (`2026-12-18`, `f41032226`) |
|---|---|---|---|
| `coding-harness-q0l5` | in_progress | **CLOSE (merged)** | Merged as PR #568 (`a4449f702`, carries `Closes-Bead: coding-harness-q0l5`); residual investigation already in `coding-harness-fcnc`. |
| `coding-harness-363r.9` | open | **CLOSE (completed spike)** | Completed 2026-12-15 (`spike/deepseek-pi-writer` at `6d3339b33`, 3 changes measured); follow-up already in `coding-harness-363r.10`. |
| `coding-harness-h3mp` | open | **CLOSE after drift check** | PR #577 (`a441e32d8`) archived all 9 finished folders; residual `review-loop-deep-a` is a 1-line decision and branch-folder drift is in `coding-harness-l54q`. |
| `coding-harness-cseo` | open | **CLOSE (overtaken)** | Inline `research-swarm/v2` records are no longer written to `research.md` (`PR #510`) and sidecars are filtered (`PR #579`, `7a1f30671`); legacy replay is in `jd2j`. |
| `coding-harness-apnn` | open | **VERIFY & CLOSE (or narrow to P3)** | `research.md` no longer holds inline 29k-line manifests since PR #510; close unless sidecars still embed the full model catalog (if so, narrow title and demote P3). |
| `coding-harness-m98e` | open | **CLOSE / DEFER P4** | Codex subscription ended 2026-12-15 (`coding-harness-363r.7`); generic host quota/cooldown moves to `a6ns.14` and `363r.12`. |
| `coding-harness-k93f` | open | **CLOSE & drop `BLOCKS: np8z`** | Markdown fixed-line skeleton for repair answers is superseded by Pilot A JSON Schema (`k7tv`/`np8z`/`fagu`). Remove its blocking edge to `np8z`. |
| `coding-harness-07d8` | open | **CLOSE (superseded)** | Superseded by the 2026-12-18 `dra6` decision (single ADR 0027 pointer sentence; do not rewrite historical ADRs) and `1nuy`. |
| `coding-harness-mwzv.15` | open | **CLOSE on `mwzv.19` / Pilot A** | Counting refused rows and blocking clean status is absorbed by `mwzv.19` and Pilot A `harness findings intake`. |
| `coding-harness-8kht` | open | **FOLD into `nbb8` & CLOSE** | Legacy paid ladder (`qwen3.7-plus`) is retired by Runner v2 Guardrail #3; its 2026-12-18 `minimax-m3` timeout note is the same per-call-timeout bug as `coding-harness-nbb8`. |
| `coding-harness-242c` | open | **DEMOTE P3 / CLOSE with Runner v2** | In-place `plan_baseline_restore` bug (`BLOCKED_BY: vg9`) disappears completely under Runner v2 Guardrail #1 (disposable worktrees). |
| *(P3 dup)* `coding-harness-mwzv.20` | open (P3) | **FOLD into `x2r3` & CLOSE** | Exact duplicate of P2 `coding-harness-x2r3` (home/temp paths in `findings.md`); copy 2026-12-18 `routes-without-codex` 1c evidence into `x2r3`. |

#### Table D.3 — P2 beads to RE-SCOPE onto Pilot A (`tools/harness/`) and Runner v2 (19 P2 beads)

| Bead(s) | Current Status | Proposed Re-scope |
|---|---|---|
| `coding-harness-5ane.11` | in_progress (stale) | Reset to `open`; architectural umbrella for Pilot A (`loop.json` canonical, `loop.md` rendered view, atomic fsync+lock in Rust). |
| `coding-harness-k7tv`, `coding-harness-np8z` | open | Core of Pilot A (`harness-schema` + `harness findings intake`). Repoint `k7tv` from Python `stage2_findings.py` to `tools/harness/`; drop `k93f` blocker on `np8z`; keep `BLOCKS: fagu`. |
| `coding-harness-03ws`, `coding-harness-mwzv.21` | open | Unify into Pilot A `harness triage` (`--phase 4b|6`, one runner-owned writer for loop and phase-6 rows, House rule 9). |
| `coding-harness-363r.13`, `coding-harness-5cud` | open | Solved structurally by Pilot A (`ReviewerOutput::NoFinding` and field-level JSON validation); no v1 regex patches needed unless urgent. |
| `coding-harness-159n` | open | Target directly at Pilot A Part 2 (`harness-leakcheck` branch scoping + `tests/` secret exemption, paired with `5ane.14`). |
| `coding-harness-mwzv.16` | open | Items (4), (5), and the 2026-12-18 `duplicate of` format mismatch are resolved by Pilot A; split remaining tiny prompt/doc fixes (1–3) into one small cleanup. |
| `coding-harness-s9r` | in_progress (stale) | Reset to `open`; becomes Runner v2 Layer 3 (`infra/workspace` disposable worktree, Guardrail #1) — do not rebase stale 436+-behind branch onto `stage2.py`. |
| `coding-harness-psfl`, `coding-harness-twvx` | open / in_progress | Reset `twvx` to `open`; align both directly onto `dra6` + Pydantic (`config/harness/*.yaml`) + Runner v2 `adapters/models` instead of rebasing conflicted `stage2.py` edits. |
| `coding-harness-a6ns.13`, `coding-harness-a6ns.11`, `coding-harness-a6ns.5` | open | Place `a6ns.13` (containment) and `a6ns.11` (supervisor core) inside the same `tools/harness/` Cargo workspace. Note: `a6ns.10` already merged (`PR #553`); intentionally keep P2 behind Pilot A while learning Rust. |
| `coding-harness-363r.10`, `coding-harness-5ane.4` | open | Align with Runner v2 `adapters/models` + add `tsc --noEmit` coverage for `stage2_repository_pathlock.mjs`; drop Codex sub-item from `5ane.4`. |
| `coding-harness-atxy`, `coding-harness-t58m` | open | Consolidate into `dra6` + Runner v2 `ModelClient` admission layer (live catalog first, graceful skip on missing/403 models). |

#### Table D.4 — Stale `in_progress` P2 claims to reset (8 P2 beads)

Only 4 P2 `in_progress` beads have active lanes on `2026-12-18` (`coding-harness-363r.7`, `coding-harness-dra6`, `coding-harness-mwzv.14`, `coding-harness-mwzv.19`, plus `coding-harness-a6ns.16` between slice 1 and slice 2). Reset these 8 idle P2 claims (`in_progress` → `open`, or tag `parked`; `q0l5` is closed in Table D.2):

- `coding-harness-3npe` (idle since `2026-12-08`), `coding-harness-5ane.11` (`2026-12-04`), `coding-harness-8etv` (`2026-12-11`), `coding-harness-b0ti` (`2026-12-01`), `coding-harness-f9sv` (`2026-12-02`), `coding-harness-oag7` (`2026-12-11`), `coding-harness-s9r` (`2026-12-09`), `coding-harness-twvx` (`2026-11-14`). Also mark `coding-harness-bxxt.25` `in_progress` until its phase-6 re-check merges.

#### Table D.5 — P2 beads to DEMOTE to P3 (41 P2 non-epics, shrinking existing P2 non-epics from 104 to 50 before promotions)

- **5 already-`deferred` external spikes (keep `deferred`, move P2 → P3):** `coding-harness-3gc6`, `coding-harness-myuc`, `coding-harness-tdfj`, `coding-harness-v8qa`, `coding-harness-vu5g`.
- **10 v1-specific quirks overtaken by Runner v2 / Pilot A:** `coding-harness-rm8` (`stage2_session` out of core), `coding-harness-jd2j` & `coding-harness-foqm` (pre-filter stored lens states), `coding-harness-kz5r` (in-place repair held-path revert), `coding-harness-ytua` (v1 `run_attempts` / renamed ledger test), `coding-harness-b0ti` (v1 guard-test check), `coding-harness-csm` (mostly done by ADR 0025; keep 80-line tail requirement for Runner v2), `coding-harness-mfth` (overlaps `np8z`/`nbb8`/`dulf`), `coding-harness-2arx` (MINOR batching waits on `mwzv.9` + Runner v2), `coding-harness-yv9i.1` (fixed cause classes belong in Runner v2 JSON logs).
- **7 secondary research-swarm & doc refinements:** `coding-harness-asg1`, `coding-harness-n76m`, `coding-harness-nxdy`, `coding-harness-orbx`, `coding-harness-pu9`, `coding-harness-v5vf`, `coding-harness-e88p`.
- **6 prompt/reporting polish items waiting on Pilot A or lower ROI:** `coding-harness-a3a7`, `coding-harness-4fvl`, `coding-harness-hf4f` (ADR 0021 amendment already merged as PR #546; part 1 fits better on Pilot A JSON prompts, part 2 waits on shadow run), `coding-harness-szwr` (becomes trivial once `loop.json` exists), `coding-harness-fcnc` (diagnosed 2026-12-14 as a test-thread race in `test_stage2.py:4438`), `coding-harness-jdsr` (fold into `coding-harness-oag7` as same signal-race family).
- **13 workflow/DX/tooling items outside the next 2–4 weeks' critical path:** `coding-harness-6b45`, `coding-harness-7ftj`, `coding-harness-91bf` (immediate `plans/INDEX.md` pain moves to P1 via `hxqm`), `coding-harness-9bv1`, `coding-harness-bw73.4`, `coding-harness-cjf9`, `coding-harness-gtey`, `coding-harness-oatb` (fold into `a6ns.5`/`2uk`), `coding-harness-qwpx.1`, `coding-harness-wpb0`, `coding-harness-x9o8` (less urgent once verify drops from 24 min to < 5 min), `coding-harness-z8eq`, `coding-harness-yv9i.4` (resolved once Runner v2 / `harness` binary decouples lanes from stale worktree runner copies).

#### Table D.6 — Remaining P2 beads to KEEP in P2 or promote to P1 (33 non-epics + 9 P2 epics; 100% of 113 P2 beads accounted for)

- **Promoted P2 → P1 (2 beads, counted in P1 cap above):** `coding-harness-dra6`, `coding-harness-mwzv.9`.
- **Active lanes finishing now (5 beads — keep P2 until merged/closed):** `coding-harness-363r.7` (piece 1c), `coding-harness-mwzv.14`, `coding-harness-mwzv.19`, `coding-harness-bxxt.25`, `coding-harness-a6ns.16` (slice 2 read-only status command; slice 1 `jobs.py wait` already merged as PR #589).
- **Security & correctness (9 beads — keep P2):** `coding-harness-5ane.3` (red-first token isolation), `coding-harness-5ane.6` (CI least-privilege + SHA-pinned actions), `coding-harness-xul8` (Pi neutral path), `coding-harness-x2r3` (home/temp path neutralization, absorbing P3 `coding-harness-mwzv.20`), `coding-harness-g4jr` (resource-floor refusal must not trigger repair), `coding-harness-mwzv.12` (release booked phase-6 re-check on no verdict), `coding-harness-s37r` (re-mark disagree rows on full phase-6 review), `coding-harness-in27` (`research-handoff` legacy cutoff), and `coding-harness-f9sv` (decide whether to finish branch or port provenance stamping into Runner v2).
- **Reliability, speed & process hygiene (17 beads — keep P2):** `coding-harness-nbb8` (per-call timeout below 45-min round limit, absorbing `coding-harness-8kht`), `coding-harness-dulf` (short format re-ask limit + substitute), `coding-harness-1t4j` (stop attempt before verify when 0 model files changed), `coding-harness-3g53` (live Go privacy-table refresh), `coding-harness-8etv` (one `make verify` per tree hash), `coding-harness-1ga5` (testing strategy updated with 2026-12-18 data), `coding-harness-oag7` (signal-race flakiness, absorbing `coding-harness-jdsr`), `coding-harness-r5nb` (pin terms dates in tests), `coding-harness-rj7b` (cap advisory markdownlint noise), `coding-harness-qwpx.2` (measured plan size before implement), `coding-harness-ug8r` (never call system `python3`; align with `coding-harness-b2mv` `uv`), `coding-harness-3npe` (stale claims hygiene), `coding-harness-4lve` (no-work-lost slices 2–4), `coding-harness-8v2c.2` (group duplicate research questions / size swarm by class), `coding-harness-glqo` (replace timed-out research seat), `coding-harness-mwzv.13` (multi-slice plan ledger), and `coding-harness-j8bl` (`next.json` hand instruction).
  *(Cross-check: 11 closed [Table D.2] + 19 re-scoped [Table D.3] + 41 demoted [Table D.5] + 2 promoted [`dra6`, `mwzv.9`] + 5 active + 9 security/correctness + 17 reliability/hygiene = **104 of 104 P2 non-epics**!)*
- **All 9 P2 epics:**
  - **Raise P2 → P1 epic (1):** `coding-harness-04fj` (Kit, instances & LakeSwitch alignment — already marked rank 1 on 2026-12-07 and owns P1 children `2uk`, `04fj.1`).
  - **Close after reparenting child `coding-harness-yuw.3` to `coding-harness-bw73` (1):** `coding-harness-yuw` (October weekday night-run epic, superseded by `bw73` and `a6ns`).
  - **Keep P2 epics (7):** `coding-harness-5ane`, `coding-harness-89d8`, `coding-harness-8e96`, `coding-harness-8v2c`, `coding-harness-kpo7`, `coding-harness-qwpx`, `coding-harness-uh5a`.

#### Table D.7 — Existing P3 beads to promote (avoiding duplicates!) & only 2 genuinely new beads

| Bead | Current | Proposed | Role in the Target Picture |
|---|---|---|---|
| `coding-harness-cqwd` | P3 | **Promote → P1** | CI text-only fast path; pair with `leerprobe -n auto` (`scripts/kit/probe.py:542`, already ordered for the next free slot on `2026-12-18`). |
| `coding-harness-alq2` | P3 | **Promote → P1** | Guideline §5 Guardrails: `pyright` CI gate for `scripts/` + `pydantic` boundary enforcement + `tsc --noEmit` on the 4 Pi `.mjs` files. |
| `coding-harness-yv9i.5` | P3 | **Promote → P1** | Rust binary delivery path in CI (macOS/Linux/Windows checksums) + `tools/harness/` workspace; prerequisite for Pilot A and LakeSwitch kit (`2uk`). |
| `coding-harness-hxqm` | P3 | **Promote → P1** | Generate `plans/INDEX.md` instead of committing it (eliminated 4×56 min merge-conflict CI runs in night run `2026-12-13-a`). |
| `coding-harness-w2ay` | P3 | **Promote → P2** | Local `make verify` runs `leerprobe` only when kit files changed (CI keeps it always); coordinate with `2afq` (ADR 0025). |
| `coding-harness-7so`, `coding-harness-dmmy` | P3 | **Promote → P2** | CI parallel shards + drop redundant `push` verify on `main` (cuts CI wall-clock from ~50 min to ~8–10 min). |
| `coding-harness-5ane.14` | P3 | **Promote → P2** | One leak check per swarm run; pairs directly with Pilot A `harness-leakcheck`. |
| `coding-harness-l7i7` | P3 | **Promote → P2** | Architectural rule (ADR): CLI + JSON contract + black-box tests for new/Rust tools. |
| `coding-harness-fagu` | P3 | **Promote → P2** | Pass Pilot A's `harness findings schema` JSON Schema through to OpenCode Go / Pi calls. |
| `coding-harness-zypf`, `coding-harness-ykd7`, `coding-harness-73gi.3` | P3 | **Promote → P2** | Follow-ups right after `dra6`: catalog-sync verb, fast CI check for `model-registry.yaml`-only PRs, remove model names from prompts/`WORKFLOW.md`. |
| `coding-harness-b2mv`, `coding-harness-6g4w` | P3 | **Promote → P2** | `uv` as single Python entry point (Guideline §5 + `ug8r`); narrow phase-6 re-check after MAJOR (pairs with `mwzv.9`). |
| **NEW BEAD 1** *(to create)* | — | **Create as P1 (`bounded` + ADR 0013)** | **ADR 0013 amendment:** restrict `criterion-ledger` to active live changes (unlocking 2,386 archived tests) and enforce a runner baseline-test deletion guard across 100% of `def test_` functions. |
| **NEW BEAD 2** *(to create)* | — | **Create as P2 (`bounded`)** | **Local verify & fixture quick wins:** `scripts/touch_map.py` `tokenize` + identical-hash skip (`17.45 s → < 1 s`) and `scope="session"` git template in `tests/test_stage2.py` (`world`/`sworld`). *(Note: `leerprobe -n auto` ships right away alongside `cqwd`.)* |

## Working state and parallel-session boundary

- **Origin head measured (`2026-12-18`):** `origin/main` at `f41032226` (PR #591 merged).
- **Main checkout (repository root):** untouched on local `main` `28bcc4735` (160 commits behind `origin/main`).
- **This handover's isolated worktree & branch:** `.claude/worktrees/handover-2026-12-18-runner-v2-and-p1-p2-audit` on branch `docs/handover-2026-12-18-runner-v2-and-p1-p2-audit`, branched directly from `origin/main` `f41032226`. Only file added: `docs/journal/handover/2026-12-18-runner-v2-pilot-a-and-p1-p2-audit.md`.
- **Open pull requests at cut-off (`2026-12-18`, `gh pr list --state open`):**
  - PR #593 (`docs/handover-2026-12-18-where-and-module-splits`, this session's earlier handover, CI green, waiting for maintainer merge)
  - PR #555 (`feat/runner-modules`, Draft) and PR #556 (`decide/runner-modules-relaxed-check`, Draft)
- **Parallel-session ownership (House rule 4):** Claude Code is the active single tracker writer and lane orchestrator (live tracker updates measured through `2026-12-18T18:07Z`; process list `pgrep` not readable inside standard sandbox). This Antigravity session wrote **zero** Beads records and touched **zero** files outside its isolated handover worktree.

## Validation

Measured on `2026-12-18` against `origin/main` `f41032226` in worktree `.claude/worktrees/handover-2026-12-18-runner-v2-and-p1-p2-audit`:

- **Ran locally (text-only handover rule, `AGENTS.md`):**
  - `make -C .claude/worktrees/handover-2026-12-18-runner-v2-and-p1-p2-audit venv` — green (Python 3.12 worktree environment for `stamp_staged` pre-commit hook).
  - `.venv/bin/python -m pytest tests/test_feedback_channel.py tests/test_provenance.py -q` — **145 passed, 13 skipped** (handover schema, frontmatter, and provenance checks green).
  - `.venv/bin/python scripts/check_frontmatter_current.py` — **exit 0** (`1373 held documents, every updated: is current`).
  - `.venv/bin/python scripts/check_dangling_bead_ids.py` — **exit 0** (`Alle zitierten Vorgangs-IDs loesen im Export auf`; 152 cited `coding-harness-*` IDs verified against Dolt tracker).
  - `.venv/bin/python scripts/check_docs.py` — **0 broken links** in this handover (only the standard `last_reviewed`/`owner` advisory lines common to all handovers).
  - Automated audit cross-check — **134/134** P1+P2 beads explicitly covered with full `coding-harness-*` IDs and **0** absolute home-directory paths.
- **Not run locally:** Full `make verify` (skipped by `AGENTS.md` text-only rule for Markdown outside `scripts/`, `tests/`, `prompts/`, `decisions/`; hosted CI is the merge gate).

## Addendum — 2026-12-18, Polyglot-Governance §5–§7 Rust and cross-language contract completion

Verified on `2026-12-18` against `origin/main` `f41032226` after auditing the second half of the maintainer's *Guideline: Sprachwahl & Polyglot-Governance im Agentic SWE* (§5 Rust row and mandatory review focus, §6 two-language interface standard, §7 quick-check) against the repository. Three concrete gaps are added to the Phase 0/1 plan and Pilot A contract (Sections A and B above remain unchanged):

1. **Close the verified Rust CI gap in `scripts/supervisor_leg.py` (§5 Rust check loop):**
   - Measured at `f41032226`: `tools/supervisor/rust-toolchain.toml` (`channel = "1.100.1"`) already installs `components = ["rustfmt", "clippy"]`, yet `scripts/supervisor_leg.py` (`COMMANDS`, lines 24–27) runs only `cargo build --release --locked` and `cargo test --locked`.
   - **Action (fold into the Rust workspace / delivery slice under bead `coding-harness-yv9i.5`):** Add `cargo clippy --locked -- -D warnings` (and `cargo fmt --check`) to `scripts/supervisor_leg.py` so every platform leg enforces the §5 Rust check loop (`cargo check` / build + `cargo clippy -- -D warnings` + `cargo test`).
2. **Tighten Rust anti-escape-hatch lints and domain newtypes in `tools/harness/` (§5):**
   - Add `redundant_clone = "deny"` and `cloned_ref_to_slice_refs = "deny"` under `[workspace.lints.clippy]` in `tools/harness/Cargo.toml`, paired with a review focus against reflexive `.clone()` used to work around the borrow checker.
   - Enforce explicit domain newtypes (`RepoRelativePath`, `FindingId`, `RoundNumber`, `ChangeSlug`) alongside `enum` state models and `Result` error returns across `harness-schema` and `harness-triage`.
3. **Add a blocking Rust↔Python JSON Schema contract test (§6 interface standard & §5 contract consistency):**
   - **Boundary choice (§6):** Pilot A deliberately uses **CLI + JSON Schema** (aligned with bead `coding-harness-l7i7`) rather than PyO3/C-ABI because the runner is not an in-process high-throughput data pipeline and must remain callable uniformly from Claude Code, Codex, Antigravity, and Pi without Python-ABI coupling. If an in-process hot path is ever required later, §6 prescribes PyO3/C-ABI/Arrow (never embedding Go).
   - **Mechanical enforcement:** `harness findings schema` (`schemars`) is the single source of truth. Pilot A must include a blocking CI contract test that verifies the generated Rust JSON Schema and shared golden round-trip fixtures directly against the Python `pydantic` boundary models, preventing cross-language schema drift mechanically.
4. **Mandatory review focus (§5) vs. existing review lenses (`model-endpoints.yaml`, lines 774–819) & §7 quick-check:**
   - Business/domain logic (`spec-fidelity-and-scope`) and security/isolation (`hostile-input-and-failure-paths`) are covered; `state-retry-and-abort` covers retries and limits and should explicitly watch for missing timeouts, unbounded queues, and resource leaks in Rust/process changes; cross-language contract consistency is enforced by the CI contract test above rather than prose alone.
   - The §7 30-second quick-check (item 2 orchestration/eval → Python; item 4 parser/verifier/safety core → Rust; item 5 two-language subset + Gate 4 + upfront §6 contract) confirms `Python + Rust` as the exact fit.

### Addendum validation (`2026-12-18`, worktree on `f41032226`)

- Re-ran `.venv/bin/python -m pytest tests/test_feedback_channel.py tests/test_provenance.py -q`, `scripts/check_frontmatter_current.py`, `scripts/check_dangling_bead_ids.py`, and `scripts/check_docs.py` after appending this addendum (all green; 0 broken links, 0 absolute home-directory paths).

## Addendum — 2026-12-18, Local vs. GitHub CI split and transferable principles from Anthropic's Rattle

Verified on `2026-12-18` against `decisions/gates.yaml` at `origin/main` `f41032226` (26 gates total: 24 in `verify`, 2 in `drift`) and online research on `github.com/anthropics/rattle` (unmaintained December 2026 research preview; source repository not cloned). Prior sections remain unchanged.

### 1. Target Local vs. GitHub Actions split (`decisions/gates.yaml` audit)

Measured at `f41032226`: 20 `verify` gates carry `placement: both`, of which 18 are `seconds` gates (~45 s combined) and only **two** (`pytest` 18.6 min + `leerprobe` 5.3 min) cause 99% of local `make verify` duration. Target division:

- **Local (writer machine, target `< 2 min` — eliminates local lock contention):**
  - **Writer-only (secrets/admin auth):** `leakcheck` / `harness leakcheck` (local denylist) and `ruleset` live test only (maintainer `gh` auth).
  - **Fast static guardrails (§5):** `ruff check`, `ruff format --check`, `pyright`, `tsc --noEmit` (Pi `.mjs`), and on Rust edits `cargo clippy --locked -- -D warnings`, `cargo fmt --check`, and `cargo test --locked`.
  - **Fast process/doc seconds-gates (~20–30 s with one shared bead render):** `plans-registry`, `frontmatter-current`, `dangling-beads`, `decision-continuity`, `adr-answers`, `interview-minimums`, `question-context`, `criterion-ledger` (live-only), `research-handoff`, `gate-schema`, `agent-policy-drift`, `ci-drift`, `ramp-valves`, `finding-duplicates`, `guard-test-environment`, and the Rust↔Python JSON Schema contract test.
  - **Targeted tests + red-first / guard proofs** (Runner v2 80/15 unit+fake pyramid `< 10 s`); `leerprobe` locally **only** when kit files changed (with `-n auto`, ~1 min).
  - **Drop locally:** `markdownlint` (advisory/report only; avoids local `npx` latency and noisy logs).
- **GitHub Actions (hosted CI, parallel & free on public repo, target `< 8–10 min`):**
  - Full `pytest` suite sharded across 3–4 parallel jobs (`coding-harness-7so`), full `leerprobe` (`-n auto`) as a parallel job (`coding-harness-w2ay`), 3-platform Rust builds + `clippy`/`fmt` + release binaries (`coding-harness-yv9i.5`), text-only fast path (`~1 min`, `coding-harness-cqwd`), no redundant third `push` run on `main` (`coding-harness-dmmy`), plus `markdownlint`, `lychee`, and nightly `drift`.
- **Tracker proposal addition (Table D.7):** Promote existing P3 bead `coding-harness-u3qg` (full verify runs in hosted CI instead of the single local slot) to **P2** alongside `coding-harness-2afq`, `coding-harness-w2ay`, `coding-harness-7so`, and `coding-harness-dmmy`. Over time this allows retiring local queue complexity (`verify_lock.py`, `coding-harness-x9o8`, `coding-harness-wpb0`).

### 2. Transferable principles from Anthropic's Rattle (without adopting Rattle itself)

Rattle itself is explicitly **not** adopted (unmaintained research preview, unaudited, known soundness holes; violates Polyglot Guideline §1 and §4). Four of its core principles already align with Pilot A and Runner v2 (minimal trusted Rust kernel, contract-first interfaces, opaque black-box module boundaries under `coding-harness-l7i7`, and fast incremental cached feedback). **Three concrete additions** to carry into Pilot A and Phase 0/1:

1. **Property-based invariant tests (`proptest`) in Pilot A (`tools/harness/`):** Pragmatic 80/20 counterpart to Rattle's `requires`/`ensures` contracts — test thousands of generated inputs against hard invariants (e.g. `harness leakcheck` output never emits matched secret bytes or rule patterns; `TriageDecision::Rejected` never fails on `Where`; `loop.json` ↔ `loop.md` rendering is deterministic and idempotent).
2. **Explicit verification-level receipts (`verified: targeted` vs. `verified: full`):** Mirror Rattle's explicit `proved` vs. `unproved` boundary so a fast local targeted check can never masquerade as a full hosted CI merge proof (pairs with `coding-harness-8etv`, `coding-harness-u3qg`, and named exceptions under `coding-harness-z8eq`).
3. **Compact harness-neutral Agent Skills beside `tools/harness/`:** Ship focused `skills/` definitions for the `harness` CLI contract (e.g. triage and Pilot A Rust workflows) usable across Claude Code, Codex, Antigravity, and Pi, rather than expanding prose rules in `AGENTS.md` and `docs/WORKFLOW.md`.

### Second addendum validation (`2026-12-18`, worktree on `f41032226`)

- Re-ran `.venv/bin/python -m pytest tests/test_feedback_channel.py tests/test_provenance.py -q`, `scripts/check_frontmatter_current.py`, `scripts/check_dangling_bead_ids.py`, `scripts/check_docs.py`, and the 134/134 coverage / zero-home-path check after appending this addendum (all green).
