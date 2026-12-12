---
title: "Decisions — stamp-day-source"
category: decisions
status: accepted
implementation_status: done
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-5v6t
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-28", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — stamp-day-source

Phase-1a record for `stamp-day-source` (bead `coding-harness-5v6t`).

## SKIP · interview

status: skipped
reason: "Bounded bug fix the bead specifies (measured 2026-11-09), run autonomously under the bounded standing grant (2026-11-25): stamping and checking the updated: date use one day source, with a test that commits at 00:30 +0100. Which source (the commit's own recorded offset, or UTC on both sides) is a reversible [DETAIL] the spec settles; preferring the commit's offset because check_frontmatter_current.py already documents it. No product or architectural choice is open."

## Q-1 · Fourth spec-review round

asked: 2026-11-29
answer: "authorized — the maintainer answered on 2026-11-29 in the Claude Code session (ich gebe die vierte runde frei): one fourth spec-review round of the final draft, because the spec changed after round three to settle its rows."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three.
  Repository change: none.
  Architecture change: none.

In the context of a spec changed after its third review, facing an unreviewed contract, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-11-29

## Q-2 · Ambiguity S-15 (a draft's new document stamped before midnight, checked after)

asked: 2026-11-30
answer: "Reading B: the checkpoint rerun judges only the documents the runner stamped in this attempt, so the draft verb does not inherit a failure that only midnight caused. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-15 of stamp-day-source.
  Intention: a stamp the runner wrote is judged on the day it was written.
  Today: prepare_derived stamps a new ADR before midnight and the checkpoint check after midnight reads it as stale.
  Repository change: plans/changes/stamp-day-source/spec.md in the final draft; scripts/stage2.py checkpoint refresh.
  Architecture change: none.

In the context of a draft that crosses midnight, facing a checkpoint that would fail on the runner's own fresh stamp, we decided that the checkpoint rerun judges only the documents stamped in this attempt, to achieve no failure caused by the clock alone, accepting that other documents keep their ordinary check — 2026-11-30

## Q-3 · Ambiguity S-16 (draft's own attempt loop as a work loop)

asked: 2026-11-30
answer: "Reading B: yes — draft()'s own attempt loop counts as a work loop; a refused draft checkpoint saves its attempt and rewrites its time line to rejected. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-16 of stamp-day-source.
  Intention: every refused attempt leaves the same record, whatever the verb.
  Today: the spec leaves open whether the draft verb's attempt loop follows the work-loop rules.
  Repository change: plans/changes/stamp-day-source/spec.md in the final draft; scripts/stage2.py draft.
  Architecture change: none.

In the context of a refused draft checkpoint, facing two readings of what a work loop is, we decided that draft's attempt loop is one, to achieve a saved attempt and a rejected time line for every refusal, accepting one more verb under the work-loop rules — 2026-11-30

## Q-4 · Minor S-17 (symlinked or outside document at the checkpoint refresh)

asked: 2026-11-30
answer: "The checkpoint refresh refuses a symlinked, aliased or outside-the-worktree document like prepare_derived does, as a named checkpoint failure. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-17 of stamp-day-source.
  Intention: the refresh writes only real files inside the worktree.
  Today: the spec does not say what the refresh does with a symlink, an alias or a path outside the worktree.
  Repository change: plans/changes/stamp-day-source/spec.md in the final draft; scripts/stage2.py checkpoint refresh and a test.
  Architecture change: none.

In the context of refreshing stamps at a checkpoint, facing documents that are not plain files in the worktree, we decided to refuse them like prepare_derived as a named checkpoint failure, to achieve one rule for both writers, accepting a refused checkpoint where a link was meant — 2026-11-30
