---
title: "Research — findings-no-abs-paths"
status: draft
implementation_status: none
date: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-vu2h
class: bounded
owner: Data Architect
provenance: human-written
tags: [research]
---

# findings no abs paths — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-vu2h)

> Class: bounded (proposed 2026-10-31). A runner output fix inside existing behaviour, no ADR.
>
> Found by review row L3-3 of architecture-reconcile (2026-10-31, model hy3): the stage-2 runner's attempt diagnostics in plans/changes/<name>/findings.md carry absolute local paths such as /Users/<user>/coding-harness/.git/worktrees/<name>/stage2/attempts/... and machine-specific logs. The repository is public since 2026-10-20; on origin/main 33 files under plans/ and docs/ contained the home path on 2026-10-31 (git grep, counted then). Neighbour of coding-harness-xul8 (Pi sends local paths to models), which covers model requests, not committed files.
>
> Needed: the runner writes repository-relative or neutral paths (e.g. <git-dir>/stage2/attempts/...) into committed artefacts; a test plants a home path and expects it absent from findings.md; whether the 33 existing files are rewritten is a separate decision (history keeps them anyway).
