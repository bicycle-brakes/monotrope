---
title: "Plan — hooks-registered"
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
tags: [plan, hooks]
---

# Plan — hooks-registered

```text
For you: verification reports unregistered hooks and registrations with broken targets.
Done when: the check passes on the repository and fails on planted faults, and the rule is raised.
Appetite: 4 hours for phase 4, including repairs; stop at the limit.
Not now: hook behavior, host installation state and a general overdue-valve gate.
Pre-mortem: suppose it failed: most likely because a registration form is silently overlooked.
Starts unless you say stop.
```

## Steps and files

1. Create `tests/test_hooks_registered.py` with `test_every_hook_script_here_is_registered` and fixture-based mutation tests. Read `.claude/settings.json`, `.agents/hooks.json`, `.codex/hooks.json` and `tools/claude-code/settings.json`; resolve the existing project-root, relative, installed-source and wrapper commands without executing them. Discover hook entry points independently of registrations, treat conventional `.beads/hooks/` names as Git registrations and `session-scan.sh` as a helper, and reject unknown registration forms instead of silently skipping them. Check readable targets and interpreter availability or direct executability; do not require the execute bit on a script invoked by `bash` or `python3`. Cover template and skeleton fixtures even when absent in the tree.
2. Update `scripts/ramp_valves.py` to remove only the `hooks-registered-tests` active valve after its enforcer exists; preserve unrelated valves.
3. After the accepted implementation attempt, the orchestrator alone updates the human-decided `docs/governance/regelwerk.md`: raise the hook-registration rule from level 2 to 4, name the new test, and record the change in its version history. This is the rule raise already specified by the interview skip; the implement attempt must not edit this held path.
4. Update `scripts/kit/probe.py`: add the repository-specific enforcer to `REIST_NICHT` because its pinned inventory cannot travel in the kit, and raise `DECKEL` by one (45 to 46, after PR #485 took 44 to 45) to account for that exemption.
5. Run `python3 -m pytest tests/test_hooks_registered.py tests/test_ramp_valves.py -q`, then run `python3 scripts/jobs.py start -- make verify` and inspect the detached job result. The full verification also checks the rule set and its gates.

Do not change hook registrations, user settings, hook behavior, other valves, templates or skeletons. `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` is absent; adding a general overdue-valve gate is outside this bounded change.

Explore fallback: Stage 1, Claude Haiku 5.5 (`claude-haiku-5-5`), because GLM Flash explore failed on 2026-11-29.

## Criterion ledger

- 1: tests/test_hooks_registered.py::test_every_hook_script_here_is_registered — an unregistered hook passes.
- 1: tests/test_hooks_registered.py::test_unregistered_hook_fails — a planted unregistered hook passes.
- 2: tests/test_hooks_registered.py::test_broken_target_fails — a missing, unreadable or non-runnable target passes.
- 3: tests/test_hooks_registered.py::test_registration_forms_are_checked — a fault in any supported registration form passes.
- 4: tests/test_hooks_registered.py::test_helper_needs_no_registration — the session scan helper is reported.
- 5: tests/test_hooks_registered.py::test_template_and_skeleton_faults_fail — a planted unregistered hook or missing target passes.
- 6: tests/test_hooks_registered.py::test_rule_is_raised_and_valve_closed — the rule or active valve still names the ramp; `scripts/kit/probe.py` exempts the repository-specific enforcer in `REIST_NICHT` and raises `DECKEL` by one (45 to 46 after PR #485 took 44 to 45) because the pinned inventory cannot travel with the kit.

## Runner route — 2026-11-29

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Runner route — 2026-11-30

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-11-29 21:59:34–22:01:41 UTC, 127 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-29 22:21:53–22:43:52 UTC, 1319 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-11-29 22:44:10–22:52:56 UTC, 526 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-11-29 22:53:11–22:55:04 UTC, 113 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-11-30 18:11:03–18:16:04 UTC, 301 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_hooks_registered.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-11-30 18:26:43–18:30:35 UTC, 232 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_hooks_registered.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-11-30 21:08:50–21:11:31 UTC, 161 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-11-30 21:11:46–21:19:09 UTC, 443 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-11-30 21:19:29–21:25:58 UTC, 389 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-11-30 21:29:27–21:38:22 UTC, 536 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-11-30 21:38:38–21:45:44 UTC, 426 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_hooks_registered.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
