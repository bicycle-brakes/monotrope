---
title: "Spec — review-scoped-recheck"
status: accepted
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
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
adr_files: [docs/adr/0017-codex-repairs-taken-findings.md, docs/adr/0021-review-swarms-until-clean.md]
adr_question: {proposed: "yes", reason: "The change amends existing accepted architecture decisions about phase-6 review scope."}
neighbours: [plans/changes/review-mechanism/spec.md, plans/changes/adr-0021-consumed-ladder/spec.md, plans/changes/ladder-next-step/spec.md, plans/changes/phase6-guard-evidence/spec.md, plans/changes/repair-scope-guard/spec.md, plans/changes/red-first-baseline/spec.md, plans/changes/review-loop-deep-a/spec.md, plans/changes/review-diff-4000/spec.md]
---

# Spec — review-scoped-recheck

A phase-6 re-check focuses on the repair when the previous review found only minor issues, while serious findings retain a full review (bead `coding-harness-har2`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-10-27 three pull requests took 14 phase-6 rounds and 15.3 hours of repair time, with 8.5 hours in rejected attempts; full re-checks kept finding further cases (`research.md`, Topic). At research baseline `956efdf29966` the runner treated any heading beginning `## Phase 6` as a re-check and sent the same whole-change review instruction each time; the documented consumed-ladder route also required the whole diff (`research.md`, Q-1 and Q-4 in `decisions.md`).

## Terms

**Re-check:** a phase-6 review after a prior phase-6 block with a heading accepted by the findings reader. **Repair scope:** the change's non-merge commits on the first-parent chain after the preceding reviewed commit. A clean merge of main is excluded. A merge with conflict resolution or a reviewed commit that is no longer an ancestor requires a whole-change review. An **out-of-repair finding** is a row of a scoped re-check whose `Where` names no file in the repair's file list; first reviews and whole-change re-checks have no such rows.

## Acceptance criteria

1. When there is no earlier valid phase-6 heading, the reviewer is instructed to review the whole change.
   *Refuted by:* a prefix-only or quoted heading causing a scoped first review.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-4`.
2. When any row of the preceding phase-6 block has a Severity other than exactly `MINOR`, its re-check reviews the whole change, regardless of Status or Finding text.
   *Refuted by:* narrowing after a rejected MAJOR, an ambiguity or malformed Severity.
   *Basis:* `decisions.md#Q-1`.
3. When every row of the preceding phase-6 block has Severity exactly `MINOR` and the repair scope is reliable, its re-check reviews that scope and whether the repaired findings' classes are closed.
   *Refuted by:* a whole-change instruction in that case, or an instruction omitting a repaired finding or its shared mechanism.
   *Basis:* `decisions.md#Q-1`.
4. When the preceding block is clean, its severity or reviewed commit cannot be read, the commit is not an ancestor, or a later merge resolved a conflict, the re-check reviews the whole change and its call line says why scope could not be narrowed.
   *Refuted by:* refusal, a narrowed instruction, or an unreported fallback in any such case.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-4`.
5. When any phase-6 review or re-check runs, a fresh full `make verify` of the committed head must pass before the reviewer is called.
   *Refuted by:* a call following a failed, stale or skipped full verification.
   *Basis:* `decisions.md#Q-1`.
6. When a re-check runs, it uses a fresh read-only reviewer session.
   *Refuted by:* resuming the earlier review or repair session, or allowing the reviewer to write.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-3`.
7. When an out-of-repair MINOR finding is judged fixable by hand in a few lines, the orchestrator fixes it in the change; otherwise, if the existing accepted-minor-limit conditions hold, it records it in the change's one collecting bead and marks its row `rejected — moved to bead <id>`.
   *Refuted by:* a finding lost without either disposition, an ineligible finding moved, or a moved row with a different status.
   *Basis:* `decisions.md#Q-2`.
8. When a phase-6 row is marked `rejected — moved to bead <id>`, the findings gate requires its Severity to be exactly `MINOR` and at most one distinct collecting bead id across the change's phase-6 blocks.
   *Refuted by:* the gate accepting a moved MAJOR row or two distinct collecting bead ids.
   *Basis:* `decisions.md#Q-2`.
9. When a finding is MAJOR or BLOCKER, or cannot meet the existing accepted-minor-limit conditions, it remains in the change.
   *Refuted by:* moving a correctness or security finding, or a MAJOR or BLOCKER finding, to the collecting bead.
   *Basis:* `decisions.md#Q-2`.
10. When the same mechanism is found a second time, the existing structural-remedy rule remains authoritative.
    *Refuted by:* the side-finding rule bypassing that rule.
    *Basis:* `decisions.md#Q-2`.
11. When the consumed-ladder route reaches phase 6, the scope rule above applies without changing its next-step instruction.
    *Refuted by:* requiring a whole diff for a qualifying MINOR-only re-check solely because the ladder was consumed, or introducing a new next-step verb.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-4`.
12. When phase-6 scope is described in `docs/adr/0017-codex-repairs-taken-findings.md`, `docs/adr/0021-review-swarms-until-clean.md`, `docs/WORKFLOW.md` (phase 4b, phase 6, night-run rule 1 and Hand repairs), `prompts/04b-review-loop.md`, `prompts/06-review.md` or criterion 11 of `plans/changes/ladder-next-step/spec.md`, it agrees with these criteria and preserves fresh full verification.
    *Refuted by:* a listed text requiring a whole diff for every re-check or permitting release without the full check.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-3`.
13. When a scoped re-check runs, the runner gives the reviewer the commit range and repair file list, and only the preceding block's `fixed` or `taken` rows for judging their classes.
    *Refuted by:* an omitted range or file list, inclusion of rejected or older rows, or writing a truncated repair diff into the prompt.
    *Basis:* `decisions.md#Q-1`.
14. When a phase-6 review or re-check is conducted by hand on the night-run or spike path, the orchestrator applies the same scope rule and records the scope in its request and recorded block.
    *Refuted by:* either path narrowing a serious or uncertain round, or omitting the scope from its request or block.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-3`.

## Non-goals

Changing review-loop round ceilings, model routing, reviewer confinement, the spec-review round rule, guard-test obligations, or the next-step protocol; rebuilding mechanism enumeration already delivered by review-mechanism; changing model governance or dated availability statements. Online interchange and public advisory topics are outside this change.

## Protected areas

The customer instance and tracker internals are outside this change. Held paths are edited only by the orchestrator after an accepted implementation attempt.

## Definition of Done

- `make verify` green, including the research-handoff and interview gates.
- The ADRs named in criterion 12, `docs/WORKFLOW.md`, `prompts/04b-review-loop.md`, `prompts/06-review.md` and `plans/changes/ladder-next-step/spec.md` move with the code.
- Protected areas and non-goals remain untouched, shown by the pull request file list.
- The pull request closes `coding-harness-har2` and its last commit carries `Closes-Bead: coding-harness-har2`.
- Special runs: none.

## Open decisions

[DETAIL] Six hours including repairs is the phase-4 stop because the change touches shared review infrastructure and doctrine. Round-1 review details are recorded in `decisions.md`: uncertain scope falls back to a whole-change review so historical verdicts do not strand a lane; the orchestrator judges what is a few lines. The by-hand paths follow doctrine rather than a runner check. No maintainer decision is open.

[DETAIL] S-14: The repair scope is reliable only when the reviewed commit lies on HEAD's first-parent chain and every commit after it on that chain is a non-merge commit or a merge that `scripts/enqueue_pr.py::commit_problems` accepts as a clean merge of main; every other history makes the re-check read the whole change.

[DETAIL] S-15: A preceding verdict that marks `disagree` on a released loop row counts as a serious round, so the next re-check reads the whole change.

[DETAIL] S-16: Reading B: a row whose Finding cell begins with `[AMBIGUITY]` is an ambiguity row as `stage2.py::mechanism_exempt` reads it and makes the round serious; this replaces the last sentence of the round-1 detail S-3.

[DETAIL] S-17: Reading A: a fix that would need another phase-6 re-check meets the "expensive review pass" condition of the accepted-minor limit, which is the case Q-2 was answered for.

[DETAIL] S-18: Reading A: a moved row's Status begins with exactly `rejected — moved to bead <id>` and may continue with `: <reason>`; other rejected statuses that name a bead stay house-rule-10 rows as today and are neither counted nor refused by this change's gate.

[DETAIL] S-19: Reading B: the strict heading grammar decides the scope only, and the session choice and the other readers keep their prefix reading; when the newest block by prefix is not a block of the strict grammar, the re-check reads the whole change.

[DETAIL] S-20: Criterion 3 is read with the details S-14, S-15, S-16 and S-19: the scope counts as reliable only when none of their cases holds, and a whole-change review in one of those cases does not refute criterion 3.

[DETAIL] S-21: Every fallback to a whole-change review is reported in the call line with its reason, the cases of S-14, S-15, S-16, S-19 and S-25 included.

[DETAIL] S-22: Reading A: the guard-test instruction stays unchanged, so a scoped re-check still reads every guard test of the change; the scoped instruction names this as its one whole-change part.

[DETAIL] S-23: The runner passes `refs/remotes/origin/main` as it stands, without fetching; a merge that ref does not hold makes the re-check a whole-change one and is reported under S-21.

[DETAIL] S-24: The call line of a scoped re-check says that it was scoped and gives the commit range and the file list.

[DETAIL] S-25: A repair that changes the change's own `spec.md` or `design.md` makes the scope unreliable, so the re-check reads the whole change.
