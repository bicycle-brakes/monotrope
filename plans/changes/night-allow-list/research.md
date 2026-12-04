---
title: "Research — night-allow-list"
class: bounded
status: draft
implementation_status: none
date: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-oswk
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-04", model: "glm-5.3-flash"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# night allow list — Research

## Topic (bead coding-harness-oswk)

> Class: bounded. A /night slash command in tools/claude-code/ opens, from a running session, a new terminal running python3 ~/.claude/night.py with a start message (maintainer, 2026-11-16). The same change carries the night allow list into tools/claude-code/night-settings.json, which tonight exists only by hand in ~/.claude/night-settings.json. Measured 2026-11-16T22:55Z in run 2026-11-16-a: its rules Edit(/Users/mikypiky/coding-harness/**) and Write(...) do not match - a single leading slash is relative to the settings file (the overlay in a temp dir), the absolute form is //path - so every repository Edit/Write is denied under dontAsk; compound shell commands with touch/echo/test are denied too. Hints: stage2.py session already opens a Terminal window (house rule 9, one entry point), and the list must not hard-code the maintainer's home path.

Stage-2 call, 2026-12-04: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1403 files, 6595 commits, 12 rules.

## Runner exploration — 2026-12-04

Research complete. Here is the prose for `plans/changes/night-allow-list/research.md` (structure: what exists today · where it lives · what is unclear · which files a change would touch, plus candidate neighbours for the header).

---

## What exists today

**The night profile already exists and is installed as part of the kit** (predecessor change `night-stall-guard`, archived at `plans/changes/archive/2026-11-16-night-stall-guard/spec.md`, bead `coding-harness-ibde`, status accepted/done). `tools/claude-code/night.py` wraps `claude --settings <overlay> --permission-mode dontAsk`: it reads the settings layers (user settings under `$CLAUDE_CONFIG_DIR` else `~/.claude`, the Git worktree's `.claude/settings.json`, and `.claude/settings.local.json` — `night.py` functions `user_settings_path`, `project_root`, `load_settings`), builds a private overlay in a temp directory (`night.py` `main`, `tempfile.mkdtemp(prefix="claude-night-")`), and cleans it up after the child exits. The overlay repeats every sourced `deny` and turns every sourced `ask` into a `deny` (`night.py` `build_overlay`); it never copies layer `allow` rules — `build_overlay` iterates only `("deny", "ask")` over the layers. The child environment carries `HARNESS_UNATTENDED=1` (`night.py` `UNATTENDED`), which the repo's PreToolUse hook `scripts/agent_policy_hooks.py claude-code` (registered in `.claude/settings.json`, matcher `Bash|.*merge_pull_request`) also treats as ask→deny.

**The fragment is where allow rules would live, and it is allow-free today.** `night.py` reads its settings fragment from beside its own file (`FRAGMENT_NAME = "night-settings.json"`, so the installed copy is `~/.claude/night-settings.json`). The repository's fragment `tools/claude-code/night-settings.json` contains exactly `{"permissions": {"defaultMode": "dontAsk"}}` and nothing else. `build_overlay` deep-copies the fragment into the overlay and only refuses/pops `ask` rules — fragment `allow` rules would pass through verbatim into the effective night settings. Two tests pin today's contract: `tests/test_night_profile.py::test_launcher_forces_noninteractive_permissions` asserts `"allow" not in overlay["permissions"]` ("the night profile must not add blanket allows" — this assertion reads the repo fragment and would fail once the fragment carries allow rules), and `tests/test_night_profile.py::test_the_night_fragment_carries_the_mode_and_no_ask` pins `defaultMode == "dontAsk"` and no `ask`. The installer `tools/claude-code/install.sh` copies both `night.py` and `night-settings.json` into `~/.claude` (its `files` list), keeping a differing previous file as `<name>.bak-<timestamp>` — so an install replaces a hand-maintained `~/.claude/night-settings.json` with the repository fragment, which is exactly the drift this change closes. `tests/test_night_profile.py::test_install_backup_and_check_cover_night_assets` covers both assets through that backup/check mechanism.

**The hand-maintained allow list exists only outside the repository, with measured evidence.** The bead text (in this file's Topic section) records run `2026-11-16-a` (2026-11-16T22:55Z): rules of the form `Edit(/Users/mikypiky/coding-harness/**)` did not match — a single leading slash resolves relative to the settings file, which for the night run is the overlay copy in the temp directory; the absolute form is `//path` — so every repository Edit/Write was denied under `dontAsk`, and compound shell commands with `touch`/`echo`/`test` were denied too. The follow-up measurement, `docs/journal/handover/2026-11-17-night-plan-2026-11-17-a.md` ("Night-profile facts, measured 2026-11-17 ~21:10Z"), found the hand list then working: the overlay had 33 allow rules, 43 deny rules, 0 ask rules, mode `dontAsk`; allowed were `.venv/bin/python --version` (also after a `cd <worktree> &&` prefix), `echo`, `sed -n`, `find`, `cat … | head`; denied were `.venv/bin/python3 …`, `rm -f …`, `gh pr merge …` and a `>` redirect into a file. The same handover records Claude Code's warning that `Write(...)` allow rules are ignored and only `Edit(...)` rules count (the list carries `Edit` rules for both paths, so writing works), that the runner must start as `.venv/bin/python scripts/stage2.py …` because the system Python lacks PyYAML (bead `coding-harness-s55e`), and states literally: "Moving the list into `tools/claude-code/` is bead coding-harness-oswk" — this change. Merging stays denied on purpose; pull requests wait for the maintainer.

**The absolute path form is in live use in the day settings.** `.claude/settings.json` (repository project layer) denies `Edit(//**/.omnigent/config.yaml)` — the `//path` absolute spelling — and allows exactly two commands, `Bash(python3 scripts/enqueue_pr.py *)` and `Bash(.venv/bin/python scripts/enqueue_pr.py *)`, with the merge/codex/omnigent `ask` set beside them. The same file denies all Omnigent terminal tools (`mcp__omnigent__sys_terminal_launch`, `sys_terminal_send`, `sys_terminal_close`).

**A `/night` slash command is not there.** No `commands/` directory and no night skill exists under `tools/claude-code/` (only `skills/handover/SKILL.md`, whose frontmatter shows the kit's skill shape: `name` + `description`, German display text). The installer's `files` list contains no command or skill beyond `skills/handover/SKILL.md`. The repository-side precedent for a slash command is `.claude/commands/workflow-start.md`; no `/night` exists in either place.

**One Terminal-opening mechanism exists.** `scripts/stage2_session.py` holds the fixed AppleScript (`APPLESCRIPT = 'on run argv … do script (item 1 of argv) …'`, dispatched through `osascript` as argv data, `main` of `stage2.py session`) that opens the interactive session's Terminal window; `scripts/ci_gates.py` pins `stage2_session.py` as "Helper of scripts/stage2.py session, never an entry point of its own — it opens a macOS Terminal window" (ADR 0012, `docs/adr/0012-interactive-stage-2-sessions-run-through-the-checked-runner.md`, is the accepted decision behind the checked session runner). This is the existing single Terminal-dispatch path the bead's hint refers to.

**The Antigravity sibling has the same problem class, tracked under a different bead.** `tools/antigravity/night.py` only sets `HARNESS_UNATTENDED=1` around `agy`; it builds no settings overlay. Its settings file lives outside the repository at `~/.local/state/coding-harness/night/agy-night-settings.json`. `docs/journal/handover/2026-12-03-night-agy-run-end.md` records bead `coding-harness-gmto` (P3, bounded): an unsupported `/*` glob in `read_file`/`write_file` entries broke the sandbox (`sandbox configuration error: readwrite /Users/mikypiky/.local/state/coding-harness/*: globs not supported.`), missing `permissions.allow` entries cost 19 h 23 min of prompt waits (largest: `cd` 163×, `tail` 96×, `grep` 89×), and piped/chained shell filters (`|` 48×, `&&`/`||`/`;` 81×, `for` 3×) defeat prefix matching. No change folder for `coding-harness-gmto` exists under `plans/` (grep for `gmto`: no files) — it is a bead without artefacts, distinct from `coding-harness-oswk`.

**Near-name neighbour, different mechanism:** `plans/changes/agents-write-allowlist/spec.md` (bead `coding-harness-5ane.20`) is rule RB-A4 — `.claude/agents/*.md` agent definitions declaring `writes:` locations with a guard test (`tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write`, `docs/governance/regelwerk.md` RB-A4). It shares only the word "allowlist" with the night permission list.

## Where it lives

- Launcher and fragment: `tools/claude-code/night.py`, `tools/claude-code/night-settings.json`; installer `tools/claude-code/install.sh`; documentation `tools/claude-code/README.md` ("The pieces" table and "Night runs (unattended)" section) and `docs/WORKFLOW.md` §"The night profile" (paragraph starting "since the night-stall-guard change, 2026-11-09").
- Tests: `tests/test_night_profile.py` (whole file is the night-profile suite).
- Day permission shapes: `.claude/settings.json` (`permissions.allow/ask/deny`), tested by `tests/test_merge_guard.py` and `tests/test_agent_policy.py`.
- Terminal dispatch: `scripts/stage2_session.py` (`APPLESCRIPT`, dispatch in its launch function), entry via `scripts/stage2.py session`; pinned by `scripts/ci_gates.py` and `tests/test_stage2_session.py`.
- Evidence trail: `plans/changes/archive/2026-11-16-night-stall-guard/` (spec/plan/findings/decisions), `docs/journal/handover/2026-11-17-night-plan-2026-11-17-a.md`, `docs/journal/handover/2026-12-03-night-agy-run-end.md`, `tools/antigravity/night.py`.
- Unattended policy: `scripts/agent_policy_hooks.py`, `scripts/agent_policy.py`, active change `plans/changes/agent-policy-list/spec.md`.

## What is unclear

- **The current content of the hand-maintained `~/.claude/night-settings.json` is not read** — it is outside the repository. What exists is the 2026-11-17 measurement (33 allow / 43 deny / 0 ask and the named samples), not today's file. Whether it has drifted since is an open question for the interview/spec.
- **Whether the project layer's `permissions.allow` rules are honored at night is not measured.** The overlay carries only `deny` plus the mode; `night.py`'s docstring claims "Claude Code still reads them there" for the native layers, but the only measured working night allows came from the fragment/overlay itself (the 33 rules). The day `enqueue_pr` allows in `.claude/settings.json` have no night measurement.
- **How repo-scoped `Edit` allow rules can avoid hard-coding the maintainer's home path has no in-repository example.** The bead states the constraint as a hint ("the list must not hard-code the maintainer's home path"); the only working measured form is `Edit(//Users/mikypiky/coding-harness/**)`-shaped absolute rules, and whether Claude Code expands `$HOME` or supports another project-relative spelling in permission rules is documented nowhere in this repository.
- **Whether the recorded Claude Code behaviors still hold in the installed version.** The `Write(...)`-ignored/`Edit(...)`-counts warning and the compound-command denials are measurements of 2026-11-16/17; `plans/changes/archive/2026-11-16-night-stall-guard/plan.md` (Verification section) itself warns that repository documentation of deny/ask/allow precedence is historical evidence and must be re-probed against the installed Claude Code's local help before the permission contract is relied on.
- **The exact matching rule for compound shell commands under Claude Code is unmeasured** — the bead records that `touch`/`echo`/`test` compounds were denied, not which spelling would match; the detailed per-command counts and the prefix-matching statement come from the Antigravity run (`coding-harness-gmto`), a different host, and do not transfer unverified.
- **The intended form of the `/night` slash command** (kit skill like `skills/handover/SKILL.md` versus a commands file, and how it opens the Terminal window without becoming a second Terminal-dispatch path beside `stage2_session.py`) — the bead states the requirement ("opens, from a running session, a new terminal running python3 ~/.claude/night.py with a start message, maintainer 2026-11-16"); no artefact in the repository decides the form. Not designed here.

## Which files a change would have to touch

`tools/claude-code/night-settings.json` (carry the allow list into the fragment); `tests/test_night_profile.py` (the `"allow" not in overlay` pin and the fragment-contract test read the repository fragment directly, and the suite's fixture design — temp `HOME`/`CLAUDE_CONFIG_DIR` and a fake `claude` — proves shape without the real home path); `tools/claude-code/install.sh` (already installs the fragment; a new command/skill file would need an entry in its `files` list); `tools/claude-code/README.md` and the night-profile paragraph of `docs/WORKFLOW.md` (both document the current allow-free contract); for the `/night` command, a new file under `tools/claude-code/` (none exists today) plus its README row; any Terminal-opening reuse would go through `scripts/stage2_session.py`/`stage2.py session`, whose "helper, never an entry point of its own" pin lives in `scripts/ci_gates.py`.

**Candidate neighbours for the header:** `plans/changes/archive/2026-11-16-night-stall-guard/spec.md` (predecessor, defines the fragment contract) · `plans/changes/agent-policy-list/spec.md` (HARNESS_UNATTENDED ask→deny, shared policy check) · `plans/changes/stage2-session/spec.md` (the Terminal session dispatch, ADR 0012) · `plans/changes/agents-write-allowlist/spec.md` (near-name only: RB-A4 agent definitions) · `plans/specs/implementation-verification/spec.md` (living spec, verification gates). The Antigravity allow-list work is bead `coding-harness-gmto` with no change folder yet.
