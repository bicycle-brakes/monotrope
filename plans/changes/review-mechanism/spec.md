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

1. When a phase-4b or phase-6 reviewer reports a finding, the instructions require one row per mechanism with all affected places the reviewer can establish in Where.
   *Refuted by:* either review prompt or an assembled free, paid or phase-6 prompt permits separate rows for known sibling places or omits the request for them.
2. When such a reviewer reports a finding, the instructions require a short `Mechanism:` name in the Finding cell and a choke point when one is known.
   *Refuted by:* an applicable prompt omits either instruction or requires a free reviewer to infer an unseen choke point.
3. When a new phase-4b or phase-6 finding lacks a valid mechanism name, the runner refuses its answer under the existing format-retry policy.
   *Refuted by:* a missing, empty or malformed name is accepted, or a valid six-cell row is refused for lacking a choke point.
4. When a mechanism name is extracted from a finding, its normalized value permits the orchestrator to identify the same named mechanism across rounds.
   *Refuted by:* equivalent names normalize differently, or a missing name is treated as an identified mechanism.
5. When a taken finding names multiple distinct repository file paths, a repair is accepted only if its red-first or guard proof covers every listed path.
   *Refuted by:* a repair whose proven tests omit one listed path is accepted, including when a test merely mentions that path without exercising it.
6. When a repair supplies one or more test anchors for a finding, each anchor must pass the applicable red-first or guard proof before the repair is accepted.
   *Refuted by:* one failing or unexecuted anchor is accepted, or a single test proving all paths is rejected solely for being one anchor.
7. When existing findings without mechanism names or phase-2a spec-review answers are read, their existing format remains valid.
   *Refuted by:* a historical row becomes unreadable or a phase-2a answer is rejected for lacking a mechanism.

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

- [DETAIL] Keep the name as a structured suffix in the existing Finding cell, with an optional choke point, to preserve the table and identity contract (`decisions.md`).
- [DETAIL] Permit one or multiple test anchors, and normalize names in one helper; both choices are reversible and retain the existing review format (`decisions.md`).
- [DETAIL] Use a six-hour phase-4 stop including repairs; the runner proof and compatibility paths need coordinated tests.
