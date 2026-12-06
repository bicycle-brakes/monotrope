---
title: "Spec — stale-claims"
status: draft
implementation_status: none
date: 2026-12-06
last_reviewed: 2026-12-06
updated: 2026-12-06
supersedes: null
superseded_by: null
bead: coding-harness-3npe
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-06"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, beads, night-run]
class: bounded
appetite: 3
adr_files: []
---

# Spec — stale-claims

Make abandoned claims visible and keep lane status aligned with actual work (bead coding-harness-3npe). Research: `research.md`; decisions: `decisions.md`.

## Problem

- On 2026-12-06, the topic recorded 29 beads in progress last touched on 2026-11-13–28, including five without a branch; research did not independently remeasure those figures.
- The branch-aware registry check reports a branch-only match as information but does not measure its age (`research.md`, 2026-12-06).
- The recorded session-start hook and night routine do not report stale claims, and research found no status reset when a lane is parked (`research.md`, 2026-12-06).

## Terms

- **Lane:** a worktree and its change; its recorded branch is the `branch: <name>` note written when the lane opens.
- **Parked lane:** an in-progress bead whose lane has no running job and which the orchestrator stops working in this session; reaching the appetite alone does not park it.
- **Age:** elapsed time since the committer date of the newest branch commit absent from `origin/main`, or since the bead entered in progress if the branch has no such commit. Seven days means 168 hours.
- **N:** the configured number of lanes allowed to run; parked lanes are open beads labelled `parked`.

## Acceptance criteria

1. When a session starts, the stale-claim check reports every in-progress bead with no recorded branch or with an age of at least seven days.
   *Refuted by:* a branchless bead or one exactly 168 hours old is omitted, or one younger than 168 hours is flagged.
2. When each night-run wake is handled, the maintainer status names the same stale claims and its single summary line counts them.
   *Refuted by:* the wake omits a stale claim or its count differs from the shared check.
3. When the check reads branches, it first fetches origin quietly and reports use of cached refs if the fetch fails.
   *Refuted by:* a failed fetch is presented as fresh data or prevents use of readable cached refs.
4. If tracker or branch data cannot be read, the check reports the failure instead of a clean empty result.
   *Refuted by:* a failed tracker or branch read yields an unqualified empty result.
5. When an authorised writer parks a lane, its bead is open, labelled `parked`, and has a note naming its branch.
   *Refuted by:* the status, label or branch note is absent after successful parking.
6. When a parked bead is resumed, the existing recorded branch is reused and its `parked` label is removed.
   *Refuted by:* resumption creates a different branch or leaves the label behind.
7. When a session handover is prepared, it lists every in-progress bead with its title, identity, branch and age, marking stale claims.
   *Refuted by:* an in-progress bead outside running lanes or any of its required details is missing.
8. When a lane is started or resumed, `scripts/new_change.py` is the sole supported entry point for setting its bead in progress.
   *Refuted by:* the documented lane-start or resume procedure writes in-progress status through another entry point.
9. When a new lane starts, its worktree and `feat/<name>` branch from `origin/main`, change folder and claim are coupled so failure does not leave a partial lane presented as successful.
   *Refuted by:* a failed tracker write is reported as a successful lane, or a claim survives without its branch and folder.
10. If the tracker tool is unavailable, lane creation skips the tracker write and says so.
    *Refuted by:* the tool silently skips the claim or reports a claim was made.
11. When a lane starts or resumes, the configured limit N permits at most N in-progress beads and at most 2N in-progress plus parked beads, counting every in-progress bead in this tracker.
    *Refuted by:* an ordinary start or resume succeeds when either limit would be exceeded.
12. When a limit blocks a start or resume, the refusal names the parked lanes.
    *Refuted by:* a parked lane is omitted from the refusal.
13. When the maintainer explicitly orders one exception, the command accepts the quoted reason for that one invocation and records it on both the new and parked beads.
    *Refuted by:* an empty reason is accepted, a later invocation inherits the exception, or either note lacks the reason.
14. When an exception is used, the oldest eligible lane by the age above is parked and the handover shows the exception and parking.
    *Refuted by:* a younger eligible lane is parked or the handover omits the exception.
15. If parking is refused or the oldest lane still has a running job, the exception does not start the new lane.
    *Refuted by:* a new claim is made despite a refused parking write or a running job.

## Non-goals

- Automatically closing beads, deleting branches or worktrees, or treating age alone as permission to park work.
- A new scheduler, independent heartbeat, dashboard or tracker replacement.
- Changing the general tracker ownership rule or reassigning another session's work without its existing authorisation.

## Protected areas

- Other repositories and customer-instance content are outside this change.
- Existing tracker data and unrelated branch contents are not rewritten as part of implementation.

## Definition of Done

- `make verify` green; the workflow and handover instructions move in the same pull request as the code.
- The protected areas and non-goals are checked against the pull request's file list.
- The pull request closes bead `coding-harness-3npe` and its last commit carries `Closes-Bead: coding-harness-3npe`.
- Special runs: none.

## Open decisions

[DETAIL] The threshold is inclusive and uses elapsed hours, so the boundary is reproducible. Parked beads are distinguished by their label and are resumed deliberately through the same entry point; a parked bead is not automatically selected as new work. Parking releases its assignment as permitted by the existing tracker ownership rules so a later authorised session can resume it. A failed parking or claim write is reported and does not permit the exception to continue. These reversible details prevent lost or accidentally restarted work.
