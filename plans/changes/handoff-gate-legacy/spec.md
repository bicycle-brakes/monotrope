---
title: "Spec — handoff-gate-legacy"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-in27
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, research]
class: bounded
adr_files: []
---

# Spec — handoff-gate-legacy

The research handoff check identifies new feature and architectural changes that lack a research swarm or a maintainer-granted exception (bead coding-harness-in27). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-13 the research handoff check exempted every change with no research-swarm/v2 evidence as legacy, regardless of its class or date; the archived go-access-point change was reported as legacy despite a recorded routing exception (`research.md`, “What exists today”). The gate had no adoption day, so evidence alone determined the exemption.

## Acceptance criteria

The adoption date below is the proposal in `decisions.md#Q-1`, pending the maintainer's decision.

1. When a feature or architectural change is dated on or after the recorded adoption day and has neither a complete research-swarm/v2 run nor a valid exception, the check reports a finding.
   *Refuted by:* Such a change passes as legacy, including when its research file is missing or contains only an incomplete run.
2. When such a change has a valid exception, the check reports the change and the maintainer-answered question record that grants it.
   *Refuted by:* The exception passes silently or without identifying its record.
3. When an exception record lacks an answered maintainer question or a non-empty `research_swarm_exception` reason, the record does not grant an exception.
   *Refuted by:* An agent answer, open question, or empty reason makes an otherwise unqualified change pass.
4. When a feature or architectural change is dated before the adoption day and has no swarm evidence, the check reports its legacy exemption.
   *Refuted by:* The older change is required to acquire a swarm or a retroactive exception.
5. When a bounded or spike change has no swarm evidence, the new requirement does not make it fail.
   *Refuted by:* Such a change is charged with a feature's swarm requirement.
6. When evidence, the applicable class, date, adoption record or exception record cannot be read unambiguously, the check does not report a successful measurement.
   *Refuted by:* Missing or malformed required metadata or ambiguous evidence is silently treated as a legacy exemption or valid exception.
7. When a complete swarm run exists, its existing handoff obligations remain checked even if an exception is present.
   *Refuted by:* The exception hides an unanswered research item or an invalid spec basis.
8. When the rule is adopted, the workflow and interview instructions describe its date, scope and visible exception.
   *Refuted by:* Either instruction omits or contradicts one of those properties.

## Non-goals

- Creating retroactive exceptions or requiring new research for changes dated before adoption.
- Changing the research swarm, existing handoff obligations, other gates or the class of this change.
- Recording the maintainer's approval on their behalf.

## Protected areas

Existing architecture decision records and the seven prior changes identified in `decisions.md#Q-1` remain unchanged; their history is not rewritten.

## Definition of Done

- `make verify` is green on the final head.
- The workflow and interview prompt move with the check; the adoption record is updated in the decision pull request.
- The protected areas and non-goals are checked against the pull request's file list.
- The pull request closes bead coding-harness-in27 and its last commit carries `Closes-Bead: coding-harness-in27`.
- Special runs: none.

## Open decisions

### [DECISION] Adoption day (existing question `decisions.md#Q-1`)

Topic: The first day on which a new feature or architectural change must have a research swarm or a granted exception.
Intention: Apply the decided rule without inventing exceptions for work that already passed.
Today: The gate exempts changes without swarm records regardless of date.
Repository change: Record a date in the adoption registry and enforce it in the check.
Architecture change: None; the existing adoption registry and check retain their roles.

Goal in one sentence: Set the first day the new duty applies.
Options: Start on this change's merge day, leaving the seven identified changes unheld; or start on the swarm's original merge day, requiring resolution of those seven changes.
Recommendation: Start on this change's merge day, because it avoids inventing retroactive exceptions.
If you say "yes" (Ja, ok): The duty begins on the day this change merges, accepting that the seven identified changes remain unheld.
What is lost: Starting on the original merge day would cover the seven; starting on this merge day would avoid retrospective work.
Downside you accept: The proposed later day leaves seven changes unheld; the earlier day requires those changes to be resolved without inventing grants.

Should the duty start on this change's merge day with that downside?

[DETAIL] The adoption day itself is included in the proposed rule: Q-1 says “from the day”, making the boundary explicit and testable.
