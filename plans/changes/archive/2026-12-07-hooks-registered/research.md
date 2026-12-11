---
title: "Research — hooks-registered"
status: accepted
implementation_status: done
date: 2026-11-29
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-5ane.24
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-29", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# hooks registered — Research

## Topic (bead coding-harness-5ane.24)

Class: bounded. Ramp valve 'hooks-registered-tests' (scripts/ramp_valves.py), rule RB-H4 in docs/governance/regelwerk.md; maintainer 2026-11-25 (bead coding-harness-5ane.1): build the enforcer in the 72-hour run; the valve was re-dated to 2026-12-31 meanwhile. Write tests/test_hooks_registered.py::test_every_hook_script_here_is_registered so that it holds today and fails on a planted fault; then the valve is due and the rule is raised in the rule set (tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open).

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

Stage-2 call, 2026-11-29: explore · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-haiku-5-5 · reason GLM Flash explore failed on 2026-11-29; stage-1 fallback · leak check clean over 1325 files, 6224 commits, 12 rules.

## Runner exploration — 2026-11-29

## Research: hooks-registered (phase 1)

All paths are relative to this worktree. Nothing outside the worktree and its git directory was read. The change's own `research.md` is a skeleton, so these facts are new.

### What exists today

**The rule and its valve**
- `docs/governance/regelwerk.md`, section H, rule **RB-H4**: every hook script is registered, and every registration points to a runnable script, bidirectionally, including in template and skeleton. Stufe 2, enforcer `Ramp:hooks-registered-tests`.
- `scripts/ramp_valves.py`, valve table, entry `hooks-registered-tests`: enforcer `tests/test_hooks_registered.py::test_every_hook_script_here_is_registered`, date `2026-12-31`. A comment on the entry records the re-date from 2026-11-30 on 2026-11-25 (bead coding-harness-5ane.1).
- `scripts/ramp_valves.py`, `_enforcer_exists(ref)`: its docstring says it checks whether the named test function really exists. I read only the docstring, not the body.

**Registrations in JSON**
- `.claude/settings.json`: PreToolUse (matcher `Bash|.*merge_pull_request`) runs `scripts/agent_policy_hooks.py claude-code`. SessionStart runs `tools/claude-code/hooks/beads-start.sh`.
- `tools/claude-code/settings.json`: SessionStart runs `handover.sh start` and `parallel-sessions.sh start`. UserPromptSubmit runs `recap.sh prompt` and `parallel-sessions.sh prompt`. Stop runs `recap.sh stop`. These commands point to `~/.claude/hooks/`, not to the worktree. The repository sources are `tools/claude-code/hooks/*`, which the installer copies. I did not read `tools/claude-code/install.sh`.
- `.agents/hooks.json`: a top-level block `coding-harness-start` with SessionStart runs `./hooks/session-start.sh`, which resolves to `.agents/hooks/session-start.sh`. This block has no nested `hooks` array, unlike the others. A `hooks` block has PreToolUse (matcher `run_command|.*merge_pull_request`) running `scripts/agent_policy_hooks.py antigravity`.
- `.codex/hooks.json`: PostCompact, PreCompact, SessionStart and UserPromptSubmit run `"$(git rev-parse --show-toplevel)"/tools/bd codex-hook <Event>`. The target is a subcommand of the `tools/bd` wrapper, not a script file of its own.

**Hook scripts on disk**
- `.agents/hooks/session-start.sh`
- `tools/claude-code/hooks/`: `beads-start.sh`, `handover.sh`, `parallel-sessions.sh`, `recap.sh`, `session-scan.sh`
- `scripts/agent_policy_hooks.py`: a thin adapter for Claude Code and Antigravity. The description is in the `scripts/kit/manifest.yaml` entry for that file.
- `.beads/hooks/`: `post-checkout`, `post-merge`, `pre-commit`, `pre-push`, `prepare-commit-msg`. These are git hooks. I found no JSON registration for them. How git is pointed at this directory was not read.

**Script-to-script call.** `tools/claude-code/hooks/beads-start.sh` runs `session-scan.sh` from its own directory. `tests/test_beads_start.py` calls `session-scan.sh` directly. No JSON registration of `session-scan.sh` exists in the repository.

**Template and skeleton.** `templates/` holds Markdown and YAML files (`adr.md`, `spec.md`, `design.md`, `findings.md`, `handover.md`, `gate-record.yaml`, `repo-settings.md`, and others). It contains no hook scripts and no hook registrations. In `scripts/kit/manifest.yaml`, the hook-related entries are `scripts/agent_policy_hooks.py` and the tracker pin, whose text names the git hooks. A glob for `templates/**` and `skeleton/**` found no skeleton directory. I did not read the manifest in full.

**Tests**
- `tests/test_hooks_registered.py`: not found.
- `tests/test_hook_behaviour.py`: named by valve `hook-behaviour-tests` (RB-H1/H2/H3). Not found.
- `tests/test_ramp_valves.py`: contains one function, `test_the_valve_list_is_not_empty`. It does not contain `test_no_valve_is_due_and_still_open`.
- `tests/test_regelwerk.py` exists. I did not read it.

**The change's own files**
- `plans/changes/hooks-registered/research.md`: skeleton with the topic section and a stage-2 log line. It has no `neighbours:` header.
- `plans/changes/hooks-registered/decisions.md`: records the phase-1a skip, bounded change, bead coding-harness-5ane.24.

### What is unclear

1. **The "due" check is not in the tree.** `scripts/ramp_valves.py` and `docs/governance/regelwerk.md` both say `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` demands that the rule be raised once its enforcer exists. That function is not in `tests/test_ramp_valves.py`. I did not check whether another file holds the same logic under another name.
2. **"Runnable" is not defined.** The rule does not say whether it means the file exists, is executable, or runs successfully. I did not check file modes.
3. **Targets outside the worktree.** `tools/claude-code/settings.json` points to `~/.claude/hooks/`. Whether a repository test can resolve those paths depends on the installer, which I did not read.
4. **Non-file targets.** Entries in `.codex/hooks.json` target `tools/bd codex-hook <Event>`. Whether the enforcer should treat that as a script path is not stated.
5. **Helper scripts.** `session-scan.sh` is called by `beads-start.sh` and is not registered itself. The rule text does not say whether such helpers count as "hook scripts".
6. **Two shapes in `.agents/hooks.json`.** The `coding-harness-start` block has a different structure from the `hooks` block.
7. **Template and skeleton.** The rule names "Vorlage und Skelett", but no matching path exists in the repository. I found no hook files under `templates/`.
8. **Stale text.** `plans/changes/archive/2026-09-20-2ee-triage/research.md` says the hooks live in `.claude/hooks`. That directory does not exist in this worktree, although `.claude/settings.json` does. I did not establish when this changed.
9. **Git hooks wiring.** I did not read how `.beads/hooks/*` is connected to git.
10. **Not read:** the body of `_enforcer_exists`, `tests/test_regelwerk.py`, `tools/claude-code/install.sh`, and `scripts/kit/manifest.yaml` in full.

### Neighbours (for the `neighbours:` header)
- `plans/changes/agent-policy-list/spec.md`: an active change. Its requirement 13 says that when generated hook registrations differ in command, matcher or timeout from the policy-module source, repository verification fails. I read only the matching lines.
- `plans/changes/archive/2026-09-20-2ee-triage/research.md`: the origin of RB-H1 to RB-H4 valves.
- `plans/changes/worktree-setup-hook/spec.md` and `plans/changes/worktree-setup-hook-race/spec.md`: hook-related changes listed in `plans/INDEX.md`. I did not open their content.

The phase prompt requires a `neighbours:` header in `research.md`. The file does not have one yet, and the runner adds neighbours the finders suggest.

### Searches that found nothing
- In `plans/`, a search for "hook registered" and variants found no living spec. Only `plans/specs/implementation-verification/spec.md` exists under `plans/specs/`, and it did not match. I did not run a broader search for "hook" in that file.

### Files a change would have to touch (from the repository's own references)
- `tests/test_hooks_registered.py`: to be created, named by the valve and by `decisions.md`.
- `scripts/ramp_valves.py`: the valve entry already exists.
- `docs/governance/regelwerk.md`: RB-H4 is at Stufe 2 with its enforcer reference. The repository does not say what "raised" changes in this file.
- Registration files the test would read: `.claude/settings.json`, `tools/claude-code/settings.json`, `.agents/hooks.json`, `.codex/hooks.json`.
- Hook sources the test would check: `.agents/hooks/session-start.sh`, `tools/claude-code/hooks/*.sh`, `scripts/agent_policy_hooks.py`, and possibly `.beads/hooks/*`.
- `tests/test_ramp_valves.py`: the file the comments name as holding the raise check, which does not contain it.
