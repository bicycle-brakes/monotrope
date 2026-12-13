---
title: "Decisions — architectural-interview-minimum"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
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

## Orchestrator `[DETAIL]` resolutions for round-1 spec review (S-1..S-5, 2026-12-05)

The change is `class: bounded`; the orchestrator settles these rows under WORKFLOW §4.

- **[DETAIL] S-1:** neither reading as written. A missing entry means the architectural minimum is not adopted in that repository: architectural changes keep today's rule, and the output names that. An entry that is present but invalid makes the run "cannot measure" (exit 3). Other classes keep their verdict in both cases, so kit repositories without the entry lose nothing.
- **[DETAIL] S-2:** criterion 1 reads: when an architectural change dated on or after the day has fewer than five counted answers, the gate reports a finding.
- **[DETAIL] S-3:** the texts state the minimum of five and that it applies to architectural changes dated on or after their own adoption day; they do not repeat the day itself, which only the adoption record holds. Criterion 8 is refuted as well when a text leaves the prospective scope out.
- **[DETAIL] S-4:** the key is `interview-minimums-architectural` in `decisions/adoption.yaml`. Where it is earlier than the gate's own day, the later of the two applies.
- **[DETAIL] S-5:** for an architectural change dated after the gate's day but before the architectural day, the gate prints an exemption line that names the architectural day, in the form of today's exemption line.

## Orchestrator `[DETAIL]` resolutions for round-2 spec review (S-6..S-9, 2026-12-05)

- **[DETAIL] S-6:** reading B, the gate's existing rule. A change is subject only when it is dated after the effective day, as `check_interview_minimums.py` and ADR 0014 already count; criterion 1 says "after", not "on or after".
- **[DETAIL] S-7:** reading A. Only a text that makes the five answers depend on an ADR refutes criterion 9; the class definition, that an architectural change comes with its ADR, stays.
- **[DETAIL] S-8:** the proposed AGENTS.md cell keeps every existing entry and reads: "the class minimums met — feature ≥ 3 · architectural ≥ 5 from its adoption day · ADR change ≥ 5 (feature with ADR: 5 total) · spike 3 topics or reasoned skip · bounded 1 or reasoned skip — gate `interview-minimums`". Criterion 10 compares against this text.
- **[DETAIL] S-9:** the "not adopted" line appears only on runs that measure at least one architectural change dated after the gate's day, on the success line and beside findings alike.

## Q-2 · Ambiguity S-10 (round 3): who writes the adoption line

asked: 2026-12-05
answer: "Ja — maintainer answered on 2026-12-06 (chat): reading A. The orchestrator writes exactly the line interview-minimums-architectural: <the preparation day> into decisions/adoption.yaml on the branch; the pull request becomes a decision pull request; the merge stays the maintainer's."
answered_by: maintainer
status: answered
context: |
  Topic: the adoption day of the architectural minimum.
  Intention: the minimum is in force when the pull request merges.
  Today: decisions/adoption.yaml is human-decided and holds no such line.
  Repository change: one line in decisions/adoption.yaml on the branch.
  Architecture change: none.

In the context of a new interview minimum, facing a choice between the orchestrator writing the adoption line and a later decision pull request, we decided the orchestrator writes it, to put the minimum in force with the merge — 2026-12-06

## Q-3 · Ambiguity S-11 (round 3): an invalid adoption entry

asked: 2026-12-05
answer: "Ja — maintainer answered on 2026-12-06 (chat): reading A. An entry that is present but invalid makes the whole run report 'cannot measure' (exit 3): a broken human-decided record stops the gate."
answered_by: maintainer
status: answered
context: |
  Topic: a mistyped or malformed interview-minimums-architectural entry.
  Intention: a broken human-decided record is noticed at once.
  Today: the spec leaves open whether other classes keep their verdict.
  Repository change: the gate exits 3 on an invalid entry.
  Architecture change: none.

In the context of a round-3 ambiguity of architectural-interview-minimum, facing the reading the maintainer chose, we decided as answered above — 2026-12-06
