---
title: "Research — commit-hook-test-locale"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-2mou
class: bounded
neighbours: [plans/changes/archive/2026-12-07-commit-hook-stamp/spec.md]
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# commit hook test locale — Research

## Topic (bead coding-harness-2mou)

> Measured 2026-12-09 18:19 UTC, job 0226b9 (review review-scoped-recheck, night run 2026-12-09-a): the full make verify before phase 6 went red on test_commit_stamps_staged_held_documents, test_later_commit_abort_keeps_stamp and test_only_commit_keeps_other_staged_edits_in_the_real_index. Git ran in German ('Commit aufgrund leerer Beschreibung abgebrochen.') and the tests look for 'Aborting'. tests/test_commit_hook_stamp.py::_env copies os.environ and pins no LC_ALL. Same tests were green in jobs started from an earlier session. Fix: _env sets LC_ALL=C (or LANGUAGE=C) for every git call. Stopgap in the run: jobs started as 'env LC_ALL=C ...'. Related: coding-harness-10mf (night allow-list, python3 is 3.9).

Stage-2 call, 2026-12-12: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1600 files, 7746 commits, 12 rules.

## Runner exploration — 2026-12-12

# Research: commit-hook-test-locale (bead coding-harness-2mou)

This is the explorer's report for the runner to append to `research.md`. Nothing here is a recommendation. Every fact names its source; the line numbers below are for the reader's orientation only.

## What exists today

- **The failing tests.** `tests/test_commit_hook_stamp.py` defines `test_later_commit_abort_keeps_stamp` (asserts `"Aborting" in erg.stderr` at the `--only` commit and in the `-a` / `-i` loop) and `test_only_commit_keeps_other_staged_edits_in_the_real_index` (asserts `"Aborting" in erg.stderr` after `commit --only ... -m ""`). Both use an empty commit message to make git abort after the hook has run. The string `"Aborting"` is git's English wording, so the assertion depends on git's message locale.
- **`_env` helper.** `tests/test_commit_hook_stamp.py::_env` builds the environment from `os.environ`, drops every `GIT_*` variable, pins `GIT_CONFIG_GLOBAL=/dev/null` and `GIT_CONFIG_NOSYSTEM=1`, prepends the running interpreter's directory to `PATH`, and sets the `STAMP_STAGED_*` clock variables. It does not set `LC_ALL`, `LANG` or `LANGUAGE`, so the caller's locale is inherited.
- **Who calls `_env`.** `_git` (`tests/test_commit_hook_stamp.py::_git`) passes `env=_env(...)` to every git call. Some direct `subprocess.run` calls in the same file also pass `_env`, but at least one does not: the test around line 501 (`/bin/sh` on the hook with `env=_env(PATH=...)`) does pass it, while the check around the hook-installer calls (`INSTALLER` with `--check`, around lines 577, 792 and 999) passes no `env` at all and inherits the process environment.
- **Failure text in the topic.** The bead's topic records (job 0226b9, 2026-12-09) that git printed the German message `Commit aufgrund leerer Beschreibung abgebrochen.` instead of `Aborting commit due to empty commit message`. That job log is not in this worktree; I did not read it. The claim that git emits the German text is therefore taken from the bead, not checked here.
- **Earlier red runs with another cause.** `plans/changes/archive/2026-12-07-commit-hook-stamp/findings.md` (the 2026-11-30 implement attempt) records nine red tests in this file, including `test_later_commit_abort_keeps_stamp` and `test_commit_stamps_staged_held_documents`. The traceback shown is a `dataclasses` `AttributeError` under a Homebrew Python 3.12 interpreter, not a locale message. Those failures are a different cause and are not the locale failure.
- **Precedent for forcing C locale in this repository.**
  - `scripts/stage2.py::run_git` (the helper around line 8516) forces `LC_ALL=C` over the supplied environment and says its purpose is that git's reason stays English.
  - `scripts/adoption.py` and `scripts/job_containment.py` set `LC_ALL: "C"` in their subprocess environments.
  - `tests/test_stage2.py` has tests named `test_run_git_forces_c_locale_and_keeps_every_diagnostic_line`, `test_merge_base_keeps_git_diagnostic_in_c_locale` and `test_trusted_registry_keeps_git_archive_diagnostic_in_c_locale`.
  - `tests/test_repo_settings.py` (around line 1769), `tests/test_tracker_trust.py` (around line 206), `tests/test_beads_start.py` (around lines 459 and 484) and `tests/test_close_merged_beads.py` (`test_utf8_output_survives_ascii_locale`) also set `LC_ALL` to `C` in their environments.
- **Handover note on the runner's git.** `docs/journal/handover/2026-11-13-night-five-lanes.md` records a "root fix `LC_ALL=C` for the runner's git" for the verify-tmp-cleanup lane. That is the only handover I found that mentions the fix for git in the runner. I did not check whether it reached the commit-hook tests.
- **Stopgap in the topic.** The bead says the night jobs were started as `env LC_ALL=C ...`. This is a shell-level workaround outside the tests; nothing in the tree (`scripts/jobs.py`, `scripts/job_containment.py`) was found to set it for these tests.
- **Related bead `coding-harness-10mf`.** The topic names it as a night allow-list issue where `python3` is 3.9. `rg` for `10mf` finds it only in this change's research file; no `plans/changes/night-allow-list` artefact mentions it. Not read further.
- **Plan index.** `plans/INDEX.md` lists `changes/commit-hook-test-locale/research.md` as draft, with no implementation status.

## Where it lives

- Tests: `tests/test_commit_hook_stamp.py` (`_env`, `_git`, `_repo`, `_install_hook`, `_blob`, `_work`, and the three named tests).
- Hook and installer under test: `scripts/hooks/stamp_staged.py` and `scripts/hooks/install_stamp_hook.py` (both copied into the throwaway repository by `_repo` and `_install_hook`).
- Git-runner precedent: `scripts/stage2.py::run_git`, and the `LC_ALL` settings listed above.

## What is unclear

1. **Which assertion fails in `test_commit_stamps_staged_held_documents`.** I read the first part of this test (its setup and the staged documents, roughly lines 195–224) and found no `"Aborting"` or other locale-dependent string in the lines I read. The topic says it went red in the same run. Whether its failure is caused by the locale, and which line of it fails, is not established here: the job log 0226b9 would show it, and it is not in the worktree.
2. **Whether any other test in the file depends on git's wording.** A grep for `Aborting`, `erg.stderr` and `stderr` assertions found the three `"Aborting"` checks and several other `stderr` checks (for example `"stamp_staged" in erg.stderr` around line 488, `"not a staged regular file" in erg.stderr` around line 1044). I did not classify each of them as locale-sensitive or not.
3. **Calls that do not pass `_env`.** The installer calls (`--check`) and the `bd hooks install` call do pass or omit `env` as described above. Whether the hook's own `git` and `python3` calls inside those runs inherit the caller's locale was not traced.
4. **Whether `LC_ALL=C` reaches the hook.** `_env` copies the caller's environment; the hook runs with that environment when it is started through `_git`. I did not confirm that the hook's `git` calls read `LC_ALL` (versus `LANG` or `LANGUAGE`) before the test process starts.
5. **Why the German message appeared.** The topic says the night run's locale was German. I did not check the shell or launcher environment of the night jobs; the handovers from 2026-12-08 and 2026-12-09 would show it.
6. **Scope of the precedent.** I did not verify that `run_git` in `scripts/stage2.py` is the only git launch helper in the runner, nor whether any hook path outside `tests/` runs git without `LC_ALL=C`.

## Files a change would have to touch

Read-only fact: the only files named by the topic are `tests/test_commit_hook_stamp.py` (`_env`) and the bead itself. The other files above (`scripts/hooks/stamp_staged.py`, `scripts/hooks/install_stamp_hook.py`, the `LC_ALL` helpers in `scripts/stage2.py`) are where the same question already has an answer in the code. Which of them a change would touch is for the spec to decide, not this report.

## What I did not read

- The job log of the 2026-12-09 run (job 0226b9) and any night-run handover from 2026-12-08 or 2026-12-09 beyond the ones I listed by name.
- The full bodies of `test_commit_stamps_staged_held_documents` (after its first 30 lines) and the other `stderr` assertions in `tests/test_commit_hook_stamp.py`.
- The `.beads/hooks/*` scripts, `scripts/hooks/stamp_staged.py` and `scripts/hooks/install_stamp_hook.py` beyond what the test file shows about them.
- Bead `coding-harness-10mf` (no artefact in the repository carries it).
