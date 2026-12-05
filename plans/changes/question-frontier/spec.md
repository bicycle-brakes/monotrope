---
title: "Spec — question-frontier"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-e4zd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, question-protocol]
class: bounded
appetite: 2
adr_files: []
---

# Spec — question-frontier

Questions follow settled prerequisites and make the recommended answer easier to give (bead `coding-harness-e4zd`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-05 the research found that the question protocol in `docs/WORKFLOW.md` and `prompts/01a-interview.md` does not specify which eligible question comes next or require a yes to accept its recommendation. The existing context gate checks presence, not ordering or wording; questions can therefore be repeated or require more attention to answer.

## Terms

**Frontier:** the open questions whose prerequisites have been settled.

## Acceptance criteria

The rules below apply to every question an agent puts to a person, across phases and conversation; a reviewer reports an ambiguity without choosing a reading, and the orchestrator frames any resulting question. A plan card that starts unless stopped is a notice, not a question; a widening card asks a question. Recording a question in bead notes or a handover parks it immediately and is not asking it.

1. When choosing a question, the protocol requires selecting one whose prerequisites are settled.
   *Refuted by:* A question with an unsettled prerequisite is eligible.
   *Basis:* decisions.md#Q-1; round-1 details S-1 and S-3.
2. When choosing among frontier questions, the protocol requires selecting the one that would bring the most open questions onto the frontier.
   *Refuted by:* The protocol omits this ranking or permits selecting a candidate that brings fewer questions onto the frontier.
   *Basis:* decisions.md#Q-1; round-1 detail S-6.
3. When frontier candidates would bring the same number of questions onto the frontier, the protocol requires choosing the one blocking more lanes (changes), then the one first recorded in a bead note or `asked:` if still tied; an unrecorded question ranks after recorded ones.
   *Refuted by:* The protocol omits or contradicts either tie-break or its measure.
   *Basis:* decisions.md#Q-1; round-1 detail S-6.
4. When a question is presented, the protocol requires wording it so that yes or Ja accepts the recommendation and its shown downside, equally with ok.
   *Refuted by:* Yes, Ja or ok leaves the recommendation or its shown downside unsettled, or yes replaces ok.
   *Basis:* decisions.md#Q-1; round-1 detail S-4.
5. When a question is presented, the protocol requires naming the recommendation and up to two real alternatives, explicitly saying when only one real alternative exists without inventing another.
   *Refuted by:* A real second alternative is omitted, or an invented alternative is required when only one exists, or that limitation is not stated.
   *Basis:* decisions.md#Q-1; round-1 detail S-2.
6. When questions are collected in the 15:00 decision block, the protocol requires listing them in the ranking of criteria 2 and 3, making each independently answerable, and including at most the first frontier question per change.
   *Refuted by:* The protocol permits a block out of that ranking, a dependent question, or more than one question per change.
   *Basis:* decisions.md#Q-1; round-1 detail S-3.
7. When a security question, leak-check block or stop blocking every lane is urgent, the protocol retains asking it at once while applying the frontier rule.
   *Refuted by:* The protocol makes an eligible urgent question wait for 15:00, or permits urgency to bypass an unsettled prerequisite.
   *Basis:* decisions.md#Q-1; round-1 detail S-3; research.md, What exists today.
8. While the workflow and prompts state or restate a question rule, their text agrees with these criteria; a prompt's existing pointer to the workflow carries rules it does not restate.
   *Refuted by:* A restated rule conflicts with the workflow or a prompt lacking a restatement lacks its pointer to the workflow.
   *Basis:* decisions.md#Q-1; round-1 detail S-5.
9. While changing the protocol and its restatements, the existing one-question-at-a-time, context and downside requirements remain in force.
   *Refuted by:* A changed instruction removes or contradicts one of those requirements.
   *Basis:* decisions.md#Q-1; round-1 details S-1, S-3 and S-4.

10. When more than two real alternatives exist, the protocol requires naming the two strongest and the number omitted.
    *Refuted by:* The protocol omits either the selection or the count of omitted alternatives.
    *Basis:* decisions.md#Q-1; round-2 detail S-16.
11. When an urgent question has an open prerequisite, the protocol requires asking that prerequisite at once first.
    *Refuted by:* The protocol permits the prerequisite to wait for the decision block.
    *Basis:* decisions.md#Q-1; round-2 detail S-12.

## Non-goals

- Amend ADR 0018, automate judgments about prerequisites or relative unblocking, or check the semantic quality of individual questions.
- Ask the whole frontier at once or bundle the separate context-line change (bead `coding-harness-04xk`), which requires its own decision.

## Protected areas

ADR 0018 stays unchanged as stated in the maintainer's answer. The existing question-context gate remains a presence check; this change does not alter historical decision records.

## Definition of Done

- `make verify` green, with tests that detect missing or inconsistent declared protocol rules.
- `docs/WORKFLOW.md`, `prompts/01a-interview.md` and `prompts/02-spec.md` move together; the pull request proposes exact replacement wording for `AGENTS.md`, which the maintainer writes. No ADR changes.
- Protected areas and non-goals remain untouched, shown by the pull request's file list.
- The pull request closes `coding-harness-e4zd` and its last commit carries `Closes-Bead: coding-harness-e4zd`.
- Special runs: none.

## Open decisions

[DETAIL] Use two hours as the phase-4 appetite: the change is limited to protocol text and checks, and the limit can be revised.


[DECISION] The ADR question's literal answer

Thema: Die Ja-oder-Nein-Frage, ob eine Architekturentscheidung schriftlich festgehalten wird.
Absicht: Eine kurze Antwort soll eindeutig bleiben und korrekt dokumentiert werden.
Heute: Die Antwort Ja oder Nein wird für diese Frage wörtlich gespeichert.
Repository-Änderung: Das Frageprotokoll legt fest, was Ja bei einer empfohlenen Antwort bedeutet.
Architektur-Änderung: Keine; es geht um die Bedeutung der Antwort, nicht um eine neue Systemkomponente.

Ziel in einem Satz: Die Antwort auf die Architekturfrage soll eindeutig und richtig festgehalten werden.
Optionen: (1) Ja übernimmt die Empfehlung, auch wenn sie gegen einen Architekturentscheid lautet; die Aufzeichnung muss dann die gewählte Bedeutung wiedergeben. Nachteil: Ja kann als Nein zur eigentlichen Architekturfrage verstanden werden. (2) Die Architekturfrage behält ihre wörtliche Ja-oder-Nein-Bedeutung. Nachteil: Ja übernimmt nicht immer die Empfehlung.
Empfehlung: Option 2, weil die bestehende Aufzeichnung die Antwort wörtlich übernimmt.
Wenn du „ok“ sagst: Die Architekturfrage behält ihre wörtliche Bedeutung; andere Fragen folgen der vereinbarten Ja-Regel.
Was verloren geht: Eine einheitliche Bedeutung von Ja als Zustimmung zur Empfehlung bei jeder Frage.
Welchen Nachteil akzeptierst du: die mögliche Umdeutung von Ja bei Option 1 oder die Ausnahme von der Ja-Regel bei Option 2?
