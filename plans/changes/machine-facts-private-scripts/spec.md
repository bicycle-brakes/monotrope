---
title: "Spec — machine-facts-private-scripts"
status: draft
implementation_status: done
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-wblp
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, machine-facts]
class: bounded
appetite: 1
adr_files: []
---

# Spec — machine-facts-private-scripts

The snapshot's read-only test measures its own bytecode writes without interference from other workers (bead coding-harness-wblp). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-14, CI run 49267767103 failed the snapshot's bytecode assertion; the test compares the shared `scripts/` tree, which other parallel test workers can change during its measurement. The author attributed the observed bytecode to another worker, but the writer and the full cause were not verified (`research.md`).

## Acceptance criteria

Terms. *Source tree*: the folder the check copies; by default this repository root. *Copy*: a folder in the test's own temporary directory, outside the temporary repository whose state the test compares. It holds the whole `scripts/` folder of the source tree without `__pycache__` folders and `*.pyc` files, and the files of `tools/pi/` that `scripts/stage2.py` needs for its import. *Bytecode*: a `*.pyc` file or a `__pycache__` folder. *The check*: one function in `tests/test_machine_facts.py` that takes the source tree and an optional callable. In this order it makes the copy, takes the first reading of the bytecode in the copy's `scripts/`, calls the callable once if there is one, runs the real command from the copy in a subprocess, asserts that the command exited with 0, takes the second reading and asserts that both readings are equal. A temporary source tree of criteria 1 and 2 is made from this repository by the same copy rule, so the command runs in it. `test_snapshot_is_local_and_read_only` calls it.

1. When bytecode appears in the source tree's `scripts/` between the first and the second reading, the check passes.
   *Refuted by:* The check, given a temporary source tree and a callable that writes a `*.pyc` file into that tree's `scripts/`, fails. A check that reads the source tree instead of the copy does so. The test never writes into this repository's own `scripts/`.
2. When the command run from the copy writes bytecode beside the scripts in the copy, the check fails and its message names the bytecode.
   *Refuted by:* The check passes on a temporary source tree whose `scripts/machine_facts.py` carries one added statement that writes a `*.pyc` file into its own folder and leaves the exit code at 0.
3. When the command runs from the copy, it loads the same modules from `scripts/` as it does in the checkout, `stage2` included, and loads none from this repository's own `scripts/`.
   *Refuted by:* `run_report.stage2` is `None` in the run from the copy, or a loaded module's file lies in this repository's `scripts/`. A copy without the files of `tools/pi/` shows the first.
4. When `test_snapshot_is_local_and_read_only` runs, it still asserts everything it asserts today: the three allowed read-only commands, exit code 0, the four output labels and the time stamp, the unchanged temporary repository, and bytecode disabled before `run_report` is imported. The child still runs without `PYTHONDONTWRITEBYTECODE` and `PYTHONPYCACHEPREFIX`.
   *Refuted by:* The diff of the test removes or weakens one of these assertions, or the child's environment keeps one of the two variables. This criterion is shown by the diff, not by a new test.

## Non-goals

- Change the snapshot command or its read-only contract.
- Identify the writer of the bytecode observed in CI or change parallel test execution.
- Watch this repository's own `scripts/` any longer: other workers write there. The command resolves its modules from its own folder (criterion 3), so what it would write beside its scripts appears in the copy.

## Protected areas

`scripts/machine_facts.py` and other production scripts remain unchanged: the fault addressed is in the test's measurement.

## Definition of Done

- `make verify` green.
- This spec and `plan.md` are up to date in the same pull request; no ADR.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-wblp` and its last commit carries `Closes-Bead: coding-harness-wblp`.
- Special runs: none.

## Open decisions

[DETAIL] Set the phase 4 appetite to one hour, repairs included: this is a bounded test change and the limit is reversible.

[DETAIL] S-3: criterion 2 has three red cases, one planted statement each: a `*.pyc` file beside `machine_facts.py`, a `*.pyc` file inside `scripts/__pycache__/`, and an empty `scripts/__pycache__` folder; both readings list `*.pyc` files and `__pycache__` folders at every depth of the copy's `scripts/`, as today's test does.
