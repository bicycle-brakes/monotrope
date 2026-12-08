---
title: "Decisions — restore-keeps-runner-entries"
category: decisions
status: accepted
implementation_status: done
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-7awf
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-28", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, runner]
---

# Decisions — restore-keeps-runner-entries

Phase-1a record for `restore-keeps-runner-entries` (bead `coding-harness-7awf`).

## SKIP · interview

status: skipped
reason: "Bounded runner bug fix seen twice (bead coding-harness-5tyh, loop rows L1-2 and L9-3), run autonomously under the bounded standing grant (2026-11-25): when the runner restores findings.md after a rejected attempt, the entries the runner itself wrote (scan and audit lines) survive. The bead names two remedies (restore only model-written content, or re-append the runner's entries after the restore); which one is a reversible [DETAIL] for the spec. No product or architectural choice is open."

## Q-1 · Fourth spec-review round

asked: 2026-11-29
answer: "authorized — the maintainer answered on 2026-11-29 in the Claude Code session (ich gebe die vierte runde frei): one fourth spec-review round of the final draft, because round three left two [AMBIGUITY] rows (S-11, S-12) whose answers change the spec."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three.
  Repository change: none.
  Architecture change: none.

In the context of a spec whose third review left ambiguities that change it, facing an unreviewed contract, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-11-29

## Q-2 · Ambiguity S-15 (the two further restores of findings.md)

asked: 2026-11-30
answer: "Criterion 1 covers every restore of findings.md, including the parent-gone or aliased-parent batch at scripts/stage2.py:12706-12707, which must add the runner's own records back. One named exception: repair's hand-off restore at :13761 still removes the runner's hand-step listing from :13695, because removing that uncommitted listing on a red gate is what that restore exists for (L5-1). The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-15 of restore-keeps-runner-entries.
  Intention: no restore of findings.md silently drops a record the runner wrote, except the one restore built to drop the runner's own hand-step listing.
  Today: the batch at :12707 writes findings_before directly and overwrites a skip record that :12570 had kept; the hand-off restore at :13761 removes the listing on purpose.
  Repository change: plans/changes/restore-keeps-runner-entries/spec.md criteria 1 and 5 in the final draft; scripts/stage2.py restore at :12707.
  Architecture change: none.

In the context of five restores of findings.md, facing a batch restore that erases a runner record and a hand-off restore that must erase one, we decided that criterion 1 covers every restore with the hand-off restore named as the one exception, to achieve runner records that survive every rollback, accepting one documented exception that keeps L5-1 intact — 2026-11-30

## Q-3 · Ambiguity S-16 (criterion 6 on the draft verb)

asked: 2026-11-30
answer: "Reading A: criterion 6 is limited to run_attempts (implement and repair). The checkpoint scan at scripts/stage2.py:9865 drops a duplicate only when implement or repair calls it; the draft verb, which takes no findings snapshot, keeps today's recording. The refutation is narrowed to implement and repair attempts. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-16 of restore-keeps-runner-entries.
  Intention: the deduplication interval starts at an attempt's own findings snapshot, which only implement and repair have.
  Today: a draft attempt with one skipped path writes three identical scan records under one audit line.
  Repository change: plans/changes/restore-keeps-runner-entries/spec.md criterion 6 in the final draft.
  Architecture change: none.

In the context of a deduplication rule defined from an attempt's findings snapshot, facing a draft verb that has no snapshot, we decided to limit criterion 6 to implement and repair, to achieve a rule with a defined interval, accepting that draft keeps its repeated scan records — 2026-11-30

## Q-4 · Ambiguity S-17 (two identical LIFECYCLE_UNCHANGED restoration lines)

asked: 2026-11-30
answer: "Deduplication wins: a rolled-back attempt whose lifecycle fields were unchanged shows the lifecycle report once (the line from :12883), and the line at scripts/stage2.py:12934 carries only the rollback part, so no byte-identical restoration line appears twice. The third sentence of criterion 6 is reworded to one line per distinct report. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-17 of restore-keeps-runner-entries.
  Intention: one attempt never shows the same runner record twice.
  Today: both restore_attempt_lifecycle calls (:12578, :12926) return the same LIFECYCLE_UNCHANGED entry and restoration_line builds two identical lines.
  Repository change: plans/changes/restore-keeps-runner-entries/spec.md criterion 6 in the final draft; scripts/stage2.py :12934.
  Architecture change: none.

In the context of a rolled-back attempt that produces two identical lifecycle reports, facing a rule that forbids duplicates and a rule that wants one line per report, we decided that deduplication wins and the second line carries only the rollback part, to achieve a findings file without repeated records, accepting one line where two reports coincide — 2026-11-30
