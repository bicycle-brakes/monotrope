---
title: "Spec — stale-claims"
status: draft
implementation_status: none
date: 2026-12-06
last_reviewed: 2026-12-07
updated: 2026-12-07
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
- **Parked lane:** an open bead labelled `parked`. Parking applies when the orchestrator stops working an idle lane in this session, including for a maintainer question, a denied step or session end; appetite alone does not park it.
- **Age:** elapsed time since the committer date of the newest branch commit absent from `origin/main`, or, when there is no such commit or recorded branch, since the newest `in_progress_since` claim line, retaining older lines as history; legacy claims without that time use `updated_at` and disclose that fallback. Seven days means 168 hours.
- **N:** `lanes` in the root `harness-limits.yaml`, default 3, changed by commit. A running job has a running `scripts/jobs.py` record whose working directory is the lane worktree; an interactive session without such a record counts as having no running job. An eligible lane has no running job, its recorded branch is not missing from origin, and no other actor holds its bead claim. A session is non-first when the session-start marker registers another writing session in this repository; claims use the session actor.

## Acceptance criteria

1. When a session starts, the stale-claim check reports every in-progress bead with no recorded branch or with an age of at least seven days.
   *Refuted by:* a branchless bead or one exactly 168 hours old is omitted, or one younger than 168 hours is flagged.
2. When each night-run wake is handled, the German status message to the maintainer names the same stale claims, and the single UTC summary line in `lane-watch.log` counts them.
   *Refuted by:* the wake omits a stale claim or its count differs from the shared check.
3. When the check reads branches, it first fetches origin quietly and reports use of cached refs if the fetch fails.
   *Refuted by:* a failed fetch is presented as fresh data or prevents use of readable cached refs.
4. If tracker or branch data cannot be read, the check reports the failure instead of a clean empty result.
   *Refuted by:* a failed tracker or branch read yields an unqualified empty result.
5. When an authorised writer parks a lane, its bead is open, labelled `parked`, and has a note naming its branch.
   *Refuted by:* the status, label or branch note is absent after successful parking.
6. When a parked bead is resumed with the tracker available, the existing recorded branch is reused and its `parked` label is removed.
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
12. When a limit blocks a start or resume, the refusal names in-progress and parked lanes separately.
    *Refuted by:* an in-progress or parked lane is omitted or the lists are not distinguished.
13. When the maintainer explicitly orders one exception, the command accepts the quoted reason for that one invocation and records it on the new bead and, if a lane is parked, on that parked bead.
    *Refuted by:* an empty reason is accepted, a later invocation inherits the exception, or a required note lacks the reason.
14. When an exception is used because the N cap blocks, the oldest eligible lane by the age above is parked and the handover shows the exception and parking.
    *Refuted by:* a younger eligible lane is parked or the handover omits the exception.
15. If the N cap blocks and parking is refused or no in-progress lane is eligible, the exception does not start the new lane.
    *Refuted by:* a new claim is made when the N cap blocks despite a refused parking write or no eligible lane.

16. When the first writer stops working an idle lane in this session, the session-end and night-run procedures call `scripts/new_change.py --park <bead>`.
    *Refuted by:* either procedure omits the park step for a stopped idle lane.
17. When a new lane is created, its branch is pushed to origin immediately.
    *Refuted by:* creation reports success while its branch has not been pushed.
18. If a recorded branch is absent from origin, the check reports a separate “branch missing on origin” finding immediately, excludes it from stale counts and parking, and retains its lane slot, regardless of age or a local copy.
    *Refuted by:* an absent origin branch is silently treated as fresh.
19. When a lane is claimed, one claim note records `branch: <name>` and `in_progress_since: <UTC time>`.
    *Refuted by:* either line is absent from the claim note.
20. If the invoker is a non-first writing session, parking and over-limit operations are refused with a notice and its tracker writes are limited to its own claim and its single branch-and-time note; removing `parked` on resume is part of the claim write.
    *Refuted by:* a non-first session parks, uses an exception, or writes other tracker data.
21. If the tracker tool is unavailable, the limit and resume use the bead export, disclose that it may lag, and skip tracker writes with a notice.
    *Refuted by:* an unavailable export is treated as empty, a skipped write is silent, or the limit is bypassed.
22. If a claim fails after the worktree, branch and folder exist, they remain, the failure is reported, and `--resume <bead>` can retry the claim.
    *Refuted by:* failure is reported as success, those assets are removed, or retry is refused solely because they exist.
23. If `--over-limit` is supplied when no limit blocks, the command refuses it.
    *Refuted by:* an unnecessary exception starts a lane or parks one.
24. If only the 2N cap blocks and fewer than N lanes are in progress, an authorised exception starts the lane without parking another.
    *Refuted by:* an eligible exception parks a lane or is refused solely for that cap.

25. When a non-first session ends with an idle lane, it writes a handover comment naming the lane for the first writer.
    *Refuted by:* the session ends without that comment.
26. When the first writer next runs the stale check after that comment, the check lists the lane for the first writer to park.
    *Refuted by:* the lane is omitted or is silently parked by the check.
27. When a branchless bead is parked, its note says `no branch recorded`.
    *Refuted by:* parking fails solely for the absent branch or invents a branch.
28. When a branchless bead is resumed, it uses `--branch <name>` or the branch of the change folder whose header names the bead; if neither is available it refuses and identifies the missing branch.
    *Refuted by:* it guesses a branch or proceeds without one.
29. When a new lane is created, the change folder and regenerated index are committed before the branch is pushed.
    *Refuted by:* a successful push lacks that commit.
30. If the branch push fails, creation reports failure without claiming the bead and preserves the worktree, branch and folder for `--resume` to retry the push.
    *Refuted by:* a claim is made, assets are removed, or retry cannot push them.
31. When a session handover is prepared, it lists open beads labelled `parked` and exceptions recorded in the preceding seven days.
    *Refuted by:* a parked bead or a qualifying exception is absent.
32. When a parking or exception is recorded, its note starts respectively with `parked: <UTC> branch: <name> reason: <text>` or `over-limit: <UTC> reason: <text>`.
    *Refuted by:* the relevant note lacks the required prefix or fields.
33. When the stale check reads tracker data, it uses the live tracker if available, otherwise the export with a lag notice.
    *Refuted by:* it uses an export despite an available tracker or silently falls back.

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

[DETAIL] The origin branch is authoritative even when a local copy exists; the fallback claim timestamp is disclosed because legacy records lack the new time. The threshold is inclusive and uses elapsed hours, so the boundary is reproducible. Parked beads are distinguished by their label and are resumed deliberately through the same entry point; a parked bead is not automatically selected as new work. Parking releases its assignment as permitted by the existing tracker ownership rules so a later authorised session can resume it. A failed parking or claim write is reported and does not permit the exception to continue. These reversible details prevent lost or accidentally restarted work.
