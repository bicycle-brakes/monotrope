---
title: "Decisions — ruff-cache-ignored"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-dt11
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — ruff-cache-ignored

## SKIP · interview

status: skipped
reason: A bounded bug fix whose wanted state the bead states in full: the repository's ignore rules carry `.ruff_cache/`, so neither the scope check of an attempt nor the leak check sees the cache (bead coding-harness-dt11, two measured failures of 2026-12-09). On 2026-12-14 the maintainer let the night session fill the free lane places with P1 and P2 bugs that leave `scripts/stage2.py` unchanged (answer 'A', relayed by the watch session, 08:53 UTC).

## Decided by the agent

[DETAIL] The fix is a `.ruff_cache/` line in the root `.gitignore`, the first of the two ways the bead names. Reason: the scope check reads the ignore rules as they stood before the attempt, so the ignore file ruff writes into its own cache does not count for it, while a root rule does. Moving the cache with `cache-dir` is not chosen.

[DETAIL] No code of the runner or the leak check changes. Both read git's ignore rules already; the tests show that for each of them with a real cache directory that has no ignore file of its own.

[DETAIL] Only the ruff cache is covered. The bead names no other cache.
