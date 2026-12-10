---
title: "Decisions — no-work-lost"
category: decisions
class: bounded
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-fbv8
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview, night-run]
---

# no-work-lost — Decisions

Class: bounded (bead coding-harness-fbv8; one answered question or a reasoned
skip is owed — a skip below, written during night run 2026-12-10-a).

## SKIP · interview

status: skipped
reason: The maintainer set the scope himself on 2026-12-10 (bead coding-harness-fbv8, notes of 2026-12-10; start handover of night run 2026-12-10-a, rank 2): the first slice only, parts (1) and (5) — push after each checkpoint, and a listing of branches missing on origin and worktrees with uncommitted work, measured with `git ls-remote`, not `@{u}`. The intent and the done-condition are in the bead; the exploration's open points are mechanics, decided below with reasons. Nothing here changes an ADR, a held file or a security boundary.

## Decided by the agent

[DETAIL] **One push point: `checkpoint` in `scripts/stage2.py`.** Both the
runner's checkpoint commit and the orchestrator hand-step commit the runner
makes pass through it, so the push sits there once (house rule 9). It pushes
the lane's current branch by name to `origin` (`git push origin
HEAD:refs/heads/<branch>`), without relying on an upstream. Reason: on
2026-12-10 the lanes' upstream was `origin/main`, so `@{u}` would have pushed
to the wrong place or hidden the gap.

[DETAIL] **A failed push does not fail the checkpoint.** The commit stands;
the runner prints one line on standard error and writes the same line into the
loop record (`push of <branch> failed: <last line of git's error>`), and the
listing below reports the branch at the next wake or handover. Reason: the
attempt's work is safe in the local commit; turning a network fault into a
failed attempt would throw away a good result.

[DETAIL] **No push from `main`, a detached HEAD or a branch the change does
not own.** On those the push is skipped and the skip is named on standard
error. Reason: the runner must never push to `main`; a detached HEAD has no
branch to push.

[DETAIL] **The orchestrator's own commits outside the runner** are pushed by
the orchestrator after each hand step; the doctrine says so in
`docs/WORKFLOW.md` ("Hand repairs by the orchestrator" and "Night runs"), and
the listing is the check that catches a missed push. Reason: the runner
cannot see commits it did not make; a git hook for them is part (2) of the
bead, not this slice.

[DETAIL] **The listing is one new read-only command** that reads
`git worktree list --porcelain -z` and one `git ls-remote --heads origin`, and
prints for every worktree under `.claude/worktrees/`: its branch, whether the
branch exists on origin, how many local commits origin does not have, and the
count of uncommitted changes — tracked modifications and untracked files that
are not ignored, shown as two numbers. Exit 0 when nothing is missing, 1 when
something is, 2 when it cannot measure. Reason: an untracked new file can be
real work (an ADR draft lay untracked for weeks, bead notes of 2026-12-06);
ignored files such as `.venv` are not work.

[DETAIL] **Origin unreachable means "not measured", never "nothing
missing".** The command prints that origin could not be read and exits 2.
Reason: the repository's rule that what could not be read is "not read",
never "none".

[DETAIL] **The worktree-list parser is shared, not copied a third time.** The
listing takes the parser `scripts/machine_facts.py` already has, moved into a
shared function if needed; `scripts/pr_sync.py` keeps its own copy in this
slice and the duplicate is named as a follow-up. Reason: one more copy would
be a new side route; moving `pr_sync.py` too would widen the change.

[DETAIL] **`tools/claude-code/hooks/handover.sh` keeps its per-checkout
`@{u}` count in this slice.** It shows the state of the one checkout a session
starts in; the handover routine and the run end call the new listing for all
lanes. The `@{u}` reading is named in the spec as a known limit with a
follow-up. Reason: the hook is the maintainer's display (`tools/claude-code/`)
and its reinstall is his step.

[DETAIL] **Tests never push to a real remote.** Every new test uses a local
bare repository as `origin`. Reason: a test that reaches GitHub is neither
repeatable nor safe.

## Q-1 · Fourth spec-review round

asked: 2026-12-10
answer: "authorized — a fourth spec-review round for no-work-lost (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
context: |
  Topic: whether a fourth spec-review round may run for this change after three Opus rounds.
  Intention: the spec, with every row of three rounds answered, gets one more review instead of being re-sliced.
  Today: three Opus spec-review rounds gave 7, 3 and 4 rows (S-1..S-14), all answered as [DETAIL] in spec.md, Open decisions. The runner refuses round 4 without this record (job 20261210T174313Z-8b7d34). The orchestrator asked through the watch session at 18:05Z and recommended yes; the maintainer chose "Ja, vierte Runde (Empfohlen)" in the watch session's dialog at about 22:08Z.
  Repository change: one more spec-review round on this change.
  Architecture change: none.

In the context of a spec whose three review rounds are all answered, facing a runner that allows a fourth round only on the maintainer's word, we decided to authorize one fourth spec-review round, to achieve a reviewed spec without re-slicing, accepting one more review call. — 2026-12-10
