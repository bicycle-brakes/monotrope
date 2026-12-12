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

## Acceptance criteria

1. When the installed stamp hook runs in a checkout with an executable `.venv/bin/python`, it invokes that checkout's interpreter for `stamp_staged.py` regardless of the `python3` on PATH.
   *Refuted by:* a system Python sentinel runs, or the checkout interpreter is not invoked.
2. When that interpreter is missing or not executable, the stamp hook reports how to prepare the environment and fails the commit without invoking system Python.
   *Refuted by:* the hook skips stamping, permits the commit, invokes system Python, or gives no preparation instruction.
3. When the stamp script fails, the hook fails the commit.
   *Refuted by:* a nonzero stamp result permits the commit.
4. When `/workflow-start` opens a change in a prepared checkout, its documented command invokes `.venv/bin/python`.
   *Refuted by:* the command invokes PATH Python or cannot open the change using the prepared environment.
5. When a Python workflow command in the researched instruction files or non-bootstrap Make targets is presented, it selects `.venv/bin/python` for repository scripts and Python modules.
   *Refuted by:* an in-scope command still prescribes bare `python3` or runs with a PATH Python sentinel.
6. When an in-scope workflow command needs the checkout interpreter and it is absent or not executable, it fails visibly rather than falling back to system Python.
   *Refuted by:* the command succeeds via PATH Python or reports success without doing the work.
7. When the stamp hook is installed or repaired, its generated block has the same interpreter selection and failure behavior as criteria 1–3.
   *Refuted by:* reinstalling the hook restores the PATH lookup, permits a missing interpreter, or hides a stamp failure.
8. When the night permission profile is used with the documented `.venv/bin/python` commands, those commands match an allowed rule.
   *Refuted by:* the profile does not match the documented invocation.
9. When a future edit reintroduces bare `python3` in the in-scope workflow commands or generated stamp hook, an automated check fails.
   *Refuted by:* such a regression passes the check.

## Non-goals

- Changing `scripts/stage2.py`, including its own usage and hint text, while the runner split is in progress; handle that text after stage 1 of the split (bead `coding-harness-vg9`).
- Removing `venv_guard`, supporting Python 3.9 for repository scripts, or changing the verify runner's interpreter-selection contract.
- Replacing the system interpreter used to bootstrap `make venv`, changing Python installation, or changing unrelated historical examples.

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

[DETAIL] The regression check covers the explicitly researched instruction files and the generated hook, rather than all historical repository text; this makes the agreed scope measurable without rewriting history.
