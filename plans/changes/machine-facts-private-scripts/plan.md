---
title: "Plan — machine-facts-private-scripts"
category: plan
status: draft
implementation_status: done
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

1. `tests/test_machine_facts.py`: move the subprocess part of `test_snapshot_is_local_and_read_only` into one function, the check of the spec. It takes the source tree (default: the repository root), copies `scripts/` without `__pycache__` and `*.pyc` and the file of `tools/pi/` that `scripts/stage2.py` reads on import (its path taken from the runner's `PI_MANIFEST`) into a folder of the test's temporary directory, runs the existing probe from the copy and compares the bytecode in the copy. An optional callable, called once after the first bytecode reading and before the command starts, lets a test write into a temporary source tree at a fixed point, without timing. The check asserts exit code 0 before it compares the bytecode; the temporary source trees are runnable copies made by the same copy rule. Each reading lists `*.pyc` files and `__pycache__` folders at every depth; the test of criterion 2 runs three cases (a file beside the script, a file in `scripts/__pycache__/`, an empty `scripts/__pycache__`). The probe also reports whether `run_report.stage2` was loaded and where the loaded modules lie. Keep the assertions criterion 4 lists and the two removed environment variables; the two comparisons of bytecode move from this repository's own `scripts/` to the copy, so nothing watches the shared folder any longer (third non-goal of the spec). Add the three tests of the criterion ledger; no test writes into the repository's own `scripts/`.
2. `plans/changes/machine-facts-private-scripts/spec.md` and `plans/changes/machine-facts-private-scripts/plan.md`: retain these acceptance criteria and this implementation record; `plans/changes/machine-facts-private-scripts/findings.md` records subsequent review findings.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_machine_facts.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached verification job's exit using `python3 scripts/jobs.py list` before phase 6.

## Criterion ledger

- 1: tests/test_machine_facts.py::test_snapshot_ignores_shared_scripts_bytecode — the check reads the source tree instead of the copy.
- 2: tests/test_machine_facts.py::test_snapshot_detects_own_bytecode — a command that writes bytecode beside its scripts passes the check.
- 3: tests/test_machine_facts.py::test_snapshot_copy_loads_the_same_modules — the copy lacks a file, so the command runs without the runner module, or it loads modules from the checkout.
- 4: not a test — the diff of `test_snapshot_is_local_and_read_only` shows that the listed assertions stay.

## What stays untouched

Production scripts, parallel test configuration and the snapshot's contract stay unchanged.

## Explore route

On 2026-12-14 exploration used the Stage-1 route `haiku`, model `claude-haiku-5-5`; the reason for the route is not recorded in `research.md`.

## Time used

2026-12-14 13:17:07–13:19:18 UTC, 131 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-14 14:06:32–14:09:07 UTC, 155 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_machine_facts.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
