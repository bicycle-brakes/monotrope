---
title: "Decisions — architectural-interview-minimum"
category: decisions
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-hg6w
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, spec-review]
---

# Decisions — architectural-interview-minimum

Phase-1a record for `architectural-interview-minimum` (bead `coding-harness-hg6w`).

## Q-1 · The interview minimum of an architectural change

asked: 2026-11-21
answer: "B — maintainer answered on 2026-12-04 (chat), against the recommendation: an architectural change always needs at least five answered questions, with or without its own ADR. MINIMUMS in scripts/check_interview_minimums.py changes from 0 to 5 for architectural, with an adoption day so existing changes are exempt; the AGENTS.md row 1a changes too. Who writes the AGENTS.md row was not said: the orchestrator hands the exact text to the maintainer in the pull request."
answered_by: maintainer
status: answered
context: |
  Topic: how many answered interview questions an architectural change owes.
  Intention: an architectural change is never built on fewer answers than a feature.
  Today: MINIMUMS gives architectural 0, five only when the change claims its own ADR; AGENTS.md row 1a names no architectural entry.
  Repository change: scripts/check_interview_minimums.py, its tests, the WORKFLOW paragraph; AGENTS.md text proposed in the pull request.
  Architecture change: none.

In the context of an interview gate without a minimum for architectural changes, facing a choice between five only with an own ADR and five always, we decided on five always, to make architectural changes rest on at least as many answers as features, accepting more questions for changes that reuse an existing ADR — 2026-12-04
