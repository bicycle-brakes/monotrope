---
title: "Spec — architectural-interview-minimum"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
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

Architectural changes dated after adoption owe five maintainer answers whether or not they edit an architecture decision record (ADR) (bead `coding-harness-hg6w`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-05 the interview gate gave architectural changes a class minimum of zero; it required five answers only for an owner of a changed ADR. The workflow does not state the independently required minimum, and the class table describes the old rule (`research.md`, “What exists today”). The maintainer chose five in either case and exemption for existing changes (`decisions.md#Q-1`).

## Acceptance criteria

1. When an architectural change dated after the effective adoption day has fewer than five counted answers and no changed ADR, the interview gate reports a class-minimum finding.
   *Refuted by:* Four counted answers pass.
2. When an architectural change subject to the new class minimum has at least five counted answers, that minimum passes.
   *Refuted by:* Five counted answers produce a class-minimum finding.
3. When an architectural change owns a changed ADR, five counted answers satisfy its interview duty in total.
   *Refuted by:* Five answers fail or ten are required.
4. When an architectural change is dated on or before the effective adoption day and owns no changed ADR, the new class minimum does not apply.
   *Refuted by:* Such a change without answers receives a new class-minimum finding.
5. When an architectural spec date cannot be read and the architectural rule is adopted, the gate applies the new class minimum.
   *Refuted by:* An unreadable date exempts a change with fewer than five answers.
6. When the architectural adoption entry is absent, the gate retains the existing architectural rule.
   *Refuted by:* A missing entry imposes the new minimum.
7. When the architectural adoption entry is present but invalid, the whole run reports that it cannot measure with exit code 3, including when another class has a finding.
   *Refuted by:* An invalid entry yields a measured verdict.
8. When the gate measures other classes or an ADR owner with the architectural entry absent or valid, their existing interview and adoption rules remain in force.
   *Refuted by:* A feature, spike, bounded change or ADR owner gets a different verdict solely because of the new class rule.
9. When a reader consults the workflow, class overview or interview prompt, each states the five-answer architectural minimum and that it applies to changes dated after their own adoption day.
   *Refuted by:* Any text omits the minimum or its prospective scope, makes the five answers depend on an ADR, or substitutes the gate's day for the architectural day.
10. When the pull request presents the agent instructions update, it includes this exact proposed replacement for the interview table cell: “the class minimums met — feature ≥ 3 · architectural ≥ 5 from its adoption day · ADR change ≥ 5 (feature with ADR: 5 total) · spike 3 topics or reasoned skip · bounded 1 or reasoned skip — gate `interview-minimums`”.
    *Refuted by:* The pull request omits or changes any part of that replacement.
11. When both adoption days exist, the effective adoption day for the architectural class minimum is the later of the gate's day and the architectural rule's day.
    *Refuted by:* A change dated between an earlier architectural day and the gate day is charged the new minimum.
12. When a named architectural change is dated after the gate's adoption day and on or before the architectural adoption day and owns no changed ADR, the gate prints an exemption line naming the architectural day.
    *Refuted by:* The gate reports the change as measured or names only the gate's day, including on the architectural adoption day.

13. When the architectural adoption entry is absent and a run measures at least one architectural change dated after the gate’s adoption day, the gate reports that the new minimum is not adopted on success and alongside findings.
    *Refuted by:* The report is missing on either outcome, or appears without such a change.

14. When this decision pull request is prepared, the orchestrator adds `interview-minimums-architectural` with the preparation day to `decisions/adoption.yaml`.
    *Refuted by:* The entry is absent or records a different day.

## Non-goals

Changing other classes' minimums, the ADR ownership rule, record-counting rules or the interview process; retroactively imposing the new class minimum on existing changes; writing the agent-instructions row on the maintainer's behalf.

## Protected areas

`AGENTS.md` is human-written: the orchestrator proposes the exact replacement in the pull request. The existing adoption date and gate registration remain unchanged; the new adoption entry is human-decided and the orchestrator writes it on this branch (`decisions.md#Q-2`); its merge is the maintainer's decision.

## Definition of Done

- `make verify` green; the interview and adoption boundary cases pass.
- `docs/WORKFLOW.md`, `docs/how-it-works.md`, and `prompts/01a-interview.md` agree with the gate; the pull request presents the proposed `AGENTS.md` cell.
- Protected areas and non-goals respected, shown by the pull request's file list.
- The pull request closes `coding-harness-hg6w`; its last commit carries `Closes-Bead: coding-harness-hg6w`.
- Special runs: none.

## Open decisions

[DETAIL] Use a separate adoption entry for the architectural minimum, leaving the existing gate date intact: reusing that earlier date would newly charge already begun architectural changes. The entry is `interview-minimums-architectural`; the orchestrator writes the decision pull request preparation day. The effective day itself is exempt, matching the existing gate boundary (`decisions.md`, S-6); a named change on that day receives the same exemption output as one before it, because both are exempt. The invalid-entry result applies to the whole run (`decisions.md#Q-3`).
