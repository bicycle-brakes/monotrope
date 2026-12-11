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
