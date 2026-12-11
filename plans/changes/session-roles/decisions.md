---
title: "Decisions — session-roles"
class: architectural
status: draft
implementation_status: none
date: 2026-12-11
created: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-bw73.5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-11", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# Decisions — session-roles

The questions were asked group by group by the watch session in its window on
2026-12-11, from research run bc86d589fa842599cc60582f9c45c6f5; the maintainer
declined a collective confirmation ("Gruppe für Gruppe fragen"). The answers
below are relayed by the watch session, labels verbatim. Further groups follow.

## Q-1 · Group B — who writes the tracker when both roles run

asked: 2026-12-11
answer: '"Die Rolle entscheidet (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - bc86d589fa842599cc60582f9c45c6f5/H-24
  - bc86d589fa842599cc60582f9c45c6f5/H-28
  - bc86d589fa842599cc60582f9c45c6f5/H-38
  - bc86d589fa842599cc60582f9c45c6f5/H-39
  - bc86d589fa842599cc60582f9c45c6f5/H-45
  - bc86d589fa842599cc60582f9c45c6f5/H-85
  - bc86d589fa842599cc60582f9c45c6f5/H-92
context: |
  Topic: which rule names the tracker writer when the night session and the watch session both run: house rule 4's first-started writing session, or the role.
  Answer as relayed: the night session writes the tracker, whichever session starts first; house rule 4 gets one sentence, which the maintainer inserts himself (AGENTS.md is his to edit).
  Architecture change: the tracker writer of a night run with two roles is fixed by role, not by start order.

In the context of a night run with a night session and a watch session, facing a house rule that gives the tracker to whichever session started first, we decided that the night role writes the tracker regardless of start order, to keep one writer that does not depend on timing, accepting one added sentence in house rule 4. — 2026-12-11

## Q-2 · Group C — the wake cadence

asked: 2026-12-11
answer: '"Beide 15 Minuten"'
answered_by: maintainer
status: answered
research_items:
  - bc86d589fa842599cc60582f9c45c6f5/H-3
  - bc86d589fa842599cc60582f9c45c6f5/H-17
  - bc86d589fa842599cc60582f9c45c6f5/H-37
  - bc86d589fa842599cc60582f9c45c6f5/H-40
  - bc86d589fa842599cc60582f9c45c6f5/H-47
  - bc86d589fa842599cc60582f9c45c6f5/H-48
  - bc86d589fa842599cc60582f9c45c6f5/H-52
  - bc86d589fa842599cc60582f9c45c6f5/H-60
  - bc86d589fa842599cc60582f9c45c6f5/H-68
context: |
  Topic: whether the watch session wakes every 15 minutes and what that does to the documented 30-minute night wake (docs/WORKFLOW.md, "Night runs"; night-heartbeat).
  Answer as relayed: both sessions wake every 15 minutes. This was not the watch session's recommendation. It changes the documented 30-minute rule for the night session as well.
  Still open from this group: H-30, whether a second recurring wake needs an ADR that amends the night-heartbeat decision or falls under ADR 0026's narrow exemption. It is not covered by this answer and is not listed above.
  Architecture change: the night run's wake cadence moves from 30 to 15 minutes for both roles.

In the context of a night run with two roles, facing a documented 30-minute wake and a proposed 15-minute watch cadence, we decided that both sessions wake every 15 minutes, to keep the two roles in step, accepting a change to the documented wake rule and twice the wake calls. — 2026-12-11

## Q-3 · Group D — how /night starts both roles

asked: 2026-12-11
answer: '"lösung 1, können beide fenster auch in vscode in tmux starten?"'
answered_by: maintainer
status: answered
research_items:
  - bc86d589fa842599cc60582f9c45c6f5/H-2
  - bc86d589fa842599cc60582f9c45c6f5/H-5
  - bc86d589fa842599cc60582f9c45c6f5/H-18
  - bc86d589fa842599cc60582f9c45c6f5/H-21
  - bc86d589fa842599cc60582f9c45c6f5/H-44
  - bc86d589fa842599cc60582f9c45c6f5/H-49
  - bc86d589fa842599cc60582f9c45c6f5/H-56
  - bc86d589fa842599cc60582f9c45c6f5/H-57
  - bc86d589fa842599cc60582f9c45c6f5/H-62
  - bc86d589fa842599cc60582f9c45c6f5/H-74
context: |
  Topic: which start path carries the watch role, and whether `/night` may open a second window.
  Answer as relayed: option 1, "/night öffnet zwei Fenster (Empfohlen)". The contract of `/night` changes (scripts/night_session.py::main, night-allow-list criterion 6); the start for other harnesses stays with a6ns.5.
  Open, not decided: the maintainer's added question whether both windows can also start in VS Code in tmux. Today's dispatch is fixed to AppleScript against Terminal.app (scripts/terminal_dispatch.py, read by the watch session); neither tmux nor the VS Code terminal exists there. This is a new wish to be asked as its own question.
  Architecture change: `/night` dispatches one window per role.

In the context of a night run that needs a night role and a watch role, facing a `/night` contract of one launcher and one window, we decided that `/night` opens two windows, to start both roles from one command, accepting a change to the night launcher's contract and night-allow-list criterion 6. — 2026-12-11

## Q-4 · Group F — where the session roles live in the registry

asked: 2026-12-11
answer: '"Neuer Abschnitt (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - bc86d589fa842599cc60582f9c45c6f5/H-1
  - bc86d589fa842599cc60582f9c45c6f5/H-6
  - bc86d589fa842599cc60582f9c45c6f5/H-19
  - bc86d589fa842599cc60582f9c45c6f5/H-22
  - bc86d589fa842599cc60582f9c45c6f5/H-26
  - bc86d589fa842599cc60582f9c45c6f5/H-32
  - bc86d589fa842599cc60582f9c45c6f5/H-41
  - bc86d589fa842599cc60582f9c45c6f5/H-46
  - bc86d589fa842599cc60582f9c45c6f5/H-50
  - bc86d589fa842599cc60582f9c45c6f5/H-53
  - bc86d589fa842599cc60582f9c45c6f5/H-63
  - bc86d589fa842599cc60582f9c45c6f5/H-76
  - bc86d589fa842599cc60582f9c45c6f5/H-80
  - bc86d589fa842599cc60582f9c45c6f5/H-88
  - bc86d589fa842599cc60582f9c45c6f5/H-90
context: |
  Topic: whether the night and watch roles enter `model-registry.yaml`, and where: a new section, `research_swarm.roles`, or entries beside `steps`.
  Answer as relayed: a section of its own for session roles in `model-registry.yaml`, reached through a decision pull request with an addendum to the registry ADR; the reader (its closed `SECTIONS` and validator) is extended.
  Architecture change: the registry gains a session-roles section; the registry ADR gets an addendum.

In the context of two session roles that need a declared home, facing a registry whose top level is closed, we decided to add a section of its own for session roles through a decision pull request with an ADR addendum, to keep roles apart from steps and research seats, accepting a reader and validator change. — 2026-12-11

## Q-5 · Group G — where the conversation between the sessions is recorded

asked: 2026-12-11
answer: '"Eigene Datei, verlinkt (Empfohlen)"'
answered_by: maintainer
status: answered
research_items:
  - bc86d589fa842599cc60582f9c45c6f5/H-7
  - bc86d589fa842599cc60582f9c45c6f5/H-9
  - bc86d589fa842599cc60582f9c45c6f5/H-20
  - bc86d589fa842599cc60582f9c45c6f5/H-42
  - bc86d589fa842599cc60582f9c45c6f5/H-81
  - bc86d589fa842599cc60582f9c45c6f5/H-84
context: |
  Topic: whether the watch-to-night conversation is recorded in `decisions.md` Q records, in the answers schema, or in a file of its own.
  Answer as relayed: a conversation file of its own in the run's state folder; the handover links to it and carries its summary; the Q records are not rebuilt.
  Still open from this group: H-86 (whether answers relayed by the watch session stand as `answered_by: maintainer`), asked separately; not listed above.
  Architecture change: none to the decision records; one new run artefact in the state folder.

In the context of a deliberation between two sessions, facing a Q-record grammar built for maintainer answers, we decided to keep the conversation in a file of its own that the handover links and summarises, to leave the decision records unchanged, accepting that the conversation lives outside the repository until the handover summarises it. — 2026-12-11
