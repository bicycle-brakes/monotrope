---
title: "Decisions — guard-no-silencer"
category: decisions
status: accepted
implementation_status: done
date: 2026-11-30
created: 2026-11-30
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-5ane.23
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-30", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, gates]
---

# Decisions — guard-no-silencer

Phase-1a record for `guard-no-silencer` (bead `coding-harness-5ane.23`).

## SKIP · interview

status: skipped
reason: "Bounded enforcer the bead fully specifies, run autonomously under the bounded standing grant (2026-11-25) and the maintainer's 2026-11-25 order to build the audit-437 enforcers (bead coding-harness-5ane.1): tests/test_hook_behaviour.py::test_no_guard_is_registered_with_a_silencer holds today and fails on a planted fault, then the ramp valve 'hook-behaviour-tests' is due and rules RB-H1/H2/H3 are raised. Follow-up question Q-1 was answered by the maintainer on 2026-12-02."

## Q-1 · Split hook-behaviour-tests valve for RB-H1 and RB-H3 while deferring RB-H2 (Option 1)

asked: 2026-12-02
answer: "Option 1 — split ramp valve hook-behaviour-tests: raise RB-H1 (no silencer) and RB-H3 (matcher) now with tests/test_hook_behaviour.py::test_no_guard_is_registered_with_a_silencer (and matcher/parser enforcement); move RB-H2 (fail-closed exit 2 vs JSON deny + missing-interpreter exit 127) behind its own dated ramp valve + follow-up bead (coding-harness-2l9y, deadline 2026-12-31)."
answered_by: maintainer
status: answered
context: |
  Topic: Whether to raise all three rules RB-H1..H3 together or split `hook-behaviour-tests` after Round-1 spec review (`S-1`, `S-2`, `S-3`) found that Claude Code returns JSON `permissionDecision: deny` with exit 0 and neither host handles missing interpreters with exit 2.
  Intention: Land the RB-H1 silencer and RB-H3 matcher/parser enforcers without weakening RB-H2 or modifying host adapter protocols outside this bounded bead.
  Today: `docs/governance/regelwerk.md` (human-decided) lists RB-H1, RB-H2, and RB-H3 at level 2 naming `Ramp:hook-behaviour-tests`, pointing to `tests/test_hook_behaviour.py::test_no_guard_is_registered_with_a_silencer` (`deadline: 2026-12-31`).
  Repository change: Implement `tests/test_hook_behaviour.py` enforcing RB-H1 (`test_no_guard_is_registered_with_a_silencer` + planted faults + report-hook registration checks) and RB-H3 (tool-name matchers and parser filtering without shell `grep`). Re-point `REGEL_VENTILE["hook-behaviour-tests"]` in `scripts/ramp_valves.py` to the deferred RB-H2 test `tests/test_hook_behaviour.py::test_guards_fail_closed_with_exit_2_on_missing_interpreter_or_unreadable_input` (tracked in `coding-harness-2l9y`, deadline `2026-12-31`, with dated comment noting RB-H1/RB-H3 enforcement). Leave `docs/governance/regelwerk.md`, `.claude/settings.json`, `.agents/hooks.json`, and `scripts/agent_policy*.py` untouched by automation, and propose the exact `docs/governance/regelwerk.md` RB-H1/RB-H3 level-4 + RB-H2 `Ramp:hook-behaviour-tests` update (plus major version raise and §4 impact entry) in the Decision PR body for the maintainer.
  Architecture change: None; Claude Code JSON protocol and interpreter invocation stay unchanged until `coding-harness-2l9y`.

In the context of `RB-H2` differing from the existing Claude Code JSON-deny protocol and missing-interpreter shell behavior, facing a choice between holding back RB-H1/RB-H3 or changing host adapters mid-change, we decided on Option 1 (enforce RB-H1 and RB-H3 now via `tests/test_hook_behaviour.py`, re-point `hook-behaviour-tests` to the deferred RB-H2 test under `coding-harness-2l9y` until `2026-12-31`, and propose the `docs/governance/regelwerk.md` edit in the Decision PR), to achieve immediate blocking checks for silencers and matchers without manufacturing fake RB-H2 coverage, accepting that fail-closed exit-2 and missing-interpreter enforcement wait for `coding-harness-2l9y`. — 2026-12-02

## Orchestrator `[DETAIL]` resolutions for Round-1 Spec Review (S-1..S-8)

- **[DETAIL] S-1 / S-2 / S-3 (RB-H2 deferred & valve choreography without editing `human-decided` `regelwerk.md` before merge):** Resolved by Q-1 Option 1 (`coding-harness-2l9y`). Remove RB-H2 exit-2 / missing-interpreter assertions from the deliverable scope of `5ane.23` and note existing `tests/test_agent_policy.py` behavior as background only. Because `docs/governance/regelwerk.md` is `human-decided` and untouched until the maintainer applies the proposed diff in the Decision PR, `tests/test_regelwerk.py::test_every_named_ramp_exists_and_no_valve_is_orphaned` requires `"hook-behaviour-tests"` to remain in `REGEL_VENTILE`; re-pointing `"hook-behaviour-tests"` in `scripts/ramp_valves.py` to `"tests/test_hook_behaviour.py::test_guards_fail_closed_with_exit_2_on_missing_interpreter_or_unreadable_input"` (deadline `"2026-12-31"`, bead `coding-harness-2l9y`) keeps both `ramp-valves` and `test_regelwerk.py` green while recording RB-H1/RB-H3 coverage.
- **[DETAIL] S-4 (RB-H3 applicable tools & matcher shape):** Scope RB-H3 matcher checking to the registered PreToolUse policy guard matchers in `.claude/settings.json` (`Bash|.*merge_pull_request`) and `.agents/hooks.json` (`run_command|.*merge_pull_request`) against the registered shell & merge tool names they guard (`Bash` / `run_command` and `*merge_pull_request` tool-name union patterns without argument regexes), verify the guard command delegates argument inspection to the Python parser (`scripts/agent_policy_hooks.py` / `scripts/agent_policy.py`) without shell `grep`, and reject planted argument-dependent matchers, omitted shell/merge tool names, or shell `grep` commands in temporary test fixtures. Omnigent MCP tools use static `permissions.deny`/`ask` rules and adding new hooks remains a Non-goal.
- **[DETAIL] S-5 (RB-H1 report-hook registration scope & silencer patterns):** Inspect report-hook registration `command` strings across `.claude/settings.json` (`SessionStart`), `.agents/hooks.json` (`coding-harness-start.SessionStart`), and `tools/claude-code/settings.json` (`SessionStart`, `UserPromptSubmit`, `Stop`) separately from defensive redirects inside `.sh` scripts. Reject `|| true`, `2>/dev/null`, and direct whitespace/shell suppression variants (`2> /dev/null`, `>/dev/null`, `&>/dev/null`, `||true`, `|| :`, `; exit 0`) in registration commands while keeping report-script internals untouched.
- **[DETAIL] S-6 (invoked guard script & imported policy modules):** `test_no_guard_is_registered_with_a_silencer` inspects the registered guard commands AND both `scripts/agent_policy_hooks.py` and its policy modules (`scripts/agent_policy.py`, `scripts/merge_guard.py`, `scripts/omnigent_policy.py`) via the shared checker helper in `tests/test_hook_behaviour.py`, matching both exact patterns and spacing variants in shell strings/subprocesses.
- **[DETAIL] S-7 (nonexistent `test_no_valve_is_due_and_still_open` reference):** Drop stale references to `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` (never present in tree) and keep `tests/test_ramp_valves.py` unchanged; active valve checks are `scripts/ramp_valves.py` (`ramp-valves` gate) and `tests/test_regelwerk.py`.
- **[DETAIL] S-8 (planted-fault demonstration form):** Demonstrate planted silencer and matcher faults in `tests/test_hook_behaviour.py` against temporary fixture copies calling the exact same checker helpers used on the live repository (and optionally `STAGE2_PLANT_FAULT=1`), never editing held `.claude/settings.json` or `.agents/hooks.json`.

## Orchestrator `[DETAIL]` resolutions for Round-2 Spec Review (S-9..S-15, 2026-12-03, final draft)

- **[DETAIL] S-9 (report-hook registration scope includes `.codex/hooks.json` and `statusLine`):** Widen report-hook registration checks to cover all tracked hook hosts: `.claude/settings.json` (`SessionStart`), `.agents/hooks.json` (`SessionStart`), `.codex/hooks.json` (`SessionStart`, `UserPromptSubmit`, `PreCompact`, `PostCompact`), and `tools/claude-code/settings.json` (`SessionStart`, `UserPromptSubmit`, `Stop`, and `statusLine.command`). This leaves zero unmeasured report-hook clauses for RB-H1.
- **[DETAIL] S-10 (definition of "Guard" in PreToolUse checks):** Reading A — every `PreToolUse` hook registration in `.claude/settings.json` and `.agents/hooks.json` is treated as a guard and checked for silencers, parser delegation (`scripts/agent_policy_hooks.py`), and absence of shell `grep`. A planted rogue `PreToolUse` group without parser delegation therefore fails AC5 cleanly.
- **[DETAIL] S-11 (RB-H3 matcher shape and rejection criteria):** Reading A — each host's PreToolUse matcher must equal its exact tool-name union string (`Bash|.*merge_pull_request` for `.claude/settings.json`, `run_command|.*merge_pull_request` for `.agents/hooks.json`), and the checker explicitly rejects argument-syntax matchers (e.g. `Bash(git push*)`, parentheses, whitespace), widened/reordered matchers, or matchers omitting the shell tool or `.*merge_pull_request`.
- **[DETAIL] S-12 (Decision PR choreography vs untouched `regelwerk.md`):** Reading A — this change's pull request is the Decision PR (`decide(regelwerk): ...`, label `decision`, decision template). Automation leaves `docs/governance/regelwerk.md` untouched on all automated commits (verified before maintainer action) and includes the exact proposed `regelwerk.md` diff in the PR body for the maintainer to apply on this PR before merge; DoD wording distinguishes automated commits from the maintainer's merge-time edit.
- **[DETAIL] S-13 (narrowed `hook-behaviour-tests` valve description):** Narrow the tuple description of `REGEL_VENTILE["hook-behaviour-tests"]` in `scripts/ramp_valves.py` to `"RB-H2: guards fail closed on unreadable input or missing interpreter (RB-H1/RB-H3 enforced by coding-harness-5ane.23)"` with a dated comment naming `coding-harness-5ane.23` and `coding-harness-2l9y`.
- **[DETAIL] S-14 (remove stale comment AND fix stale module docstring):** Reading B — remove the stale `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` comment at `scripts/ramp_valves.py:171-174` AND update the module docstring at `scripts/ramp_valves.py:21-22` so neither claims `tests/test_ramp_valves.py` fails on due valves.
- **[DETAIL] S-15 (closed list of shell suppression patterns, Python `contextlib.suppress` unaffected):** Reading A — match the closed list of shell suppression forms (`|| true`, `||true`, `|| :`, `2>/dev/null`, `2> /dev/null`, `>/dev/null`, `&>/dev/null`, `; exit 0`) in registered hook `command` strings and shell/subprocess invocations in `scripts/agent_policy_hooks.py` and its policy modules (`scripts/agent_policy.py`, `scripts/merge_guard.py`, `scripts/omnigent_policy.py`), ignoring Python comments/docstrings and Python `contextlib.suppress` (so `scripts/omnigent_policy.py:475` passes cleanly).

## Q-2 · Ambiguity S-16

asked: 2026-12-03
answer: "Scan commands, not every string — maintainer answered on 2026-12-03 (AskUserQuestion): scan registered hook command strings, REGISTRATIONS command strings and the arguments of subprocess or os.system calls; comments, docstrings and policy pattern tables are not scanned."
answered_by: maintainer
status: answered
context: |
  Topic: which Python text of the four guard modules is scanned for shell silencers.
  Intention: unblock implement; round 3 was the last allowed spec review.
  Today: none of the four modules calls subprocess or os.system; the REGISTRATIONS commands stand at scripts/agent_policy.py:613 and :623.
  Repository change: tests/test_hook_behaviour.py.
  Architecture change: none.

In the context of guard modules that hold both commands and policy patterns, facing a choice between scanning commands only or every string literal, we decided to scan commands (including REGISTRATIONS), to catch a planted silencer without rejecting policy data, accepting that other string literals are not scanned — 2026-12-03

## Q-3 · Boundary of the silencer test

asked: 2026-12-04
answer: "Forbid it for guard hooks only — maintainer answered on 2026-12-04 (AskUserQuestion, then chat): guard hooks may start no other program and open no inner shell; report hooks keep the search for direct silencers."
answered_by: maintainer
status: answered
context: |
  Topic: which silencer forms the test has to recognize.
  Intention: phase 6 cannot end while the spec promises every form.
  Today: three phase-6 reviews found ever new hidden forms; none of the four guard modules starts a program (measured on 2026-12-04).
  Repository change: spec.md and tests/test_hook_behaviour.py.
  Architecture change: none.

In the context of silencers hidden in strings, facing a choice between recognizing every form and forbidding process starts, we decided to forbid them in guard hooks, to make the check a yes-or-no question, accepting that a guard that later needs a program needs a rule change first — 2026-12-04

- **[DETAIL]** The registered Antigravity command picks its interpreter with `$( … )`. It stays: its exact text is pinned, so nothing can be added to it.
- **[DETAIL]** The maintainer allowed the orchestrator on 2026-12-04 to commit the planned rule-set edit on this branch. The wording of RB-H1 follows Q-3; the merge stays the maintainer's decision.
