---
title: "Plan — guard-no-silencer"
status: draft
implementation_status: none
date: 2026-11-30
last_reviewed: 2026-12-03
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-5ane.23
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-03"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, hooks]
---

# Plan — guard-no-silencer

```text
For you: Silenced guards and invalid tool matchers become blocking checks; the fail-closed rule stays deferred.
Done when: the checks pass on the current tree and reject planted faults, with the rule update proposed for your decision.
Appetite: 4 hours for phase 4, including repairs; stop at the limit.
Not now: changing guard protocols, registrations, report-script redirects or fail-closed behavior.
Pre-mortem: suppose it failed: most likely because a check misses a silencer or matcher variant.
Starts unless you say stop.
```

## Steps and files

1. Create `tests/test_hook_behaviour.py` with the exact top-level silencer test, shared checks of all guard and report surfaces in the spec, and matcher/parser checks. Fail on missing or unreadable surfaces; exercise every listed silencer on each applicable surface, including `.codex/hooks.json` and `statusLine.command`, and rogue registrations, reordered or widened matchers, omitted tools, argument matchers and shell `grep` faults using temporary copies and the same helpers as the live checks.
2. Change `scripts/ramp_valves.py`: retain `hook-behaviour-tests`, point it to `tests/test_hook_behaviour.py::test_guards_fail_closed_with_exit_2_on_missing_interpreter_or_unreadable_input`, retain the 2026-12-31 deadline, set its description to `RB-H2: guards fail closed on unreadable input or missing interpreter (RB-H1/RB-H3 enforced by coding-harness-5ane.23)`, add a dated comment naming this bead and `coding-harness-2l9y`, remove the stale due-check test comment and correct the module docstring’s false due-check claim. Do not define the deferred test.
3. The orchestrator prepares the exact proposed `docs/governance/regelwerk.md` diff in the decision pull request: raise RB-H1 and RB-H3 to level 4 naming their actual tests, leave RB-H2 at level 2 on `Ramp:hook-behaviour-tests`, preserve escaped pipes, bump the major version from the version current at the edit and supply the required impact entry. This human-decided file is not edited by the implementation attempt or automation; the maintainer applies the proposed edit on this same decision pull request before merge, with title `decide(regelwerk): …`, label `decision` and the decision template.
4. Leave `.claude/settings.json`, `.agents/hooks.json`, `.codex/hooks.json`, `tools/claude-code/settings.json`, `scripts/agent_policy_hooks.py`, `scripts/agent_policy.py`, `scripts/merge_guard.py`, `scripts/omnigent_policy.py`, `tests/test_ramp_valves.py`, report scripts and other valves unchanged. The first three are held paths and are read only; `tools/claude-code/settings.json` is not a held path.
5. Run `python3 -m pytest tests/test_hook_behaviour.py tests/test_regelwerk.py tests/test_gate_machinery.py -q`, then `python3 scripts/jobs.py start -- env -u HARNESS_JOB_RECORD make verify` and inspect the job result. Record the fixture fault evidence and phase-6 reviewed commit in the pull request.

## Criterion ledger

- 1: tests/test_hook_behaviour.py::test_no_guard_is_registered_with_a_silencer — clean surfaces fail.
- 2: tests/test_hook_behaviour.py::test_planted_guard_silencers_are_rejected — a planted guard silencer passes.
- 3: tests/test_hook_behaviour.py::test_planted_report_silencers_are_rejected — a planted report registration silencer passes.
- 4: tests/test_hook_behaviour.py::test_guard_matchers_cover_tools_without_arguments — a reordered, widened, omitted-tool or argument matcher passes.
- 5: tests/test_hook_behaviour.py::test_guard_commands_delegate_argument_filtering — shell grep or missing parser delegation passes.
- 6: tests/test_hook_behaviour.py::test_hook_valve_defers_fail_closed_rule — the target, deadline or description differs, or the silencer test makes the valve due.
- 7: tests/test_gate_machinery.py::test_the_ramp_valve_gate_goes_red_when_a_valve_is_due — a due valve passes; review also checks the stale comment and module docstring are corrected.
- 8: not a test — phase-6 review compares the decision pull request's exact proposed rule diff with the spec; an unmeasured or omitted rule refutes it.
- 9: not a test — phase-6 review checks the proposed version and impact entry against the spec; a missing or inconsistent impact refutes it.

## Time used

2026-11-30 01:47:49–01:49:42 UTC, 113 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-03 07:28:59–07:31:14 UTC, 135 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-03 19:10:45–19:12:43 UTC, 119 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-03 20:54:23–21:10:21 UTC, 958 s — implement · attempt 1 · route flash · model glm-5.3-flash · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_agents.py`, `tests/test_findings_per_model.py`, `tests/test_gate_machinery.py`, `tests/test_hook_behaviour.py`, `tests/test_ramp_valves.py`, `tests/test_regelwerk.py`, `tests/test_venv_guard.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ramp-valves` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-03 21:37:39–22:13:03 UTC, 2124 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_agents.py`, `tests/test_findings_per_model.py`, `tests/test_gate_machinery.py`, `tests/test_hook_behaviour.py`, `tests/test_ramp_valves.py`, `tests/test_regelwerk.py`, `tests/test_venv_guard.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ramp-valves` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-03 22:26:36–22:27:55 UTC, 78 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_hook_behaviour.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-03 22:55:04–23:01:12 UTC, 368 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_hook_behaviour.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-03 23:44:41–23:53:44 UTC, 544 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_hook_behaviour.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-04 13:23:47–13:31:50 UTC, 483 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_hook_behaviour.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
