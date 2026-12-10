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

- `make verify` green; the pull request includes `docs/WORKFLOW.md`, `prompts/04b-review-loop.md`, `tools/claude-code/skills/handover/SKILL.md` ([DETAIL] S-9) and the implementation and tests named in the plan.
- Protected areas and non-goals are checked against the pull-request file list.
- The pull request closes bead `coding-harness-fbv8` and its last commit carries `Closes-Bead: coding-harness-fbv8`.
- Special runs: none.

## Open decisions

[DETAIL] Inventory counts non-ignored untracked files separately as well as tracked changes: a new untracked file can be real work, and the maintainer's tracked-file minimum remains covered (`decisions.md`).

[DETAIL] If the live origin hash is unavailable locally, the inventory reports the comparison as not measured instead of fetching or guessing: this preserves read-only behavior and avoids a false clean result.

The Flash spec round of 2026-12-10 (deepseek-v4.1-flash, 38 rows) raised ten questions; the orchestrator answered each once below during night run 2026-12-10-a. The rows that ask the same question point to the row named here.

[DETAIL] F1-1: **An owned lane branch** is the branch HEAD names when the runner's checkout is a linked worktree registered under `<main checkout>/.claude/worktrees/` and that branch is neither `main` nor `master`. Its name need not match the change. The primary checkout on any branch, a worktree outside `.claude/worktrees/`, `main`, `master` and a detached HEAD are not owned: the runner skips the push and prints one skip line naming the reason. Reason: the 2026-12-10 incident was lane worktrees whose commits never reached origin. A lane on a freely named branch (WORKFLOW §3 rule 2) must still push, and the primary checkout is the maintainer's.

[DETAIL] F1-2: **The inventory's branch set** is every local branch except `main`, `master` and those under `backup/`. It does not depend on worktrees, so a lane branch whose worktree was removed is still named. The excluded `backup/` branches appear as one count line and never change the exit code. Reason: the maintainer found the local-only branches by listing branches, and the `backup/` branches are kept local on purpose. Where `decisions.md` keys the listing to worktrees, this criterion-8 reading prevails: the output has a branch section and a worktree section (answers F3-4).

[DETAIL] F2-3: **The missing-commit count** of a branch is `git rev-list --count <branch> --not <every advertised origin head hash>`. That is the commits reachable from the branch and from no head origin advertises. One rule serves an absent branch and an ahead branch. A branch counts as "ahead" or "missing work" when its count is above 0. A branch absent on origin with count 0 is listed as absent, does not change the exit code, and is not counted as missing work. Reason: a lane freshly cut from `main` holds nothing that origin lacks.

[DETAIL] F2-7: **Exit precedence is 2 over 1 over 0, and nothing measured is withheld.** Every measured finding is printed even when something else could not be measured. An unmeasured comparison is named with "not measured" and its reason, and then the exit is 2. A branch known to be absent whose count cannot be measured (an advertised hash missing locally) is named as absent with "count not measured", and the exit is 2. Reason: one wake with origin down must not hide the dirty worktrees this change exists to surface (answers F1-4 and F4-3).

[DETAIL] F1-3: **The inventory's worktree set** is every non-bare record of `git worktree list --porcelain`, the primary checkout included. Reason: the long-untracked draft of 2026-12-06 sat in the primary checkout.

[DETAIL] F2-6: **Unusual worktree records do not make the run exit 2 by themselves.**
- A registration whose directory is gone is named "registered, directory missing, not measured" and does not change the exit code. Stale registrations are normal in this repository (`scripts/machine_facts.py` counts them).
- A worktree on a detached HEAD, or on a branch without a local ref, is measured for its status like any other and shown as detached.
- Only a `git status` that fails on an existing directory is unmeasured, and that makes the exit 2.

[DETAIL] F1-8: **The two worktree counts** come from `git status --porcelain=v1 -z --untracked-files=all --no-renames`.
- Tracked work counts one per entry whose status is not `??`. A rename therefore counts as a deletion plus an addition, and a staged-then-edited file (`MM`) counts once.
- Untracked work counts one per untracked file, so a directory holding three new files counts 3.
- Ignored files are not listed and not counted.
- Reason: the per-file unit matches `scripts/pr_sync.py`, and `--no-renames` keeps one entry per path.

[DETAIL] F1-7: **No read changes any index.** Every git call of the inventory runs with `GIT_OPTIONAL_LOCKS=0`, as `scripts/stage2_research_history.py` already does. The read-only test compares the bytes of every worktree's index file, plus the refs, before and after a run. Reason: a plain `git status` rewrites another worktree's index stat cache, which is a write into another lane.

[DETAIL] F1-5: **A failed push is reported first on standard error, as one line naming the branch and git's last error line.**
- A loop record for the change and this worktree may already exist under the runner's state directory. Then the same text is also appended to it as its own prose paragraph, beginning `Checkpoint push failed (<UTC time>):`, and never as a table row.
- When no record exists, none is created.
- A failed append to the record gets a second standard-error line and never fails the checkpoint.
- The criterion-4 test checks both cases. It also checks that the record's rows parse unchanged after the append.
- Reason: draft, plan and implement checkpoints have no loop record, and inventing one would collide with the review loop's own lifecycle.

[DETAIL] F1-6: **The orchestrator pushes its own hand commits immediately**, with `git push origin HEAD:refs/heads/<branch>` and never a bare `git push`. This is the same target rule as the runner's. A failed push goes into the run's handover. The next wake retries it before that lane's next job. The instruction stands in `docs/WORKFLOW.md`, "Night runs", and in `prompts/04b-review-loop.md`.

[DETAIL] S-1: **The `--not` set holds only the advertised origin hashes present in the local object store.**
- When the branch's own same-named origin hash is missing locally, that branch alone gets "count not measured", and the exit is 2.
- Any other advertised hash missing locally is left out. The output then names how many were missing and says the counts are upper bounds. That never changes the exit code by itself.
- Reason: origin always advertises queue heads this clone has not fetched. An upper bound can only name too much, never call work safe that is not, and a missing queue head must not turn every run into exit 2.

[DETAIL] S-2: **A `.venv` symlink at a worktree's root is not work.** An untracked entry exactly `.venv` that is a symbolic link is left out of the untracked count. The worktree's line says `.venv link not counted`. Nothing else is excluded, and `.gitignore` stays unchanged. Reason: `decisions.md` says `.venv` is not work, and lanes link it by design (`tool_state` in `scripts/stage2.py`).

[DETAIL] S-3: **This slice closes bead coding-harness-fbv8, and parts (2) to (4) move to bead coding-harness-4lve.** The orchestrator filed that bead on 2026-12-10; it depends on fbv8. The Definition of Done's `Closes-Bead: coding-harness-fbv8` stands. Reason: the later slices keep an open tracker item of their own, and the merge closes what it finished.

[DETAIL] S-4: **"Missing" means absent from every advertised origin head, as F2-3 counts.** Criterion 8's "absent from its same-named origin branch" reads that way. A commit that origin holds under another name, for example `backup/<branch>-<date>`, is not lost, so its branch is not named for it. Reason: the inventory exists to find work at risk. A commit on origin under any name is safe.

[DETAIL] S-5: **Every checkpoint push and every `ls-remote` runs with the same three settings, in code, never in the caller's config:**
- `core.hooksPath=/dev/null`, as `scripts/pr_sync.py` sets it;
- `GIT_TERMINAL_PROMPT=0`, as `scripts/stage2_research_history.py` sets it;
- a 60-second time limit.

A timeout or a hook-free rejection of the push counts as a failed push under criteria 3 and 4. A timeout of `ls-remote` counts as "cannot read origin" under criterion 10. The tests plant a timeout through the injected git runner. Reason: a prompt or a slow hook must end as a reported failure, never as a wait.

[DETAIL] S-6: **The push instruction stands in three places**: WORKFLOW "Hand repairs by the orchestrator", WORKFLOW "Night runs", and `prompts/04b-review-loop.md`. It covers every commit the orchestrator makes in a lane, by day or by night, not only repairs. A failed push is named, by day in the session's closing message and handover, at night in the run's handover. Reason: the two readings of criterion 6 then agree, and a hand commit is a hand commit whatever its purpose.

[DETAIL] S-7: **The inventory runs at the run end and at a session handover only (criterion 13); a wake does not run it.**
- A failed runner push is retried by that lane's next checkpoint push. It pushes `HEAD`, so the earlier commits go with it.
- At the run end the orchestrator pushes every branch the inventory names before writing the handover. Night-run rule: "every lane branch is on origin."
- Reason: the wake order stays as it is, and the run end already owes that check.

[DETAIL] S-8: **At the run end the orchestrator pushes only the run's own lane branches**, the branches of the worktrees listed in the run's `lanes.txt`. Every other branch the inventory names is only listed in the handover. Before the inventory the orchestrator runs `git fetch origin`, so a lane merged that night is not counted again from a stale clone. The fetch is the orchestrator's step, not the inventory's, and the inventory stays read-only. Reason: another session's branches and the maintainer's local branches are not the run's to publish, and a fetch turns S-1's upper bounds into exact counts for the lanes that get pushed.

[DETAIL] S-9: **Criterion 13 covers both routines a session uses**: the WORKFLOW prose and the `/handover` skill, `tools/claude-code/skills/handover/SKILL.md`.
- The skill's step 2 keeps its upstream reading, named as that reading.
- It gains one step that runs the inventory and pastes its output, or its unmeasured state.
- The skill file joins the Definition of Done's file list, and the pull request says the maintainer reinstalls it after the merge.
- `AGENTS.md` stays unchanged: its handover bullet points to the skill.
- Reason: a session ending through `/handover` must not skip the inventory, and the `--spec-review-inventory` precedent changed WORKFLOW and the skill together.

[DETAIL] S-10: **The push-failure append runs under the loop record's lock.**
- When the checkpoint's caller already holds that lock (`repair` holds it for its whole run), the append uses it through the existing `lock_held` path and takes no second `flock`.
- Otherwise the append takes the lock itself.
- When the lock is refused, the append is skipped with the second standard-error line of F1-5.
- The criterion-4 test covers both: a `repair` checkpoint with the lock held, and a draft checkpoint with a record and no lock held.
- Reason: the one verb that has a record must be able to write to it.

[DETAIL] S-11: **The reported error line is git's cause line.**
- It is the first stderr line that begins with ` ! `. That is git's per-ref rejection, which names the branch and the reason, for example `(non-fast-forward)`.
- When there is none, it is the last line that begins with `error:` or `fatal:`.
- When there is none of those either, it is the last non-empty line.
- `hint:` lines are never chosen.
- A timeout reports `timed out after 60 s`.

The test plants a non-fast-forward rejection on the local bare origin and asserts the ` ! [rejected]` line.

[DETAIL] S-12: **"The run's own lane branches" are the branches of every worktree the run served**, not only the lines `lanes.txt` holds at the end. The orchestrator keeps one line per worktree it served in `lanes.txt` until the run end. A parked or finished lane stays listed, with its state. The run-end push walks all of them. Reason: a lane that finished early can hold the very hand commit whose push failed.

[DETAIL] S-13: **At the run end the inventory runs twice: before the pushes and after them. The handover carries the second output and its exit code.** The first output goes only into the run's log line. Reason: only the second run shows whether a run-end push failed.

[DETAIL] S-14: **The `/handover` skill runs the inventory only in coding-harness, and always the main checkout's copy.**
- It runs `<main checkout>/scripts/<inventory>`. The main checkout is the parent of `git rev-parse --path-format=absolute --git-common-dir`, so a lane cut before this change still finds the script.
- In portfolio and lakeswitch the step is skipped with the line `inventory: not part of this repository`.
- A script missing from the main checkout gives the line `inventory: not available in <path>`. That line is distinct from the inventory's own exit 2.
- Reason: the skill serves three repositories, and parked lanes lag far behind main.

[DETAIL] F4-6: **"The handover" in criterion 13** is the handover file the ending session writes under `docs/journal/handover/`. The documented routine is prose in `docs/WORKFLOW.md`, for the session handover and the night-run end: run the inventory and paste its whole output, or its unmeasured state, into that file. `templates/handover.md`, `scripts/handover_schema.py` and `tools/claude-code/hooks/handover.sh` stay unchanged in this slice. Reason: the hook is a protected area, and a schema field would be a handover-convention change of its own.

[DETAIL] S-15: **S-1 prevails over F2-7.** An advertised hash missing locally that is not the branch's own same-named hash leaves the count measured as an upper bound, with exit 1 when the branch is at risk; F2-7's "count not measured" with exit 2 applies only when the branch's own count cannot be computed at all. For the input given: `feat/x` is named absent with 2 (an upper bound), exit 1.

[DETAIL] S-16: **The retry is best effort** (reading A). The lane's next job starts whatever the retry's outcome; a push that fails again is named again in the handover and in the run-end inventory. A non-fast-forward rejection is cured by the existing step "merge main into a lane before its next job" (fetch, then merge the lane's origin branch), not by a new step; the retry belongs to the existing step "serve free lanes", so the wake order of S-7 stays as it is.

[DETAIL] S-17: **AC 7 is refuted by a stale read too.** A test moves or deletes origin's `feat/x` after the last fetch, so `refs/remotes/origin/feat/x` still shows the old hash; the inventory must report origin's current state from a fresh `git ls-remote`, and a build that reads `refs/remotes/origin/*` fails it.

[DETAIL] S-18: **A daily handover of a multi-day run is a session handover, not a run end** (reading A). Its pull request carries the inventory's output; S-8's fetch and pushes and S-13's second run come only before the run end. The daily routine runs the inventory script itself, so it does not depend on the Claude Code `/handover` skill.

[DETAIL] S-19: **A push the night profile denies is a denied step, not a failed push** (reading B). It is recorded with the command and the deny in the handover, under "Needed from the maintainer", and never retried at night; the lane's other work goes on, and the run-end inventory names the branch as missing on origin. No other route around the deny is taken.
