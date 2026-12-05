---
title: "Decisions — minor-rows-do-not-hold"
category: decisions
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-fyf8
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, spec-review]
---

# Decisions — minor-rows-do-not-hold

Phase-1a record for `minor-rows-do-not-hold` (bead `coding-harness-fyf8`).

## Q-1 · Small spec-review rows from round two on

asked: 2026-11-28
answer: "Build it — maintainer answered on 2026-11-28 ('mache das') and on 2026-12-04 (chat, A): from round two on, [AMBIGUITY] and MINOR rows the orchestrator answers as [DETAIL] in Open decisions do not stale the newest review; the orchestrator writes the rule sentence into AGENTS.md on the pull request, and the maintainer merges it."
answered_by: maintainer
status: answered
context: |
  Topic: whether small spec-review rows hold a lane after round two.
  Intention: night runs do not stop on details.
  Today: any change to spec.md after the newest review makes implement refuse it as stale, and after round three only the maintainer may answer.
  Repository change: scripts/stage2.py, its tests and one sentence in AGENTS.md.
  Architecture change: none.

In the context of lanes that park on minor rows, facing a choice between building the exception and keeping every row a stop, we decided to build it, to keep night runs moving, accepting that the orchestrator settles small details itself — 2026-12-04
