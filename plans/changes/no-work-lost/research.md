---
title: "Research — no-work-lost"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-fbv8
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-10", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# no work lost — Research

## Topic (bead coding-harness-fbv8)

> Maintainer, 2026-12-06 (chat): how can done work be prevented from getting lost? Measured 2026-12-06 (checked twice): six branches of this night run's own lanes held about 280 unpushed commits (pushed at once); of ten older local branches, four were already in main and six held work found nowhere else (pushed; three that had diverged on GitHub went to backup/<branch>-2026-12-06 without force); of 20 worktrees with uncommitted files, 2 belonged to running jobs, 15 held only appended runner records or a .venv link, and 3 held real work (swarm-answer-reader with an ADR draft since 2026-11-16, isolated-attempts, model-catalog-catch-up), saved as WIP commits and pushed. Parked branches lay 1,100-2,100 commits behind main. Build: (1) every lane commit is pushed at once (the runner after each checkpoint, the orchestrator after each hand step) and the heartbeat names any branch with unpushed commits; (2) parking a lane and ending a session make a WIP commit of uncommitted work and push it (a hook); (3) the heartbeat merges main into each parked branch weekly and reports a conflict instead of leaving it; (4) a worktree is removed only when its branch is merged or fully pushed and it holds no uncommitted work; (5) the handover lists unpushed branches and worktrees with uncommitted work. Related: coding-harness-3npe (stale claims, WIP limit), coding-harness-bxxt.4 (merged worktree cleanup).

> **Scope of this change (maintainer, 2026-12-10; night run 2026-12-10-a, rank 2): the first slice only, parts (1) and (5).** (1) Every lane commit reaches origin at once: the runner pushes the lane branch after each checkpoint commit it makes, and the orchestrator pushes after each hand step. (5) One read-only command lists, for the handover and the run end, every lane branch that is missing on origin or holds commits origin does not have, and every worktree with uncommitted work to tracked files — measured with `git ls-remote --heads origin`, not with `@{u}` (on 2026-12-10 the lanes' upstream was `origin/main`, which hid four branches that existed only locally). Parts (2), (3) and (4) stay in the bead for later slices. Class: bounded.

Stage-2 call, 2026-12-10: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1526 files, 7449 commits, 12 rules.

## Runner exploration — 2026-12-10

## Research: no-work-lost (bead coding-harness-fbv8, parts 1 and 5, class `bounded`)

Sources are read with Read, Grep and Glob only. I ran no git command, so the repository's branch and worktree state is the maintainer's 2026-12-10 measurement, not something I re-checked.

### What exists today

**The runner's checkpoint commits locally and never pushes.** In `scripts/stage2.py`, `_commit_checkpoint` runs `git commit` with the `stage2-runner` identity and one `Assisted-by` trailer per model. `checkpoint` then checks that exactly one descendant commit exists and that the tree is clean. Neither function calls `push`. A search of `scripts/` finds `git push` only in `scripts/pr_sync.py` (a `--force-with-lease` push to an open pull request's branch, for `sync` and `merge-main`) and in `scripts/close_merged_beads.py` (`bd dolt push`). A lane's checkpoint commits therefore stay local until a person or another command pushes them.

**Orchestrator hand steps also commit without pushing.** The repair path in `scripts/stage2.py` calls `checkpoint` with the message `docs(<change>): hand steps for the orchestrator <ids>`. The same path is what writes held rows as hand steps. The orchestrator's own push after a hand step is described only in prose, in `docs/WORKFLOW.md` around the hand-step section, and in `prompts/04b-review-loop.md`. I did not read that prompt file.

**Four existing readers look at local state, and none lists lane branches missing on origin:**

- `scripts/pr_sync.py`, `checkout_problem` and `branch_checkouts`: refuses to push a branch whose local checkout is dirty (`git status --porcelain=v1 --untracked-files=all`) or has commits beyond the expected head (`rev-list --count <expected>..<head>`). It covers only branches with an open pull request, and it is a guard on pushing, not a listing. Its parser of `git worktree list --porcelain -z` is a second copy of the one in `scripts/machine_facts.py`.
- `tools/claude-code/hooks/handover.sh`: the session facts count uncommitted files (`git status --porcelain`) and compare against upstream with `rev-parse --abbrev-ref '@{u}'` and `rev-list --left-right --count '@{u}...HEAD'`. This is the upstream-based measurement the maintainer flagged. A branch with no upstream takes an `else` branch that I did not read in full.
- `scripts/machine_facts.py`, `worktree_field`: counts registered non-bare worktrees, "stale registrations included". It checks no status and no branch.
- `scripts/check_worktree_state.sh`: a per-worktree precondition that fails on an unfinished rebase, merge or cherry-pick, a detached HEAD, a wrong branch, or a HEAD that moved backwards against a recorded commit. It does not check for uncommitted files or unpushed commits.

`scripts/pr_sync.py` also has one single-branch `git ls-remote origin refs/heads/<branch>` near line 773. I did not read the function around it.

**Doctrine.** `docs/WORKFLOW.md` §3 has one-branch-per-change and worktree rules, including removing a worktree after the merge. The "Night runs" section describes a 30-minute wake whose step order does not include a branch-versus-origin check. `docs/WORKFLOW.md` "Pull requests stay mergeable" says the sync runs on request. I read these sections only through grep hits, not in full.

**Neighbouring change.** `plans/changes/drift-lane-branches/spec.md` (bead coding-harness-l54q, status draft, class `bounded`) adds a search over origin branches to the drift check, and it makes the origin fetch prune deleted heads. Its non-goals exclude "reading unpushed work". Its research (`plans/changes/drift-lane-branches/research.md`) states that `pr_sync.py sync` only covers branches with an open pull request, so lane branches before their pull request sit outside it.

### Where it lives

- Checkpoint commit and its push point: `scripts/stage2.py`, `_commit_checkpoint` and `checkpoint`.
- Hand-step commit: `scripts/stage2.py`, the repair function that calls `checkpoint` with the hand-step message.
- Unpushed and dirty checks: `scripts/pr_sync.py`, `checkout_problem`; `tools/claude-code/hooks/handover.sh`, the session-facts block.
- Worktree count: `scripts/machine_facts.py`, `worktree_field`.
- Existing tests in the area: `tests/test_stage2.py`, `tests/test_pr_sync.py`, `tests/test_machine_facts.py`, `tests/test_worktree_state.py`, `tests/test_handover_entry.py`. I did not open them.

### What is unclear

1. **Scope of "uncommitted work".** The maintainer's scope says tracked files only. `checkout_problem` counts untracked files too (`--untracked-files=all`). Which rule the listing follows is not settled in any file I read.
2. **Failure of the push.** `checkpoint` currently raises a `CallFailed` error for failures. Nothing says whether a failed push should fail the checkpoint, be logged, or be left for the wake to report. Neither the bead nor the change folder settles this.
3. **Branches without an upstream.** A first push needs an upstream to be set, and the new listing must not depend on `@{u}`. Whether lane branches already track `origin/<branch>` is not visible from the tree, and the maintainer's note says they tracked `origin/main`.
4. **Offline behaviour of the listing.** The listing needs origin. Nothing I read says what it prints when origin cannot be reached: an unknown state, or a stale one.
5. **Overlap with existing commands.** `handover.sh` already reports unpushed commits for the current worktree, and the `drift-lane-branches` change enumerates origin branches. Under house rule 9 (one entry point per action), a new listing command must either replace one of these or be stated as a deliberate second route. The tree does not show which the maintainer wants.
6. **Measured counts.** The 280 commits, the six branches, the three worktrees with real work and the 1,100 to 2,100 commits behind main are the maintainer's measurement from 2026-12-06 and 2026-12-10. I did not verify them.

### Which files a change would have to touch

- Part (1), the push: `scripts/stage2.py`, `checkpoint` (one place that covers both the runner checkpoint and the hand-step commit, since both call it); the orchestrator push after a hand step in the doctrine (`docs/WORKFLOW.md`) and the orchestrator prompt (`prompts/04b-review-loop.md`, to be read first); the matching cases in `tests/test_stage2.py`.
- Part (5), the listing: a new read-only command (location to be decided), with its own test file. It may reuse the worktree-list parser of `scripts/pr_sync.py` or `scripts/machine_facts.py`, but that would be a third copy and a shared module is the cleaner route.
- Reporting: `tools/claude-code/hooks/handover.sh` (its `@{u}` measurement), and the handover template, so the handover lists unpushed branches and worktrees with uncommitted work.
- Not in this slice (parts 2, 3, 4): the WIP-commit hook, the weekly merge of main into parked branches, and worktree removal.

**Neighbours known** (for the `neighbours:` header; the runner adds those the finders suggest):
- `plans/changes/drift-lane-branches/spec.md` (opened here; its non-goal excludes reading unpushed work)
- `plans/changes/archive/2026-12-07-worktree-setup-hook/spec.md` (exists per Glob; matches "worktree", not opened here)
