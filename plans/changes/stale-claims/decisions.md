---
title: "Decisions — stale-claims"
category: decisions
status: draft
implementation_status: none
date: 2026-12-06
created: 2026-12-06
last_reviewed: 2026-12-06
updated: 2026-12-06
supersedes: null
superseded_by: null
bead: coding-harness-3npe
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-06"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, beads, night-run]
---

# stale-claims — Decisions

Class: bounded. The scope stands in the bead (`coding-harness-3npe`, notes of
2026-12-06): flag in_progress beads without a commit on their branch for 7
days or without a branch; only `scripts/new_change.py` sets in_progress, in the
step that creates branch and change folder; a work-in-progress limit; parking
resets a bead to open; the handover lists every in_progress bead.

## Q-1 · What the work-in-progress limit is and when it may be exceeded

asked: 2026-12-06
answer: "Ja, with a change — maintainer answered on 2026-12-06 (chat): new_change.py refuses a new lane at the limit and names the parked lanes, but the limit depends on the number of lanes allowed to run, which may be more than 3 at times; with the maintainer's explicit order it may be exceeded once, the reason recorded in the bead and the oldest lane parked visibly."
answered_by: maintainer
status: answered
context: |
  Topic: the limit on beads in progress at the same time.
  Intention: finish lanes before new ones start, so no bead stays in progress unseen.
  Today: no limit; 29 beads stood in progress, idle for one to three weeks (measured 2026-12-06).
  Repository change: scripts/new_change.py, one central lane-count value, tests.
  Architecture change: none.

In the context of beads that stayed in progress for weeks, facing a choice between a hard limit, a limit the maintainer may lift once and a warning only, we decided that the limit is the configured lane count plus as many parked lanes and that the maintainer's explicit order lifts it once with a recorded reason, to finish lanes before new ones start, accepting that a lane may be parked to make room — 2026-12-06
