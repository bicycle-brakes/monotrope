---
title: "Decisions — no-system-python"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-nysb
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — no-system-python

## SKIP · interview

status: skipped
reason: bounded bug whose direction the maintainer set in the bead — on 2026-12-10 he asked for the cause to be solved durably, and on 2026-12-11 (interview with claude-bddh, answer "a") he made it a P1 bug with the stated goal that hooks and skills call `.venv/bin/python` and fail loudly when it is missing. Scope limit from the plan of night run 2026-12-11-a — `scripts/stage2.py` stays untouched while the runner is split (bead coding-harness-vg9). Texts in held paths go to him as exact wording in the pull request; no choice is left for an interview at night.

## Flash spec round — settled by the orchestrator (2026-12-12)

Twenty-four rows of the cheap first round (deepseek-v4.1-flash, five passes), all taken; they fall into seven groups. Each settlement stays inside the bead's text and the maintainer's stated goal (hooks and skills call `.venv/bin/python` and fail loudly when it is missing); the Opus round reviews the result. Nothing here was run, except that `make venv` in a worktree of this night produced `.venv/bin/python` (2026-12-12, worktree runner-modules-relaxed-check).

- **FS-1 · which interpreter, which root (F1-2, F3-1, F3-4, F4-3, F5-1):** the name is `.venv/bin/python` everywhere this change writes one; it is the name the night profile's recorded rule matches. The root is the root of the worktree in which the command or the commit runs (`git rev-parse --show-toplevel`), never the main checkout's: every lane worktree has its own environment from the lane setup, and one without it is exactly the unprepared state that must be visible. Existing `.venv/bin/python3` spellings in the documents stay; they are not bare.
- **FS-2 · the hook fails closed, and what that replaces (F3-2, F4-2, F1-6, F3-5):** in a framework checkout the hook block fails the commit when `.venv/bin/python` is missing or not executable, and its message names `make venv`. This is the maintainer's answer of 2026-12-11 recorded in the bead; it replaces, for this one path, criterion 7 of the archived change commit-hook-stamp ("missing Python 3 … exits zero") and the matching sentence under "What passes with a warning" in `docs/WORKFLOW.md`, which moves in the same pull request. The other skip paths of the block (no repository root, no `stamp_staged.py`) keep their notice and exit zero. A repository that is not a framework checkout — a kit instance, as `scripts/venv_guard.py` tells one apart — keeps today's block behaviour. The suite's throwaway repositories get the interpreter from the fixture: it links the running interpreter as `.venv/bin/python` in the repository it builds; the hook gets no override variable.
- **FS-3 · an interpreter that runs but cannot measure (F1-3, F4-1, F5-2):** unchanged. When the checkout's interpreter runs and the currency gate is not importable, `stamp_staged.py` still reports "not measured" and exits zero, as criterion 7 of commit-hook-stamp says. The incident of 2026-12-10 was the wrong interpreter, which FS-1 and FS-2 end; an environment built without its requirements is named as a limit in the plan and goes to the maintainer as a question, not into this change.
- **FS-4 · which documented commands move (F1-1, F5-4):** every command line in the researched instruction files that starts a repository script or module with bare `python3` moves to `.venv/bin/python`, the `python3 scripts/stage2.py <verb>` lines in the documents and prompts included: they are the commands that fail on Python 3.9. Deferred is only the text inside `scripts/stage2.py` itself. If a test or the runner pins one of those document lines word for word, that line stays, and the pull request lists it. `README.md` joins the scope for its three command lines and the sentence about activation (row F5-4 names lines 165, 211, 234–235). Not moved: prose that describes the verify runner's selection, and `python3 ~/.claude/night.py`, which starts a file outside the checkout.
- **FS-5 · the Makefile (F1-4, F5-3, F3-3):** `test` and `staleness` keep their recipes word for word, because `tests/test_ci.py` pins them against `decisions/gates.yaml`; that file is not touched. `venv`, `lock`, the `PYTHON ?=` line and `verify` stay as they are (bootstrap and the verify runner's own selection, a non-goal). Every other target that starts a repository script moves to `.venv/bin/python`.
- **FS-6 · "fails visibly" and the night profile (F1-8, F3-6, F5-5, F1-7, F3-7, F4-4):** the criterion on visible failure covers the Make targets only: without `.venv` such a target exits non-zero, and the shell's own message is enough; documented commands get no guard and no hint. The night profile is not edited (the change night-allow-list records its rules); its criterion becomes a static one — every command this change writes begins with `.venv/bin/python `, the prefix of the recorded rule — and is checked by the test of FS-7. The profile's `Bash(python3 scripts/*)` rule stays.
- **FS-7 · the regression check (F1-5):** one test holds the list of files in scope and the exceptions of FS-4 and FS-5 by file and wording. It fails on a command that begins with the token `python3` in a code span, a code block or a Make recipe of those files; a path such as `.venv/bin/python3` and running prose do not count. For the hook it reads both the installer's block text and the tracked `.beads/hooks/pre-commit`.

Decided here without the maintainer and listed for him in the handover: FS-2's limit to framework checkouts, and FS-3 (an environment that cannot measure still lets the commit through).

## Spec-review round 1 (Opus) — lane parked for the maintainer (2026-12-12)

Fourteen rows (job 20261212T004320Z-4604c7): 3 MAJOR, 6 ambiguity, 5 MINOR. The orchestrator settles none of them: the three MAJOR rows and row S-3 decide what this change is, and they are the maintainer's. The spec is not edited until he has answered.

What the review shows: the change is larger than the class `bounded` the orchestrator gave it at night. Moving the documented commands and the Make recipes reaches CI, four existing test files, text that travels with the kit, and needles in `tests/test_stage2.py`.

Questions, each with the orchestrator's recommendation:

1. **Slice (S-6, S-7, S-8, S-1, S-2, S-5, S-10, S-12, S-13, S-14).** Recommended: this change keeps only the commit hook and the `/workflow-start` command — the two places that failed on 2026-12-10 — and the documented commands and Make recipes become a second change with its own interview. Reasons: CI is a framework checkout without `.venv` and at least one test there runs a Make target (S-6); four test files hand the recipes a fake `python3` through PATH, and one of them would start the real archiver with `--write` (S-7); `prompts/` and `docs/WORKFLOW.md` travel with the kit, where an instance may have no `.venv` (S-8); the needles for the `stage2.py` commands sit in `tests/test_stage2.py`, which the runner split rewrites mechanically (S-2).
2. **What is a framework checkout for the hook (S-3, S-4).** The guard's two-file test also matches the instance `lakeswitch-ai`, as this repository's documents describe it; the hook would refuse commits there and name `make venv`, although the Makefile does not travel. Recommended: the hook fails closed only where the Makefile with a `venv` target stands in the worktree root; elsewhere it keeps today's block.
3. **The other hooks (S-9).** The PreToolUse policy hook, the session-start hook and the `tools/bd` call start repository scripts with the `python3` on PATH. Recommended: in scope of the first slice, since the maintainer's goal names "hooks and skills".
4. **The docstring of `stamp_staged.py` (S-11).** Recommended: it moves with the behaviour, in the first slice.

## Q-1 · The size of this change after spec-review round 1

asked: 2026-12-12
answer: '"Verkleinern (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: the first Opus round showed that the change is larger than the class `bounded` (question 1 of the parked list above).
  Intention: fix the two places that failed on 2026-12-10 without pulling CI, the Make recipes and the travelling kit texts into one change.
  Today: the spec covered the commit hook, `/workflow-start`, every documented command and eight Make targets.
  Repository change: this change keeps the commit hook and the `/workflow-start` command; the documented commands, the Make recipes and the other callers become a second change (bead coding-harness-ug8r).
  Architecture change: none.

Answered on 2026-12-12 in the window of the watch session claude-mp and relayed by it; the night session did not hear it itself. The three further questions he left to the session, large points excepted; they are answered below.

In the context of a change that had grown past its class, facing a choice between redoing it as a larger change and cutting it down, we decided to keep only the commit hook and `/workflow-start` (maintainer, relayed by the watch session), to fix what failed, accepting that documented commands keep the system interpreter until the second change. — 2026-12-12

## Q-2 · The three further questions of the parked list

asked: 2026-12-12
answer: 'answered by the night session, as the maintainer left them to the session'
answered_by: orchestrator
status: answered
context: |
  Topic: questions 2 to 4 of the parked list: the framework test of the hook, the other callers of `python3`, the docstring of `stamp_staged.py`.
  Intention: keep the narrowed change narrow and never block a commit in an instance that has no Makefile.
  Today: each question carried a recommendation; the one on the other callers said they belong to the first change.
  Repository change: (2) the hook fails closed only where a Makefile with a `venv` target stands in the worktree root, elsewhere it keeps today's block; (3) the PreToolUse policy hook, the session-start hook and the `tools/bd` call go to the second change, against the earlier recommendation, because the maintainer's answer to Q-1 names only the commit hook and `/workflow-start` and the policy hook is configured in `.claude/settings.json`; (4) the docstring of `stamp_staged.py` moves with the behaviour, in this change.
  Architecture change: none.

In the context of three questions left to the session, facing an earlier recommendation that would widen what the maintainer had just cut, we decided to keep the other callers out and to take the other two recommendations, to stay within his answer, accepting that three callers still start the system interpreter until the second change. — 2026-12-12

## Q-3 · Open for the maintainer: the edit of the `/workflow-start` command file

asked: 2026-12-12
answer: '"Ich wende den Patch an (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: the plan gives the orchestrator the edit of `.claude/commands/workflow-start.md`. The night session's permission mode refused that edit on 2026-12-12, so the edit was not made and no other way was tried. The implementation (job fe6e54) had failed before, both attempts, because its two new tests for the command require that edit.
  Intention: finish the change; the spec (criteria 4 and 10) is reviewed with no open row.
  Today: the command file runs `python3 scripts/new_change.py`.
  Recommendation: the maintainer, or a session allowed to edit commands, makes this edit — the command line becomes `.venv/bin/python scripts/new_change.py '<name>' --bead '<id>'`, followed by the paragraph "The interpreter is the worktree's own environment, with no fallback: never run the script with any other interpreter. If `.venv/bin/python` is missing or cannot be executed, report that failure, say to run `make venv` in this worktree, and stop." Then the implementation is started again. A patch with this text lies beside the night run's log as `nysb-workflow-start.patch`; whether it applies was not checked.
  Repository change: one held command file.
  Architecture change: none.

Answered on 2026-12-12 in the window of the watch session claude-mp and relayed by it; the night session did not hear it itself. On his word the watch session applied `nysb-workflow-start.patch` in this worktree with `git apply`; the night session compared the diff with the patch and committed it.

In the context of a command file the night session's permission mode would not let it edit, facing a choice about who makes the edit, we decided to have the prepared patch applied from the watch window (maintainer, relayed), to finish the change without loosening the night permissions, accepting a hand step on a held file that the pull request names. — 2026-12-12

## Q-4 · Finishing the implementation by hand

asked: 2026-12-12
answer: '"Handabschluss (Empfohlen)"'
answered_by: maintainer
status: answered
context: |
  Topic: the implementation (job cb5891, both attempts) failed on one existing test, `tests/test_commit_hook_stamp.py::test_tracked_hook_calls_the_stamp`: it asks that the committed `.beads/hooks/pre-commit` holds the block the installer writes. The change alters that block; plan step 3 lets the orchestrator regenerate the held hook only after an accepted attempt, and the model may not edit it. No attempt can pass in that order.
  Intention: finish the change; the spec is reviewed with no open row and the command file is committed.
  Today: the last attempt stands uncommitted in the worktree `no-system-python-3`; the command-file tests pass there.
  Recommendation: a hand finish, as on 2026-11-17 for pi-neutral-paths — the orchestrator takes the last attempt's changes unchanged, runs `.venv/bin/python scripts/hooks/install_stamp_hook.py`, runs the full check, commits only on green, and the pull request names both hand steps. The other way, a runner change that regenerates held files before its check, is a runner change and waits for the runner split.
  Repository change: the last attempt's files and the regenerated held hook `.beads/hooks/pre-commit`, committed by the orchestrator.
  Architecture change: none.

Answered on 2026-12-12 about 22:30 UTC in the window of the watch session claude-mp (the time is the watch session's statement) and relayed by it; the night session did not hear the answer itself.

In the context of a change no attempt could pass while the held hook lagged behind its installer, facing a hand finish or a runner change that waits for the split, we decided to finish by hand (maintainer, relayed by the watch session), to deliver the reviewed change now, accepting two named hand steps on held files. — 2026-12-12

## Opus round 2 — settled by the orchestrator (2026-12-12)

Five rows, all taken; nothing here was run.

- **FS-9 · `/workflow-start` without an environment (S-15, MAJOR):** the command is `.venv/bin/python scripts/new_change.py` with no fallback of any kind; where the interpreter is missing it fails, and the command file says to run `make venv`. This follows the goal the maintainer stated for this bead: hooks and skills fail loudly.
- **FS-10 · the four small rows together (S-16 to S-19):** the framework test is a rule line beginning `venv:` in the file named `Makefile` in the worktree root; "cannot be imported" means an `ImportError`, as the script treats it today; a repair replaces the block an earlier installer wrote; the workflow's description of the hook names the environment as a precondition of a commit, and the `AGENTS.md` sentence waits for bead coding-harness-ug8r.

## Verification after the hand finish

The full `make verify` ran on 2026-12-13 on the tree committed as `9fa88edaa`: exit 0, 9346 passed, 17 skipped. It ran as a plain background command and not as a detached job, against the rule of `AGENTS.md`; inside a job three unrelated tests fail on `main` too (bead coding-harness-mm7c). The two runs before it, inside jobs, failed only on those three tests and, in one, on date stamps.
