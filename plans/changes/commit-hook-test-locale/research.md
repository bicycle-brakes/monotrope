---
title: "Research — commit-hook-test-locale"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-2mou
owner: Data Architect
provenance: human-written
tags: [research]
---

# commit hook test locale — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-2mou)

> Measured 2026-12-09 18:19 UTC, job 0226b9 (review review-scoped-recheck, night run 2026-12-09-a): the full make verify before phase 6 went red on test_commit_stamps_staged_held_documents, test_later_commit_abort_keeps_stamp and test_only_commit_keeps_other_staged_edits_in_the_real_index. Git ran in German ('Commit aufgrund leerer Beschreibung abgebrochen.') and the tests look for 'Aborting'. tests/test_commit_hook_stamp.py::_env copies os.environ and pins no LC_ALL. Same tests were green in jobs started from an earlier session. Fix: _env sets LC_ALL=C (or LANGUAGE=C) for every git call. Stopgap in the run: jobs started as 'env LC_ALL=C ...'. Related: coding-harness-10mf (night allow-list, python3 is 3.9).
