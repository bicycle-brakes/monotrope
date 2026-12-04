---
title: "Decisions — implement-without-zai"
category: decisions
status: draft
implementation_status: none
date: 2026-12-04
created: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-364q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-04", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, runner]
---

# Decisions — implement-without-zai

Phase-1a record for `implement-without-zai` (bead `coding-harness-364q`).

## Q-1 · Which routes implement takes after Z.ai

asked: 2026-12-04
answer: "Build it tonight; implement runs on Sonnet first, then Codex — maintainer answered on 2026-12-04 (AskUserQuestion), changing the recommended order Codex, then Sonnet."
answered_by: maintainer
status: answered
context: |
  Topic: the routes of the runner's implement step.
  Intention: implement keeps working after 2026-12-08.
  Today: implement() checks the Z.ai route first and refuses once its terms have expired; Sonnet runs only after two failed Flash attempts or with --stage2-off.
  Repository change: scripts/stage2.py, its tests and the route tables in docs/WORKFLOW.md.
  Architecture change: none.

In the context of the Z.ai terms that expire on 2026-12-08, facing a choice between Codex first and Sonnet first, we decided on Sonnet first, then Codex, to keep implement running, accepting more use of the Claude quota — 2026-12-04

## Orchestrator details

- **[DETAIL]** The question also proposed that small-change exploration moves to Haiku and the last
  draft fallback to Opus. The answer changed only the order for implement, so both are kept as
  proposed.
