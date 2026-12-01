---
title: "Spec — review-mechanism"
status: draft
implementation_status: none
date: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-har2.1
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, review-loop]
class: bounded
appetite: 6
adr_files: []
---

# Spec — review-mechanism

Review findings identify a shared failure mechanism and repairs prove the listed places (bead coding-harness-har2.1). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- At commit `31be3b01`, the phase-4b and phase-6 prompts do not ask reviewers to group sibling locations by mechanism or identify a shared choke point (`research.md`, What exists today).
- At the same commit, a repair names one test and the runner does not check whether its proof covers every path in the finding; returning mechanisms are identified by reading prose (`research.md`, What exists today).

## Terms

**Mechanism:** the shared cause of the reported failure. **Choke point:** a place where one correction closes all listed instances. A free reviewer can report only what is visible in its supplied diff.

## Acceptance criteria

1. When a phase-4b or phase-6 reviewer reports a finding, the free, paid and phase-6 instructions require one row per mechanism and every affected place the reviewer can establish in Where.
   *Refuted by:* a free, paid or phase-6 prompt omits grouping or the available places.
9. When a free, paid or phase-6 reviewer reports a finding subject to the mechanism requirement, the instructions require the final `Mechanism: <name>` suffix and describe its grammar and the optional `; Choke point: <target>` suffix.
   *Refuted by:* any of the three instructions omits either suffix or the name grammar.
2. When a reviewer knows a choke point, the instructions require its identification and its file in Where if outside the affected places.
   *Refuted by:* a prompt permits an out-of-scope choke-point file to be named only in Finding, or a free reviewer must infer a point outside the diff.
3. When a new applicable finding contains a mechanism name, the runner accepts a normalized name of 2–64 lowercase letters, digits and hyphen-separated groups, in the final `Mechanism:` suffix, optionally followed by `; Choke point: <target>` and at most one trailing parenthesized or square-bracketed reference, such as `(criteria 3 and 5)`, `[criterion 5]` or `(non-goal 2)`. The optional target has 1–120 characters without a semicolon or raw pipe; an earlier quoted `Mechanism:` label does not replace the final suffix.
   *Refuted by:* a valid suffix is refused or an empty, overlong or malformed normalized name is accepted.
4. When a mechanism name is normalized, surrounding whitespace and backticks and trailing punctuation are stripped, letters lowercased, and runs of whitespace, underscores and hyphens collapsed to one hyphen.
   *Refuted by:* `Repair_Scope.` and `repair scope` yield different names.
5. When a runner-repaired finding lists at least two distinct places, its proof supplies one red-first or guard test anchor per place, or a parametrized test with at least as many cases as places.
   *Refuted by:* a proof with fewer anchors and fewer cases than places is accepted. A place is a distinct tracked file and optional line or range in Where, excluding tests and the change folder; untracked paths and directory grants are not counted. Equivalent `:line` and `#Lline` references count once; a bare path is dropped when a line-specific entry for that path exists; distinct overlapping ranges remain distinct. Identical anchors are counted once. This count is evidence of proof breadth, not runtime line tracing or a guarantee that each case exercises its intended place (decisions.md#Q-2).
6. When a repair supplies multiple anchors, every anchor must pass the applicable red-first or guard proof before acceptance.
   *Refuted by:* an unexecuted or failed anchor is accepted. The fixed status and test mark list the anchors in order, and guard evidence permits one line per anchor.
7. When historical findings without mechanism names or phase-2a spec-review answers are read, their existing format remains valid.
   *Refuted by:* a historical row becomes unreadable, or the phase-2a prompt requests a mechanism or refuses an answer without one.
8. When a new applicable finding repeats a normalized mechanism in an earlier round of the same change, the runner compares earlier phase-6 blocks and released loop blocks in `findings.md` and earlier rounds in the current loop record, and reports `returning mechanism: <slug> (first seen in <ID>)` using the earliest recorded finding in document or round order.
   *Refuted by:* a match in any one of the three sources is ignored, a different name matches, or a later ID is reported.

The scope of “applicable” in criteria 3, 8 and 9, treatment of non-test and hand repairs in criterion 5, the precise refusal policy, the proof count and the treatment of an added choke-point file remain subject to the open decisions below. They must be resolved before these criteria are final.

## Non-goals

- Redesign phase-2a spec reviews, change the six-cell answer table, or amend an architecture decision record.
- Guarantee discovery of places inaccessible to a reviewer, infer semantic equivalence between differently named mechanisms, or automate the decision to take a finding.
- Replace existing repair scope, phase-6 review or guard-proof rules.

## Protected areas

The customer instance is out of bounds; existing held-path and provenance protections remain in force.

## Definition of Done

- `make verify` passes, including regressions for the above behavior.
- The runner, its tests, both review prompts and `docs/WORKFLOW.md` move in the same pull request.
- Protected areas and non-goals are checked against the pull request file list.
- The pull request closes the review-mechanism work item (bead `coding-harness-har2.1`); its last commit carries `Closes-Bead: coding-harness-har2.1`.
- Special runs: none.

## Open decisions

[DECISION] **Which findings and repairs must carry proof?**

Topic: Die Prüfpflicht für Befunde ohne Fehler und für Reparaturen ohne Test.
Intention: Die Vorgabe soll vorhandene Ausnahmen nicht unbemerkt verändern.
Today: Mehrdeutigkeitsbefunde und als nicht testbar eingestufte Reparaturen haben eigene Wege; handbearbeitete Befunde laufen nicht durch die automatische Reparaturprüfung.
Repository change: Die Spezifikation legt fest, welche dieser Wege eine Mechanismuskennung beziehungsweise einen Testnachweis benötigen.
Architecture change: Die bestehenden Prüf- und Reparaturwege bleiben bestehen; ihre Zulassungsbedingungen könnten enger werden.

Goal in one sentence: Festlegen, welche Ausnahmen für den neuen Nachweis gelten.
Options: A — Mehrdeutigkeitsbefunde und als nicht testbar eingestufte oder handbearbeitete Reparaturen ausnehmen; vorhandene Wege bleiben nutzbar. B — alle einbeziehen; jede dieser Ausnahmen muss den neuen Nachweis erfüllen.
Recommendation: A — weil die bestehenden Ausnahmen erhalten bleiben und die automatische Prüfung weiterhin nur automatisch reparierte Befunde betrifft.
If you say "ok": Mehrdeutigkeitsbefunde benötigen keine Kennung; nicht testbare und handbearbeitete Reparaturen sind von der automatischen Mehrstellenprüfung ausgenommen.
What is lost: B würde eine einheitliche Pflicht für alle Befunde und Reparaturen schaffen.
Downside you accept: A lässt diese Fälle ohne automatische Mehrstellenprüfung; B kann bestehende zulässige Wege blockieren.

Welche Option und welchen genannten Nachteil akzeptierst du?

[DECISION] **How should new review answers be validated and reported?**

Topic: Schreibweise der Kennung und Verhalten bei fehlerhaften Antworten.
Intention: Prüfende Modelle und die ausführende Prüfung brauchen denselben eindeutigen Vertrag.
Today: Die Prüfschleife wiederholt ein fehlerhaftes Format einmal; die abschließende Prüfung verwirft es ohne Wiederholung. Frühere Befunde werden von Menschen verglichen.
Repository change: Festgelegt werden Normalisierung vor oder nach der Prüfung, Wiederholung bei der abschließenden Prüfung und automatische Hinweise auf wiederkehrende Kennungen.
Architecture change: Die bestehenden Prüfwege bleiben; ein automatischer Vergleich ergänzt ihre Ausgabe.

Goal in one sentence: Einen eindeutigen und nachvollziehbaren Umgang mit Kennungen festlegen.
Options: A — vor der Prüfung normalisieren, bisherige Wiederholungsregeln beibehalten und frühere Befunde derselben Änderung automatisch melden. B — ausschließlich bereits normierte Kennungen zulassen, eine Wiederholung für die abschließende Prüfung ergänzen und den Vergleich bei Menschen lassen.
Recommendation: A — weil gebräuchliche Schreibweisen akzeptiert und Rückkehrer ohne neuen Wiederholungsweg sichtbar werden.
If you say "ok": Die Prüfung normalisiert zuerst, behält die bisherigen Wiederholungsregeln und meldet übereinstimmende Kennungen aus früheren Runden derselben Änderung.
What is lost: B würde eine strengere Eingabe und eine zusätzliche Wiederholung bei der abschließenden Prüfung bieten.
Downside you accept: A kann eine fehlerhafte abschließende Antwort vollständig verwerfen und gleich benannte unterschiedliche Ursachen melden; B erfordert strenge Schreibweise und manuellen Vergleich.

Welche Option und welchen genannten Nachteil akzeptierst du?

[DECISION] **How many failing cases demonstrate a multi-place repair?**

Topic: Die Nachweise für mehrere betroffene Stellen.
Intention: Die dritte Spezifikationsprüfung hat zwei mögliche Lesarten des bereits gewählten Testnachweises gefunden.
Today: Ein Test mit mehreren Fällen gilt bislang als vorher fehlgeschlagen, wenn mindestens ein Fall fehlschlägt.
Repository change: Die Reparaturprüfung würde festlegen, wie viele einzelne Testfälle vor der Reparatur beziehungsweise mit eingebautem Fehler fehlschlagen müssen.
Architecture change: Der bestehende Reparaturweg bleibt; die Annahme eines Nachweises könnte strenger werden.

Goal in one sentence: Festlegen, wie viele einzelne Fehlschläge ein Nachweis für mehrere Stellen braucht.
Options: A — je Test genügt ein Fehlschlag; bei einem Test mit mehreren Fällen können andere Fälle schon vorher bestehen. B — mindestens so viele unterschiedliche Fälle müssen fehlschlagen wie Stellen gezählt werden; das kann Reparaturen mit weniger unterscheidbaren Fehlerfällen ausschließen.
Recommendation: B — weil die gewählte Mehrstellenprüfung damit auch bei einem Test mit mehreren Fällen eine entsprechende Anzahl von Fehlschlägen verlangt.
If you say "ok": Mindestens N unterschiedliche Fälle aus eindeutigen Testankern müssen vor der Reparatur beziehungsweise mit eingebautem Fehler fehlschlagen; alle ausgewählten Fälle müssen danach bestehen.
What is lost: A würde einen Nachweis mit weniger unterscheidbaren Fehlschlägen zulassen.
Downside you accept: A kann mehrere Stellen mit nur einem Fehlschlag durchlassen; B kann eine wirksame gemeinsame Reparatur ohne N unterscheidbare Fehlschläge ablehnen.

Welche Option und welchen genannten Nachteil akzeptierst du?

[DECISION] **Does an added choke-point file count as a place?**

Topic: Die Zählung einer zusätzlich genannten gemeinsamen Reparaturstelle.
Intention: Die dritte Spezifikationsprüfung zeigt, dass diese Stelle für den erlaubten Reparaturumfang genannt werden muss, ihr Einfluss auf die Anzahl der Testfälle aber offen ist.
Today: Die Prüfung erlaubt Reparaturen an den im Befund genannten Stellen; sie zählt dafür noch keine Testfälle.
Repository change: Die neue Mehrstellenprüfung würde die zusätzlich genannte Datei entweder mitzählen oder aus der Zahl ausnehmen.
Architecture change: Der bestehende Reparaturumfang bleibt bestehen; nur die Berechnung des verlangten Nachweises ändert sich.

Goal in one sentence: Festlegen, ob die zusätzliche gemeinsame Reparaturstelle einen weiteren Testnachweis verlangt.
Options: A — mitzählen; jede passende Stelle im Befund erhöht die verlangte Zahl. B — ausnehmen; nur die betroffenen Stellen erhöhen sie, die gemeinsame Stelle muss aber zuverlässig erkannt werden.
Recommendation: A — weil dieselbe klare Zählregel für alle genannten Stellen gilt.
If you say "ok": Eine zusätzlich genannte, sonst passende gemeinsame Reparaturstelle zählt zur Zahl der nachzuweisenden Stellen.
What is lost: B würde keinen zusätzlichen Nachweis allein wegen der gemeinsamen Reparaturstelle verlangen.
Downside you accept: A kann einen zusätzlichen schwer unterscheidbaren Fehlerfall verlangen; B benötigt eine zuverlässige Zuordnung der frei beschriebenen Reparaturstelle.

Welche Option und welchen genannten Nachteil akzeptierst du?

[DECISION] **Which ambiguity findings are exempt from the mechanism name?**

Topic: Das Erkennen von Mehrdeutigkeitsbefunden ohne Mechanismuskennung.
Intention: Die dritte Spezifikationsprüfung hat verschiedene vorhandene Schreibweisen für solche Befunde gefunden.
Today: Die bestehende Prüfung erkennt Mehrdeutigkeit sowohl im Schweregrad als auch am Anfang des Befundtexts.
Repository change: Die neue Pflicht zur Kennung könnte dieselben Schreibweisen ausnehmen oder nur den Schweregrad berücksichtigen.
Architecture change: Der bestehende Prüfweg bleibt; nur die Ausnahme von der neuen Kennungspflicht wird festgelegt.

Goal in one sentence: Festlegen, welche Mehrdeutigkeitsbefunde ohne Kennung zulässig bleiben.
Options: A — nur den Schweregrad berücksichtigen; eine Markierung allein im Befundtext reicht nicht. B — die vorhandene Erkennung in beiden Feldern sowie den Schweregrad ohne eckige Klammern berücksichtigen.
Recommendation: B — weil vorhandene Markierungen weiter als Mehrdeutigkeit erkannt werden.
If you say "ok": Ein Befund ist ausgenommen, wenn sein Schweregrad unabhängig von Groß- und Kleinschreibung `AMBIGUITY` mit oder ohne eckige Klammern lautet oder sein Text nach optionalem Leerraum mit `[AMBIGUITY]` beginnt.
What is lost: A würde die Ausnahme auf ein einziges Feld begrenzen.
Downside you accept: A kann einen bereits als mehrdeutig erkannten Befund wegen fehlender Kennung verwerfen; B lässt mehr Schreibweisen ohne Kennung zu.

Welche Option und welchen genannten Nachteil akzeptierst du?

[DETAIL] The suffix stays in the Finding cell to preserve the six-cell table and identity contract; its optional choke-point target has 1–120 characters without semicolon or raw pipe. The final suffix is used when the text contains an earlier quoted label.
[DETAIL] The six-hour phase-4 stop includes repairs; the runner proof and compatibility paths need coordinated tests.
