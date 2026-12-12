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

1. Change `scripts/hooks/install_stamp_hook.py` to generate a hook that resolves the checkout root, invokes its `.venv/bin/python`, reports `make venv` and exits nonzero when unavailable, and propagates the stamp script's failure. Preserve existing non-stamp hook content. The orchestrator updates the held `.beads/hooks/pre-commit` through the installer after the accepted attempt; do not hand-write the generated block.
2. Change `Makefile` non-bootstrap targets to invoke `.venv/bin/python` for scripts and modules; keep the `PYTHON` choice and commands needed to create `.venv`. Change `tests/test_commit_hook_stamp.py` to exercise installation, invocation with a PATH sentinel, missing and non-executable environments, and nonzero stamp exit. Add `tests/test_no_system_python.py` for executable workflow commands, the permission rule and a regression scan of the named instruction files and generated hook, excluding bootstrap and the explicitly deferred runner-owned text.
3. After the accepted implementation attempt, the orchestrator applies held-path edits: `AGENTS.md`, `.claude/commands/workflow-start.md`, `tools/claude-code/skills/handover/SKILL.md`, and `prompts/01-explore.md`, `prompts/02-spec.md`, `prompts/02a-spec-review.md`, `prompts/02b-design.md`, `prompts/03-plan.md`, `prompts/04-implement.md`, `prompts/04b-review-loop.md`, `prompts/06-review.md`, `prompts/07-commit.md`, `prompts/research-recheck.md` prescribe `.venv/bin/python` for in-scope commands. Change `docs/WORKFLOW.md` likewise and preserve its description of verify's selection contract. Check `tools/claude-code/night-settings.json` for the existing matching `.venv/bin/python` permission; change it only if necessary to admit those invocations, without broadening other permissions. Install the maintained Claude Code assets with `tools/claude-code/install.sh` when applying those changes.
4. Run `.venv/bin/python -m pytest tests/test_commit_hook_stamp.py tests/test_no_system_python.py -q`, then `python3 scripts/jobs.py start -- make verify` and inspect the detached job's result. Repeat the targeted checks and full verification after the orchestrator's held-path edits; the full run must measure the final tree.

Explore fallback: on 2026-12-12 explore used the Stage-1 Haiku route, model `claude-haiku-5-5` at `claude-code-plan`; the reason for that route is not recorded in `research.md`.

Do not change `scripts/stage2.py`, `scripts/venv_guard.py`, `scripts/verify_all.sh`, bootstrap interpreter selection, or historical documents. The existing verify override remains available.

## Criterion ledger

- 1: not yet written tests/test_commit_hook_stamp.py::test_stamp_hook_uses_checkout_python — PATH Python runs or checkout Python is bypassed.
- 2: not yet written tests/test_commit_hook_stamp.py::test_stamp_hook_refuses_unavailable_checkout_python — missing or non-executable Python permits a commit or lacks guidance.
- 3: not yet written tests/test_commit_hook_stamp.py::test_stamp_hook_propagates_stamp_failure — a failing stamp permits a commit.
- 4: not yet written tests/test_no_system_python.py::test_workflow_start_uses_checkout_python — the documented command selects PATH Python or cannot open a change.
- 5: not yet written tests/test_no_system_python.py::test_workflow_commands_use_checkout_python — an in-scope command uses bare Python.
- 6: not yet written tests/test_no_system_python.py::test_workflow_commands_fail_without_checkout_python — a command falls back or succeeds with no environment.
- 7: not yet written tests/test_commit_hook_stamp.py::test_installed_stamp_hook_preserves_python_contract — installation produces a hook with different behavior.
- 8: not yet written tests/test_no_system_python.py::test_night_profile_allows_checkout_python — the invocation does not match the permission rule.
- 9: not yet written tests/test_no_system_python.py::test_no_bare_python_in_workflow_entry_points — a bare Python regression passes.

## Time used

2026-12-12 00:04:20–00:06:55 UTC, 155 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
