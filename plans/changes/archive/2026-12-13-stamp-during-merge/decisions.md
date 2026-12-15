---
title: "Decisions — stamp-during-merge"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-y6h0
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — stamp-during-merge

## SKIP · interview

status: skipped
reason: the bead states the behaviour (a merge needs no stamps; --stamp touches only files whose content differs from origin/main) after a measured incident. Committed merges are already handled; what is left is the state between `git merge` and `git commit`, settled in Q-1.

## Q-1 · What the gate measures while a merge is not yet committed

asked: 2026-12-13
answer: 'what it will measure once the merge is committed: a held file whose content equals a merge parent''s version is dated by the history of that side, not by today; only a file that differs from every parent counts as changed today; --stamp follows the same rule'
answered_by: orchestrator
status: answered
context: |
  Topic: the newest-non-merge-commit rule dates committed merges correctly, but while MERGE_HEAD exists every merged-in file is an uncommitted modification and therefore dated today.
  Intention: merging the main branch into a lane adds no stamp-only changes to other changes' documents.
  Today: `check_frontmatter_current.py --stamp` run during a merge stamps every merged-in held document; the commit hook already applies the parent rule (`scripts/hooks/stamp_staged.py`).
  Repository change: the gate's dating of modified files while a merge is in progress, and its tests.
  Architecture change: none.

Not asked of the maintainer. The night run's rule allows it: the choice stays inside this lane, mirrors the rule the commit hook already applies and is undone by a later pull request.

In the context of merges made by every lane, facing a gate that dates merged-in files today until the commit exists, we decided to measure the merge as its committed form, to avoid foreign stamp diffs, accepting a second history read while a merge is open. — 2026-12-13
