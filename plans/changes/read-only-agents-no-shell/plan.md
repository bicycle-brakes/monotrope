---
title: "Plan — read-only-agents-no-shell"
status: draft
implementation_status: none
date: 2026-11-28
last_reviewed: 2026-11-28
updated: 2026-12-03
supersedes: null
superseded_by: null
bead: coding-harness-5ane.22
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, agents, ramp-valves]
---

# Plan — read-only-agents-no-shell

```text
For you:     The five identified read-only agents are checked for shell and writing tools.
Done when:   The definitions pass, planted faults fail, partial enforcement is recorded, and make verify is green.
Appetite:    2 hours of phase 4, repairs included — stop at the limit.
Not now:     Executor scopes, deny-list enforcement and automatic classification of new roles.
Pre-mortem:  suppose it failed: most likely because the rule claims more coverage than the test supplies.
Starts unless you say stop.
```

## Files and sequence

1. Extend `tests/test_agents.py` without removing the existing write-allowlist tests. Add `test_read_only_agents_have_no_bash` and a shared checker over the five named files; require each file and an explicit, nonempty string or YAML list of string names restricted to `READ_ONLY_TOOLS`. Do not reuse `_tools_of` without tightening it: it coerces non-strings and drops empty entries. Add fixtures for every invalid form in the spec and valid forms, and exercise temporary baseline copies through the same checker. An always-on fixture copies a baseline definition to `tmp_path`, adds `Bash`, and asserts the shared checker reports it; do not add a fault switch for this guard.
2. Change `scripts/ramp_valves.py`: retain `agents-tool-scopes`, repoint it to `tests/test_agents.py::test_read_only_agents_scope_and_deny_clauses`, retain deadline `2026-12-31`, set its description to `RB-A2 (remaining clauses): executor shell scopes and four permissions.deny entries (read-only no-shell enforced by coding-harness-5ane.22)`, and add a dated comment naming this change and follow-up bead `coding-harness-1ecn`, including the uncovered future read-only roles that must be covered before RB-A2 reaches level 4. The authorized tracker owner verifies that the follow-up bead includes those roles and updates its scope if necessary. Test `_enforcer_exists` against the real named test as a synthetic reference and assert the entire live tuple.
3. The orchestrator prepares the decision pull request and the maintainer applies the `docs/governance/regelwerk.md` row edit in that same pull request. Proposed row: ``| **RB-A2** | Read-only-Agents führen kein `Bash`, `Write` oder `Edit`; wer eine Shell hat, deklariert ihren Umfang; `permissions.deny` enthält mindestens Prod-Deploy, `bundle destroy`, Force-Push und `rm -rf` | 2 | `tests/test_agents.py::test_read_only_agents_have_no_bash` (Teil-Erzwinger); `Ramp:agents-tool-scopes` (übrige Anforderungen) | P L I |``. The maintainer owns this human-decided edit; the stage-2 attempt does not write it. Propose a patch version increment (currently `9.0.0` to `9.0.1`; adjust to the then-current version) and the following top history entry, using the final version and date. Review the row in the PR; do not add a test asserting it before the maintainer edit. The rule-set tests validate the valve reference and history block, not the level-2 test reference; review the row and execute the named test.

   ```markdown
   ### 9.0.1 — <date of edit>

   - **Geändert:** RB-A2 remains level 2; partial enforcement names `tests/test_agents.py::test_read_only_agents_have_no_bash` and retains `Ramp:agents-tool-scopes` for the remaining obligations.
   - **Tests:** `tests/test_agents.py::test_read_only_agents_have_no_bash` added for the five identified read-only agents.
   - **Agents/Hooks/Templates:** No definitions, hooks or templates change.
   - **lakeswitch-ai:** keine Nachführung nötig — Enforcer prüft Framework-Agenten unter .claude/agents/; der Test bleibt hier, bis das Kit ihn mitliefert
   ```

   The final maintainer commit or a trailing commit carries `Closes-Bead: coding-harness-5ane.22`.
4. Update the criterion ledger in `plans/changes/read-only-agents-no-shell/plan.md` as tests are written. The runner maintains `plans/changes/read-only-agents-no-shell/findings.md` and `plans/INDEX.md`; record phase-4 time below. No file is deleted.

Do not change agent definitions, permission policies, generated settings, other rules, or the deferred enforcer. The existing valve is retained rather than closed until those remaining obligations are enforced.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_agents.py tests/test_regelwerk.py
.venv/bin/python3 -m pytest -q tests/test_agents.py::test_read_only_agents_have_no_bash
python3 scripts/jobs.py start -- make verify
```

The pytest command includes the always-on planted-shell fixture and must pass before and after the maintainer edit. Check the detached verification job's exit and record the results and commit in the pull request.

## Criterion ledger

- 1: tests/test_agents.py::test_read_only_agents_have_no_bash — a baseline definition with an unlisted tool passes.
- 2: tests/test_agents.py::test_read_only_invalid_tools_are_rejected — a missing, empty, malformed or non-string declaration passes.
- 3: tests/test_agents.py::test_read_only_valid_tools_are_accepted — a valid string or list is rejected.
- 4: tests/test_agents.py::test_read_only_planted_shell_is_rejected — a planted Bash is missed by the shared checker.
- 5: tests/test_agents.py::test_read_only_valve_predicate_recognizes_enforcer — the predicate misses the existing test.
- 6: tests/test_agents.py::test_read_only_valve_tracks_remaining_clauses — the live tuple differs.
- 7: tests/test_agents.py::test_read_only_missing_baseline_is_rejected — a missing baseline definition passes.
- 8: not a test — decision PR review checks the level, partial enforcer, remaining valve, patch increment and matching four-line history entry; rule-set tests check the valve and history, and pytest executes the named test. A missing or incorrect part refutes it.

## Runner route — 2026-11-28

Stage-1 route: explore · model claude-haiku-5-5 · reason: GLM through Z.ai at its weekly limit until 2026-11-29.

## Time used

2026-11-27 23:12:10–23:14:22 UTC, 132 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-03 07:28:21–07:30:29 UTC, 128 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-03 19:11:06–19:13:04 UTC, 118 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-03 20:14:54–20:16:40 UTC, 106 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-03 20:49:27–21:00:56 UTC, 690 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-03 21:01:14–21:06:17 UTC, 303 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_agents.py`, `tests/test_findings_per_model.py`, `tests/test_gate_machinery.py`, `tests/test_ramp_valves.py`, `tests/test_regelwerk.py`, `tests/test_venv_guard.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ramp-valves` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-03 21:26:55–21:27:51 UTC, 56 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-03 21:36:55–21:37:48 UTC, 54 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
