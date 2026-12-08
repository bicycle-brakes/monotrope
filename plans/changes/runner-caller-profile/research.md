---
title: "Research — runner-caller-profile"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-m77s
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "glm-5.3-flash"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: bounded
---

# runner caller profile — Research

## Topic (bead coding-harness-m77s)

> Class: bounded.
>
> Why: on 2026-11-24 every Opus spec-review call for isolated-writing-attempts failed twice with 'claude call failed: exit 1' and fell back to deepseek-v4.1-flash, although Opus answered in the calling session (profile ~/.claude-mp). Measured 2026-11-24 ~19:40 CET with the runner's allow-listed environment: without CLAUDE_CONFIG_DIR claude answers 'You've hit your 5-hour limit · resets 8:10pm (Europe/Berlin)'; with CLAUDE_CONFIG_DIR=~/.claude-mp it answers OK. Cause: scripts/stage2.py ENV_ALLOW (line ~458) does not list CLAUDE_CONFIG_DIR, and run_work_model passes foreign_env({}) for Claude routes, so the call always uses the default profile.
>
> What (maintainer decides): either pass CLAUDE_CONFIG_DIR through for non-GLM Claude routes (the call then uses the caller's account), or keep the default profile deliberately and record that in docs/WORKFLOW.md and the refusal text, so a limit on the default profile is named instead of an opaque exit 1.

Stage-2 call, 2026-12-05: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1411 files, 6690 commits, 12 rules.

## Runner exploration — 2026-12-05

Research complete. Here is the phase-1 result for `runner-caller-profile`, ready to append to `plans/changes/runner-caller-profile/research.md` (after the Stage-2 call line).

## What exists today

**The allow-list and its builder.** `foreign_env(own)` (`scripts/stage2.py`, `def foreign_env`, ~1039) builds every foreign call's environment: it copies exactly the names in `ENV_ALLOW` (`scripts/stage2.py`, ~471: `PATH`, `HOME`, `USER`, `LOGNAME`, `SHELL`, `TMPDIR`, `LANG`, `LC_ALL`, `LC_CTYPE`, `TERM`, `TZ`, `CODEX_HOME`) from the runner's own environment, then overlays the call's own variables. `CLAUDE_CONFIG_DIR` is not in that tuple, so no runner child inherits it. `CODEX_HOME` already is allow-listed, so the runner's Codex calls (`run_codex`, `scripts/stage2.py` ~3297, launched with `foreign_env({})`) do inherit the caller's Codex config home when it is set — the precedent for a config-home pass-through.

**One choke point serves three Claude launch sites.**
1. `run_work_model` (`scripts/stage2.py` ~7678) is the runner's single `claude -p` work call, used by spec-review, explore, draft, implement and repair. On a subscription route (`key is None` — `OPUS`, `HAIKU`, `SONNET`, all endpoint `claude-code-plan`, `scripts/stage2.py` ~229–240) it passes `foreign_env({})` (~7717), so the call runs on the default profile. On a keyed GLM route it builds `glm_env(...)` (`scripts/stage2.py` ~1046), which sets a fresh, empty `CLAUDE_CONFIG_DIR` inside the call's temp directory — GLM calls are deliberately profile-isolated.
2. `claude_command` (`scripts/stage2_research_run.py` ~1018) launches the research swarm's Claude seats — finders, finder merge, topic author, judge (`OPUS_ROLES`, `scripts/stage2_swarm.py` ~398; launcher `claude-code` in `LAUNCHERS`, ~401) — and returns `self.runner.foreign_env({})` as their environment (~1069), i.e. also the default profile.
3. `probe_claude` (`scripts/stage2_availability.py` ~601), the tool-free reachability probe of `prepare-explore`, also runs with `runner.foreign_env({})` (~625), so the probe measures the same default profile the real call uses today.

The swarm's online Pi seats get `public_env` (`scripts/stage2_swarm.py` ~696: only `PATH` — no home, no profile); the review loop's Pi calls get their own `HOME`/`PI_CODING_AGENT_DIR` plus `OPENCODE_API_KEY` (`scripts/stage2.py` ~2907, ~2954); the runner's own steps, including `make verify` children, inherit `runner_env(foreign_env(...))` (`scripts/stage2.py` ~11124, ~13968) — a name added to `ENV_ALLOW` therefore also reaches the verify child's environment, and `tests/test_verify_lock.py` (~1936–1941) reads `stage2.ENV_ALLOW` and asserts it carries no `HARNESS_*` name.

**Which verbs run on a subscription (default-profile) Claude route.** Spec-review: Opus twice, then the declared Pi fallback (`spec_review`, `scripts/stage2.py` ~4743 and ~4758; the fallback is read from the `spec_review:` block of `model-endpoints.yaml` (750–754): `fallback_model: deepseek-v4.1-flash`, default `None` in `spec_review_call_config` ~3961). Explore bounded/spike: GLM Flash with key; the `--stage2-off` route is Haiku with `key=None` (`scripts/stage2.py` ~12221–12242). Implement: GLM Flash twice, then Sonnet stage-1 with `key=None` (~13735–13742). Repair: Codex twice, then Sonnet stage-1 with `key=None` (~14990–14996). Draft: Codex twice, then GLM with key — no subscription-Claude route (~14560–14564). Swarm explores: Claude seats as above, online seats on Pi/Go.

**The observed failure.** A failed call is reported as `claude call failed: exit <n> (…)` — built by `fail()` (`scripts/stage2.py` ~1222–1244) from the exit code and the last stderr line — retried once after `pause_seconds`, then the Pi fallback runs (`run_fallback_review`, `scripts/stage2.py` ~4635). The recorded cause: without `CLAUDE_CONFIG_DIR` the call uses the default profile, whose 5-hour limit had been reached (`docs/journal/handover/2026-11-24-night-run-2026-11-23-a-morning.md`, "The runner passes no `CLAUDE_CONFIG_DIR` …"; `docs/journal/handover/2026-11-25-night-run-seven-prs.md`, "its 5-hour limit was hit twice tonight (spec-review fell back to deepseek once)").

**Doctrine and decision.** `docs/WORKFLOW.md` ~1478–1480 states every foreign call gets "an environment built from an allow-list, not the caller's"; ~1529–1530 states "The Stage-1 fallback uses normal Claude Code authentication and never reads either key." The isolation motive is documented where it was introduced: an empty `CLAUDE_CONFIG_DIR` keeps the user's global instructions and hooks out (`plans/changes/archive/2026-09-30-stage-2-codex-glm/research.md` ~316–331), and profile settings live under `$CLAUDE_CONFIG_DIR`, else `~/.claude` (`tools/claude-code/night.py`, `user_settings_path` ~63–66; `tools/claude-code/README.md` ~155). The runner's Claude argv carries `--restricted --safe-mode --strict-mcp-config` but no `--setting-sources` and no `--bare` (`scripts/stage2.py` `run_work_model` command list; `scripts/stage2_research_run.py` `claude_command`) — both switches exist per the CLI help that archived research recorded (~322–327). The maintainer answered Q-1 on 2026-12-04: the runner passes `CLAUDE_CONFIG_DIR` through for its Claude calls, so they use the calling session's profile, accepting the shared limit (`plans/changes/runner-caller-profile/decisions.md`).

**Tests.** The offline suite runs a fake `claude` that records its whole environment and, when `CLAUDE_CONFIG_DIR` is set, the directory's listing (`tests/test_stage2.py` ~335 and ~355–358). `test_the_foreign_environment_is_the_runners` (~2404–2427) asserts the spec-review and explorer Claude calls carry no `ANTHROPIC_*` variable and no credential; it pins no `CLAUDE_*` name on those calls (only the Pi loop call asserts a `CLAUDE_`-prefix absence, ~2420). No test asserts the presence or absence of `CLAUDE_CONFIG_DIR` on a runner Claude call today (grep over `tests/` finds `config_listing` only at the fake's recording site).

## Where it lives

`scripts/stage2.py`: `ENV_ALLOW` (~471), `glm_env` (~1046), `run_work_model` (~7678, key-None branch ~7717), `spec_review` (~4691), `run_fallback_review` (~4635), `spec_review_call_config` (~3961), route tables at ~13735, ~14560, ~14990; `scripts/stage2_research_run.py`: `claude_command` (~1018, env at ~1069); `scripts/stage2_availability.py`: `probe_claude` (~601); `scripts/stage2_swarm.py`: `public_env` (~696), `OPUS_ROLES`/`LAUNCHERS` (~398–401); `model-endpoints.yaml` `spec_review:` block (750–754); `docs/WORKFLOW.md` (~1478–1480, ~1529–1530); `tests/test_stage2.py` fake CLI (~335, ~355–358) and `test_the_foreign_environment_is_the_runners` (~2404); `tests/test_verify_lock.py` ENV_ALLOW guard (~1936).

## What is unclear about it

- Whether the swarm's Claude seats (`claude_command`) fall under the decision's "its Claude calls" or only `run_work_model`'s routes — the decision text names no verb set (open for the spec).
- Whether `probe_claude` must see the same environment as the call it probes: it goes through the same `foreign_env` today, so an `ENV_ALLOW` change moves both together, while a route-local change inside `run_work_model` would leave the probe measuring the default profile — a fact, not decided anywhere I found.
- What a passed-through profile loads into a `claude -p` call: the archived measurement implies profile hooks/instructions do load when the directory is passed (`2026-09-30-stage-2-codex-glm/research.md` ~328–331); whether any of them changes behaviour under the runner's argv (`--restricted`, `--safe-mode`, `--strict-mcp-config`, no `--setting-sources`/`--bare`) has not been measured in this repository — open. What the Claude Code docs say about `-p` settings loading from `CLAUDE_CONFIG_DIR` was not read for this research.
- The pass-through is a no-op for a session that does not set `CLAUDE_CONFIG_DIR` (it then runs on `~/.claude` per `tools/claude-code/night.py` ~63–66). The maintainer's profile `~/.claude-mp` is named only in handovers and this change's own files; nothing in `scripts/` or `tools/` names it (grep — "not there" in code, "there" in journal prose).

## Which files a change would have to touch

`scripts/stage2.py` (`ENV_ALLOW` ~471 and/or the key-None branch of `run_work_model` ~7717); `scripts/stage2_research_run.py` (`claude_command` env ~1069, if the swarm seats follow); `scripts/stage2_availability.py` (`probe_claude` only via `ENV_ALLOW`; a separate edit only if probe and call are meant to differ); `tests/test_stage2.py` (the environment test ~2404, assertions on the fake claude's recorded env/`config_listing`); `tests/test_verify_lock.py` guard stays as the existing `ENV_ALLOW` constraint; `docs/WORKFLOW.md` (the two sentences at ~1478–1480 and ~1529–1530).

## Neighbouring artifacts read

`plans/changes/archive/2026-09-30-stage-2-codex-glm/` (spec.md and research.md — origin of the allow-list and the empty-`CLAUDE_CONFIG_DIR` GLM isolation); `plans/changes/archive/2026-10-07-stage2-mimo/research.md` (~459, ~624 — `CLAUDE_CONFIG_DIR` context; its spec.md exists, not read); `plans/specs/implementation-verification/spec.md` (searched for foreign-env content — none found, only runner-owned verify variables at ~66; not a content neighbour); the two handovers named above.

## What a passed-through profile loads under the runner's flags (measured by the orchestrator, 2026-12-08)

The maintainer's answer to loop row L1-8 (2026-12-06): runner calls get only the caller profile's login, not its instructions, settings and hooks; first measure whether Claude Code allows that. Measured on 2026-12-08 with Claude Code 2.1.336, model `claude-haiku-5-5`, no tools, an environment of `HOME`, `PATH`, `USER` and `CLAUDE_CONFIG_DIR` only, output format `stream-json` with hook events.

The runner's three Claude calls — the work call in `scripts/stage2.py`, the research seat in `scripts/stage2_research_run.py`, the availability probe in `scripts/stage2_availability.py` — all carry `--restricted --safe-mode --strict-mcp-config` already. Claude Code's own help describes `--restricted` as ignoring user, project and local settings files and `--safe-mode` as starting with all customizations disabled, CLAUDE.md, skills, plugins, hooks and custom agents among them, while authentication keeps working.

| Run | Profile, directory | Flags | Call | Hooks started | Instruction file in context | Skills / agents at start |
|---|---|---|---|---|---|---|
| A2 | the caller's logged-in profile, inside this repository | none of the three | exit 0 | `SessionStart` | yes — the model quoted the first heading of the maintainer's personal instructions | 31 / 15 |
| B2 | same | `--restricted --safe-mode --strict-mcp-config --permission-prompts none` | exit 0 | none | no — the model answered `NONE` | 18 / 5 |
| A | default profile (hooks in its settings), empty directory outside the home | none of the three | authentication failed, the profile's login had expired | `SessionStart` twice, `UserPromptSubmit` twice | not read (no answer) | 26 / 6 |
| B | same | the runner's flags | authentication failed likewise | none | not read | 18 / 4 |

Result: with the flags the runner already passes, the profile contributes its login and nothing else that was measured — no hook started, no instruction file reached the model, and only the built-in skills and agents remained. Row L1-8's statement that instructions, settings and hooks load into every runner call was a reading of the code, not a measurement, and is not reproduced. Option B of the maintainer's answer holds as the code stands; option C (back to the default profile) is not needed.

Not measured: an instruction file lying inside the profile directory itself (neither profile used here has one in a logged-in state), and settings keys other than hooks, such as `model` or `env` in the profile's `settings.json`; for both only the help text above speaks.

