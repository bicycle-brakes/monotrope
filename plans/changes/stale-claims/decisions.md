---
title: "Decisions — stale-claims"
category: decisions
status: draft
implementation_status: none
date: 2026-12-06
created: 2026-12-06
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-3npe
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-06"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, beads, night-run]
---

# stale-claims — Decisions

Class: bounded. The scope stands in the bead (`coding-harness-3npe`, notes of
2026-12-06): flag in_progress beads without a commit on their branch for 7
days or without a branch; only `scripts/new_change.py` sets in_progress, in the
step that creates branch and change folder; a work-in-progress limit; parking
resets a bead to open; the handover lists every in_progress bead.

## Q-1 · What the work-in-progress limit is and when it may be exceeded

asked: 2026-12-06
answer: "Ja, with a change — maintainer answered on 2026-12-06 (chat): new_change.py refuses a new lane at the limit and names the parked lanes, but the limit depends on the number of lanes allowed to run, which may be more than 3 at times; with the maintainer's explicit order it may be exceeded once, the reason recorded in the bead and the oldest lane parked visibly."
answered_by: maintainer
status: answered
context: |
  Topic: the limit on beads in progress at the same time.
  Intention: finish lanes before new ones start, so no bead stays in progress unseen.
  Today: no limit; 29 beads stood in progress, idle for one to three weeks (measured 2026-12-06).
  Repository change: scripts/new_change.py, one central lane-count value, tests.
  Architecture change: none.

In the context of beads that stayed in progress for weeks, facing a choice between a hard limit, a limit the maintainer may lift once and a warning only, we decided that the limit is the configured lane count plus as many parked lanes and that the maintainer's explicit order lifts it once with a recorded reason, to finish lanes before new ones start, accepting that a lane may be parked to make room — 2026-12-06

## Spec review round 1 — settled as details (orchestrator, 2026-12-06)

The class is `bounded`, so the orchestrator settles rounds 1 and 2 (WORKFLOW,
phase 2a). Each detail follows the maintainer's aim: no begun work is lost and
no bead stays in progress unseen.

- **[DETAIL] S-1:** a bead's branch is the branch recorded on the bead when its lane opens (a note line `branch: <name>` that `scripts/new_change.py` writes). A bead in progress with no recorded branch is reported as "no branch recorded"; the existing search over origin branches is not reused, because main and every fork from it carry the artefact.
- **[DETAIL] S-2:** the age is the committer date of the newest commit on the branch that is not on `origin/main`; a branch with no commit of its own counts from the day the bead was set in progress.
- **[DETAIL] S-3:** the check is one script, `scripts/stale_claims.py`. The session-start hook runs it; the night-run wake (docs/WORKFLOW.md, Night runs) runs it in each heartbeat, names the stale claims in the maintainer status, and the one summary line counts them.
- **[DETAIL] S-4:** the check fetches `origin` quietly first; if the fetch fails it reads the cached refs and says that its branch data come from the cache.
- **[DETAIL] S-5:** in this spec a parked lane is a bead in progress whose lane has no running job and that the orchestrator stops working in this session, for any reason (maintainer question, a denied step, the end of a session). Appetite never parks (maintainer, 2026-12-06, coding-harness-e4zd).
- **[DETAIL] S-6:** parking sets the bead to open, adds the label `parked` and a note naming the branch. When a parked bead is taken again, `new_change.py` resumes its recorded branch instead of opening a new one, and removes the label.
- **[DETAIL] S-7:** reading A — every in-progress write goes through `scripts/new_change.py`; the hand claim in WORKFLOW §3 item 5 is replaced by `new_change.py --resume <bead>`.
- **[DETAIL] S-8:** `new_change.py` creates the worktree `.claude/worktrees/<name>` and the branch `feat/<name>` from `origin/main`, then writes the tracker through `tools/bd` when it is present; without `bd` (CI) it skips the tracker write and says so.
- **[DETAIL] S-9:** two caps: at most N lanes run (N is the one configured lane count) and at most 2N beads are in progress, running plus parked.
- **[DETAIL] S-10:** every bead in progress in this repository's tracker counts; the tracker has one writer at a time, and the legacy claims were reset on 2026-12-06.
- **[DETAIL] S-11:** the oldest lane is the bead in progress whose branch has gone longest without a commit (the age of S-2). The reason is written on the new lane's bead and on the parked bead; "visibly" means both notes and a line in the handover.
- **[DETAIL] S-12:** the order reaches the script as `new_change.py --over-limit "<reason, quoting the maintainer>"`. A script cannot verify who gave the order; the record is the safeguard, as for every other note, and the handover shows each exception.
- **[DETAIL] S-13:** the handover is the session handover (hook and skill). It already lists beads in progress; the change adds each bead's branch and age and marks the stale ones.

## Spec review round 2 — settled as details (orchestrator, 2026-12-06)

- **[DETAIL] S-14:** a parked lane is an open bead with the label `parked`; the label decides. A refusal lists the running lanes (in progress) and the parked lanes (to resume) apart. The 2N cap counts beads in progress plus open beads labelled `parked`.
- **[DETAIL] S-15:** `new_change.py` pushes the new branch at once (no begun work stays local, coding-harness-fbv8). A recorded branch missing on origin is reported at once as "branch missing on origin", whatever its age.
- **[DETAIL] S-16:** the claim note that `new_change.py` writes carries `branch: <name>` and `in_progress_since: <UTC time>`. A bead in progress without that line takes bd's `updated_at` and the report says so.
- **[DETAIL] S-17:** the maintainer status is the German status each night-run heartbeat ends with (the heartbeat's own instruction); the one summary line in `lane-watch.log` counts the stale claims. The run's handover file is not touched by a wake.
- **[DETAIL] S-18:** one step parks: `scripts/new_change.py --park <bead>`. The night-run rules and the handover skill call it whenever the orchestrator stops working a lane (a maintainer question, a denied step, the end of a session); the stale check catches a lane that slipped.
- **[DETAIL] S-19:** an eligible lane is a bead in progress with no running job that the invoker may write. If every lane in progress has a running job, the exception is refused and names them.
- **[DETAIL] S-20:** a lane has a running job when `scripts/jobs.py` holds a running record whose working directory is the lane's worktree. A day session without a jobs.py record counts as no running job.
- **[DETAIL] S-21:** house rule 4 holds. A non-first writing session's `new_change.py` writes only its claim, as one note that carries the branch and time lines; `--park` and `--over-limit` refuse in such a session with a notice. The first writer writes the parking and exception notes.
- **[DETAIL] S-22:** N is `lanes` in one new central file at the repository root, `harness-limits.yaml` (default 3), read by `new_change.py` and the stale check. It travels with the kit as a skeleton each repository fills (maintainer, 2026-12-06, coding-harness-coaa). Raising N is a commit to that file.
- **[DETAIL] S-23:** without `bd` the limit is counted from the bead export with a notice that it may lag; `--resume` reads the export; every tracker write is skipped with a notice.
- **[DETAIL] S-24:** if the claim fails after worktree, branch and folder exist, they stay and the failure is reported; `new_change.py --resume <bead>` retries the claim on them.
- **[DETAIL] S-25:** `--over-limit` when no limit blocks is refused with a notice (nothing to lift). When only the 2N cap blocks and fewer than N lanes run, the exception admits the lane without parking one.

## Spec review round 3 — MAJOR and MINOR rows settled for the final draft (orchestrator, 2026-12-07)

The three readings that change the spec (S-26, S-27, S-34) go to the maintainer.

- **[DETAIL] S-28:** a session is a non-first writing session when the session-start hook has registered another writing session in the same repository (the marker it already writes); `new_change.py` reads that marker. A bead is writable by the invoker when no other actor holds its claim. The claim is written under the session's actor name.
- **[DETAIL] S-29:** a non-first session that ends with an idle lane writes its handover comment naming the lane; the first writer's next stale check lists it and the first writer parks it.
- **[DETAIL] S-30:** `--park` on a bead without a `branch:` note parks it with the note "no branch recorded". `--resume` on such a bead takes `--branch <name>`, or the branch of the change folder whose header names the bead; with neither it refuses and says which is missing.
- **[DETAIL] S-31:** `new_change.py` commits the new change folder and the regenerated index ("docs(<name>): open the change") and then pushes the branch.
- **[DETAIL] S-32:** parking and exception notes start with a fixed line: `parked: <UTC> branch: <name> reason: <text>` and `over-limit: <UTC> reason: <text>`. The handover lists open beads labelled `parked` and the exceptions of the last seven days.
- **[DETAIL] S-33:** the stale check reads the live tracker through `bd` when present, otherwise the bead export with the notice that it may lag (as for the limit).

## Q-2 · S-26: does removing the parked label count as part of a second session's claim

asked: 2026-12-06
answer: "A — maintainer answered on 2026-12-07 06:30 UTC (chat): removing the parked label counts as part of a second session's claim (one write); a second session may resume a parked lane."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review row S-26 of `stale-claims` — resuming a parked lane from a second session.
  Intention: a non-first session writes only its claim (S-21); resuming a parked lane also removes the `parked` label, a second write.
  Today: a parked lane is an open bead with the label `parked` (S-14); nothing resumes it.
  Repository change: `scripts/new_change.py --resume` removes the label in the same write as the claim note.
  Architecture change: none.

In the context of a second session resuming a parked lane, facing a one-write rule for non-first sessions, we decided that removing the parked label is part of the claim write, to let a second session resume a parked lane, accepting one more field in that write — 2026-12-07

## Q-3 · S-27: does a resumed lane's age count from its latest claim

asked: 2026-12-06
answer: "Yes — maintainer answered on 2026-12-07 12:25 UTC (chat): a resumed lane's age counts from its latest claim (the newest in_progress_since line); older claim lines stay as history."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review row S-27 of `stale-claims` — the age of a resumed bead.
  Intention: a resumed lane must not be flagged stale at once because of its first claim's date.
  Today: the claim note carries `in_progress_since` (S-16); a resumed bead may carry several such lines.
  Repository change: the stale check reads the newest `in_progress_since` line.
  Architecture change: none.

In the context of beads resumed after parking, facing several claim lines in one bead, we decided that the age counts from the newest `in_progress_since` line and older lines stay as history, to flag only lanes idle since their latest claim, accepting that history is read but not counted — 2026-12-07

## Q-4 · S-34: is a recorded branch missing on origin a stale claim at once

asked: 2026-12-06
answer: "C — maintainer answered on 2026-12-07 12:39 UTC (chat): a recorded branch missing on origin is reported at once as its own finding ('branch missing on origin'), not as a stale claim: the lane keeps its slot and is not parked (protects local-only work, coding-harness-fbv8). Accepted downside: a second finding type in the stale check."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review row S-34 of `stale-claims` — a claim whose branch is not on origin.
  Intention: S-15 reports a missing branch at once; it was open whether that also counts as a stale claim and parks the lane.
  Today: no check; work may live only in a local worktree.
  Repository change: the stale check reports "branch missing on origin" as a separate finding; it does not count toward stale claims or park the lane.
  Architecture change: none.

In the context of claims whose recorded branch is not on origin, facing the risk of parking a lane whose work is only local, we decided that a missing branch is its own finding and the lane keeps its slot, to protect local-only work, accepting a second finding type in the stale check — 2026-12-07

## Review loop round 1 — decisions by the orchestrator (2026-12-08)

Of 24 rows: 16 taken, four duplicates (L1-7 of L1-12, L1-8 of L1-13, L1-16 of L1-2, L1-17 of L1-9), four not taken (count corrected on 2026-12-08; the first version said 15 and five):

- **[DETAIL] L1-10:** `--over-limit` without `tools/bd` refuses: the exception must be recorded in the tracker, and nothing can be recorded without it.
- **[DETAIL] L1-11:** a failed tracker read lets the stale report run marked incomplete, while opening, parking and resuming refuse: a limit that cannot be counted must not admit a lane.
- **L1-22 — accepted limit:** the repeated `git fetch` costs time, not correctness; named in the pull request.
- **L1-23 — decided by the maintainer (Q-4, S-34 C):** a branch missing on origin is its own finding and the lane keeps its slot.

The taken rows include both BLOCKERs: the tracker is read through `scripts/bead_render.py` only (L1-12, ADR 0004), and every count rests on the record shape `tools/bd export` really writes, proven against a real export instead of the fixture's own shape (L1-13). L1-20: `harness-limits.yaml` travels as a skeleton each repository fills, not as an unchanged mechanism file (maintainer, 2026-12-06, coding-harness-coaa). L1-21: the remote and its default branch are read, not fixed as `origin/main` — the kit runs in other repositories (direction of 2026-12-07).

## Repair of round 1 — state after the hand acceptance (orchestrator, 2026-12-08)

Fifteen of the sixteen taken rows are fixed in b054f8e7e, each with its test named in the loop record; the full `make verify` on that head is green (job 7a6046, 1,636 s). **L1-9 is open:** no tracker write carries `--if-assignee` yet, and parking checks neither the assignee nor a running job. The runner left it as a hand step because its fix amends `docs/adr/0005-workers-claim-their-own-bead.md`, a held path: the code change and the ADR amendment go together in a decision pull request the maintainer merges. Round 2 of the loop starts after it.

