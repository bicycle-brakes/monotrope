---
title: "Spec — no-system-python"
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
tags: [spec, python]
class: bounded
adr_files: []
---

# Spec — no-system-python

The stamp hook and `/workflow-start` use the current worktree's Python environment (bead `coding-harness-nysb`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- On 2026-12-10 the main checkout's system Python was 3.9.6 and its virtual environment was 3.12.15; the stamp hook reported its measurement unavailable and `/workflow-start` failed to import YAML (research, night-run evidence).
- On 2026-12-12 the hook and `/workflow-start` selected `python3` from PATH, while the guard could not reliably re-execute under Python 3.9 (research).

## Terms and scope

A framework worktree for this hook has a file named `Makefile` at its root containing a rule line beginning `venv:` (decisions Q-2 and FS-10); targets from included files, other makefile names or multi-target rules do not qualify. The root is that of the worktree where the commit runs, not the shared main checkout. A prepared worktree has an executable `.venv/bin/python` with the requirements installed. `/workflow-start` runs its command from the worktree root.

## Acceptance criteria

1. When the stamp script exists in a framework worktree with an executable `.venv/bin/python`, the hook invokes that worktree's interpreter for it regardless of PATH.
   *Refuted by:* a PATH Python sentinel runs or the worktree interpreter is bypassed.
2. When the stamp script exists in a framework worktree whose `.venv/bin/python` is missing or not executable, the hook fails the commit and names `make venv` in its diagnostic.
   *Refuted by:* the commit proceeds, PATH Python runs, or the diagnostic omits `make venv`.
3. When the stamp script exits nonzero, the hook fails the commit.
   *Refuted by:* a nonzero stamp result permits the commit.
4. When `/workflow-start` opens a change in a prepared worktree, its command invokes `.venv/bin/python scripts/new_change.py` from that root with the validated arguments.
   *Refuted by:* the command invokes PATH Python or cannot open the change in a prepared worktree.
5. When the hook is installed or repaired, its generated block has the same behavior as criteria 1–3 and 6–8.
   *Refuted by:* a freshly installed or repaired block behaves differently in any of those cases, including running an old PATH Python block alongside the new block.
6. When the hook cannot find the repository root or the stamp script, it reports the skip and permits the commit.
   *Refuted by:* either condition blocks the commit or is silently skipped.
7. When a worktree does not have a root Makefile with a `venv` target, the hook retains its existing block behavior.
   *Refuted by:* such a checkout without a virtual environment is newly refused; its existing `python3 "$_stamp_root/scripts/hooks/stamp_staged.py"` call remains available.
8. When importing the currency gate under the checkout interpreter raises `ImportError`, the stamp script reports that measurement was not performed and permits the commit.
   *Refuted by:* that state blocks the commit or is reported as measured.
9. When the hook's warning behavior is described in `docs/WORKFLOW.md` or the `scripts/hooks/stamp_staged.py` docstring, it distinguishes the unavailable framework interpreter, which blocks, from a currency-gate import that raises `ImportError`, which does not.
   *Refuted by:* either description says a missing framework interpreter merely warns or that an `ImportError` from the gate blocks.

10. When `/workflow-start` has no executable worktree interpreter, it fails without any fallback and its command file directs the user to run `make venv`.
   *Refuted by:* it runs another interpreter, succeeds, or omits that guidance.
11. When the installer repairs a hook containing the earlier `STAMP STAGED v1` block, it replaces that block.
   *Refuted by:* the old block remains alongside the replacement.
12. When `docs/WORKFLOW.md` describes lane setup or the stamp hook, it states that the worktree environment is a precondition for a commit in a framework worktree when the stamp script exists, including when lane setup is skipped.
   *Refuted by:* the description permits a commit without the environment or omits the consequence of skipping setup.

## Non-goals

- Other documented commands, Make recipes, the PreToolUse policy hook, session-start hook and `tools/bd` caller are deferred to the separate change (bead `coding-harness-ug8r`).
- Changing `scripts/stage2.py` or its own usage and hints during the runner split (bead `coding-harness-vg9`).
- Removing `venv_guard`, adding Python 3.9 support, changing verify's interpreter selection, the night permission profile, or environment bootstrap. The lane setup sentence in `AGENTS.md` is deferred to the separate change (bead `coding-harness-ug8r`).

The missing-interpreter behavior replaces criterion 7 of the archived `commit-hook-stamp` spec only for framework worktrees; its other warning cases remain.

## Protected areas

- Customer-instance content stays outside this framework change.
- `scripts/stage2.py` stays untouched during the runner split.

## Definition of Done

- `make verify` green on the final implementation, including held-path edits.
- The hook documentation and tests in `plan.md` move with the code; no ADR changes.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes `coding-harness-nysb` and its last commit carries `Closes-Bead: coding-harness-nysb`.
- Special runs: none.

## Open decisions

[DETAIL] The worktree's literal `.venv/bin/python` is required, including in linked worktrees, because each lane owns its environment and the night profile matches this spelling.
