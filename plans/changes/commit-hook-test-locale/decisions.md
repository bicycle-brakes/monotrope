---
title: "Decisions — commit-hook-test-locale"
category: decisions
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-2mou
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — commit-hook-test-locale

## SKIP · interview

status: skipped
reason: bounded test bug with a fixed scope in the bead — three tests of `tests/test_commit_hook_stamp.py` compare git's English wording while the helper `_env` inherits the caller's locale; the bead names the fix (the helper pins the C locale for every git call). The maintainer made the timing- and environment-dependent tests rank 10 of night run 2026-12-11-a on 2026-12-11 ("Wackelige Tests reparieren"); no choice is left for an interview.
