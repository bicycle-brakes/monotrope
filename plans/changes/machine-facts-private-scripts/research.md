---
title: "Research — machine-facts-private-scripts"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-wblp
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# machine facts private scripts — Research

## Topic (bead coding-harness-wblp)

> Measured 2026-12-14 in CI, PR 580 (only a handover file changed), head 8323975c0, run 49267767103, job gates (3.12): 1 failed, 9618 passed; tests/test_machine_facts.py::test_snapshot_is_local_and_read_only, AssertionError 'the invocation wrote bytecode beside its own scripts'. The test compares every .pyc under the checkout's shared scripts/ before and after its own call (lines 478-481 and 519-520). Likely cause, not proven: a test on another worker imported a script (the differing bytecode in the log belongs to the jobs code) and wrote its .pyc in between. Possible fix: run the snapshot on a private copy of the scripts, so only its own writes count. Effect: a 40-minute check turns red on an unrelated pull request.

Stage-2 call, 2026-12-14: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1699 files, 8128 commits, 12 rules.

## Runner exploration — 2026-12-14

Research for `machine-facts-private-scripts` (bead coding-harness-wblp), read-only, nothing edited.

**What exists today**

- `plans/changes/machine-facts-private-scripts/research.md` is the only file in the change directory. It holds the topic: CI run 49267767103 on PR 580 (head 8323975c0, job gates, Python 3.12) had 1 failed and 9618 passed. The failure is `tests/test_machine_facts.py::test_snapshot_is_local_and_read_only` with `AssertionError: the invocation wrote bytecode beside its own scripts`. The header declares no spec, no class and no `neighbours:` list. No `spec.md` exists yet for this change.
- `scripts/machine_facts.py` (sets `sys.dont_write_bytecode = True` at line 31, before `import run_report` at line 45) prints a read-only snapshot. Its docstring says it writes "no file, no bytecode, no Git or tracker state, no network".
- `tests/test_machine_facts.py::test_snapshot_is_local_and_read_only` (lines 430–520):
  - Lines 476–482 take a byte-for-byte snapshot of every `*.pyc` under the real `REPO_ROOT/scripts/` (`bytecode_state()`) and the set of `scripts/**/__pycache__` directories.
  - Lines 483–510 run the script in a subprocess with `PYTHONDONTWRITEBYTECODE` and `PYTHONPYCACHEPREFIX` removed from the environment. A probe sets `sys.dont_write_bytecode = False` before `runpy.run_path`, so the script's own line 31 is what turns bytecode off again.
  - Lines 519–520 assert that the `.pyc` mapping and the `__pycache__` set are unchanged. The check covers the whole shared `scripts/` tree, not only the child process's writes.
- `.github/workflows/ci.yml:82` and `Makefile:22` run `python3 -m pytest tests/ -q -n auto` (pytest-xdist 3.8.0 is pinned in `pyproject.toml:28`). Several workers therefore share one `scripts/` directory during the same run.
- Other scripts that set bytecode off at import: `scripts/jobs.py:38` and `scripts/run_report.py:40`. Tests that set `PYTHONDONTWRITEBYTECODE=1` in their own subprocess environments: `tests/test_commit_hook_stamp.py:80`, `tests/test_workflow_entry.py:246,259,460,517`, `tests/test_stage2.py:22394`. `tests/test_machine_facts.py:484` removes that variable on purpose for its subprocess.
- The archived predecessor `plans/changes/archive/2026-11-16-night-machine-facts/` (spec, plan, findings) has the original acceptance criterion 7, which the test cites. Its findings record that criterion 7 was first checked by this same test, which was red first and then green.

**What is unclear, or not read**

- The CI log itself is not in the repository. Which module wrote the differing `.pyc` is not verified here. The topic's attribution to the jobs code is the author's reading, not something I could confirm.
- It is not verified whether the CI gates job sets `PYTHONDONTWRITEBYTECODE` for its workers. If it does not, any xdist worker importing a module from `scripts/` between the two snapshots can write a `.pyc` there. The test's comparison would then see that write even though the snapshot itself wrote nothing. Whether this is the whole mechanism is open.
- `prompts/01-explore.md` and `docs/WORKFLOW.md` were not read in this pass.
- No `spec.md` or `decisions.md` exists for this change, so the class and the acceptance criteria are not declared here.

**Which files a change would have to touch (as found)**

- `tests/test_machine_facts.py` (the assertion block at lines 475–520 and the probe around line 487).
- `scripts/machine_facts.py` (only if the snapshot itself is meant to change; its own writes are already suppressed at line 31).
- `plans/changes/machine-facts-private-scripts/research.md` (header: `provenance`, `neighbours:`, and the required class declaration are missing).
