---
title: "Decisions — setup-timeout-test-clock"
category: decisions
status: draft
implementation_status: none
date: 2026-12-16
created: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-bxxt.25
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — setup-timeout-test-clock

## SKIP · interview

status: skipped
reason: bounded test bug with its scope fixed in the bead — one test of `tests/test_worktree_setup_hook.py` asserts on wall-clock time around a real 2 s setup limit and turned a full `make verify` red under machine load; the bead names the remedy (independence from machine load, as pull request 568 does for the step-budget test) and leaves no choice that changes behavior for anyone. The maintainer was not asked about this change's content. On 2026-12-16 he asked the orchestrating session to fill one more lane ("kannst du eine weitere lane belegen") and decided that the check-chain beads come right after the Codex replacement; the orchestrating session picked this bead for that lane.
