---
title: "Decisions — ledger-adoption-date"
category: decisions
status: accepted
implementation_status: done
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-64fa
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-28", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, gates]
---

# Decisions — ledger-adoption-date

Phase-1a record for `ledger-adoption-date` (bead `coding-harness-64fa`).

## SKIP · interview

status: skipped
reason: "Bounded fix the bead fully specifies, run autonomously under the bounded standing grant (2026-11-25): check_criterion_ledger.py reads its cutoff from the criterion-ledger entry of decisions/adoption.yaml (decided in PR #276, bead coding-harness-wpv) instead of the hard-coded CUTOFF; the PR states that moving from 2026-10-11 to 2026-10-29 widens the exemption to archived plans of 10-11..10-28 without a ledger. No product or architectural choice is open."

## Q-1 · Fourth spec-review round

asked: 2026-11-29
answer: "authorized — the maintainer answered on 2026-11-29 in the Claude Code session (\"ich gebe die vierte runde frei\"): one fourth spec-review round of the final draft, because round 3 left an [AMBIGUITY] row (S-6) and a MINOR row (S-7) that change the spec."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three.
  Repository change: none.
  Architecture change: none.

In the context of a spec whose third review left rows that change it, facing an unreviewed contract, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-11-29
