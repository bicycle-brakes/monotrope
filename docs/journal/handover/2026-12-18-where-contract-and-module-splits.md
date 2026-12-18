---
title: "Session handover — 2026-12-18: Where-cell blockage, LLM-runner data contract, module-split PR audit, and bead proposals for Claude"
category: handover
created: 2026-12-18
updated: 2026-12-18
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: antigravity
  version: "Gemini 4 Neon, 2026-12-18"
tags: [handover, triage, review-loop, runner-modules, beads, antigravity]
target_ref: a751dbb79
status: pending
session: "antigravity/b6facb87-9ffd-46b6-8585-940163d83c92"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

Measured on `2026-12-18` at `12:40 CET` (`origin/main` at `a751dbb79`, after merge of pull request #589 implementing `jobs.py wait`). This read-only Antigravity session analyzed three connected issues at the maintainer's request and prepared concrete proposals for the active Claude Code session to pick up:

1. **The immediate `triage` blockage** on review rows `L13-1`, `L13-2` and `L13-3` from `qwen3.8-flash` in `routes-without-codex` (places separated by ` / ` in the `Where` cell, `~/.local/state/coding-harness/stage2/routes-without-codex@2c39ebe7/loop.md`, lines 75–77) and the prior `L2-2` case in `setup-timeout-test-clock` (bead `coding-harness-bxxt.25`, commit `2fa9283e9`).
2. **The structural LLM-to-runner data contract** behind recurring format failures across `Where`, `Origin`, and `No finding.`, and how to replace Markdown-table round-tripping with validated JSON once the first runner module is extracted.
3. **An audit of the open module-split draft pull requests (#555 and #556)**, their specs and ADR drafts, and the overlapping tracker backlog around findings, triage, and `scripts/stage2.py` modularization.

This session made **no tracker writes** and **no edits in the main checkout** (which runs a parallel Claude Code session). Only this handover file was created in an isolated worktree.

## Next step

In the active Claude Code session (the single tracker writer), present the proposed plan below to the maintainer for one confirmation — specifically whether to (a) execute the small immediate fix pull request for unified `Where`-cell handling (bead `coding-harness-mwzv.19`) first and (b) apply the proposed bead consolidation batch in Beads — and then start the confirmed slice in its own lane worktree branched from `origin/main`.

## Needed from the maintainer

1. **Merge this handover pull request** when reviewed (maintainer merges all pull requests).
2. **Approve the execution order with Claude Code:**
   - **Recommended:** Ship the small `bounded` fix for the `Where`-cell grammar mismatch and `rejected`-row refusal (bead `coding-harness-mwzv.19`) immediately, apply the bead consolidation batch listed under "Open work and blockers", then extract the first side-effect-free runner module (`stage2_findings`) and build the typed JSON LLM-to-runner contract on top of it (beads `coding-harness-k7tv`, `coding-harness-np8z`, `coding-harness-fagu`).
   - **Alternative:** Skip the interim Markdown normalization fix and go straight to extracting `stage2_findings` followed by the JSON findings contract (leaves current Markdown-based lanes exposed to `Where` refusals in the meantime).
3. **Confirm whether PR #555 and PR #556 stay open as unmerged drafts** (maintainer's 2026-12-16 choice) and whether the ADR-0025 targeted-check goal of PR #556 is folded into class-based local verification (bead `coding-harness-2afq`) instead of being pursued separately.

## Decisions and preferences

Confirmed decisions read from the repository and tracker (not re-asked):

- **Runner modularization direction (2026-12-15 and 2026-12-16, comments on bead `coding-harness-vg9`):** The large multi-module spec is parked; a single module (`stage2_findings` proposed first) is cut as its own small change, with PR #555 and PR #556 kept open as unmerged templates (`"Ein Modul als eigene Änderung"`, `"Okay, lass sie als ungemergde Vorgaben offen"`).
- **Plan size measurement (2026-12-15, comment on bead `coding-harness-vg9`):** Every plan shall record a measured size metric (lines changed / tests affected) before implementation, with slicing required above a threshold (`"Messung im Plan"`). No bead exists for this rule yet.
- **One-time `Where` hand edit (2026-12-18, commit `2fa9283e9`):** The maintainer's consent for editing `L2-2` in `setup-timeout-test-clock` was one-time only and does not cover `L13-1`..`L13-3` in `routes-without-codex`.
- **House rule 11 ("Code before prose", `AGENTS.md`):** State a program reads back must be a schema-validated JSON file written by code, never Markdown parsed back.
- **Autonomy vs. control analysis (2026-12-15, from night run `2026-12-13-a` transcripts `efb9e0b6` and `d04c3323`):** Shift control from mid-run interactive questions to machine-checked path boundaries plus one consolidated merge gate, move mechanical polling into deterministic scripts (`jobs.py wait` already merged as #589), and replace ad-hoc triage scripts with validated runner verbs.

## Open work and blockers

Task status stays in Beads. All items below are **verified findings and concrete proposals** for the Claude Code session to execute after maintainer confirmation; no bead was modified by this session.

### A. Root-cause findings on the `Where`-cell blockage (measured at `origin/main` `a751dbb79`)

1. **Unconditional `Where` validation in `triage`:** `scripts/stage2.py:14117` executes `test_only = where_is_test_only(targets[0][4], root)` *before* `if decision == "taken" and test_only:`. Any unrecognized token in `Where` therefore blocks `rejected`, `taken — not a test`, and `taken — guard test`, even though the test-only guard applies only to bare `taken`.
2. **Four conflicting `Where` parsers in the codebase:**
   - Focused-loop intake (`scripts/stage2_review_lenses.py:45`, `LOCATION`) extracts only the first `path:line` anywhere in the cell — line 5 of `~/.local/state/coding-harness/stage2/routes-without-codex@2c39ebe7/loop.md` already records `{"file": "scripts/stage2.py", "line": 6325}` cleanly, yet the raw cell text `scripts/stage2.py:6325 / scripts/stage2.py:6327 / scripts/stage2.py:6331` is written into the Markdown table.
   - `triage` (`scripts/stage2.py:13599`, `where_locations`) splits only on `[\s,;]+|\\\|`, treats the standalone `/` token as an untracked path, and raises `Refused`.
   - `repair_scope_locations` (`scripts/stage2.py:13627` via `where_named_tokens`) and `where_places` (`scripts/stage2.py:13704`) implement two more permissive grammars that never refuse.
3. **Recurring systemic cause:** Parsing LLM-authored Markdown tables back into runner state caused five separate recent incidents: missing location prompt wording (bead `coding-harness-76os`, PR #588), invented `Origin` values (bead `coding-harness-mwzv.14`, active branch `fix/origin-cell-form`), `Where` separators and prose (`L2-2` and `L13-1`..`L13-3`, bead `coding-harness-mwzv.19`), Opus adding prose after `No finding.` in phase 6 (bead `coding-harness-363r.13`), and bare filenames in `Where` (bead `coding-harness-3ha6`, parked branch `fix/triage-where-cell`).

### B. Proposed two-stage fix

- **Stage 1 — Immediate small `bounded` PR (bead `coding-harness-mwzv.19`):**
  1. Move `where_is_test_only(...)` in `scripts/stage2.py:14117` inside `if decision == "taken":` so `rejected`, `taken — not a test`, and `taken — guard test` never fail on `Where`.
  2. Add deterministic code-side separator normalization (` / `, `;`, `,`, backticks, parentheses around `path:line`) at intake before applying the same strict location reader used by `triage`; rows that still have no valid tracked location are refused at intake and trigger one format retry (folding in the remaining retry scope of bead `coding-harness-76os`). Also treat a standalone `/` token as a separator in `where_locations` so already-recorded rows like `L13-1`..`L13-3` are unblocked without hand edits.
  3. Pin `LOCATION_SENTENCE`, intake normalization, and `triage` to one grammar in tests, including regression cases for `L2-2` (parenthetical prose) and `L13-1`..`L13-3` (` / ` separators).
  4. Leave `Origin` untouched so there is no merge conflict with the in-flight `fix/origin-cell-form` branch (bead `coding-harness-mwzv.14`).
- **Stage 2 — Structural LLM-to-runner contract (built on `stage2_findings` after Cut 1):**
  1. **Typed JSON output from reviewers (never Markdown tables):** Models return a fixed schema (`verdict: "findings" | "no_finding"`, `findings: [{severity, dimension, locations: [{path, line, end_line?}], summary, mechanism, choke_point}]`) via `--json-schema` (Claude/Codex) or `response_format` / a Pi `submit_findings` tool (OpenCode Go). `Origin` is omitted from reviewer schemas entirely and set only by the runner/orchestrator.
  2. **Strict Pydantic intake gate with one machine-targeted retry:** Validate JSON types, enums, and tracked repository paths (`git ls-files`, or `line: 0` for absent items) at intake; feed the exact Pydantic validation error back once on failure. Nothing unvalidated enters state.
  3. **JSON as sole source of truth, Markdown as rendered view:** Persist `loop.json` / `findings.json` and render `loop.md` / `findings.md` deterministically for human reading. `triage`, `repair`, and gates read JSON only.

### C. Audit of open module-split PRs (#555 and #556) (measured at `origin/main` `a751dbb79`)

- **PR #555 (`feat/runner-modules`, Draft — ADR 0031, module map, `split_rename.py`, `split_compare.py`, contract tests):**
  - `CONFLICTING` and **227 commits behind `origin/main`** (last updated `2026-12-15 13:42 UTC`).
  - AST diff on `scripts/stage2.py`: `origin/main` has `19,839` lines vs. `19,763` on PR #555, with **11 added top-level definitions** (`DIFF_PREFIX_FLAGS`, `OPUS_REVIEW`, `_C_ESCAPE`, `_C_ESCAPES`, `_QUOTED_SIDE`, `_UNPRINTABLE_IN_PATH`, `_unquote_diff_side`, `lens_input`, `path_label`, `phase6_call_id`, `phase6_diff`) and **3 removed definitions** (`SESSION_LINE`, `_DIFF_GIT_HEADER`, `recorded_2a_session`).
  - Architectural weakness confirmed: `scripts/stage2_module_map.yaml` forces every top-level definition across all 563+ symbols to stay listed, breaking the contract test on every unrelated `stage2.py` PR, while `split_rename.py` and `split_compare.py` kept generating new review edge cases over three consecutive re-checks before a single module moved.
  - Valuable asset to reuse: `stage2_findings` in the map has `effects: false` and 31 pure parser/renderer definitions — ideal as Cut 1 (with only a minimal import-cycle and no-facade-import guard, without requiring the full 563-definition map or rename/compare scripts up front), creating the exact clean module on which Stage 2 (JSON findings contract) should land.
- **PR #556 (`decide/runner-modules-relaxed-check`, Draft — ADR 0025 amendment):**
  - Stacked on `feat/runner-modules`, contains only 1 Markdown diff (`docs/adr/0025-targeted-check-after-repair.md`, +46/-1 lines), no code.
  - Directly overlaps P1 bead `coding-harness-2afq` (local verification follows the change class, ADR 0025 amendment), which addresses verification cost more simply and broadly than a complex reverse-import AST selector that still falls back to full verification for lower modules.
- *(Only other open PR at cut-off: #591 `decide(ember-lens-seat)`, `MERGEABLE`, non-draft, unrelated to module splits.)*

### D. Proposed bead updates (for the single tracker writer to review and apply)

| Bead | Proposal |
| --- | --- |
| `coding-harness-mwzv.19` (P2, `Where` grammar) | Scope as the immediate Stage-1 `bounded` PR; absorb the remaining format-retry requirement from `coding-harness-76os`. |
| `coding-harness-76os` (P1, dropped rows without `path:line`) | Remove the stale `BLOCKS` edge from `coding-harness-vg9`; close once `coding-harness-mwzv.19` merges (PR #588 already shipped the prompt sentence). |
| `coding-harness-3ha6` (P3, parked `triage-where-cell` from 2026-11-28) | Close as superseded once `coding-harness-mwzv.19` and `coding-harness-k7tv` cover the remaining scope (or fold bare-filename handling explicitly). |
| `coding-harness-03ws` (P2, `triage` writes `Where`, `Broke a test`, `Origin`) | Remove `BLOCKS` edge from `coding-harness-vg9`; narrow to `Broke a test` only (`Origin` is covered by `coding-harness-mwzv.14`, `Where` by `coding-harness-mwzv.19`/`coding-harness-k7tv`) or subsume into `coding-harness-k7tv`. |
| `coding-harness-25os` (P3, runner verb for `Status`/`Where`/`Origin`) | Close as duplicate of `coding-harness-o2s1`, `coding-harness-mwzv.14`, `coding-harness-mwzv.19`, and `coding-harness-k7tv`. |
| `coding-harness-k7tv` (P2, structured finding locations), `coding-harness-np8z` (P2, format is the runner's job), `coding-harness-fagu` (P3, Go JSON Schema) | Link as one coherent two-step Stage-2 sequence after Cut 1 (`stage2_findings`): (1) Pydantic JSON findings contract + renderer (`k7tv` + `np8z`), (2) provider schema pass-through (`fagu`). Cross-reference `coding-harness-363r.13` (`No finding.` prose) and note on `coding-harness-4me` that the 2026-10-11 Markdown-as-source choice is superseded by house rule 11. |
| `coding-harness-vg9` (P1, split `stage2.py`) | Update description to reflect the 2026-12-15/16 single-module-cut pivot, create a focused child bead for Cut 1 (`stage2_findings` without the full-file map lock), and remove stale `BLOCKS` edges to unrelated/parked items (`coding-harness-242c`, `coding-harness-76os`, `coding-harness-03ws`, `coding-harness-gvgw`). |
| `coding-harness-vg9.1` (P3, architecture guard test) | Update from the 2026-11-24 baseline to a lean guard checking already-cut `stage2_*` modules (no import of `stage2`, acyclic graph, import-module style). |
| `coding-harness-2afq` (P1, class-based local verification) | Add note that it supersedes the narrower ADR-0025 module-selector approach drafted in PR #556. |
| *(New bead from 2026-12-15 decision in `coding-harness-vg9`)* | Open a dedicated bead for `"Messung im Plan"` (plan records measured lines/affected tests before implementation, enforced by a gate). |

### E. Context from earlier in this session (night run `2026-12-13-a` transcript audit, cut-off `2026-12-15 15:30 UTC`)

- Analyzed night session (`efb9e0b6`, 41.77 h, 8,850 tool calls, 13 compactions, 1.36 B cache-read tokens, 81 `dontAsk` denials) and watch session (`d04c3323`, 40.62 h, 4,289 tool calls, 5 compactions, 645 M cache-read tokens, 17 `dontAsk` denials) plus 169 runner jobs (139 exit 0, 18 exit 2 refusals, 11 exit 1/4 failures; wall-clock active job utilization 45.6%; 25 `prepare-loop` runs taking 2.14 h total; 13 ad-hoc `mark_*.py` triage scripts in `~/.local/state/coding-harness/night/2026-12-13-a/`).
- Remaining high-leverage night-run follow-ups beyond PR #589 (`jobs.py wait`): repo-wide `prepare-loop` reachability caching, deterministic `night_status.py` for the watch session, read-only `git -C` / `git ls-remote` / `git rev-list` entries in `tools/claude-code/night-settings.json`, removing `plans/INDEX.md` from commits (bead `coding-harness-hxqm`), date-independent swarm tests (bead `coding-harness-r5nb`), and resolving the `--maintainer` contradiction between the 2026-12-10 watch rule and `scripts/agent_policy.py` (bead `coding-harness-uzos`).

## Working state and parallel-session boundary

Measured on `2026-12-18` at `12:40 CET`:

- **This handover:** branch `docs/handover-2026-12-18-where-and-module-splits`, worktree `.claude/worktrees/handover-2026-12-18-where-and-module-splits`, branched from `origin/main` at `a751dbb79`.
- **Main checkout (repository root):** untouched, clean on local `main` at `28bcc4735`.
- **Parallel sessions observed (`ps aux` at `12:38 CET`):** `claude-mp-coding-harness` (PID `9105`, tmux session `claude-mp-coding-harness`), a second `claude` process (PID `46930`), and a waiting shell loop in `.claude/worktrees/setup-timeout-test-clock` (PID `55956`).
- **Tracker ownership:** this Antigravity session performed **read-only** `tools/bd` queries only and never wrote to Dolt or pushed `refs/dolt/data`. Tracker write ownership remains with the active Claude Code session.
- **Unmodified in-flight branches inspected (read-only):** `origin/fix/origin-cell-form` (`d321c2c46`, bead `coding-harness-mwzv.14`), `origin/feat/routes-without-codex-1c` (`251344ca6`), `origin/fix/setup-timeout-test-clock` (`9179dc7c5`, bead `coding-harness-bxxt.25`), `origin/fix/triage-where-cell` (`a44bf2bda`, bead `coding-harness-3ha6`), `origin/feat/runner-modules` (`4ed5d5466`, PR #555), and `origin/decide/runner-modules-relaxed-check` (`68bb0e153`, PR #556).

## Validation

- **Read and verified at `origin/main` `a751dbb79` (`2026-12-18`):** `scripts/stage2.py` (`where_locations`, `where_is_test_only`, `repair_scope_locations`, `where_places`, `triage`, `admit_loop_rows` call site), `scripts/stage2_review_lenses.py` (`LOCATION`, `LOCATION_SENTENCE`, `admit_rows`), `~/.local/state/coding-harness/stage2/routes-without-codex@2c39ebe7/loop.md` (lines 5 and 70–90), PR #555 and PR #556 metadata and diffs via `gh pr view`, AST definition diff between `origin/main:scripts/stage2.py` and `origin/feat/runner-modules:scripts/stage2.py`, specs for `origin-cell-form`, `review-loop-where-form`, `triage-where-cell`, and `runner-modules`, ADR 0031 and ADR 0025 drafts, and `tools/bd show` for all cited beads.
- **Not read:** full contents of `scripts/split_rename.py` and `scripts/split_compare.py` on PR #555; full `decisions.md` of `runner-modules` (1,354 lines); full `findings.md` of `origin-cell-form` round 2; live model behavior of `muse-ember-1.1` (the 44% false-positive rate mentioned by the maintainer was not re-measured by this session).
- **Local checks on this handover pull request:** text-only Markdown outside `scripts/`, `tests/`, `prompts/`, and `decisions/` (skips full `make verify` per `AGENTS.md`; CI is its gate). Targeted handover and document checks run in this worktree before commit (recorded in the pull request body).

## Addendum — 2026-12-18, central model and Pi version management

Measured on `2026-12-18` at `13:00 CET` against `origin/main` (`a751dbb79`) at the maintainer's request ("ich möchte modelle und pi verionen leicht und einfach zentral ändern können, dass darf nicht so ein hin und her sein").

### Measured root causes of the current friction

1. **Dead registry wiring and split config files:** `model-registry.yaml` (`313` lines) exists beside `model-endpoints.yaml` (`910` lines), yet `scripts/stage2.py` does not read `model-registry.yaml` at all (`0` code references in `scripts/stage2*.py`, only two comments). Concrete model IDs remain hardcoded across runner scripts (`scripts/stage2.py`, `scripts/stage2_research_judge.py`, `scripts/research_capture.py`, `scripts/harness.py`), documentation (`AGENTS.md`, `docs/WORKFLOW.md` 16 hits, `prompts/*.md` 9 hits), ADRs (for example PR #591 amending ADR 0030 just to place `muse-ember-1.1` on review seat 2), and more than 30 test files (`tests/test_stage2.py` 308 hits, `tests/test_stage2_swarm.py` 101 hits, `tests/test_stage2_research_availability.py` 96 hits).
2. **Petrified Pi-version and catalog tests:** Runtime code (`scripts/stage2.py`, `tools/pi/pi`, `tools/pi/install.sh`) already reads the Pi version dynamically from `tools/pi/package.json`. However, `tests/test_pi_contract.py` hardcodes `PI_MOVED_PIN = "1.9.0"` (line 87) plus four fixed 1.9.0 bundled model IDs (`kimi-k3.1-pro`, `minimax-m3.1-flash`, `step-5`, `glm-5.4`), and `tests/test_pi_pin_1_9_0.py` diffs literal YAML lines and comments of five struck models against `git merge-base` and asserts an exact fixed pair of `-free` model IDs. Any routine Pi bump or free-model change therefore breaks these historical tests.
3. **Architecture process applied to day-to-day configuration:** Because concrete model names live inside ADRs, prompts, and tests, changing a model or bumping Pi triggers the heavy seven-phase change workflow (bead, spec, spec-review rounds, review loop, ADR amendment) instead of a lean config pull request.
4. **Per-model expiry maintenance:** Data-terms expiry lives per model record in `model-endpoints.yaml`, causing midnight test breakages (such as `longcat-2.0` on `2026-12-15`) instead of being anchored once per provider privacy page and decoupled from wall-clock dates in tests.

### Target state and proposed four-step plan for Claude

- **Target for Pi updates:** One source (`tools/pi/package.json` + `tools/pi/package-lock.json`) and one lean helper (`scripts/pi_bump.py` or `make pi-bump`) that updates the manifest and lock, runs `bash tools/pi/install.sh`, executes version-agnostic Pi contract tests (manifest == lock == `pi --version`, wire protocols, overlay, pathlock, no-compaction, length refusal), prints bundled Go catalog deltas, and opens a lean `chore(pi):` pull request without a bead, spec, or review loop.
- **Target for model changes:** Strict separation between **rules** (ADRs, `AGENTS.md`, `docs/WORKFLOW.md`, `prompts/` name roles only, never concrete model IDs) and **configuration** (`model-registry.yaml` for step-to-model routing, `model-endpoints.yaml` for provider/privacy admission). Runner verbs read routes from `model-registry.yaml`, tests use synthetic fixture models and a fixed clock, and routine model/catalog updates land as lean `catalog:` / config pull requests guarded by CI schema + RB-A6 checks and the maintainer's merge.
- **Four small sequential steps (no monolithic rewrite):**
  1. **Unfreeze petrified tests first (immediate relief for Pi bumps):** Remove `PI_MOVED_PIN = "1.9.0"` and hardcoded 1.9.0 catalog IDs from `tests/test_pi_contract.py` (derive dynamically from `tools/pi/package.json`), replace the historical one-off checks in `tests/test_pi_pin_1_9_0.py` with generic schema/admission invariants, and finish date-independent swarm tests (bead `coding-harness-r5nb`).
  2. **Wire `scripts/stage2.py` to `model-registry.yaml` verb by verb** (aligning with the maintainer's 2026-12-15 note on bead `coding-harness-psfl`: start with `implement`, then `draft`, `repair`, `review`, `spec-review`, and unify `review_loop` configuration).
  3. **Remove concrete model IDs from prompts, `docs/WORKFLOW.md`, `AGENTS.md`, and routing ADRs** (beads `coding-harness-73gi.3`, `coding-harness-363r.8`, and `coding-harness-1nuy`) so routine model swaps never require an ADR amendment.
  4. **Establish the lean config PR path and provider-level terms renewal** (beads `coding-harness-zypf`, `coding-harness-3g53`, `coding-harness-mvzr`, plus a small `pi-bump` command): allow pure configuration PRs on `tools/pi/package*.json`, `model-registry.yaml`, and `model-endpoints.yaml` without beads, specs, or review loops.

### Additional bead prioritization proposal (for the single tracker writer)

- Re-promote `coding-harness-zypf` (lean catalog PRs + `catalog-sync`), `coding-harness-73gi.3` (remove model names from prompts/WORKFLOW), and `coding-harness-3g53` (per-source Go privacy renewal) from P3 to P2/P1 alongside `coding-harness-psfl` and `coding-harness-r5nb`, and add a small `bounded` bead for unfreezing `tests/test_pi_contract.py` + `tests/test_pi_pin_1_9_0.py` + `pi-bump`.

### Addendum validation

- Read and verified at `origin/main` `a751dbb79` (`2026-12-18`): `model-registry.yaml`, `model-endpoints.yaml` line count, `tests/test_pi_contract.py` (lines 60–110 and 760–845), `tests/test_pi_pin_1_9_0.py`, `tests/test_model_endpoints.py` (lines 1–120), `git grep` counts across scripts, docs, prompts, and tests, and `tools/bd show` for beads `coding-harness-zypf`, `coding-harness-1nuy`, `coding-harness-3g53`, `coding-harness-mvzr`, `coding-harness-73gi.3`, and `coding-harness-3q2e`.
- Local checks re-run on this handover worktree before the addendum commit (recorded in pull request #593).
