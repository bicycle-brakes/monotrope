---
title: "Spec — no-work-lost"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-fbv8
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, work-preservation]
class: bounded
adr_files: []
---

# Spec — no-work-lost

Checkpoint work is pushed promptly and a read-only inventory exposes work not yet on origin (bead coding-harness-fbv8). Research: `research.md`; decisions: `decisions.md`.

## Problem

- On 2026-12-10 the runner's checkpoint committed locally without pushing; hand commits also depended on a person's push (`research.md`, Runner exploration).
- The maintainer measured four local-only lane branches hidden by upstreams pointing at `origin/main` on 2026-12-10; existing readers did not inventory lanes against origin (`research.md`, scope and Runner exploration).
- On 2026-12-06 the maintainer found local-only commits and uncommitted work, including a long-untracked draft (`research.md`, Topic). Those measurements were not independently repeated in the research.

## Acceptance criteria

1. When a runner checkpoint succeeds on its owned lane branch, it attempts to push that commit to the same branch name on origin without using the configured upstream.
   *Refuted by:* the checkpoint finishes without a push attempt, or targets another branch.
2. When a runner-created hand-step checkpoint succeeds on its owned lane branch, it attempts the same push.
   *Refuted by:* a hand-step checkpoint is committed without a push attempt.
3. When a checkpoint push fails, the checkpoint remains successful and the local commit remains intact.
   *Refuted by:* a rejected push rolls back the commit or fails the checkpoint.
4. When a checkpoint push fails, the runner reports the branch and final error line on standard error and in the applicable loop record.
   *Refuted by:* either available report omits the failure, branch or error.
5. When the checkout is on `main`, detached, or on a branch the change does not own, the runner skips the push and reports the skip on standard error.
   *Refuted by:* any such checkout pushes or silently skips.
6. When the orchestrator commits a hand step outside the runner, the workflow instructs it to push that branch immediately.
   *Refuted by:* the hand-repair or night-run instructions omit that step.
7. When the inventory runs, it compares local lane branches with a fresh `git ls-remote --heads origin` result, independent of upstream configuration.
   *Refuted by:* a local-only branch tracking `origin/main` is reported as present or omitted.
8. When a lane branch is absent from origin or has local commits absent from its same-named origin branch, the inventory names it and reports the count when measurable.
   *Refuted by:* an absent or ahead branch is omitted or its measurable count is wrong.
9. When a registered lane worktree has tracked changes or non-ignored untracked files, the inventory names it and reports the two counts separately.
   *Refuted by:* either kind of work is omitted, miscounted, or ignored files are counted.
10. When the inventory cannot read origin or cannot determine a required comparison or worktree status, it identifies the unmeasured state and exits 2.
    *Refuted by:* an unreachable origin, unavailable remote object, or unreadable worktree is reported clean or yields a clean exit.
11. When all measurements succeed, the inventory exits 1 if a branch has missing commits or a worktree has tracked or non-ignored untracked work, otherwise 0.
    *Refuted by:* a dirty or missing case exits 0, or a clean case exits nonzero.
12. When the inventory runs, it does not change repository refs, worktrees, index, tracked files or remote state.
    *Refuted by:* running it changes any of those.
13. When a session handover or night run ends, the documented routine calls the inventory and includes its result or its unmeasured state in the handover.
    *Refuted by:* either routine omits the call or drops an inventory failure.

## Non-goals

- Automatic WIP commits, weekly merges into parked branches, and worktree removal: later slices of the work-preservation work.
- Replacing the session-entry hook's current-checkout upstream count; it can still miss a local-only lane branch and is not the lane inventory.
- Changing pull-request synchronization, pushing `main`, force pushing, or changing the tracker.

## Protected areas

- `tools/claude-code/hooks/handover.sh`: the existing display remains unchanged in this slice.
- Other changes' worktrees and unrelated branch contents: the inventory only reads them.

## Definition of Done

- `make verify` green; the pull request includes `docs/WORKFLOW.md`, `prompts/04b-review-loop.md` and the implementation and tests named in the plan.
- Protected areas and non-goals are checked against the pull-request file list.
- The pull request closes bead `coding-harness-fbv8` and its last commit carries `Closes-Bead: coding-harness-fbv8`.
- Special runs: none.

## Open decisions

[DETAIL] Inventory counts non-ignored untracked files separately as well as tracked changes: a new untracked file can be real work, and the maintainer's tracked-file minimum remains covered (`decisions.md`).

[DETAIL] If the live origin hash is unavailable locally, the inventory reports the comparison as not measured instead of fetching or guessing: this preserves read-only behavior and avoids a false clean result.
