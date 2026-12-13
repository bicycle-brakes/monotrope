---
title: "Decisions — handoff-gate-legacy"
category: decisions
status: draft
implementation_status: none
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-in27
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — handoff-gate-legacy

## SKIP · interview

status: skipped
reason: the maintainer decided the rule on 2026-11-04 (bead note: a feature or architectural change created after the research swarm's merge needs a swarm run, otherwise the gate is red; older changes stay exempt; a reasoned exception granted in the interview is recorded and passes visibly). The one open point, the first day the rule holds, is Q-1 below; the pull request is a decision pull request that only he merges.

## Q-1 · From which day a feature or architectural change needs a swarm run or a recorded exception

asked: 2026-12-13
answer: 'from the day this change is merged, recorded as the gate''s adoption day in decisions/adoption.yaml; no earlier change turns red and no exception is written after the fact'
answered_by: orchestrator
status: answered
context: |
  Topic: the decided rule names the research swarm's merge (the gate arrived on 2026-10-19). Measured on 2026-12-13 at 91f62d3c6: seven feature or architectural changes dated on or after that day pass the gate today without a swarm run and would turn red.
  Intention: the rule holds every new change that skips the swarm, without inventing an exception the maintainer never gave.
  Today: a change without any research-swarm/v2 record is reported as legacy and passes, whatever its class and date.
  Repository change: an adoption day for `research-handoff` in `decisions/adoption.yaml`, the rule in `scripts/check_research_handoff.py`, its tests.
  Architecture change: none; ADR 0014 (gates that exempt older changes record an adoption day) is followed.

Not answered by the maintainer (asked through the watch session on 2026-12-13, no answer when the draft started). The pull request states that this differs from his wording of 2026-11-04 and what the alternative costs (exceptions for seven named changes).

In the context of a rule decided before seven later changes passed the gate, facing red checks on finished work or exceptions written after the fact, we decided to start the rule at this change's merge day, to keep every record true, accepting that the seven stay unheld. — 2026-12-13

## Q-2 · How an exception is recorded

asked: 2026-12-13
answer: 'as a maintainer-answered question record in the change''s decisions.md that carries research_swarm_exception with a non-empty reason; the gate names the change and the record when it passes it'
answered_by: orchestrator
status: answered
context: |
  Topic: the decided rule asks for a reasoned exception granted in the interview and recorded; no field exists yet. The name research_swarm_exception was already proposed by the loop of an earlier change (2026-11-06).
  Intention: a visible pass that only the maintainer's own answer can give.
  Today: the gate reads question records in decisions.md for research items; it knows no exception.
  Repository change: one field read by the gate; the interview prompt names it.
  Architecture change: none.

Stays inside this lane and can be changed by a later pull request.

In the context of an exception the gate must be able to see, facing no existing field, we decided on one field in a maintainer-answered record, to keep the grant where his other answers are, accepting that the gate cannot tell who typed the record. — 2026-12-13

## Q-3 · Which day is written down, and where the duty starts

asked: 2026-12-13
answer: 'write 2026-12-13 into the adoption registry; a change is held when its spec date is later than that day, so the day itself is exempt'
answered_by: orchestrator
status: answered
context: |
  Topic: Q-1 names the merge day, which is not known when the pull request is written; the cheap spec round (40 rows) asked which day is recorded and whether that day itself counts.
  Intention: one literal value the pull request can carry, and the same boundary as every other adopted gate.
  Today: ADR 0014 exempts the adoption day and everything before it.
  Repository change: one line in `decisions/adoption.yaml`.
  Architecture change: none.

This refines Q-1. If the pull request is merged later than that day, a change dated in between is held; the pull request says so and the maintainer can move the day before merging.

In the context of a day that must be written before the merge, facing a prediction or a later correction, we decided to write the day of the pull request, to keep one literal value in one pull request, accepting that changes dated between it and the merge are held. — 2026-12-13
