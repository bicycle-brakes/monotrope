---
title: "Plan — agents-write-allowlist"
status: accepted
implementation_status: done
date: 2026-11-29
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-5ane.20
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-29"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, agents]
---

# Plan — agents-write-allowlist

```text
For you: Writing agents declare their permitted locations, and a guard catches missing or unrestricted declarations.
Done when: The guard passes on the definitions, fails on planted faults, and the raised rule and valve checks pass.
Appetite: 4 hours for phase 4, including repairs; stop at the limit.
Not now: Runtime sandboxing or enforcement of the rule's other obligations.
Pre-mortem: suppose it failed: most likely because a declaration appears bounded but permits the whole repository.
Starts unless you say stop.
```

## Steps and files

1. Add `tests/test_agents.py`: parse each `.claude/agents/*.md` tool list and a consistent explicit allowlist section; reject absent, empty, malformed, absolute, traversal and repository-wide entries for `Write`, `Edit` or `Bash`, but exempt read-only definitions. Provide module-level `test_agents_declare_writes_allowlist_when_they_can_write` for the valve, a `STAGE2_PLANT_FAULT=1` missing-declaration fault, and fixture tests for each invalid case and valid definitions. Patterns must designate bounded relative locations, not a root-wide wildcard.
2. After the accepted implementation attempt, the orchestrator alone adds specific, role-appropriate allowed write locations to `.claude/agents/code-generation-orchestrator.md`, `.claude/agents/entity-builder.md`, `.claude/agents/reconciliation-orchestrator.md` and `.claude/agents/entity-deployer.md`; exclude the decision tree and the agent's own acceptance report. The declarations express limits without claiming to enforce host permissions.
3. After the accepted attempt, the orchestrator alone updates the human-decided `docs/governance/regelwerk.md`: raise RB-A4 to level 4, name the guard, record that the guard covers the allowlist declaration only, bump the major version and add the four required impact lines. This is a decision pull request under the existing decision-PR process.
4. Remove the `agent-writes-allowlist` entry from `scripts/ramp_valves.py` with a closure comment. Update `tests/test_regelwerk.py` so its level-four mutation uses a still-open level-two valve instead of the raised RB-A4 row; add checks for the raised row and its history as needed. Regenerate `plans/INDEX.md` using `python3 scripts/plans_registry.py --index` after artifact headers change.
5. Run the guard normally and with `STAGE2_PLANT_FAULT=1` (the latter must fail), then run the full check through the detached job entry point: `python3 scripts/jobs.py start -- make verify`. Leave other agent definitions, runtime policies, the other RB-A4 obligations and customer repositories untouched.

## Criterion ledger

- 1: tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write — a writing agent has no bounded declaration.
- 2: tests/test_agents.py::test_invalid_write_allowlists_are_rejected — a missing, empty, malformed or unrestricted declaration passes.
- 3: tests/test_agents.py::test_read_only_agent_needs_no_write_allowlist — a read-only definition without a declaration fails.
- 4: tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write — a valid repository definition fails.
- 5: not a test — `STAGE2_PLANT_FAULT=1 python3 -m pytest tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write` must fail on the planted missing declaration; exit zero refutes it.
- 6: tests/test_agents.py::test_rule_names_guard_at_level_four — a wrong level or enforcer passes.
- 7: tests/test_agents.py::test_allowlist_valve_closed_and_history_recorded — the valve remains or the version history lacks the required entries.

## Runner route — 2026-11-30

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Time used

2026-11-29 22:39:33–22:41:37 UTC, 124 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 00:49:19–01:00:50 UTC, 691 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-11-30 01:01:08–01:07:17 UTC, 369 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-11-30 01:07:31–01:08:18 UTC, 48 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-11-30 17:20:40–17:22:18 UTC, 97 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-11-30 17:22:32–17:24:53 UTC, 141 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_agents.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
