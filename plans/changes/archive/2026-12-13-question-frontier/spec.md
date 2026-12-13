---
title: "Spec — question-frontier"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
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

The rules below apply to every question an agent puts to a person, across phases and conversation; a reviewer reports an ambiguity without choosing a reading, and the orchestrator frames any resulting question. A plan card that starts unless stopped is a notice, not a question. A widening card keeps its six fixed lines and words only its last line so yes accepts. The appetite checkpoint is a named exception: it never parks a lane and reaches the 15:00 block for information only (criteria 17 and 18; maintainer, 2026-12-06). Recording a question in bead notes or a handover parks it immediately and is not asking it.

1. When choosing a question, the protocol requires selecting one whose prerequisites are settled.
   *Refuted by:* A question with an unsettled prerequisite is eligible.
   *Basis:* decisions.md#Q-1; round-1 details S-1 and S-3.
2. When choosing among frontier questions, the protocol requires selecting the one that would bring the most open questions onto the frontier if its recommended answer is taken.
   *Refuted by:* The protocol omits the recommended-answer assumption or permits selecting a candidate that brings fewer questions onto the frontier under that assumption.
   *Basis:* decisions.md#Q-1; round-1 detail S-6.
3. When frontier candidates would bring the same number of questions onto the frontier, the protocol requires choosing the one blocking more lanes (changes), then the one first dated in a bead note, an `asked:` line or a handover if still tied; an unrecorded question ranks after recorded ones.
   *Refuted by:* The protocol omits or contradicts either tie-break or its measure.
   *Basis:* decisions.md#Q-1; round-1 detail S-6.
4. When a question other than the ADR question is presented, the protocol requires wording it so that yes or Ja accepts the recommendation and its shown downside, equally with ok.
   *Refuted by:* Yes, Ja or ok leaves the recommendation or its shown downside unsettled, or yes replaces ok.
   *Basis:* decisions.md#Q-1; round-1 detail S-4.
5. When a question is presented, the protocol requires naming the recommendation and up to two real alternatives, explicitly saying when only one real alternative exists without inventing another.
   *Refuted by:* A real second alternative is omitted, or an invented alternative is required when only one exists, or that limitation is not stated.
   *Basis:* decisions.md#Q-1; round-1 detail S-2.
6. When questions are collected in the 15:00 decision block, the protocol requires showing one list in the ranking of criteria 2 and 3, each independently answerable, with at most the first frontier question per change; one question at a time holds per change.
   *Refuted by:* The protocol permits a block out of that ranking, a dependent question, or more than one question per change.
   *Basis:* decisions.md#Q-1; round-1 detail S-3.
7. When a security question, leak-check block or stop blocking every lane is urgent, the protocol retains asking it at once while applying the frontier rule.
   *Refuted by:* The protocol makes an eligible urgent question wait for 15:00, or permits urgency to bypass an unsettled prerequisite.
   *Basis:* decisions.md#Q-1; round-1 detail S-3; research.md, What exists today.
8. While the workflow and prompts state or restate a question rule, their text agrees with these criteria; a prompt's existing pointer to the workflow carries rules it does not restate.
   *Refuted by:* A restated rule conflicts with the workflow or a prompt lacking a restatement lacks its pointer to the workflow.
   *Basis:* decisions.md#Q-1; round-1 detail S-5.
9. While changing the protocol and its restatements, the existing context and downside requirements remain in force, as does one question at a time outside the explicitly scoped decision-block exception.
   *Refuted by:* A changed instruction removes or contradicts one of those requirements.
   *Basis:* decisions.md#Q-1; round-1 details S-1, S-3 and S-4.

10. When more than two real alternatives exist, the protocol requires naming the two strongest and the number omitted.
    *Refuted by:* The protocol omits either the selection or the count of omitted alternatives.
    *Basis:* decisions.md#Q-1; round-2 detail S-16.
11. When an urgent question has an open prerequisite, the protocol requires asking that prerequisite at once first.
    *Refuted by:* The protocol permits the prerequisite to wait for the decision block.
    *Basis:* decisions.md#Q-1; round-2 detail S-12.

12. When the ADR question is asked, the protocol retains its literal yes/no meaning and records the answer exactly as stated.
    *Refuted by:* The protocol makes yes accept a recommendation of no ADR, or changes the literal recording of the answer.
    *Basis:* decisions.md#Q-1; round-2 detail S-10.

13. When a question has no defensible alternative, the protocol requires recording the decision with its reason and showing it for information rather than asking it.
    *Refuted by:* The protocol permits asking a question with no defensible alternative.
    *Basis:* decisions.md, round-3 detail S-20.
14. When a decision-block question belongs to no change, the protocol groups it under its bead or, if it has no bead, treats it as its own entry.
    *Refuted by:* The protocol leaves such a question without a grouping rule.
    *Basis:* decisions.md, round-3 detail S-21.
15. When a merge request is collected in the decision block, the protocol lists it separately from questions and excludes it from their ranking and cap.
    *Refuted by:* A merge request counts as a question for ranking or the cap.
    *Basis:* decisions.md, round-3 detail S-25.
16. When a widening plan card asks for approval, its six fixed lines remain and its final line is worded so yes accepts.
    *Refuted by:* The card requires additional question fields or its final line does not make yes accept.
    *Basis:* decisions.md#Q-2.
17. When phase 4 reaches its original appetite, the lane continues with doubled appetite and the appetite question enters the 15:00 block for information.
    *Refuted by:* The lane parks at the original appetite or the information is omitted.
    *Basis:* decisions.md#Q-5.
18. When phase 4 reaches twice its original appetite, the change is cut to a draft pull request listing open findings for the maintainer to decide at merge.
    *Refuted by:* The lane parks instead, or the draft pull request omits open findings or the merge decision.
    *Basis:* decisions.md#Q-5.
19. While the kit's working-pace template refers to the decision block, it points to the workflow section as its source without restating the block's rules.
    *Refuted by:* The template restates the block rules or lacks the section pointer.
    *Basis:* decisions.md, round-3 detail S-26.

## Non-goals

- Amend ADR 0018, automate judgments about prerequisites or relative unblocking, or check the semantic quality of individual questions.
- Ask the whole frontier at once or bundle the separate context-line change (bead `coding-harness-04xk`), which requires its own decision.

## Protected areas

ADR 0018 stays unchanged as stated in the maintainer's answer. The existing question-context gate remains a presence check; this change does not alter historical decision records.

## Definition of Done

- `make verify` green, with tests that detect missing or inconsistent declared protocol rules.
- `docs/WORKFLOW.md`, `prompts/01a-interview.md` and `prompts/02-spec.md`, `prompts/03-plan.md`, `prompts/04-implement.md` and `templates/agents-working-pace.md` move together; the pull request proposes exact replacement wording for `AGENTS.md`, which the maintainer writes. No ADR changes.
- Protected areas and non-goals remain untouched, shown by the pull request's file list.
- The pull request closes `coding-harness-e4zd` and its last commit carries `Closes-Bead: coding-harness-e4zd`.
- Special runs: none.

## Open decisions

[DETAIL] Use two hours as the phase-4 appetite: the change is limited to protocol text and checks, and the limit can be revised.
