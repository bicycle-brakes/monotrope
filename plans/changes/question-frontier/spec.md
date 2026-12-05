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

1. When choosing the next question, the protocol requires choosing from the frontier the question that unblocks the most.
   *Refuted by:* The protocol permits an unsettled prerequisite or omits the preference for the question that unblocks most.
   *Basis:* decisions.md#Q-1.
2. When wording a question, the protocol requires that answering yes accepts its stated recommendation.
   *Refuted by:* The protocol permits yes to leave the recommendation unaccepted or ambiguous.
   *Basis:* decisions.md#Q-1.
3. When presenting a question, the protocol requires a recommendation and two named alternatives.
   *Refuted by:* The protocol permits fewer than two named alternatives alongside the recommendation.
   *Basis:* decisions.md#Q-1.
4. While the question protocol is restated in the interview and spec prompts, those forms carry the same three rules.
   *Refuted by:* Either prompt omits or contradicts a rule.
   *Basis:* decisions.md#Q-1.
5. While the protocol is changed, it retains one question at a time and the existing context and downside requirements.
   *Refuted by:* The changed protocol or a changed question form removes or contradicts any of those requirements.
   *Basis:* decisions.md#Q-1; research.md, What exists today.

## Non-goals

- Amend ADR 0018, automate judgments about prerequisites or relative unblocking, or check the semantic quality of individual questions.
- Ask the whole frontier at once or bundle the separate context-line change (bead `coding-harness-04xk`), which requires its own decision.

## Protected areas

ADR 0018 stays unchanged as stated in the maintainer's answer. The existing question-context gate remains a presence check; this change does not alter historical decision records.

## Definition of Done

- `make verify` green, with tests that detect missing protocol rules.
- The workflow and the interview and spec prompts move together; no ADR changes.
- Protected areas and non-goals remain untouched, shown by the pull request's file list.
- The pull request closes `coding-harness-e4zd` and its last commit carries `Closes-Bead: coding-harness-e4zd`.
- Special runs: none.

## Open decisions

[DETAIL] Use two hours as the phase-4 appetite: the change is limited to protocol text and checks, and the limit can be revised.
