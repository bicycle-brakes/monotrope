---
title: "Research — stamp-during-merge"
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-y6h0
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# stamp during merge — Research

## Topic (bead coding-harness-y6h0)

> Measured 2026-11-23 on fix/repair-hand-held-rows (merge 6228348b): after pr_sync merge-main, check_frontmatter_current counts the merge commit as each merged-in file's last change, so --stamp bumped updated: in about twenty files of four other changes plus two handovers and gate-catalog.md; the lane's pull request then carries stamp-only diffs of other changes (review-loop row L3-6). Reverting them to origin/main's content makes them stale again (the revert is a new change). What: the gate dates a file by the last commit that changed its content relative to origin/main (or ignores merge commits whose result equals the merged-in side), so a merge needs no stamps; --stamp touches only files whose content differs from origin/main. Related: coding-harness-5v6t (UTC vs local date).

Stage-2 call, 2026-12-13: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1655 files, 7997 commits, 12 rules.

## Runner exploration — 2026-12-13

Research for `stamp-during-merge` (bead coding-harness-y6h0), from read-only inspection of this worktree. I did not run `prepare-explore` or `explore`: the explorer role here has read-only tools and runs no commands, so the Stage-2 steps and the receipt are for the orchestrator.

**What exists today**

- `scripts/check_frontmatter_current.py` is the currency gate. Its docstring and `history_dates` / `_History.dates` date each clean held file by the newest non-merge commit that changed it, replaying `git log -1 --no-merges -- <file>` with `log.follow` off over one batched `git log HEAD` (`HISTORY_ARGS`). For a merge, the replay follows the first parent the file is unchanged against, and a merge is never itself the answer. The module comment says the same.
- `check_frontmatter_current.findings` compares `updated:` with that reference date (`STALE` when older, `FUTURE` when later than tomorrow UTC). A file that is modified or untracked is measured against today, or against the runner's stamp day through `HARNESS_STAMPED` / `HARNESS_STAMP_DAY` (`stated_stamps`, `stated_today`).
- `check_frontmatter_current.run` with `--stamp` calls `stamp()` on every finding whose kind is in `STAMPABLE` (`MISSING`, `UNREADABLE`, `STALE`, `FUTURE`). It does not look at merge state, the branch, or whether the content differs from `origin/main`. The fix command it prints is `python3 scripts/check_frontmatter_current.py --stamp`.
- `scripts/hooks/stamp_staged.py` is the commit-hook stamper. Its docstring and `_selected` already apply a merge rule: while `MERGE_HEAD` exists, it stamps only staged blobs that differ from both `HEAD` and every merge parent. Deletions and renames are never selected.
- `tests/test_frontmatter_current.py` has `test_a_merge_commit_never_counts` (a `--no-ff` merge days later dates nothing; the side that changed the file does) and a test that compares the batched walk with a literal `git log -1 --no-merges` per file, including merges that keep one side, the other, or neither.
- `scripts/pr_sync.py` (the `merge-main` path named in the topic) contains no `stamp` or `frontmatter` reference in its body. Its only hit is a comment in `scripts/ci_gates.py` (`pr_sync.py` entry).
- `scripts/harness.py` (around lines 421–425) calls `check_frontmatter_current.stamped()` on in-memory text, which is a second caller of the stamp writer.
- `scripts/kit/manifest.yaml` lists `scripts/check_frontmatter_current.py` (line 127) and the stamp hook (around line 132) as kit-carried files.
- The topic and its measurement (2026-11-23, merge 6228348b, about twenty files of four other changes, two handovers, `gate-catalog.md`) are recorded in `plans/changes/stamp-during-merge/research.md` and the bead.
- `docs/WORKFLOW.md` (around lines 2663–2720) names the stamp as the fix step and says a staged held document without frontmatter refuses the commit.

**Where the topic's mechanism would sit**

The two stamp writers are `check_frontmatter_current.run(--stamp)` and `stamp_staged.py`. The merge rule exists only in the second. The reference-date walk already skips merges in the first. Which of these produced the 2026-11-23 bumps is not established by what I read.

**What is unclear**

- Whether the 2026-11-23 bumps reproduce on current `main`. I did not run the gate, and the merge-skipping walk and its test suggest the reference-date side may already handle merges. The bumps may have come from a `--stamp` run after `merge-main` rather than from a date computation. I have not checked the git history of `check_frontmatter_current.py` against 2026-11-23.
- Which caller ran `--stamp` during `pr_sync merge-main`. `pr_sync.py` shows no stamp call in what I read. I have not read the body of `pr_sync.py` or the `merge-main` path in full.
- Whether the commit hook's merge rule and the `--stamp` path can disagree on the same merge. Not checked.
- `tests/test_frontmatter_current.py` beyond the grep hits, `tests/test_commit_hook_stamp.py`, and `provenance.yaml` were not read in full.

**Files a change would have to touch (by what is currently in the code, not a design)**

- `scripts/check_frontmatter_current.py` (`run`, `findings`, `reference_dates`, `stamp` callers)
- `scripts/hooks/stamp_staged.py` (`_selected`)
- `scripts/harness.py` (the `stamped()` caller near line 421)
- `scripts/pr_sync.py` (only if its merge path calls a stamp; not confirmed)
- `tests/test_frontmatter_current.py`, `tests/test_commit_hook_stamp.py`
- `docs/WORKFLOW.md` (the stamp section around lines 2663–2720)
- `scripts/kit/manifest.yaml` (lines 127 and 132), since both files travel with the kit

**Neighbours I know of** (for the `neighbours:` header): `plans/changes/archive/2026-12-07-stamp-day-source/` (the stamp-day source, phase-6 P6-1), `plans/changes/archive/2026-12-07-commit-hook-stamp/`, `plans/changes/archive/2026-11-16-midnight-stamp-test/`, and `plans/changes/archive/2026-12-13-identity-window-from-anchor-date/`. I have not read their specs, so these are listed, not checked.
