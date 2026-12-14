---
title: "Plan — machine-facts-private-scripts"
category: plan
status: draft
implementation_status: none
date: 2026-12-14
created: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-wblp
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, machine-facts]
---

# Plan — machine-facts-private-scripts

```text
For you:     The snapshot's read-only test no longer fails because another test writes bytecode.
Done when:   Tests show outside writes are ignored, snapshot bytecode is caught, and make verify passes.
Appetite:    1 hour of phase 4 including repair; stop at the limit.
Not now:     Changing the snapshot command or finding the CI bytecode writer.
Pre-mortem:  suppose it failed: most likely because the isolated check no longer detects the snapshot's own writes.
Starts unless you say stop.
```

## Files and steps

1. `tests/test_machine_facts.py`: copy `scripts/` to a private temporary directory without existing `*.pyc` or `__pycache__`, including the command's relative dependencies; run the existing subprocess probe from that copy and compare bytecode and cache directories there. Retain the output, import-boundary, allowed-command and temporary-repository assertions. Add deterministic regression checks that inject a shared-tree write during the measurement and a bytecode write in the invoked copy, without relying on timing; the latter must demonstrate the check fails. Exercise the same check and subprocess path as the real test, not a separate imitation.
2. `plans/changes/machine-facts-private-scripts/spec.md` and `plans/changes/machine-facts-private-scripts/plan.md`: retain these acceptance criteria and this implementation record; `plans/changes/machine-facts-private-scripts/findings.md` records subsequent review findings.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_machine_facts.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached verification job's exit using `python3 scripts/jobs.py list` before phase 6.

## Criterion ledger

- 1: not yet written tests/test_machine_facts.py::test_snapshot_ignores_shared_scripts_bytecode — a write in the shared tree makes the isolated check fail.
- 2: not yet written tests/test_machine_facts.py::test_snapshot_detects_own_bytecode — a planted bytecode write in the invoked copy passes the check.
- 3: tests/test_machine_facts.py::test_snapshot_is_local_and_read_only — missing output, a forbidden command, changed temporary repository state or bytecode enabled at the import boundary passes the check.

## What stays untouched

Production scripts, parallel test configuration and the snapshot's contract stay unchanged.

## Explore route

On 2026-12-14 exploration used the Stage-1 route `haiku`, model `claude-haiku-5-5`; the reason for the route is not recorded in `research.md`.

## Time used

2026-12-14 13:17:07–13:19:18 UTC, 131 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
