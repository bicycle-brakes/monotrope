---
title: "Spec — stamp-during-merge"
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

- **Unfinished merge:** `MERGE_HEAD` exists for this checkout, whatever command wrote it (also a stopped `rebase --rebase-merges`). A cherry-pick, revert, rebase or `merge --squash` without `MERGE_HEAD` is not one.
- **Parents:** `HEAD` first, then each commit named in `MERGE_HEAD`, in that order.
- **Inherited document:** during an unfinished merge, a held document that is a regular file, has no unmerged index entry, whose index entry and working content (taken as `git hash-object --path` would store it) are the same, and whose blob id and file mode equal that path's in some parent. Where several parents match, the first in order dates it. A document whose working copy differs from its index entry is not inherited.

## Acceptance criteria

1. During an unfinished merge, the check reports for an inherited document exactly what it reports for it after the merge is committed: the same reference date, finding kind and exit status contribution.
   *Refuted by:* A merge of a branch with `--no-commit` in which an inherited document gets a different finding or date before the commit than after it.
   *Basis:* `decisions.md#Q-1`.
2. During an unfinished merge, `--stamp` leaves every inherited document byte-for-byte unchanged, also one whose header the check reports.
   *Refuted by:* After `git merge --no-commit`, `--stamp` changes a file that equals a parent's version.
   *Basis:* `decisions.md#Q-1`.
3. When an inherited document has a finding, the measuring run and the `--stamp` run both exit 1, name the document and, instead of `--stamp` as its fix, say to commit the merge first and repair it then.
   *Refuted by:* Either run exits 0 or omits the document, or the only advice for it is a command that leaves it unchanged.
4. During an unfinished merge, a held document that differs from every parent is measured and stamped as an uncommitted change is today, including the stated stamp day.
   *Refuted by:* A conflict resolution, an edit or a new document receives a history date, or a stampable one is not stamped.
   *Basis:* `decisions.md#Q-1`.
5. During an unfinished merge, a held document with an unmerged index entry is measured as today and never written by `--stamp`; when it has a finding, both runs exit 1, name it and say to resolve the conflict and add the file first. The same holds for a held symlink, which `--stamp` does not write through during an unfinished merge.
   *Refuted by:* `--stamp` writes into an unmerged file or through a link during the merge, exits 0 with such a finding, or names `--stamp` as its fix.
6. When the parents, a parent's blob ids or a parent's history cannot be read, the check exits 3; every reading is complete before the first write, so no file is written.
   *Refuted by:* A failing git read produces a verdict, or some files are stamped before the failure.
7. When no merge is unfinished, the check and `--stamp` behave as before.
   *Refuted by:* In a tree without `MERGE_HEAD`, a modified or untracked document is dated by history, or is no longer stamped.

## Non-goals

- Cherry-pick, revert, rebase and squash merges.
- Dating held symlinks, and writing through them outside an unfinished merge: both stay as today.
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

[DETAIL] S-8: a document whose working copy differs from its index entry is not inherited and counts as an uncommitted change, also when its working content equals a parent's version.

[DETAIL] S-9: in criterion 5 "measured as today" means as the check measures it at present: a file `git diff HEAD` does not list keeps its history date.

[DETAIL] S-10: for a held symlink with a finding the advice is to commit the merge first or repair the target; the resolve-and-add advice is only for an unmerged entry.
