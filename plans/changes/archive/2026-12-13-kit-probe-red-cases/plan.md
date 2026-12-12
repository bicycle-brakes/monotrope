---
title: "Plan — kit-probe-red-cases"
status: accepted
implementation_status: done
date: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-f921
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, kit]
---

# Plan — kit-probe-red-cases

```text
For you:     The kit probe carries the selected interpreter to its tests, so both runner-list cases can pass without an exemption.
Done when:   Both cases pass in both probe forms, interpreter handling is tested, and the measurements are recorded.
Appetite:    2 hours for phase 4, including repairs; stop at the limit.
Not now:     Other probe failures, kit file roles and changes to runner behavior.
Pre-mortem:  suppose it failed: most likely because the child suite still selects a different interpreter.
Starts unless you say stop.
```

## Steps and files

1. `scripts/kit/probe.py`: in `_faelle`, set child `PYTHON` to post-guard `sys.executable` when absent or empty; otherwise join a non-absolute value containing a slash to the caller's working directory without resolving symlinks; leave bare names and absolute values unchanged. Keep tracker isolation, the reason list and cap.
2. `tests/test_kit_probe.py`: double `subprocess.run` and inspect its environment for absent, empty, absolute, bare-name and slash-containing relative `PYTHON`, including a symlinked virtual environment path; check tracker isolation remains intact.
3. `plans/changes/kit-probe-red-cases/research.md`: record both forms at base `122dfd932` and the last code commit, including the invoked command, post-guard `sys.executable`, each named case's presence and outcome, exit status and verdict. At the base reproduce the failure messages in a kit copy without `.venv`, with `PYTHON` unset and `bash scripts/verify_all.sh --list` in form C’s environment, with a first `python3` on PATH that lacks PyYAML; record the command, messages, `command -v python3` and its version. Record the cause. Measure any later code repair again and record it in a following documentation commit.
4. `plans/changes/kit-probe-red-cases/plan.md`: record phase-4 time and replace ledger placeholders with actual test names. `plans/changes/kit-probe-red-cases/findings.md` and `spec.md`: retain settled review rows and the resulting yardstick. If a header edit requires `plans/INDEX.md`, the orchestrator regenerates it.

For each measurement use one in-process call to `probe.fahre()` to inspect both named case keys and call `probe.pruefe(cases)` for the strict verdict and exit status; print the invoked command and `sys.executable`. Use the same call in each environment: `PYTHON="$(pwd)/.venv/bin/python" .venv/bin/python <measurement>` and `env -u PYTHON python3.12 <measurement>`. The required bare head run must report post-guard Python 3.12 or newer; stop and report if it cannot run. Do not change probe output. If an unrelated probe failure prevents verification, record it, ask the tracker owner for a separate bead, stop and report it.

Targeted verification: `.venv/bin/python -m pytest tests/test_kit_probe.py -q`

Full verification: `python3 scripts/jobs.py start -- make verify`

The manifest, gate definitions, `tests/test_ci.py`, runner behavior and unrelated failures are outside this change. This bounded change has no design phase. Exploration ran on 2026-12-07 on the Haiku route, model `claude-haiku-5-5`; its fallback reason was not recorded in `research.md`.

## Criterion ledger

- 1: not a test — record both probe forms and inspect the case map in process; a missing, skipped or red named case refutes it.
- 2: tests/test_kit_probe.py::test_probe_passes_its_interpreter_when_python_is_unset — absent or empty `PYTHON` reaches the child without the probe interpreter.
- 3: tests/test_kit_probe.py::test_probe_preserves_explicit_python — a bare name or absolute value changes, or a slash-containing relative path remains relative or resolves symlinks.
- 4: not a test — review the base and last code commit measurements in research against the required fields and any later code repair.
- 5: not a test — review the reproduced base command, messages and cause in research; a missing cause or available message refutes it.

## Time used

2026-12-07 17:39:58–17:41:58 UTC, 121 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 19:10:24–19:12:30 UTC, 126 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 20:10:08–20:11:55 UTC, 107 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 21:09:56–21:11:45 UTC, 109 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 21:20:21–21:22:12 UTC, 111 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-07 21:22:34–21:28:20 UTC, 347 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 21:41:20–21:42:13 UTC, 53 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-07 21:42:35–21:48:58 UTC, 384 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 22:31:53–22:37:54 UTC, 362 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_research_currency.py`, `tests/test_this_repository_adoption.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
