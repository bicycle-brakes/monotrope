---
title: "Spec — lens-evidence-filter"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-5lpq
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, review-loop]
class: bounded
appetite: 3
adr_files: []
---

# Spec — lens-evidence-filter

Focused review seats receive the research judge's synthesis without raw swarm records (bead `coding-harness-5lpq`). Research: `research.md`. Decision: `decisions.md#Q-1`.

## Problem

On 2026-12-13, research found that the focused review chunks the entire change diff, including research evidence, while the paid review removes recognized evidence sidecars first (`research.md`, “What exists today”). The task records two reported oversized diffs, but the explorer did not verify their counts. The existing filter recognizes `research-evidence/<run>.md`, whereas the reported examples name files under `research/`; the explorer did not verify those examples. The maintainer chose to keep raw research records away from lenses and retain the judge's report (`decisions.md#Q-1`).

## Terms

**Raw research records** are swarm evidence sidecars, research-record files under a change's `research/` directory, and fenced `research-swarm/v2` records embedded in a legacy `research.md` publication. A synthesis is the judge's human-readable assessment in `research.md`.

## Acceptance criteria

1. When a focused review is prepared, no raw research record from the change diff reaches any lens prompt.
   *Refuted by:* An active or archived sidecar, a research-record file, or an embedded legacy record reaches a lens, including as an addition, modification, deletion, rename, or untracked file.
2. When a focused review is prepared, changed synthesis and other non-evidence content remains available to the lenses in full.
   *Refuted by:* Filtering removes the judge's synthesis, an ordinary changed file, or unrelated content in a legacy `research.md` diff.
3. When a focused review resumes with previously saved input, no raw research record in that input reaches a lens prompt.
   *Refuted by:* A saved unfiltered input is reused in a new lens call with evidence present.
4. When filtering changes a resumed focused input, completed seats from a different input revision are not reused.
   *Refuted by:* A result produced from the unfiltered revision is counted for the filtered revision.
5. When the evidence is removed, chunking covers all remaining focused input without a size truncation.
   *Refuted by:* A retained changed line is missing from the combined lens chunks.
6. When another consumer requests the full change diff, it receives the unfiltered diff.
   *Refuted by:* Fingerprints, availability binding, or another `change_diff` caller loses an evidence change.

## Non-goals

- Changing the free or paid review's existing selection and limits, research publication or evidence storage.
- Guaranteeing a real review round completes within a given time or changing model, timeout, or review-round policy.
- Rewriting existing research records or requiring a separate evidence pull request.

## Protected areas

The runner's full-diff consumers and existing review snapshots retain their purpose; the change must not alter their stored source data. The runner split remains outside this repair; the maintainer granted this change an exception to its file lock.

## Definition of Done

- Focused regression tests and `make verify` are green.
- Documents, models and ADRs moved with code: none beyond the change artifacts.
- The pull request's file list confirms the protected areas and non-goals.
- The pull request closes `coding-harness-5lpq`; its last commit carries `Closes-Bead: coding-harness-5lpq`.
- Special runs: none.

## Open decisions

[DETAIL] Use a three-hour phase-4 appetite including repairs: this is a bounded change to review input and its regressions, with a stop if the legacy format takes longer.

[DETAIL] Apply the same exclusion to saved input at the point it is consumed: existing snapshots may predate the repair, and a changed input must have a distinct revision.
