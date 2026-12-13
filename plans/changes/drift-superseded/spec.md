---
title: "Spec — drift-superseded"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-0vzd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, plans-registry]
class: bounded
adr_files: []
---

# Spec — drift-superseded

A replaced change can be settled without claiming it was implemented (bead coding-harness-0vzd). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-13, `research.md` found that `scripts/plans_registry.py` reports each artefact of a closed bead as drift unless it is both done and archived, even when the change was replaced. The maintainer reported 12 drift lines for two replaced folders on 2026-12-12; the research did not independently verify that count or those folders.

## Acceptance criteria

1. When a closed bead's change folder has a `spec.md` with `status: superseded` and a `superseded_by` pointer to an existing registry artefact, the closed-bead drift is not reported for any artefact in that folder.
   *Refuted by:* A sibling artefact or the spec still receives the closed-bead drift despite the valid folder successor.
2. When a closed bead's change folder has a superseded spec without a successor pointer, its artefacts still receive the closed-bead drift unless individually done and archived.
   *Refuted by:* An unfinished, unarchived artefact avoids that drift without a pointer.
3. When a closed bead's change folder has a superseded spec whose successor pointer does not resolve to an existing registry artefact, its artefacts still receive the closed-bead drift unless individually done and archived.
   *Refuted by:* An unfinished, unarchived artefact avoids that drift for a missing successor.
4. When a change folder's spec is not superseded, its successor pointer does not exempt its artefacts from the closed-bead drift.
   *Refuted by:* A draft or accepted spec with a valid successor suppresses the drift for an unfinished, unarchived artefact.
5. While a successor qualifies a superseded folder as settled, the registry continues to report independent lifecycle and pointer findings under their existing rules.
   *Refuted by:* A non-mutual pointer, built-and-unarchived artefact, or done artefact with an open bead loses its existing finding.

## Non-goals

Changing archive behaviour, historical artefacts, successor mutuality rules, other drift rules or tracker state is outside this change.

## Protected areas

The tracker and historical change folders remain untouched: the rule must work on existing records without rewriting them.

## Definition of Done

- `make verify` green.
- `plans/_README.md` describes the revised closed-bead rule alongside the code and tests; no ADR changes.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-0vzd`; its last commit carries `Closes-Bead: coding-harness-0vzd`.
- Special runs: none.

## Open decisions

[DETAIL] The folder's own `spec.md` supplies both superseded status and successor for its siblings: the interview skip specifies folder-level inheritance, and this avoids requiring historical siblings to acquire pointers.
