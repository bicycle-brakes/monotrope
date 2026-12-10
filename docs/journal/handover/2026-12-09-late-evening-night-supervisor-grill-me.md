---
title: "Session handover — 2026-12-09 late evening: headless Rust night supervisor grill-me"
category: handover
created: 2026-12-09
updated: 2026-12-09
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: antigravity
  version: "Gemini 4 Neon, 2026-12-09"
tags: [handover, night-run, supervisor, rust, grill-me, antigravity]
target_ref: e3dcb4a58
status: pending
session: "antigravity/c59f8fd9-7fad-4b53-a152-9435b8f054cb"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

As of `2026-12-09 23:27 CET` (`22:27 UTC`, `origin/main` at `e3dcb4a58`), this read-only advisory session in Antigravity fact-checked a four-row comparison between Sleepytoken and Monotrope against the repository and completed a nine-decision `/grill-me` interview defining a cross-platform headless night supervisor written in Rust (`tools/supervisor/`). The maintainer chose to pause the interactive night-launcher specification before round 5 (`coding-harness-a6ns.5`) and re-slice the work into four smaller packages covering a pinned Rust toolchain with CI, immediate runner model-call timeouts, a host-free Rust supervisor core with process containment, and the three headless host adapters backed by the existing Python policy list (`scripts/agent_policy.py`). No tracker record, code file, or file in the main checkout was modified because the parallel Claude Code night session owns tracker writes (`docs/journal/handover/2026-12-09-night-start-claude-run-2026-12-09-a.md`). A ready-to-paste summary message for that tracker-writing session was delivered in chat and is captured as structured decisions and tracker requests below.

## Next step

Send the recorded tracker-update batch below to the single tracker-writing session (night run `2026-12-09-a`) so it immediately halts spec-review round 5 of the multi-harness night launcher (`coding-harness-a6ns.5`), creates the new slice and follow-up beads in English, records cross-references and scope updates on the affected existing beads, checks the priority-1 cap of 15 non-epic beads, and pushes the tracker via `tools/bd dolt push`.

## Needed from the maintainer

1. **Merge this handover pull request** (and stop spec-review round 5 on the night-launcher branch `feat/night-launcher` via the running Claude Code night session so no effort is spent on the superseded interactive contract for Claude Code and Antigravity).
2. **Confirm priority-1 trade-offs when the tracker-writing session checks the live cap:** adding slices 1 through 3 as priority-1 items may exceed the standing cap of 15 non-epic priority-1 beads introduced by pull request #526; keep them at priority 2 until the tracker-writing session reports the exact count and proposes specific demotions.
   - **Recommendation:** Place slice 2 (immediate finite timeouts in `scripts/stage2.py`) into active queue execution first while resolving the priority-1 slots and the schedule impact on the `2026-12-21` kit proof in `lakeswitch-ai` (`coding-harness-2uk`).
   - **Consequence:** Active nights gain timeout protection immediately without waiting for the local Rust installation or a new architecture decision record.
3. **Install `rustup` once on this macOS host before slice 1 starts:** both `rustc` and `cargo` returned `not found` when checked on `2026-12-09`.

## Decisions and preferences

### Fact-check of the Sleepytoken comparison against `origin/main` (`e3dcb4a58`, `2026-12-09`)

- **External headless control:** Confirmed missing for the orchestrator, because the current night entry point opens an interactive macOS Terminal window (`scripts/night_session.py`). Detached runner and verification jobs already run with standard input closed (`scripts/jobs.py`, `stdin=DEVNULL`).
- **Quota limits, resets, and failover:** Confirmed missing for session budgets and resets. The runner matches `429`, rate-limit, and unavailability phrases solely to drop the free review round (`scripts/stage2.py`, `_RATE_LIMITED`). The automatic handover bead had already widened from 95 % used to 10 % remaining of the five-hour window on `2026-10-19` (`coding-harness-l9s`).
- **Time limits, termination, and circuit breaker:** Broader gap on call timeouts than originally reported, but central process containment already exists. Every `run_codex()` call (`draft`, `implement`, `repair`, and phase-6 `review`) and `run_work_model()` for `explore`, `draft`, `implement`, and `repair` invokes `launch()` with no `timeout` (`scripts/stage2.py`). The detached job launcher enforces no runtime cap either (`scripts/jobs.py`), though central `SIGTERM` to `SIGKILL` containment with a 5-second grace period and survivor reporting already lives in its own module (`scripts/job_containment.py`). Consecutive-failure circuit breaking is absent; the existing runner-limits bead only centralizes existing constants (`coding-harness-phop`).
- **Event log and rewritten morning report:** A local, read-only snapshot report already exists (`scripts/run_report.py`, closed bead `coding-harness-o2yc`), but there is neither a per-night JSON Lines event log nor an atomically rewritten morning report kept fresh during execution. Existing runner-level audit and reporting beads remain open (`coding-harness-oebl`, `coding-harness-zaqf`).
- **Antigravity CLI flags measured on `2026-12-09`:** `agy --help` and `agy usage --help` confirm `--print` (`-p`), `--sandbox`, `--settings`, `--print-timeout`, `--output-format json`, and `agy usage --json`.

### Settled design decisions (D1–D9, `2026-12-09`, not yet persisted into Beads or code — do not re-ask)

1. **D1 — Outer headless supervisor:** Unattended runs are driven by an external program with no terminal user interface that runs exactly one short, non-interactive agent turn at a time with standard input closed (`stdin=/dev/null`). Multiple lane jobs may still run in parallel underneath, which preserves a single tracker writer by construction. Version-1 operation remains a single timed block (`--until`, clean `stop` command, and optional keep-awake flag using `caffeinate`, `systemd-inhibit`, or the Windows equivalent).
2. **D2 — Immediate pivot on the night launcher:** Halt the interactive multi-harness night launcher before spec-review round 5 (`coding-harness-a6ns.5`) and re-slice immediately toward non-interactive single-turn launches paired with the headless supervisor rather than shipping the interactive contract first.
3. **D3a — Implementation language and platforms:** Build the supervisor directly in **Rust** (`tools/supervisor/`) as a single cross-platform binary targeting **macOS, Linux, and Windows**, pinned via `rust-toolchain.toml`, `Cargo.toml`, and `Cargo.lock`. Initial distribution is `cargo build --release --locked` locally and in the CI matrix; prebuilt per-platform release binaries follow later through the versioned tool-packaging work (`coding-harness-9ehx`).
4. **D3b — Modularity and centrality boundary (Rust vs. Python):** Use a small, versioned, generic **three-state hook protocol** returning `wait`, `advanced`, or `needs_agent`. Rust knows no workflow phases and is the sole launcher of agent turns. The Python repository hook holds workflow transition logic and never spawns a language model itself. The central permission rule list remains solely in Python (`scripts/agent_policy.py`); Rust requests rendered temporary overlays and deletes them on every child exit.
5. **D4 — Process containment:** Expose cross-platform process containment as a dedicated subcommand inside the Rust binary (Unix process groups via `setsid` and `killpg`; Windows Job Objects configured to terminate descendants on close). Slice 3 uses this subcommand directly for supervisor agent turns; a follow-up change redirects the detached job launcher (`scripts/jobs.py`), live runner termination (`scripts/stage2.py`), and the verification supervisor onto the same subcommand, eliminating the `tmux` requirement and restoring a single termination path (`coding-harness-a6ns.3`).
6. **D5 — Hosts in the first usable adapter package:** Ship all three orchestrator host adapters together — **Claude Code (`claude -p`), Codex (`codex exec`), and Antigravity (`agy -p`)** — enabling each host individually in the admission file only after its recorded live `PreToolUse`-hook safety check passes (maintainer decision of `2026-11-25`). Add **Pi** (covering OpenCode Go models under ADR 0012) as a separate follow-up adapter bead.
7. **D6 — Quota detection, reset cooldown, and failover:** Each host adapter encapsulates both a **proactive quota probe** (configurable threshold defaulting to 90 % used / 10 % remaining; returning `unknown` honestly when unreadable rather than guessing) and **reactive failure-pattern plus reset-time parsing**. Exhausted hosts enter `cooldown` until `resets_at` plus a small buffer (or backed-off retry when no reset instant is parseable), and the supervisor fails over immediately in a configured host order (never hardcoded in code). When every host is in `cooldown`, the supervisor rewrites `report.md` and sleeps until the earliest `resets_at`, capped by `--until`.
8. **D7 — Runtime deadlines, grace period, and three-strike circuit breaker:**
   - Staggered configurable defaults: **20 minutes** for a short supervisor agent turn; **30 minutes** (`explore`, `draft`, `review`) and **60 minutes** (`implement`, `repair`) for the currently unbounded `run_codex()` and `run_work_model()` calls (`scripts/stage2.py`, handled in its own bounded slice); **90 minutes** outer safety cap per background job.
   - Termination sends `SIGTERM` to the whole process group, waits a configurable **10-second** grace period, then sends `SIGKILL` and records any surviving processes (Windows: best-effort stop signal, 10-second wait, then `TerminateJobObject`).
   - Only **infrastructure failures** (timeout, crash or nonzero exit without a rate limit, empty or unreadable answer) increment a host's consecutive-failure counter. Rate limits transition to `cooldown`, and domain workflow outcomes (such as red tests) never count as strikes. Three consecutive infrastructure failures trip the host; after **60 minutes**, the supervisor allows **one** probe turn; if the probe fails, the host stays disabled for the remainder of the run, while any successful turn resets the counter to zero.
9. **D8 — Event log and atomically rewritten morning report:** Store per-run artifacts under the platform state directory (`$XDG_STATE_HOME/coding-harness/runs/<run-id>/`, falling back to `~/.local/state/coding-harness/runs/<run-id>/` on Unix and `%LOCALAPPDATA%\coding-harness\runs\<run-id>\` on Windows): `state.json`, append-only `events.jsonl` (required fields `schema_version`, `run_id`, `t`, `kind`, `agent`, `task`, `msg`, plus an optional `attributes` map using stable OpenTelemetry field names such as `error.type` and `duration_ms` — never pinning unstable `gen_ai.*` names in Rust and never logging prompt or answer text), and `report.md` (rewritten atomically via temporary file, `fsync`, and rename after every state save, with no per-tick Git commits, serving as the authoritative factual input for the session handover pull request under `docs/journal/handover/`).
10. **D9 — Four-slice rollout plan to the first usable night:**
    - **Slice 1 (`bounded`, new):** Pinned Rust toolchain (`rust-toolchain.toml`), initial crate layout (`tools/supervisor/` with `Cargo.toml` and `Cargo.lock`), and CI build/test matrix covering macOS, Linux, and Windows (blocked until the maintainer installs `rustup` locally).
    - **Slice 2 (`bounded`, new, immediately parallel):** Finite configurable default timeouts for `run_codex()` and `run_work_model()` (`scripts/stage2.py`, related to `coding-harness-phop`).
    - **Slice 3 (`architectural`, new, dedicated ADR, depends on slice 1):** Host-free Rust supervisor core including the containment subcommand, loop, three-state hook contract, cooldown and quota engine, three-strike circuit breaker with single 60-minute probe, `events.jsonl`, atomically rewritten `report.md`, `--until`, `stop`, and keep-awake support, tested deterministically against fake adapters.
    - **Slice 4 (re-scoped `coding-harness-a6ns.5`, depends on slice 3):** Python policy export and temporary overlay contract backed by the single rule list (`scripts/agent_policy.py`) plus the three headless host adapters (`claude -p`, `codex exec`, `agy -p`) and their recorded live `PreToolUse` checks.

### Requested bead mapping for the tracker-writing session (`tools/bd` + `tools/bd dolt push`)

- **Create under the harness-neutral night-run epic (`coding-harness-a6ns`):** slice 1 (Rust toolchain and CI scaffold, `bounded`), slice 2 (runner model-call timeouts in `scripts/stage2.py`, `bounded`), slice 3 (host-free Rust supervisor core with containment subcommand, `architectural`, dedicated ADR), follow-up Pi headless adapter (`bounded`, priority 2, after `coding-harness-a6ns.5`), and optional follow-up consecutive-failure circuit breaker for internal runner model routes (`bounded`, priority 2).
- **Re-scope preserving history:** multi-harness night launcher (`coding-harness-a6ns.5`, halt round 5, re-scope to slice 4, depend on slice 3, record CLI inspection prerequisites), standalone night watchdog (`coding-harness-a6ns.8`, narrowed to an optional version-2 operating-system autostart wrapper using `launchd`, `systemd`, or Task Scheduler), job containment follow-up (`coding-harness-a6ns.3`, adopt the Rust containment subcommand across `scripts/jobs.py`, `scripts/stage2.py`, and verification plus Linux `cgroup v2`, depend on slice 3), automatic 10 %-budget handover (`coding-harness-l9s`, unattended automation moved to the Rust supervisor cooldown plus `report.md`; optional interactive status-line warning remains), and Codex budget takeover (`coding-harness-amp`, unattended failover moved to the Rust supervisor; remaining Codex parity work stays).
- **Append cross-reference notes only:** the `advance` runner verb (`coding-harness-z40g`, plugs behind the three-state hook once merged without changing Rust), the runner JSONL audit log (`coding-harness-oebl`) and runtime report (`coding-harness-zaqf`, stay on the runner layer and correlate via `run_id` / `job_id`), centralized runner time limits (`coding-harness-phop`, covers the new defaults added in slice 2), and versioned harness tool packaging (`coding-harness-9ehx`, delivers prebuilt release binaries for `tools/supervisor/` later).

## Open work and blockers

Authoritative task status remains in Beads. A read-only query of `in_progress` issues at `2026-12-09 ~23:28 CET` returned **12 beads** (3 priority 1, 9 priority 2):

- **Priority 1:** kit installer proof for `lakeswitch-ai` by `2026-12-21` (`coding-harness-2uk`), review loop with fewer rounds (`coding-harness-3rtn`), and model registry first slice (`coding-harness-wq1m`).
- **Priority 2:** stale claim detection (`coding-harness-3npe`), state-first JSON records (`coding-harness-5ane.11`), guard-test repair enforcement (`coding-harness-b0ti`), runner-stamped artifact provenance (`coding-harness-f9sv`), flaky subprocess signal test (`coding-harness-oag7`), isolated writing attempts (`coding-harness-s9r`), central harness configuration (`coding-harness-twvx`), catalog admission of `qwen4-max` and `hy4` (`coding-harness-x0ph`), and the `advance` runner verb (`coding-harness-z40g`).

**Schedule risk and items not read:**

- **Milestone pressure:** Pulling the Rust toolchain, supervisor core, and three headless adapters forward increases schedule pressure on the `2026-12-21` external-repository proof in `lakeswitch-ai` (`coding-harness-2uk`).
- **Not read in this session (must be inspected in phase 1 of slice 4):** `claude --help` (blocked with `operation not permitted` inside the sandbox), `codex --help` (blocked by the user-configured deny rule), exact Claude Code and Codex session/quota fields, the live JSON output shape of `agy usage --json`, the current count of open priority-1 non-epic beads, and `session-scan.sh`.

## Working state and parallel-session boundary

- **Handover worktree (this session's only write):** `.claude/worktrees/handover-2026-12-09-night-supervisor`, branch `docs/handover-2026-12-09-night-supervisor`, branched from freshly fetched `origin/main` at `e3dcb4a58` with `HARNESS_NO_LANE_SETUP=1` (text-only change). No code, held governance document, or tracker entry was changed.
- **Main checkout (untouched):** branch `main` at `028a1700c` (`2026-12-02`, 567 commits behind `origin/main` `e3dcb4a58` as of `2026-12-09`), left clean and untouched.
- **Open pull requests at `2026-12-09 ~23:28 CET` (excluding this handover PR):** pull request #533 (`feat/flash-spec-round`, *one OpenCode Go model reviews the spec in five passes before the first Opus round*).
- **Parallel sessions:** The Claude Code night session (`2026-12-09-a`) is the sole designated tracker writer (`docs/journal/handover/2026-12-09-night-start-claude-run-2026-12-09-a.md`). The session-start hook reported 38 processes matching `claude|codex|agy`; `session-scan.sh` was not run. Accordingly, this session performed zero tracker writes.
- **Beads opened, changed, or closed by this pull request:** none.

## Validation

- **Text-only fast path:** This pull request adds a single Markdown handover outside `scripts/`, `tests/`, `prompts/`, and `decisions/`, so full local `make verify` is skipped and hosted CI acts as the merge gate (`AGENTS.md`).
- **Checks passed on `2026-12-09` (worktree at `e3dcb4a58` plus this file):**
  - `.venv/bin/python -m pytest tests/test_feedback_channel.py tests/test_handover_entry.py tests/test_provenance.py -q` — `138 passed, 13 skipped` (5.53 s).
  - `.venv/bin/python scripts/check_frontmatter_current.py --root .claude/worktrees/handover-2026-12-09-night-supervisor` — `1163 held documents, every updated: is current`.
- **Not run:** full `make verify`, `scripts/leakcheck.py` (not invoked), `make findings-per-model` (advisory interview session with no review loop executed), `session-scan.sh`, and `handover.sh show`.
