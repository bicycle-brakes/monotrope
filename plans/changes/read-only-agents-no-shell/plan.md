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

1. Extend `tests/test_agents.py` without removing the existing write-allowlist tests. Add `test_read_only_agents_have_no_bash` and a shared checker over the five named files; require each file and an explicit, nonempty string or YAML list of string names restricted to `READ_ONLY_TOOLS`. Do not reuse `_tools_of` without tightening it: it coerces non-strings and drops empty entries. Add fixtures for every invalid form in the spec and valid forms, and exercise temporary baseline copies through the same checker. A `STAGE2_PLANT_FAULT=1` run of the named test must fail because the planted Bash is not caught; the ordinary run must pass.
2. Change `scripts/ramp_valves.py`: retain `agents-tool-scopes`, repoint it to `tests/test_agents.py::test_read_only_agents_scope_and_deny_clauses`, retain deadline `2026-12-31`, and add a dated comment that the no-shell clause is enforced while the remaining clauses are tracked in bead `coding-harness-1ecn`. Test the existing `_enforcer_exists` against the real named test as a synthetic reference and assert the live entry and deadline separately.
3. The orchestrator prepares the decision pull request and the maintainer applies the `docs/governance/regelwerk.md` row edit in that same pull request. Proposed row: ``| **RB-A2** | Read-only-Agents führen kein `Bash`, `Write` oder `Edit`; wer eine Shell hat, deklariert ihren Umfang; `permissions.deny` enthält mindestens Prod-Deploy, `bundle destroy`, Force-Push und `rm -rf` | 2 | `tests/test_agents.py::test_read_only_agents_have_no_bash` (Teil-Erzwinger); `Ramp:agents-tool-scopes` (übrige Anforderungen) | P L I |``. The maintainer owns this human-decided edit; the stage-2 attempt does not write it. Add a test of the partial-enforcement row without claiming the deferred clauses are checked.
4. Update the criterion ledger in `plans/changes/read-only-agents-no-shell/plan.md` as tests are written. The runner maintains `plans/changes/read-only-agents-no-shell/findings.md` and `plans/INDEX.md`; record phase-4 time below. No file is deleted.

Do not change agent definitions, permission policies, generated settings, other rules, or the deferred enforcer. The existing valve is retained rather than closed until those remaining obligations are enforced.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_agents.py tests/test_regelwerk.py
STAGE2_PLANT_FAULT=1 .venv/bin/python3 -m pytest -q tests/test_agents.py::test_read_only_agents_have_no_bash
python3 scripts/jobs.py start -- make verify
```

The first command must pass after the maintainer's row edit; the second must fail on the planted shell. Check the detached verification job's exit and record the results and commit in the pull request.

## Criterion ledger

- 1: not yet written tests/test_agents.py::test_read_only_agents_have_no_bash — a baseline definition with an unlisted tool passes.
- 2: not yet written tests/test_agents.py::test_read_only_invalid_tools_are_rejected — a missing, empty, malformed or non-string declaration passes.
- 3: not yet written tests/test_agents.py::test_read_only_valid_tools_are_accepted — a valid string or list is rejected.
- 4: not yet written tests/test_agents.py::test_read_only_agents_have_no_bash — a planted Bash is missed by the shared checker.
- 5: not yet written tests/test_agents.py::test_read_only_valve_predicate_recognizes_enforcer — the predicate misses the existing test.
- 6: not yet written tests/test_agents.py::test_read_only_valve_tracks_remaining_clauses — the live reference or deadline differs.
- 7: not yet written tests/test_agents.py::test_read_only_missing_baseline_is_rejected — a missing baseline definition passes.
- 8: not yet written tests/test_agents.py::test_read_only_rule_records_partial_enforcement — the rule omits the partial test or remaining valve, or claims full enforcement.

## Runner route — 2026-11-28

Stage-1 route: explore · model claude-haiku-5-5 · reason: GLM through Z.ai at its weekly limit until 2026-11-29.

## Time used

2026-11-27 23:12:10–23:14:22 UTC, 132 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-03 07:28:21–07:30:29 UTC, 128 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
