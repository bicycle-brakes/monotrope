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

The research handoff check (`scripts/check_research_handoff.py`, gate `research-handoff`) holds a new feature or architectural change that has neither a complete research swarm run nor an exception the maintainer granted (bead coding-harness-in27). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-13 the check passed every change without a `research-swarm/v2` record as legacy, whatever its class or date (`research.md`, "What exists today"). The maintainer had decided on 2026-11-04 that a feature or architectural change created after the swarm's merge needs a swarm run or a recorded exception.

## Terms

- **Class and date** are the `class:` and `date:` lines of the change's `spec.md` header, read as `interview-minimums` reads them. No other file supplies them. A spec without a `class:` line is not held; a held class with a missing or unparseable `date:` is held.
- **Adoption day** is the entry `research-handoff` under `adopted:` in `decisions/adoption.yaml`, written by this change as 2026-12-13 (`decisions.md#Q-3`).
- A change is **held** when its `spec.md` exists, its class is `feature` or `architectural`, and its date is later than the adoption day. The adoption day itself and earlier are exempt, as ADR 0014 sets it for every adopted gate.
- A **complete run** is what the gate already counts as one. The class a run declares is not compared with the change's class.
- An **exception** is a question record in the change's own `decisions.md` with `status: answered`, `answered_by: maintainer`, a non-empty `answer` and a field `research_swarm_exception` whose value is a non-empty string, the reason. Any other shape of the field grants nothing.

## Acceptance criteria

1. When a held change has no complete run and no exception, the check reports a finding (exit 1) that names the change and the two remedies, also when `research.md` is missing or holds only an incomplete run.
   *Refuted by:* Such a change exits 0.
2. When a held change has no complete run and has an exception, the check exits 0 for it and its note names the change and every granting record; the existing finding that the spec exists without a complete run is not reported for it.
   *Refuted by:* The exception passes without naming its record, or the change still has a finding for the missing run.
3. When the only record naming `research_swarm_exception` is open, agent- or orchestrator-answered, has an empty answer, or carries a value that is not a non-empty string, it grants nothing and criterion 1 applies.
   *Refuted by:* Any of those records lets a held change without a run pass.
4. When a change without any v2 record is not held (no `spec.md`, no `class:`, class `bounded` or `spike`, or a date on or before the adoption day), the check prints today's legacy note unchanged and exits 0, whether or not it has an exception record.
   *Refuted by:* Such a change gets a finding, or its note changes.
5. When a complete run exists, every obligation the check measures today (open items, `neighbours:` header, `*Basis:*` lines, persisted inventory) stays measured, with or without an exception.
   *Refuted by:* An exception record makes one of those findings disappear.
6. When `decisions/adoption.yaml` holds no `research-handoff` entry, no change is held and the check behaves as before this change.
   *Refuted by:* A tree without the entry gets a new finding or exit 3.
7. When the adoption record is present and malformed, or the `spec.md` of a change without a complete run cannot be read while the entry exists, the check reports that it could not measure (exit 3). Unreadable or ambiguous evidence keeps today's exit 3, whatever the change's date.
   *Refuted by:* Such an input exits 0 or 1.
8. When the change is complete, each of `docs/WORKFLOW.md`, `prompts/01-explore.md`, `prompts/01a-interview.md`, `prompts/02-spec.md`, `decisions/gates.yaml`, `docs/governance/gate-catalog.md` and the gate's module docstring names `research_swarm_exception` where it describes the gate, and none of them says that every change without a run is exempt.
   *Refuted by:* One of these files lacks the field name; a test reads each of them.

## Non-goals

- Retroactive exceptions or new research for changes that are not held.
- Changes to the research swarm, its records, the other measurements of this gate, or other gates.
- Comparing the class a run declares with the change's class.
- Recording the maintainer's approval on their behalf.

## Protected areas

Existing ADRs stay unchanged; ADR 0020's sentence that older unstructured evidence is exempt stays true, because only changes dated after the adoption day are held. These seven change folders, which a rule from 2026-10-19 would have turned red, are not edited:

- `plans/changes/archive/2026-11-06-go-access-point`
- `plans/changes/archive/2026-11-06-terms-expiry`
- `plans/changes/archive/2026-11-16-research-free-paid`
- `plans/changes/archive/2026-11-26-adr-repair-check`
- `plans/changes/archive/2026-12-08-model-registry-core`
- `plans/changes/model-registry-admission`
- `plans/changes/review-fewer-rounds`

## Definition of Done

- `make verify` is green on the final head, with the adoption entry present.
- The files of criterion 8 move with the check; the adoption entry is part of the same decision pull request.
- The seven folders above and `docs/adr/` do not appear in the pull request's file list.
- The pull request names the adoption day so the maintainer can move it before merging.
- The pull request closes bead coding-harness-in27 and its last commit carries `Closes-Bead: coding-harness-in27`.
- Special runs: none.

## Open decisions

None open. The first day of the rule is answered in `decisions.md#Q-1` and `#Q-3` by the orchestrator; the maintainer was asked and had not answered, and the pull request states that this differs from his wording of 2026-11-04.
