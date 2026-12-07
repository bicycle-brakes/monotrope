---
title: "Research — runner-modules"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-vg9
class: architectural
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# runner modules — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-vg9)

> Class: architectural (proposed 2026-10-27). Splits the large stage2.py runner into cohesive modules, a module-splitting refactor.
>
> Measured on 2026-10-17: scripts/stage2.py has 3,570 lines on origin/main commit 6477d04 and 4,622 lines on the open review-loop branch at 51fcc59. The module combines command dispatch, endpoint and privacy admission, live model discovery, foreign process execution, review-loop state and persistence, implementation attempts, repair, red-first checks, verification, and checkpointing. The maintainer asked to record that this runner should be refactored. First map cohesive module boundaries, then extract responsibilities in behavior-preserving steps. Keep the CLI and workflow behavior stable during the structural change; preserve per-call leak checks, model admission, run snapshots, rollback, and checkpoint rules. Acceptance: document the proposed boundaries before moving code; add no import cycles; keep the stage2.py entry point and command behavior compatible; run focused tests after each extraction and make verify at completion; record any behavior change as a separate decision or change package. Treat model-availability preflight work as a separate scope unless explicitly combined later.
