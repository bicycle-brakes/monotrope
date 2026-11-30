---
title: "Spec — commit-identity"
status: draft
implementation_status: none
date: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-5ane.21
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-30"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, provenance]
class: bounded
adr_files: []
---

# Spec — commit-identity

Make the commit identity and assistant attribution rule enforceable (bead `coding-harness-5ane.21`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `a32d815e` the rule for real commit identities and assistant attribution is review-only and has no named enforcer; its ramp becomes due when the reserved test appears or on 2026-12-31 (`research.md`, “What exists today”). The research does not establish which history to inspect or a measurable definition of identity and attribution; choosing these determines which commits CI rejects.

## Acceptance criteria

1. When the identity enforcer is introduced, its named test passes on the repository history in scope.
   *Refuted by:* the named test fails on compliant history in the agreed scope.
2. When a commit in scope is given a disallowed identity, the enforcer rejects it.
   *Refuted by:* a planted disallowed identity passes.
3. When a commit in scope requires assistant attribution and lacks an accepted trailer, the enforcer rejects it.
   *Refuted by:* a planted missing attribution passes.
4. When the enforcer is active, the rule set names it and the corresponding ramp is closed.
   *Refuted by:* the rule retains the ramp or the ramp remains registered.

## Non-goals

- Enforcing the separate ownership-file rule or closing its ramp.
- Creating a separate agent account or rewriting existing commit history.

## Protected areas

The sibling ownership ramp and its reserved test remain untouched because they cover another rule.

## Definition of Done

- `make verify` green after the open decision is answered and the criteria made measurable.
- The rule set and ramp move with the enforcer in the same pull request.
- The protected areas and non-goals are checked against the pull request file list.
- The pull request closes `coding-harness-5ane.21` and its last commit carries `Closes-Bead: coding-harness-5ane.21`.
- Special runs: none specified.

## Open decisions

[DECISION] Commit coverage and evidence of identity and attribution

Topic: Welche Commits die neue Prüfung zurückweist.
Intention: Die Regel soll automatisch durchgesetzt werden, ohne gültige Arbeit unbeabsichtigt zu blockieren.
Today: Die Regel wird von Menschen geprüft; die Recherche fand keine messbare Definition für eine echte Identität oder für die Erkennung von Assistenzbeiträgen.
Repository change: Ein Test blockiert künftig Commits, die den gewählten Bedingungen nicht genügen; die Regel wird entsprechend angehoben.
Architecture change: Die bestehende Prüfkette bleibt bestehen; neu ist, dass ihre Commit-Prüfung über Annahme oder Ablehnung entscheidet.

Goal in one sentence: Festlegen, welche nachprüfbaren Commit-Angaben in welchem Zeitraum verbindlich sind.
Options:
- Neue Commits auf Entscheidungspfaden prüfen: Nur ein festgelegter neuer Zeitraum und diese Pfade werden blockiert; ältere oder andere Commits bleiben außerhalb der automatischen Prüfung. Nachteil: Verstöße außerhalb dieses Bereichs bleiben unentdeckt.
- Alle neuen Commits prüfen: Ein festgelegter neuer Zeitraum wird unabhängig vom Pfad geprüft. Nachteil: Die Prüfung kann mehr gültige Arbeit blockieren und erfasst ältere Verstöße nicht.
Recommendation: Neue Commits auf Entscheidungspfaden prüfen — weil die bestehende Regel dort ausdrücklich eine blockierende Prüfung nennt und der Eingriff begrenzt bleibt.
If you say "ok": Die Entscheidungspfade werden geprüft; Zeitraum und messbare Regeln für Identität und Assistenzkennzeichnung müssen noch konkret benannt werden, bevor implementiert wird.
What is lost: Die automatische Prüfung neuer Commits außerhalb der Entscheidungspfade.
Downside you accept: Bei der ersten Option bleiben Verstöße außerhalb des Bereichs unentdeckt; bei der zweiten können mehr gültige Commits blockiert werden.

Welche Option und welchen Nachteil akzeptierst du, und welche konkrete Grenze sowie welche nachprüfbaren Angaben sollen gelten?
