---
title: "Plan — guard-no-silencer"
status: draft
implementation_status: none
date: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-5ane.23
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-30"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, hooks]
---

# Plan — guard-no-silencer

```text
For you: Hook safeguards become blocking checks instead of a temporary exception.
Done when: the guard and rule checks pass and planted silencing faults fail.
Appetite: 4 hours for phase 4, including repairs; stop at the limit.
Not now: changes to guard policy, report-script redirects or hook registration completeness.
Pre-mortem: suppose it failed: most likely because a raised rule claims behavior its tests do not cover.
Starts unless you say stop.
```

## Steps and files

1. Create `tests/test_hook_behaviour.py`: discover the current pre-tool guard registrations in `.claude/settings.json` and `.agents/hooks.json` and the scripts they invoke; the exact top-level `test_no_guard_is_registered_with_a_silencer` checks both prohibited patterns in each registration command and invoked script. Do not scan unrelated report scripts. Add independent planted-fault cases for each pattern and surface, and check registered report commands for output or failure suppression. Fail on missing or unreadable guard surfaces rather than passing an empty selection.
2. In `tests/test_hook_behaviour.py`, verify each host's missing-interpreter and unreadable-input behavior and the rule's exit and diagnostic, and exercise tool-name matchers and parser filtering without shell `grep`; reuse existing policy tests in `tests/test_agent_policy.py` where they actually hold a clause. If a host cannot meet the stated behavior, stop for the orchestrator instead of raising an unsupported rule.
3. Update `scripts/ramp_valves.py` to remove only the `hook-behaviour-tests` valve and its comment when its rule references are replaced. Update `docs/governance/regelwerk.md`: raise all three hook rules to level 4, name actual existing tests for each clause, retain the escaped pipes, bump the version using the documented major precedent, and add the four required impact lines with an honest downstream assessment. The silencer test alone is not evidence for the other rules.
4. The orchestrator alone makes any held-path edits after an accepted attempt; this plan requires no registration or other held-path edits. Do not alter user settings, report or setup scripts, other valves, or the hook registration completeness rule.
5. Run `python3 -m pytest tests/test_hook_behaviour.py tests/test_agent_policy.py tests/test_regelwerk.py tests/test_gate_machinery.py -q`, demonstrate each planted silencer makes the named test fail, restore the fixtures, then run `python3 scripts/jobs.py start -- env -u HARNESS_JOB_RECORD make verify` and inspect the job result. The runner handles the final commit.

## Criterion ledger

- 1: not yet written tests/test_hook_behaviour.py::test_no_guard_is_registered_with_a_silencer — a clean guard fails.
- 2: not yet written tests/test_hook_behaviour.py::test_planted_silencers_fail_the_guard_check — a planted silencer passes.
- 3: not yet written tests/test_hook_behaviour.py::test_report_hook_registrations_are_not_silenced — a suppressed report registration passes.
- 4: not yet written tests/test_hook_behaviour.py::test_guard_faults_fail_closed_with_reason — a missing interpreter or unreadable input does not deny with exit 2 and a diagnostic.
- 5: not yet written tests/test_hook_behaviour.py::test_guard_matchers_and_argument_filtering — an omitted tool, argument matcher or shell grep passes.
- 6: tests/test_regelwerk.py::test_rules_at_level_three_or_higher_name_an_existing_enforcer — an absent enforcer is accepted; phase-6 review also checks each rule clause is actually measured and the valve is removed.
- 7: tests/test_regelwerk.py::test_sync_impact_entry_exists_for_the_current_version — required impact lines are absent; phase-6 review checks their substance and version consistency.

## Time used

2026-11-30 01:47:49–01:49:42 UTC, 113 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
