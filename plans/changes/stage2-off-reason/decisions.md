---
title: "Decisions — stage2-off-reason"
category: decisions
status: draft
implementation_status: none
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-11-28
updated: 2026-11-29
supersedes: null
superseded_by: null
bead: coding-harness-73gi.6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-28", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, runner]
---

# Decisions — stage2-off-reason

Phase-1a record for `stage2-off-reason` (bead `coding-harness-73gi.6`).

## SKIP · interview

status: skipped
reason: "Bounded fix the bead fully specifies, run autonomously under the bounded standing grant (2026-11-25): --stage2-off takes a mandatory reason value (no nargs='?'), the after-the-fact guard in scripts/stage2.py and its test are removed, and the recorded reason stays where it is. No product or architectural choice is open."

## Q-1 · Fourth spec-review round

asked: 2026-11-29
answer: "authorized — the maintainer answered on 2026-11-29 in the Claude Code session (\"ich gebe die vierte runde frei\"): one fourth spec-review round of the final draft, because round 3 left a MAJOR row (S-8) and an [AMBIGUITY] row (S-9) that change the spec."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three.
  Repository change: none.
  Architecture change: none.

In the context of a spec whose third review left rows that change it, facing an unreviewed contract, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-11-29
