---
title: "Spec — review-scoped-recheck"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-har2
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, review]
class: feature
appetite: 6
change: review-scoped-recheck
adr_question: {proposed: "yes", reason: "The change amends existing accepted architecture decisions about phase-6 review scope."}
adr_files: [docs/adr/0017-codex-repairs-taken-findings.md, docs/adr/0021-review-swarms-until-clean.md]
neighbours: [plans/changes/review-mechanism/spec.md, plans/changes/adr-0021-consumed-ladder/spec.md, plans/changes/ladder-next-step/spec.md, plans/changes/phase6-guard-evidence/spec.md, plans/changes/repair-scope-guard/spec.md, plans/changes/red-first-baseline/spec.md, plans/changes/review-loop-deep-a/spec.md, plans/changes/review-diff-4000/spec.md]
---

# Spec — review-scoped-recheck

A phase-6 re-check focuses on the repair when the previous review found only minor issues, while serious findings retain a full review (bead `coding-harness-har2`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-10-27 three pull requests took 14 phase-6 rounds and 15.3 hours of repair time, with 8.5 hours in rejected attempts; full re-checks kept finding further cases (`research.md`, Topic). At research baseline `956efdf29966` the runner treated any heading beginning `## Phase 6` as a re-check and sent the same whole-change review instruction each time; the documented consumed-ladder route also required the whole diff (`research.md`, Q-1 and Q-4 in `decisions.md`).

## Terms

**Re-check:** a phase-6 review after a prior phase-6 block with a heading accepted by the findings reader. **Repair scope:** the changes since the commit reviewed in the preceding phase-6 block, together with the prior findings and context needed to judge whether the repair closes their shared mechanisms.

## Acceptance criteria

1. When phase 6 has no earlier valid phase-6 heading, the reviewer is instructed to review the whole change.
   *Refuted by:* a first review being instructed to review only the repair, including after a prefix-only or quoted heading.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-4`.
2. When the preceding phase-6 round has any MAJOR or BLOCKER finding, its re-check is instructed to review the whole change.
   *Refuted by:* a scoped instruction for a mixed MINOR and MAJOR round or for a BLOCKER round.
   *Basis:* `decisions.md#Q-1`.
3. When the preceding phase-6 round has MINOR findings only, its re-check is instructed to review the repair scope and whether the repair closes each finding's class.
   *Refuted by:* a whole-change instruction, missing repair changes or missing instruction to inspect the shared mechanism.
   *Basis:* `decisions.md#Q-1`.
4. If the preceding round or its reviewed commit cannot be determined reliably, the runner refuses the re-check before calling the reviewer.
   *Refuted by:* a guessed scope, a reviewer call or a recorded verdict when severity or the repair baseline is unavailable or malformed.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-4`.
5. When any phase-6 review or re-check runs, a fresh full `make verify` of the committed head must pass before the reviewer is called.
   *Refuted by:* a call following a failed, stale or skipped full verification.
   *Basis:* `decisions.md#Q-1`.
6. When a re-check runs, it uses a fresh read-only reviewer session.
   *Refuted by:* resuming the earlier review or repair session, or allowing the reviewer to write.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-3`.
7. When an out-of-repair MINOR finding can be fixed by hand in a few lines, the orchestrator fixes it in the change.
   *Refuted by:* moving such a finding to a follow-up instead of fixing it.
   *Basis:* `decisions.md#Q-2`.
8. When an out-of-repair MINOR finding cannot be fixed by hand in a few lines and meets the existing accepted-minor-limit conditions, the orchestrator records it in at most one collecting bead for the change and marks its row `rejected — moved to bead <id>`.
   *Refuted by:* separate collecting beads for the same change, a lost finding, or a different row status.
   *Basis:* `decisions.md#Q-2`.
9. When a finding is MAJOR or BLOCKER, or cannot meet the existing accepted-minor-limit conditions, it remains in the change.
   *Refuted by:* moving a correctness or security finding, or a MAJOR or BLOCKER finding, to the collecting bead.
   *Basis:* `decisions.md#Q-2`.
10. When the same mechanism is found a second time, the existing structural-remedy rule remains authoritative.
    *Refuted by:* the side-finding rule bypassing that rule.
    *Basis:* `decisions.md#Q-2`.
11. When the consumed-ladder route reaches phase 6, the scope rule above applies without changing its next-step instruction.
    *Refuted by:* requiring a whole diff for a MINOR-only re-check solely because the ladder was consumed, or introducing a new next-step verb.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-4`.
12. When the governing ADRs, workflow, review prompts and ladder-next-step criterion 11 describe phase-6 scope, they agree with these criteria and preserve fresh full verification.
    *Refuted by:* any of those texts requiring a whole diff for every re-check or permitting release without the full check.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-3`.

## Non-goals

Changing review-loop round ceilings, model routing, reviewer confinement, the spec-review round rule, guard-test obligations, or the next-step protocol; rebuilding mechanism enumeration already delivered by review-mechanism; changing model governance or dated availability statements. Online interchange and public advisory topics are outside this change.

## Protected areas

The customer instance and tracker internals are outside this change. Held paths are edited only by the orchestrator after an accepted implementation attempt.

## Definition of Done

- `make verify` green, including the research-handoff and interview gates.
- The two named ADRs, `docs/WORKFLOW.md`, `prompts/04b-review-loop.md`, `prompts/06-review.md` and `plans/changes/ladder-next-step/spec.md` move with the code.
- Protected areas and non-goals remain untouched, shown by the pull request file list.
- The pull request closes `coding-harness-har2` and its last commit carries `Closes-Bead: coding-harness-har2`.
- Special runs: none.

## Open decisions

[DETAIL] Six hours including repairs is the phase-4 stop: the change touches shared review infrastructure and doctrine. A missing or unreadable prior reviewed commit or severity refuses instead of guessing; this preserves the severity-based choice. The prior reviewed commit anchors the repair range because it is already recorded with each verdict.
