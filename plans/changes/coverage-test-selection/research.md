---
title: "Research — coverage-test-selection"
status: draft
implementation_status: none
date: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-s3kf
class: feature
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# coverage test selection — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-s3kf)

> Class: feature (changes how the targeted check selects tests; interview owed). Maintainer, 2026-11-05: 'Ja' to the orchestrator's list of ideas (items 2-7).
> Why: make verify takes about 20 minutes of execution (median 1,223 s, 2026-11-05, bead coding-harness-1um6) and the file-link selection of bead coding-harness-gxwg needed nine review rounds of edge cases. Do: evaluate a coverage-based selector against the link inventory — correctness (a test that should run but is not selected), freshness after a branch switch, cost of keeping the coverage database, CI behaviour. Relates to coding-harness-0swp.

## Questions for phase 1 (night run 2026-12-10-a)

1. How does the targeted check select tests today (bead coding-harness-gxwg, file-name links), with source paths, and what did its nine review rounds of edge cases cost?
2. Which coverage-based selectors exist (for example pytest-testmon), how do they work with `pytest -n auto`, and what does each need on disk and in CI?
3. Would the change touch `scripts/stage2.py` (the runner's targeted check)? If so, which functions; code there waits for the stage2.py module split (bead coding-harness-vg9).
4. Measured cost today: a full `make verify` took 63 minutes (pytest 3,770 s) under the load of six jobs, from 2026-12-10 23:50Z to 2026-12-11 00:55Z (job 20261210T235030Z-2c5d81 of night run 2026-12-10-a, 6 failed / 9,134 passed); the bead names a median of 1,223 s on 2026-11-05.

