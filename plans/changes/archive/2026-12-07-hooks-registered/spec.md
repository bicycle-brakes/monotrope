---
title: "Spec — hooks-registered"
status: accepted
implementation_status: done
date: 2026-11-29
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-5ane.24
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-29"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, hooks]
class: bounded
appetite: 4
adr_files: []
---

# Spec — hooks-registered

Repository verification catches missing hook registrations and broken hook targets (bead coding-harness-5ane.24). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `ff58329c`, the rule requiring hooks and registrations to agree has no named enforcer. Research found four different registration files, a helper in a hook directory, installed copies and Git hooks; a simple directory-to-JSON comparison would misclassify these. The rule's ramp valve remains open, and the documented general due-valve test is absent.

## Terms

**Hook location:** a fixed list the test names (S-2): every tracked regular file directly in `.agents/hooks/`, `tools/claude-code/hooks/` and `.beads/hooks/`, plus the two single files `scripts/agent_policy_hooks.py` and `tools/claude-code/statusline.sh`. No other path of `scripts/` is a hook location. A skeleton path does not exist in this repository; the kit export of `scripts/kit/manifest.yaml` is not a hook location of this check, and an instance registers the exported hook script itself (S-14 reading A).

**Registration file:** `.claude/settings.json`, `tools/claude-code/settings.json` (its `hooks` and its `statusLine` key), `.agents/hooks.json` and `.codex/hooks.json`; for Git, the tracked directory `.beads/hooks/`, where a file whose name is a Git hook name is its own registration (S-4 reading B). The value of `git config core.hooksPath` is host state and is not read.

**Registration entry:** every JSON object at any depth of a registration file that carries a `command` key, `statusLine` of either settings file included; its event is the nearest enclosing key that names a hook event (or `statusLine`). An object inside a `hooks` array without a `command` key fails the check and is named (S-12).

**Registration inventory:** a list in the test, pinned to the repository as of this change, of every registration as the triple (registration file, event or Git hook name, target path), compared as a multiset: a second entry with an existing triple counts as an added registration (S-13 reading B). Today it holds the two entries of `.claude/settings.json`, the six of `tools/claude-code/settings.json` (statusLine included), the two of `.agents/hooks.json`, the four Codex events, and the five Git hook names (S-6, S-7).

**Declared helper:** a hook-location file listed in the test as a helper; today only `tools/claude-code/hooks/session-scan.sh`. A helper needs no registration, but at least one registered target must name its file name, and a listed helper that is missing, untracked or not tracked with mode 100755 fails the check and is named (S-1, S-3, S-18).

## Acceptance criteria

1. When the check measures the repository, every hook-location file is either the target of at least one registration or a declared helper.
   *Refuted by:* a planted file in one of the hook locations, neither registered nor declared a helper, passing the check; or a declared helper whose file name no registered target contains passing the check.
2. When the check reads a registration command, it matches it against these forms and resolves the target relative to the repository root: `bash "$CLAUDE_PROJECT_DIR/<path>"` and `python3 "$CLAUDE_PROJECT_DIR/<path>"` (interpreter form: the target must be readable); `~/.claude/<path>` (installed form: `<path>` must be in the `files` list of `tools/claude-code/install.sh` and `tools/claude-code/<path>` must exist and be tracked with mode 100755); `./hooks/<name>` in `.agents/hooks.json` (relative to `.agents/`, mode 100755); `cd .. && ${HARNESS_PYTHON:-…} <path>` (interpreter form, readable); `"$(git rev-parse --show-toplevel)"/tools/bd codex-hook <Event>` (the Codex wrapper: `tools/bd` tracked with mode 100755 and the event equal to the registration's event); and a Git hook name in `.beads/hooks/` (mode 100755). After the target (or after `<Event>` for the Codex form) a command may carry only zero or more plain argument words, each matching `[A-Za-z0-9_-]+`; the Antigravity prefix `cd .. && ${HARNESS_PYTHON:-…}` is a fixed literal of its form. Any other trailing text — `&&`, `;`, `|`, a redirection, a second program — makes the command an unknown form. A registration that matches none of these forms fails the check and is named; it is never skipped (S-5 reading B, S-8, S-17).
   *Refuted by:* a missing, unreadable or non-executable target in any one form passing the check; an installed-form target left out of the installer's `files` list passing; or a registration in an unknown form passing.
3. When the check compares the registrations it read with the registration inventory, any registration added, removed or changed in its target fails the check and names the triple; the inventory moves only with the registration in the same change.
   *Refuted by:* removing one Claude Code, Antigravity, Codex or Git registration (for example the Codex `PreCompact` entry, the Claude Code `PreToolUse` entry of `scripts/agent_policy_hooks.py`, or the file `.beads/hooks/pre-push`) passing the check.
4. When `tools/claude-code/hooks/session-scan.sh` is measured, it is not reported as unregistered, because it is a declared helper whose name `beads-start.sh` and `parallel-sessions.sh` contain.
   *Refuted by:* the session scan helper being reported as an unregistered hook.
5. When the check runs, it takes the repository root, the registration inventory and the helper list as parameters, and every failure names its file, triple or command; the real-repository test passes the pinned inventory and helper list, and each planted-fault test builds a fixture tree with its own inventory and helper list and asserts the named failure of its planted fault (S-16). On the real repository it also walks `templates/`: a file there named `hooks.json`, a `settings.json` with a `hooks` key, or any file under a directory named `hooks` fails the check as an unchecked hook location. At commit `ff58329c` there is none (S-9).
   *Refuted by:* a planted unregistered script or missing target in a fixture passing the check, or a planted `templates/x/hooks.json` passing it.
6. When the enforcer exists and its planted-fault tests pass, `tests/test_hooks_registered.py::test_every_hook_script_here_is_registered` runs the whole check (criteria 1, 2, 3 and 5) on the real repository; row RB-H4 of `docs/governance/regelwerk.md` stands at level 4 (blocking, as the earlier raises of RB-A1 and RB-M6) and names that test as its enforcer instead of `Ramp:hooks-registered-tests`, and the valve `hooks-registered-tests` leaves the active list of `scripts/ramp_valves.py` with a dated closing comment like the closed valves there (S-10, S-11 reading B). The rule set's `version:` rises to 9.0.0 (8.0.0 went to RB-A4, PR #485, merged first), and its change history gains an entry for 9.0.0 in the §4 form with the four lines **Geändert** (RB-H4 from level 2 to 4), **Tests** (`tests/test_hooks_registered.py` added), **Agents/Hooks/Templates** (no hook changed) and **lakeswitch-ai** (LakeSwitch adds the same check for its own hook locations) (S-15).
   *Refuted by:* the named test checking only one direction; the row naming the ramp, standing at a level other than 4, or naming a test that does not exist; the valve still in the active list; or the version unchanged or the 8.0.0 history entry missing one of the four lines.

## Non-goals

Hook behavior, matcher correctness, host installation state, and executing hooks with real side effects are outside this change. A general overdue-valve enforcement mechanism is separate work.

## Protected areas

User settings and customer instances are outside the repository boundary. The rule set is human-decided and its prescribed edit belongs to the orchestrator.

## Definition of Done

- `make verify` green, including planted-fault checks.
- The rule set and valve list move with the enforcer in the same pull request.
- Protected areas remain untouched except for the orchestrator's prescribed rule-set edit; non-goals remain unbuilt.
- The pull request closes bead `coding-harness-5ane.24`; its last commit carries `Closes-Bead: coding-harness-5ane.24`.
- Special runs: none.

## Open decisions

[DETAIL] Runnable means a readable target for an interpreter form, or a target tracked with mode 100755 for a direct invocation; the check never executes a hook and does not test that an interpreter is installed.

[DETAIL] The registration inventory is pinned on purpose: removing a registration is a deliberate change that moves the inventory in the same pull request, which is what lets criterion 3 go red (S-7).

None open.
