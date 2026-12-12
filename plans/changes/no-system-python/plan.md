---
title: "Plan — no-system-python"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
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
For you:     Workflow commands and the stamp hook use the checkout's Python environment instead of the system Python.
Done when:   Tests show the right interpreter runs, missing environments fail visibly, and regressions are caught.
Appetite:    4 hours for implementation and repairs; stop at the limit.
Not now:     The runner's own hints, Python 3.9 support, or changes to verify's interpreter selection.
Pre-mortem:  suppose it failed: most likely because a documented entry point still selects system Python.
Starts unless you say stop.
```

## Steps

1. In `scripts/hooks/install_stamp_hook.py`, generate the block that identifies a framework checkout as `scripts/venv_guard.py` does, resolves the current worktree root, uses its `.venv/bin/python`, fails with `make venv` when unavailable, and propagates a nonzero stamp result. Preserve the existing non-framework behavior and no-root/no-script skip paths. Leave `scripts/hooks/stamp_staged.py` unchanged: an unimportable currency gate remains warning-only.
2. In `Makefile`, change only `change`, `index`, `report`, `findings-per-model`, `leakcheck`, `gates`, `close-merged`, and `archive` to use `.venv/bin/python`. Leave `test`, `staleness`, `venv`, `lock`, `verify`, and `PYTHON ?=` verbatim. In `tests/test_commit_hook_stamp.py`, update assertions and the throwaway repository fixture to link the running interpreter as `.venv/bin/python`; exercise framework and kit checkouts, linked worktrees, unavailable interpreters, skip paths, unimportable currency gate, and nonzero stamp results without an override variable. Add `tests/test_no_system_python.py` with the scope and exceptions from the spec, including mutation checks for code spans, blocks, recipes and both hook sources, and exercise the Make targets without the environment.
3. After the accepted implementation attempt, the orchestrator runs the installer to update held `.beads/hooks/pre-commit`; do not hand-write its generated block. The orchestrator updates held `AGENTS.md`, `README.md`, `.claude/commands/workflow-start.md`, and `prompts/01-explore.md`, `prompts/02-spec.md`, `prompts/02a-spec-review.md`, `prompts/02b-design.md`, `prompts/03-plan.md`, `prompts/04-implement.md`, `prompts/04b-review-loop.md`, `prompts/06-review.md`, `prompts/07-commit.md`, and `prompts/research-recheck.md` to use the specified spelling for in-scope commands. Update `README.md`'s activation sentence and the three command lines as specified. Update `docs/WORKFLOW.md` for those commands and the hook warning distinction, preserving verify selection. Update `tools/claude-code/skills/handover/SKILL.md` for in-scope commands and install the maintained Claude Code assets with `tools/claude-code/install.sh`. List any word-for-word pinned command left unchanged in the pull request.
4. Run `.venv/bin/python -m pytest tests/test_commit_hook_stamp.py tests/test_no_system_python.py -q`, then `python3 scripts/jobs.py start -- make verify` and inspect the detached job result. Repeat targeted checks after held-path edits; full verification must measure the final tree.

Explore fallback: on 2026-12-12 explore used the Stage-1 Haiku route, model `claude-haiku-5-5` at `claude-code-plan`; the reason is not recorded in `research.md`.

Do not change `scripts/stage2.py`, `scripts/venv_guard.py`, `scripts/verify_all.sh`, `decisions/gates.yaml`, `tools/claude-code/night-settings.json`, bootstrap selection, or historical documents. A checkout environment whose interpreter runs but cannot import the currency gate still permits an unstamped commit; bring this limit to the maintainer, as recorded in `decisions.md`.

## Criterion ledger

- 1: not yet written tests/test_commit_hook_stamp.py::test_stamp_hook_uses_checkout_python — PATH Python runs or the worktree interpreter is bypassed.
- 2: not yet written tests/test_commit_hook_stamp.py::test_stamp_hook_refuses_unavailable_checkout_python — absence or non-executability permits a commit or omits guidance.
- 3: not yet written tests/test_commit_hook_stamp.py::test_stamp_hook_propagates_stamp_failure — a failing stamp permits a commit.
- 4: not yet written tests/test_no_system_python.py::test_workflow_start_uses_checkout_python — the documented command selects PATH Python or cannot open a change.
- 5: not yet written tests/test_no_system_python.py::test_workflow_commands_use_checkout_python — an unexcepted command uses bare Python.
- 6: not yet written tests/test_no_system_python.py::test_make_targets_fail_without_checkout_python — a target succeeds or runs PATH Python without the environment.
- 7: not yet written tests/test_commit_hook_stamp.py::test_installed_stamp_hook_preserves_python_contract — a freshly installed block behaves differently.
- 8: not yet written tests/test_no_system_python.py::test_written_commands_match_night_rule — a newly written command uses another prefix.
- 9: not yet written tests/test_no_system_python.py::test_no_bare_python_in_workflow_entry_points — a scoped bare Python mutation passes.
- 10: not yet written tests/test_commit_hook_stamp.py::test_stamp_hook_preserves_skip_paths — no root or script blocks or skips silently.
- 11: not yet written tests/test_commit_hook_stamp.py::test_stamp_hook_preserves_kit_behavior — a kit checkout is newly blocked.
- 12: not yet written tests/test_commit_hook_stamp.py::test_unimportable_currency_gate_still_warns — the state blocks or is reported as measured.
- 13: not yet written tests/test_no_system_python.py::test_hook_warning_documentation — the workflow describes the missing framework interpreter as warning-only.

## Time used

2026-12-12 00:04:20–00:06:55 UTC, 155 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 00:19:05–00:21:26 UTC, 141 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
