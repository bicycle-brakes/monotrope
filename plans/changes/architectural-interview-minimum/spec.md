---
title: "Spec — architectural-interview-minimum"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-hg6w
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, interview]
class: bounded
appetite: 3
adr_files: []
---

# Spec — architectural-interview-minimum

Architectural changes begun after adoption owe five maintainer answers whether or not they edit an architecture decision record (ADR) (bead `coding-harness-hg6w`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-05 the interview gate gave architectural changes a class minimum of zero; it required five answers only for an owner of a changed ADR. The workflow does not state the independently required minimum, and the class table describes the old rule (`research.md`, “What exists today”). The maintainer chose five in either case and exemption for existing changes (`decisions.md#Q-1`).

## Acceptance criteria

1. When an architectural change has a spec date after the architectural rule's adoption day and no changed ADR, the interview gate reports fewer than five counted answers.
   *Refuted by:* Four counted answers pass.
2. When such a change has at least five counted answers, the architectural class minimum passes.
   *Refuted by:* Five counted answers produce a class-minimum finding.
3. When an architectural change owns a changed ADR, five counted answers satisfy its interview duty in total.
   *Refuted by:* Five answers fail or ten are required.
4. When an architectural change's spec date is on or before the architectural rule's adoption day and it owns no changed ADR, the new class minimum does not apply.
   *Refuted by:* An existing change without answers receives a new class-minimum finding.
5. When an architectural spec date cannot be read, the gate applies the new class minimum.
   *Refuted by:* An unreadable date exempts a change with fewer than five answers.
6. When the architectural adoption day is unavailable or invalid, the gate reports that it cannot measure rather than passing.
   *Refuted by:* A missing or invalid day produces a successful verdict.
7. When the gate measures other classes or an ADR owner, their existing interview and adoption rules remain in force.
   *Refuted by:* A feature, spike, bounded change or ADR owner gets a different verdict solely because of the new class rule.
8. When a reader consults the workflow, class overview or interview prompt, each states the new architectural minimum and its prospective scope.
   *Refuted by:* Any of those texts still says five are owed only with an ADR or omits the architectural minimum.
9. When the pull request presents the agent instructions update, it includes the exact proposed replacement for the interview table cell.
   *Refuted by:* The pull request omits the text or says an ADR is required for the five answers.

## Non-goals

Changing other classes' minimums, the ADR ownership rule, record-counting rules or the interview process; retroactively imposing the new class minimum on existing changes; writing the agent-instructions row on the maintainer's behalf.

## Protected areas

`AGENTS.md` is human-written: the orchestrator proposes the exact replacement in the pull request. The existing adoption date and gate registration remain unchanged; the new adoption entry is human-decided and goes to the orchestrator.

## Definition of Done

- `make verify` green; the interview and adoption boundary cases pass.
- `docs/WORKFLOW.md`, `docs/how-it-works.md`, and `prompts/01a-interview.md` agree with the gate; the pull request presents the proposed `AGENTS.md` cell.
- Protected areas and non-goals respected, shown by the pull request's file list.
- The pull request closes `coding-harness-hg6w`; its last commit carries `Closes-Bead: coding-harness-hg6w`.
- Special runs: none.

## Open decisions

[DETAIL] Use a separate adoption entry for the architectural minimum, leaving the existing gate date intact: reusing that earlier date would newly charge already begun architectural changes. The proposed entry's date is 2026-12-05, the draft date; refresh it to the decision pull request's preparation date so changes already begun by then remain exempt. The existing date-based convention cannot distinguish changes begun later on the same day, so those remain exempt as well.
