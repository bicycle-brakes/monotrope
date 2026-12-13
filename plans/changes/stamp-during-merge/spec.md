---
title: "Spec — stamp-during-merge"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-y6h0
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, frontmatter]
class: bounded
appetite: 3
adr_files: []
---

# Spec — stamp-during-merge

While a merge is not yet committed, the currency check dates an inherited document as it will after the commit, and `--stamp` does not touch it (bead `coding-harness-y6h0`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

`git merge --no-commit` (or a merge stopped by a conflict) leaves every merged-in file as an uncommitted modification. The check dates such a file today, so `check_frontmatter_current.py --stamp` run in that state writes `updated:` into documents of other changes; the lane then carries stamp-only diffs. Lanes of this repository met this when merging `main` (bead `coding-harness-y6h0`). Committed merges are already handled: the history walk never dates a file by a merge commit (`research.md`).

## Terms

- **Unfinished merge:** `MERGE_HEAD` exists for this checkout. Cherry-pick, revert, rebase and `merge --squash` are not unfinished merges.
- **Parents:** `HEAD` first, then each commit named in `MERGE_HEAD`, in that order.
- **Inherited document:** during an unfinished merge, a held document that is a regular file, has no unmerged index entry, and whose working content, taken as `git hash-object --path` would store it, has the same blob id as that path in some parent. The file mode is not compared. This is the comparison `scripts/hooks/stamp_staged.py` makes on staged content.

## Acceptance criteria

1. During an unfinished merge, the check reports for an inherited document exactly what it reports for it after the merge is committed: the same reference date, finding kind and exit status contribution.
   *Refuted by:* A merge of a branch with `--no-commit` in which an inherited document gets a different finding or date before the commit than after it.
   *Basis:* `decisions.md#Q-1`.
2. During an unfinished merge, `--stamp` leaves every inherited document byte-for-byte unchanged, also one whose header the check reports.
   *Refuted by:* After `git merge --no-commit`, `--stamp` changes a file that equals a parent's version.
   *Basis:* `decisions.md#Q-1`.
3. When an inherited document has a finding, the check still exits 1 and, instead of naming `--stamp` as the fix for it, says to commit the merge first and repair it then.
   *Refuted by:* The run exits 0, or the only advice for that document is a command that leaves it unchanged.
4. During an unfinished merge, a held document that differs from every parent is measured and stamped as an uncommitted change is today, including the stated stamp day.
   *Refuted by:* A conflict resolution, an edit or a new document receives a history date, or a stampable one is not stamped.
   *Basis:* `decisions.md#Q-1`.
5. A held document with an unmerged index entry is measured as today and never written by `--stamp`.
   *Refuted by:* `--stamp` writes into a file that still has a conflict.
6. When the parents, a parent's blob ids or a parent's history cannot be read, the check exits 3; every reading is complete before the first write, so no file is written.
   *Refuted by:* A failing git read produces a verdict, or some files are stamped before the failure.
7. When no merge is unfinished, the check and `--stamp` behave as before.
   *Refuted by:* In a tree without `MERGE_HEAD`, a modified or untracked document is dated by history, or is no longer stamped.

## Non-goals

- Cherry-pick, revert, rebase and squash merges.
- Held paths that are symlinks: they keep today's handling.
- The commit hook, the runner's stamp day, `pr_sync`, the dating of committed merges, and the UTC/local date rule.

## Protected areas

`scripts/hooks/stamp_staged.py`, `scripts/pr_sync.py`, `provenance.yaml` and `scripts/kit/manifest.yaml` stay unchanged.

## Definition of Done

- `make verify` green on the final head.
- The tests build real merges in a temporary repository: `--no-commit`, a conflicted merge, and no merge.
- Protected areas and non-goals checked against the pull request's file list.
- The pull request closes `coding-harness-y6h0`; its last commit carries `Closes-Bead: coding-harness-y6h0`.
- Special runs: none.

## Open decisions

[DETAIL] The phase-4 appetite is three hours including repairs.
