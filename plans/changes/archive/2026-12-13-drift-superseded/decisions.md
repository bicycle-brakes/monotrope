---
title: "Decisions — drift-superseded"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-0vzd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — drift-superseded

## Q-1 · When a superseded change counts as settled

asked: 2026-12-12
answer: '"Ja"'
answered_by: maintainer
status: answered
context: |
  Topic: the drift check asks every artefact of a closed bead for `done` and an archive place; a change that was re-sliced and replaced cannot truthfully say `done`.
  Intention: the drift job can go green without a false status, and `superseded` does not become a way to stamp a line away.
  Today: 12 drift lines stay for two replaced folders (bead coding-harness-h3mp).
  Repository change: the question put to him, as the watch session quotes it: "Soll die Nacht-Session die Prüfung so ändern, dass 'superseded' mit gültigem Verweis auf den Nachfolger als erledigt zählt?"
  Architecture change: one exemption in a reporting gate, bound to a successor that exists.

Answered on 2026-12-12 at 23:54 UTC (the watch session's clock reading) in its window and relayed by it; the night session did not hear the answer itself. The watch session adds the condition it gave him: superseded counts as settled only when the folder names its successor and that successor exists; without the pointer the line stays.

In the context of replaced changes that no truthful status could settle, facing a false `done`, a blanket exemption or one bound to a successor, we decided that superseded counts as settled only when the folder names an existing successor (maintainer, relayed by the watch session), so that the line cannot be stamped away, accepting one rule more in the check. — 2026-12-12

## SKIP · interview

status: skipped
reason: the one open choice is answered in Q-1; the rest is a bounded change to one check and its tests. "The folder names its successor" is read at folder level: the artefacts of a change folder follow its `spec.md`, because only the specs of the two folders carry the pointer. Both cases are tested, with a successor that exists and without a pointer.

## Q-2 · What counts as a successor, and which folders

asked: 2026-12-13
answer: 'the stricter reading in each case: a successor is a registry artefact outside the folder, and archived folders are change folders'
answered_by: orchestrator
status: answered
context: |
  Topic: the cheap spec round showed that "an existing registry artefact" lets a folder name itself and silence its own line, and that the rule did not say whether archived folders count.
  Intention: keep the condition of Q-1, so that the line cannot be stamped away.
  Today: the only folders the reported lines come from are archived.
  Repository change: acceptance criteria 1 and 3, the non-goals and the Definition of Done of this change's spec.
  Architecture change: none.

Not asked of the maintainer (he is away). Both choices keep the drift line in every doubtful case, stay inside this lane and can be changed by a later pull request.

In the context of a rule whose loose reading would let a folder settle itself, facing a self-pointer, a disk-only target and archived folders, we decided on a successor outside the folder that the registry reads, and on archived folders counting, to keep Q-1's condition meaningful, accepting that a successor inside the same folder never counts. — 2026-12-13

## Q-3 · Chains of successors

asked: 2026-12-13
answer: 'follow the chain; it must end at an artefact that is not superseded, and a circle settles nothing'
answered_by: orchestrator
status: answered
context: |
  Topic: after Q-2 two folders naming each other could still settle each other; raised by the watch session on 2026-12-13.
  Intention: keep the condition of Q-1, so that the line cannot be stamped away.
  Today: the two replaced folders form a chain of two steps that ends at `model-registry-admission`.
  Repository change: acceptance criteria 1 and 3, the non-goals and the test list of this change's spec.
  Architecture change: none.

Not asked of the maintainer (he is away). The choice keeps the drift line in every doubtful case, stays inside this lane and can be changed by a later pull request.

In the context of a rule two folders could satisfy by pointing at each other, facing a circle or a dead end behind a valid-looking pointer, we decided to follow the chain to a live artefact, to keep Q-1's condition meaningful, accepting a few more lines of code and two more tests. — 2026-12-13

## Q-4 · Whose bead, and a successor that cannot be read

asked: 2026-12-13
answer: 'the bead the folder spec names must be closed; a successor whose status cannot be read settles nothing'
answered_by: orchestrator
status: answered
context: |
  Topic: the second spec round showed that the spec did not say whose closed bead makes a folder replaced, nor what an unreadable successor counts as.
  Intention: keep the condition of Q-1, so that the line cannot be stamped away.
  Today: both replaced folders name closed beads and point to readable specs.
  Repository change: the terms, acceptance criteria and test list of this change's spec.
  Architecture change: none.

Not asked of the maintainer (he is away). Both choices keep the drift line in every doubtful case, stay inside this lane and can be changed by a later pull request.

In the context of two cases the rule left open, facing an open bead behind a replaced spec and a successor with broken frontmatter, we decided that the line stays in both, to keep Q-1's condition meaningful, accepting that a folder stays listed until its bead is closed and its successor is readable. — 2026-12-13
