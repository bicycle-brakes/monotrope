---
title: "Decisions — verify-disk-floor"
category: decisions
status: draft
implementation_status: none
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-87b0
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — verify-disk-floor

## SKIP · interview

status: skipped
reason: the bead states the behaviour (a floor in the verify admission that a waiting job reports like the memory floor) after a measured incident of 2026-11-01. The open points, the number and the volume, are settled in Q-1 below as a default with an override; the maintainer is away and the pull request names both for him to change.

## Q-1 · How the disk floor behaves, how high it is and which volume it reads

asked: 2026-12-13
answer: 'as the memory floor: wait, recheck, refuse after the same deadline, an unreadable value admits; 5 GiB free by default with an environment override; the filesystem of the worktree the check runs in'
answered_by: orchestrator
status: answered
context: |
  Topic: the bead asks for a free-disk floor in the verify admission that a waiting job reports as it reports the memory floor; it names no number and no volume.
  Intention: a full disk must not stop every lane at once, and the floor must not block a healthy machine.
  Today: on 2026-11-01 the disk filled while four jobs and a full check ran; the admission has a memory floor only.
  Repository change: a second gate in `scripts/verify_lock.py` beside the memory gate, its tests and the module docstring.
  Architecture change: none.

Not asked of the maintainer (he is away). The night run's rule allows it: the choice stays inside this lane, is a default with an override and is undone by a later pull request. The pull request names the number for him to change.

In the context of an incident the admission could not see, facing no stated number, we decided to copy the memory floor's behaviour with a floor of 5 GiB on the worktree's filesystem, to stop before the disk is full without refusing on an ordinary day, accepting that the number is chosen and not measured. — 2026-12-13
