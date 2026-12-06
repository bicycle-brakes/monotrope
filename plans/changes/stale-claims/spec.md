---
title: "Spec — stale-claims"
status: draft
implementation_status: none
date: 2026-12-06
last_reviewed: 2026-12-06
updated: 2026-12-06
supersedes: null
superseded_by: null
bead: coding-harness-3npe
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-06"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, beads, night-run]
class: bounded
appetite: 3
adr_files: []
---

# Spec — stale-claims

Make abandoned claims visible and keep lane status aligned with actual work (bead coding-harness-3npe). Research: `research.md`; decisions: `decisions.md`.

## Problem

- On 2026-12-06, the topic recorded 29 beads in progress last touched on 2026-11-13–28, including five without a branch; research did not independently remeasure those figures.
- The branch-aware registry check reports a branch-only match as information but does not measure its age (`research.md`, 2026-12-06).
- The recorded session-start hook and night routine do not report stale claims, and research found no status reset when a lane is parked (`research.md`, 2026-12-06).

## Terms

- **Lane:** a worktree and the change it serves.
- **Parked lane:** work removed from active supervision pending a later resumption.

## Acceptance criteria

1. When a session starts, it reports each in-progress bead whose associated branch has no commit for at least seven days or has no branch.
   *Refuted by:* an eight-day-old branch or branchless bead is omitted, or a six-day-old branch is reported as stale.
2. When a night-run wake is handled, it reports the same stale claims as the session-start check.
   *Refuted by:* a stale claim is visible at session start but missing from the wake report for the same data.
3. If the tracker or branch information cannot be read completely, the check reports the failure instead of claiming there are no stale claims.
   *Refuted by:* an unavailable tracker or failed branch read produces a clean empty result.
4. When a lane is parked, its bead is returned to open with a note identifying its branch.
   *Refuted by:* a parked lane remains in progress or its note cannot identify the branch.
5. When a handover is prepared, it lists every in-progress bead with its title and identity, including those outside the running lanes.
   *Refuted by:* an in-progress bead absent from the active lane list is omitted.
6. When a new lane is created, `scripts/new_change.py` is the sole supported entry point for setting its bead in progress, coupled to creating its branch and change folder.
   *Refuted by:* the documented lane-start routine sets the status elsewhere, or a failed creation leaves the bead claimed without its branch and folder.
7. When the applicable work-in-progress limit is reached, a new lane is refused and parked lanes are named.
   *Refuted by:* ordinary creation proceeds at the limit or the refusal omits the parked lanes.
8. When the maintainer explicitly orders one exception to the limit, that exception records its reason on the bead and visibly parks the oldest lane.
   *Refuted by:* an exception works without the explicit order or reason, applies to later creations, or does not visibly park the oldest lane.

## Non-goals

- Automatically closing beads, deleting branches or worktrees, or treating age alone as permission to park work.
- A new scheduler, independent heartbeat, dashboard or tracker replacement.
- Changing the general tracker ownership rule or reassigning another session's work without its existing authorisation.

## Protected areas

- Other repositories and customer-instance content are outside this change.
- Existing tracker data and unrelated branch contents are not rewritten as part of implementation.

## Definition of Done

- `make verify` green; the workflow and handover instructions move in the same pull request as the code.
- The protected areas and non-goals are checked against the pull request's file list.
- The pull request closes bead `coding-harness-3npe` and its last commit carries `Closes-Bead: coding-harness-3npe`.
- Special runs: none.

## Open decisions

[DETAIL] The seven-day boundary includes exactly seven elapsed days: this is a reproducible interpretation of the stated threshold.

[DECISION]

Thema: Grenze für gleichzeitig begonnene und geparkte Arbeit.
Absicht: Vor dem Bau muss klar sein, wann ein neuer Arbeitsstrang verweigert wird.
Heute: Begonnene Aufgaben bleiben teils wochenlang als in Arbeit markiert; beim Parken sollen sie künftig wieder offen sein.
Repository-Änderung: Der Start neuer Arbeitsstränge würde an einer messbaren Grenze stoppen und geparkte Arbeit nennen.
Architekturänderung: Die bestehende Aufgabenverwaltung bleibt führend; die Wahl bestimmt, welche Aufgaben für die Grenze zählen.

Ziel in einem Satz: Die Grenze soll verhindern, dass zu viele begonnene Aufgaben unbeachtet bleiben.
Optionen: A — Nur Aufgaben in Arbeit zählen: Geparkte offene Aufgaben stehen auf der Hinweisliste, verbrauchen aber keinen Platz; dadurch können sich geparkte Aufgaben ansammeln. B — Geparkte Aufgaben mitzählen: Auch sie verbrauchen Platz; dadurch kann ein neuer Start trotz freier laufender Plätze blockiert sein.
Empfehlung: B — weil die beantwortete Entscheidung die erlaubte Zahl laufender Stränge und geparkte Stränge zusammen nennt.
Wenn du „ok“ sagst: Geparkte Aufgaben zählen zur Grenze; deren genaue Erkennung wird für die Umsetzung nachvollziehbar festgelegt.
Was verloren geht: A würde einen freien laufenden Platz unabhängig von geparkter Arbeit nutzbar halten.
Nachteil je Option: A erlaubt mehr angesammelte geparkte Arbeit; B kann freie laufende Plätze ungenutzt lassen.

Welchen Nachteil akzeptierst du: A oder B?
