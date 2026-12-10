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
provenance: human-written
tags: [research]
---

# no work lost — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-fbv8)

> Maintainer, 2026-12-06 (chat): how can done work be prevented from getting lost? Measured 2026-12-06 (checked twice): six branches of this night run's own lanes held about 280 unpushed commits (pushed at once); of ten older local branches, four were already in main and six held work found nowhere else (pushed; three that had diverged on GitHub went to backup/<branch>-2026-12-06 without force); of 20 worktrees with uncommitted files, 2 belonged to running jobs, 15 held only appended runner records or a .venv link, and 3 held real work (swarm-answer-reader with an ADR draft since 2026-11-16, isolated-attempts, model-catalog-catch-up), saved as WIP commits and pushed. Parked branches lay 1,100-2,100 commits behind main. Build: (1) every lane commit is pushed at once (the runner after each checkpoint, the orchestrator after each hand step) and the heartbeat names any branch with unpushed commits; (2) parking a lane and ending a session make a WIP commit of uncommitted work and push it (a hook); (3) the heartbeat merges main into each parked branch weekly and reports a conflict instead of leaving it; (4) a worktree is removed only when its branch is merged or fully pushed and it holds no uncommitted work; (5) the handover lists unpushed branches and worktrees with uncommitted work. Related: coding-harness-3npe (stale claims, WIP limit), coding-harness-bxxt.4 (merged worktree cleanup).

> **Scope of this change (maintainer, 2026-12-10; night run 2026-12-10-a, rank 2): the first slice only, parts (1) and (5).** (1) Every lane commit reaches origin at once: the runner pushes the lane branch after each checkpoint commit it makes, and the orchestrator pushes after each hand step. (5) One read-only command lists, for the handover and the run end, every lane branch that is missing on origin or holds commits origin does not have, and every worktree with uncommitted work to tracked files — measured with `git ls-remote --heads origin`, not with `@{u}` (on 2026-12-10 the lanes' upstream was `origin/main`, which hid four branches that existed only locally). Parts (2), (3) and (4) stay in the bead for later slices. Class: bounded.
