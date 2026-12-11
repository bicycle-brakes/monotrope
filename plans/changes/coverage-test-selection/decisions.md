---
title: "Decisions — coverage-test-selection"
class: feature
status: draft
implementation_status: none
date: 2026-12-11
created: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-s3kf
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-11", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# Decisions — coverage-test-selection

The questions were asked group by group by the watch session in its window on
2026-12-11. They came from research run f98150c5c230d940a014a481e5dfc5a1, using
its sorting file `s3kf-sortierung-71-punkte.md` in the state folder of night run
2026-12-10-a. The answers below were relayed by the watch session, labels
verbatim. Further groups follow.

## Q-1 · Group B — now or after the stage2.py refactor

asked: 2026-12-11
answer: '"Spec jetzt, Code nach Umbau (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - f98150c5c230d940a014a481e5dfc5a1/H-2
  - f98150c5c230d940a014a481e5dfc5a1/H-32
  - f98150c5c230d940a014a481e5dfc5a1/H-36
  - f98150c5c230d940a014a481e5dfc5a1/H-39
  - f98150c5c230d940a014a481e5dfc5a1/H-41
  - f98150c5c230d940a014a481e5dfc5a1/H-45
  - f98150c5c230d940a014a481e5dfc5a1/H-51
context: |
  Topic: two earlier decisions stood in the way: (1) this change follows the refactor of scripts/stage2.py (coding-harness-vg9), because the selection lives in stage2.py and every change there forces the full test run; (2) the condition of 2026-11-09: "coverage only if the link selection still misses tests after step 2". On 2026-12-11 the maintainer gave this change priority ("Weniger volle Läufe je Lane").
  Answer as relayed: spec and draft now, code only after the refactor; the condition of 2026-11-09 is lifted.
  Architecture change: none by itself; the order against coding-harness-vg9 is fixed for the code, not for the spec.

In the context of a change whose code sits in the module that the refactor coding-harness-vg9 splits, facing an earlier condition that held coverage back, we decided to write the spec and draft now and the code after the refactor, lifting the condition of 2026-11-09, to have fewer full runs per lane sooner, accepting that the code waits for the refactor. — 2026-12-11

## Q-2 · The full local run before phase 6

asked: 2026-12-11
answer: '"Entfällt nur bei kleinen Änderungen"'
answered_by: maintainer
status: answered
research_items:
  - f98150c5c230d940a014a481e5dfc5a1/H-12
  - f98150c5c230d940a014a481e5dfc5a1/H-57
context: |
  Topic: the question "Soll der volle lokale Lauf vor Phase 6 entfallen?", asked by the watch session; part of group D (what stays of today's contract) and of ADR 0025.
  Answer as relayed: for changes of class bounded the targeted check is enough before phase 6; larger changes keep the full local run. CI stays the full merge gate.
  Repository change: a rule change: an amendment to ADR 0025 by decision PR, tracked in its own bead, not inside this change.
  Architecture change: the full local run before phase 6 depends on the change's class.

In the context of a full local `make verify` before every phase-6 review, facing the goal of as few full test runs per lane as possible, we decided that bounded changes run only the targeted check before phase 6 while larger changes keep the full run, to save the full run where the change is small, accepting an ADR 0025 amendment by decision PR. — 2026-12-11
