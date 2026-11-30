---
title: "Decisions — restore-keeps-runner-entries"
category: decisions
status: draft
implementation_status: none
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-11-28
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-7awf
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-28", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, runner]
---

# Decisions — restore-keeps-runner-entries

Phase-1a record for `restore-keeps-runner-entries` (bead `coding-harness-7awf`).

## SKIP · interview

status: skipped
reason: "Bounded runner bug fix seen twice (bead coding-harness-5tyh, loop rows L1-2 and L9-3), run autonomously under the bounded standing grant (2026-11-25): when the runner restores findings.md after a rejected attempt, the entries the runner itself wrote (scan and audit lines) survive. The bead names two remedies (restore only model-written content, or re-append the runner's entries after the restore); which one is a reversible [DETAIL] for the spec. No product or architectural choice is open."

## Q-1 · Fourth spec-review round

asked: 2026-11-29
answer: "authorized — the maintainer answered on 2026-11-29 in the Claude Code session (ich gebe die vierte runde frei): one fourth spec-review round of the final draft, because round three left two [AMBIGUITY] rows (S-11, S-12) whose answers change the spec."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three.
  Repository change: none.
  Architecture change: none.

In the context of a spec whose third review left ambiguities that change it, facing an unreviewed contract, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-11-29
