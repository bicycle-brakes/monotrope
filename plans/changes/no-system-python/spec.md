---
title: "Spec — no-system-python"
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
tags: [spec, python]
class: bounded
adr_files: []
---

# Spec — no-system-python

The checkout's hooks and documented workflow use its locked Python environment instead of accidentally selecting the system interpreter (bead `coding-harness-nysb`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- On 2026-12-10 the main checkout's system Python was 3.9.6 and its virtual environment was 3.12.15. The commit hook reported stamping as not measured, and `/workflow-start` failed to import YAML (research, maintainer's night-run evidence, 2026-12-10).
- At the researched revision the stamp hook selects `python3` from PATH, while workflow instructions and Make targets also prescribe bare `python3`; the guard cannot reliably re-execute on Python 3.9 (research, 2026-12-12).

## Scope and terms

A framework checkout is identified as in `scripts/venv_guard.py`. Its root is the root of the worktree where the command or commit runs, not the shared main checkout. A prepared checkout has an executable `.venv/bin/python` with the requirements installed. Commands shown with a relative path are run from that root.

The instruction files in scope are `AGENTS.md`, `README.md`, `docs/WORKFLOW.md`, `.claude/commands/workflow-start.md`, `tools/claude-code/skills/handover/SKILL.md`, and `prompts/01-explore.md`, `02-spec.md`, `02a-spec-review.md`, `02b-design.md`, `03-plan.md`, `04-implement.md`, `04b-review-loop.md`, `06-review.md`, `07-commit.md`, and `research-recheck.md` under `prompts/`. In-scope commands start a repository script or module with bare `python3`, including documented `scripts/stage2.py` calls. A line pinned word for word by a test or the runner remains unchanged and is named in the pull request. Existing `.venv/bin/python3` commands, prose describing verify selection, and `python3 ~/.claude/night.py` remain unchanged.

The in-scope Make targets are `change`, `index`, `report`, `findings-per-model`, `leakcheck`, `gates`, `close-merged`, and `archive`. `test`, `staleness`, `venv`, `lock`, `verify`, and `PYTHON ?=` remain unchanged.

## Acceptance criteria

1. When the stamp hook runs in a framework worktree with an executable `.venv/bin/python` and a stamp script, it invokes that worktree's interpreter for the script regardless of PATH.
   *Refuted by:* a system Python sentinel runs or the worktree interpreter is bypassed.
2. When the framework worktree interpreter is missing or not executable and the stamp script exists, the hook fails the commit and names `make venv` in its diagnostic.
   *Refuted by:* the commit proceeds, system Python runs, or the diagnostic omits `make venv`.
3. When the stamp script exits nonzero, the hook fails the commit.
   *Refuted by:* a nonzero stamp result permits the commit.
4. When `/workflow-start` opens a change in a prepared checkout, its documented command invokes `.venv/bin/python` from the worktree root.
   *Refuted by:* the command invokes PATH Python or cannot open the change in a prepared checkout.
5. When an in-scope instruction or Make recipe starts a repository script or module, it uses `.venv/bin/python` subject to the stated exceptions.
   *Refuted by:* an unexcepted command starts with bare `python3` or a rewritten command uses another interpreter.
6. When an in-scope Make target runs without an executable `.venv/bin/python`, it exits nonzero without falling back to system Python.
   *Refuted by:* a target succeeds or runs a PATH Python sentinel; the shell's error is sufficient evidence of visible failure.
7. When the stamp hook is installed or repaired, its generated block has the same behavior as criteria 1–3 and 10–12.
   *Refuted by:* a freshly installed block behaves differently from the tracked block in any of those cases.
8. When this change writes a workflow Python command, its invocation begins with `.venv/bin/python `, the prefix of the existing night profile rule.
   *Refuted by:* a newly written invocation uses another prefix.
9. When a future edit reintroduces an unexcepted command beginning with the token `python3` in a code span, code block, or Make recipe in scope, an automated check fails.
   *Refuted by:* such a regression passes; `.venv/bin/python3` and running prose do not count. The check reads both the installer block and tracked hook.
10. When no repository root or no stamp script is found, the hook reports the skip and permits the commit.
    *Refuted by:* either condition blocks the commit or is silently skipped.
11. When a checkout is not a framework checkout, the hook retains its existing block behavior.
    *Refuted by:* a kit instance without a virtual environment is newly refused by the framework-only rule.
12. When the checkout interpreter runs but the currency gate cannot be imported, the stamp script reports that measurement was not performed and permits the commit.
    *Refuted by:* that state blocks the commit or is reported as measured.
13. When the hook behavior is documented, the warning description distinguishes the missing framework interpreter, which blocks, from an unimportable currency gate, which does not.
    *Refuted by:* the workflow still describes a missing framework interpreter as a warning-only case.

## Non-goals

- Changing `scripts/stage2.py`, including its own usage and hint text, while the runner split is in progress; handle that text after stage 1 of the split (bead `coding-harness-vg9`).
- Removing `venv_guard`, supporting Python 3.9 for repository scripts, or changing the verify runner's interpreter-selection contract.
- Changing the night permission profile or its existing `python3 scripts/*` rule.
- Replacing the system interpreter used to bootstrap `make venv`, changing Python installation, or changing unrelated historical examples.

The missing-interpreter behavior replaces criterion 7 of the archived `commit-hook-stamp` spec only for framework checkouts; its other warning cases remain.

## Protected areas

- Customer-instance content stays outside this framework change.
- `scripts/stage2.py` stays untouched during the runner split.

## Definition of Done

- `make verify` green on the final implementation, including held-path edits.
- The workflow instructions and tests listed in `plan.md` move with the code; no ADR changes.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes `coding-harness-nysb` and its last commit carries `Closes-Bead: coding-harness-nysb`.
- Special runs: none.

## Open decisions

[DETAIL] The regression check covers the named files and exceptions, because this makes the settled scope measurable without rewriting historical text.

[DETAIL] The shell diagnostic suffices for missing interpreters in Make targets; documented commands need no extra guard, keeping the change bounded.
