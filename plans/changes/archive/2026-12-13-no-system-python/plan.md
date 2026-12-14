---
title: "Plan — no-system-python"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-nysb
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12", model: "gpt-6.1-terra"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, python]
---

# Plan — no-system-python

```text
For you:     The stamp hook and /workflow-start use the current worktree's Python environment.
Done when:   Tests show the right interpreter runs and a missing hook interpreter blocks the commit with guidance.
Appetite:    4 hours for implementation and repairs; stop at the limit.
Not now:     Other Python callers, Make recipes, and the runner's own hints.
Pre-mortem:  suppose it failed: most likely because the hook mistakes a kit checkout for a framework worktree.
Starts unless you say stop.
```

## Steps

1. In `scripts/hooks/install_stamp_hook.py`, generate the canonical block: resolve the current worktree root; if its file named `Makefile` contains a rule line beginning `venv:` and the stamp script exists, use its `.venv/bin/python`, fail with `make venv` when missing or non-executable, and propagate stamp failure. Preserve the existing PATH `python3` branch in other checkouts and the no-root/no-script skip notices. The installer remains the sole writer of the hook block.
2. In `scripts/hooks/stamp_staged.py`, update the docstring's warning description; keep its `ImportError` currency-gate behavior; other import failures remain nonzero. In `tests/test_commit_hook_stamp.py`, update existing hook assertions and throwaway framework fixtures to provide a root Makefile with a `venv` target and link the running interpreter as `.venv/bin/python`; exercise linked worktrees, a PATH sentinel, missing and non-executable interpreters, stamp failure, skip paths, kit behavior, and installer regeneration and replacement of the previous `STAMP STAGED v1` block without an override variable. In `tests/test_workflow_entry.py`, check the command's interpreter and validated arguments and exercise opening a change in a prepared fixture.
3. After the implementation attempt (no attempt was accepted; the orchestrator finished it by hand, `decisions.md#Q-4`), the orchestrator runs `.venv/bin/python scripts/hooks/install_stamp_hook.py` to regenerate the held `.beads/hooks/pre-commit`; do not hand-write the block. The orchestrator updates held `.claude/commands/workflow-start.md` to invoke `.venv/bin/python scripts/new_change.py` with the existing validated arguments and no fallback, and direct users to `make venv` when it is missing. Update `docs/WORKFLOW.md` for the stamp hook warning distinction and the commit precondition even when lane setup is skipped. The orchestrator owns every held-path edit.
4. Run `.venv/bin/python -m pytest tests/test_commit_hook_stamp.py tests/test_workflow_entry.py -q` after implementation and again after held-path edits; then run `.venv/bin/python scripts/jobs.py start -- env -u HARNESS_JOB_RECORD make verify` (bead coding-harness-mm7c) and inspect the detached job result on the final tree.

Explore fallback: on 2026-12-12 explore used the Stage-1 Haiku route, model `claude-haiku-5-5` at `claude-code-plan`; the reason is not recorded in `research.md`.

Do not change other callers or Make recipes, `scripts/stage2.py`, `scripts/venv_guard.py`, `scripts/verify_all.sh`, `decisions/gates.yaml`, or `tools/claude-code/night-settings.json`. An interpreter that runs but cannot import the currency gate still permits an unstamped commit, as recorded in `decisions.md`.

## Criterion ledger

- 1: tests/test_commit_hook_stamp.py::test_stamp_hook_uses_worktree_python — a PATH sentinel runs or the wrong worktree interpreter runs.
- 2: tests/test_commit_hook_stamp.py::test_stamp_hook_refuses_unavailable_worktree_python — missing or non-executable Python permits the commit or omits guidance.
- 3: tests/test_commit_hook_stamp.py::test_stamp_hook_propagates_stamp_failure — stamp failure permits the commit.
- 4: tests/test_workflow_entry.py::test_workflow_start_uses_worktree_python — the command uses PATH Python or fails to open a change with valid arguments.
- 5: tests/test_commit_hook_stamp.py::test_installed_stamp_hook_preserves_python_contract — regenerated block differs in behavior.
- 6: tests/test_commit_hook_stamp.py::test_stamp_hook_preserves_skip_paths — a missing root or script blocks or skips silently.
- 7: tests/test_commit_hook_stamp.py::test_stamp_hook_preserves_kit_behavior — a checkout without the target is newly blocked.
- 8: tests/test_commit_hook_stamp.py::test_missing_currency_gate_warns — an unimportable gate blocks or is reported as measured.
- 9: tests/test_commit_hook_stamp.py::test_stamp_warning_documentation — either description misstates the missing interpreter or unimportable gate.
- 10: tests/test_workflow_entry.py::test_workflow_start_missing_python_fails_without_fallback — a fallback runs, the command succeeds, or guidance is missing.
- 11: tests/test_commit_hook_stamp.py::test_installer_replaces_old_stamp_block — the prior block remains or executes alongside the replacement.
- 12: tests/test_commit_hook_stamp.py::test_lane_setup_commit_precondition_documented — the workflow omits the commit precondition or the consequence of skipping setup.

## Time used

2026-12-12 00:04:20–00:06:55 UTC, 155 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 00:19:05–00:21:26 UTC, 141 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 13:11:08–13:14:17 UTC, 189 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 13:21:52–13:24:51 UTC, 179 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 18:03:21–18:11:57 UTC, 516 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-12 18:12:23–18:13:12 UTC, 49 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
