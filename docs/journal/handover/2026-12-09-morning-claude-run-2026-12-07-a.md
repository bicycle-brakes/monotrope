---
title: "Session handover — 2026-12-09 morning: night run 2026-12-07-a, interim (due 11:00 CET)"
category: handover
created: 2026-12-09
updated: 2026-12-09
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Fable 5.2, 2026-12-09"
tags: [handover, night-run, lanes, model-registry]
target_ref: 368b87043
status: pending
session: "claude-code/session_01Jh36RHLiv5EWpHkzMoQvVm"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

Night run `2026-12-07-a` (state: `~/.local/state/coding-harness/night/2026-12-07-a/`, one line per
wake in `lane-watch.log`) runs until 2026-12-09 15:00 CET under the maintainer's goal: every open
P1 bead (epics aside) ends with (a) a pull request in the merge queue after a clean phase 6, (b) a
parked lane with its exact question in the bead notes, or (c) a named bead it waits on. All figures
below were read on 2026-12-09 between 09:00 and 09:20 UTC against `origin/main` `368b87043`.

One pull request is open: #523 (runner-caller-profile, bead `coding-harness-m77s`). It is **not**
in the merge queue yet (see "Open findings of the run").

**Gap:** no orchestrator activity from 2026-12-09 02:53 to 09:00 UTC (about 6 hours). The wake
timer's notice arrived only at 09:00; `caffeinate` was running. Cause not measured. Jobs that were
already started finished in that time, nothing was served. Earlier gaps of this run, as recorded:
2026-12-08 13:45–14:33 UTC, 16:48–18:19 UTC, 22:50–23:18 UTC (usage limit).

## Next step

Serve the running jobs (table below), then answer the three maintainer questions in the order given.

## Needed from the maintainer

1. **model-registry-routes** (bead `coding-harness-psfl`, second slice of the model registry):
   `implement` failed twice the same way — Sonnet wrote about 6 of the 22 tests the criterion ledger
   owes and stopped, Codex left no work. The slice is too large for one attempt. May it be narrowed
   to a first cut (closed event list, the one decision module, the reader for `on`/`count`/`label`,
   generated prose) with the rewiring of the runner's call paths as a follow-up bead? That needs the
   record `Q-<n> · Fourth spec-review round` (answer beginning `authorized`) in
   `plans/changes/model-registry-routes/decisions.md`. Recommendation: yes, narrow it.
   Waiting behind it: runner-modules (`coding-harness-vg9`), then affected-tests-only
   (`coding-harness-s3kf`).
2. **ADR 0027 travels with the first registry slice** (bead `coding-harness-wq1m`). The maintainer's
   answer Q-35 of 2026-12-07 placed ADR 0027 in part 2; orchestrator details S-3/S-4 moved it into
   part 1, and loop round 2 reported that as MAJOR (row L2-1). The ADR's status line now says which
   decisions take effect with which slice. Whether the ADR may merge with part 1 is the maintainer's
   call at merge time.
3. **night-launcher** (bead `coding-harness-a6ns.5`) stays parked until the runner change
   "further spec-review rounds" (bead `coding-harness-yv9i.6`) is merged; then it needs the record
   `Q-<n> · Further spec-review round 5` with an answer beginning `authorized`.

## Lanes, as read at 09:20 UTC

| Lane (bead) | State | Next |
| --- | --- | --- |
| runner-caller-profile (`m77s`) | PR #523 open, CI green; enqueue refused | re-check `0746e6` running; see finding 1 |
| night-allow-list (`oswk`) | re-check nine found F-1 MAJOR (a checkout root whose name ends in a space) — taken | repair `94cd03`, then `review`, PR |
| flash-spec-round (`1ajx`) | re-check found F-1 MAJOR (a fixture masks a missing shipped declaration) — taken | repair `cad83a`, then `review` |
| model-registry-admission (`wq1m`) | one commit on main (`433a8a378`) plus loop-round-2 fixes; L2-1 to L2-8 settled | loop round 3 `252f8c` |
| spec-review-further-rounds (`yv9i.6`) | three spec rounds, implement accepted (`1020bd`) | prepare-loop `ae8940`, then loop |
| identity-window-from-anchor-date (`vxe6`) | loop round 1 repaired | loop round 2 `298bb9`; later the held regelwerk §7 entry as a decision PR |
| review-scoped-recheck (`har2`) | loop round 1 repaired (`196032`) | **owed by the orchestrator before the next round:** amendments in ADR 0017, ADR 0021, `prompts/06-review.md`, `prompts/04b-review-loop.md`, ladder-next-step criterion 11 |
| model-registry-routes (`psfl`) | parked, question 1 | second partial attempt lies uncommitted in the lane worktree |
| runner-modules (`vg9`), affected-tests-only (`s3kf`) | specs final | wait, see question 1 |
| night-launcher (`a6ns.5`) | parked, question 3 | — |
| advance-verb (`z40g`) | parked until the identity fix merges | its merge `5d52f3ded` must be redone without stamps |
| review-fewer-rounds (`3rtn`) | hand repair and ADR 0030 owed | not touched since 2026-12-08 |

Open P1 beads without a lane, each with its waiting note of 2026-12-09 in the bead:
`04fj.1` and `3ar` wait on the kit (`coding-harness-2uk`, parked with four questions);
`a6ns.6` (sandbox test, measured) waits on `a6ns.9`; `a6ns.9` and `a6ns.8` wait on night-launcher;
`fctf` waits on `har2` and `3rtn`.

## Open findings of the run

1. **A clean re-check can refuse its own pull request.** The Codex re-check of
   runner-caller-profile reported no finding but marked all 22 released loop rows
   `disagree — <the fault is fixed>`; `scripts/enqueue_pr.py` refuses a PR for each such row.
   The prompt says only "agree or disagree". New bead `coding-harness-h9a7` (P2). The re-check
   runs again; nothing was edited by hand.
2. **Each re-check of a finished lane finds one new MAJOR** (night-allow-list: nine re-checks;
   flash-spec-round likewise). Not solved; review-scoped-recheck (`har2`) is the change aimed at it.
3. **After round three the admission takes one final draft or detail lines, never both.** Three
   final drafts mixed them and had to be redone (routes, affected-tests-only, runner-modules);
   first drafts are on `backup/<change>-final-draft-1-2026-12-09`.

## Orchestrator faults of this night

- **Frontmatter stamp during a merge of main** restamped about 230 foreign files in three merges.
  Redone without stamps for night-allow-list (`0ddfebcbf`) and runner-caller-profile; advance-verb
  is still owed. PR #520 was not affected (8 files, measured).
- Loop row L2-8 of model-registry-admission misread a test (the excluded model was absent as
  required); the row's record says so.

## Hand steps in held files (named orchestrator steps)

- `docs/adr/0027-one-model-registry.md`: status line per slice; the sentence on what the registry
  load checks (rows L2-1, L2-2).
- `model-endpoints.yaml`: `opencode-go.modelle` and `research_swarm.online_free` removed (earlier
  this night), three comments corrected (row L2-3).
- model-registry-admission: repair attempts accepted by hand three times, each after measuring that
  the attempt's red or refusal was not the attempt's own (commit messages name the evidence).

## Kept, not removed

- Backup branches: `backup/wq1m-before-squash-2026-12-08` and `-09`, `backup/psfl-before-rebase-2026-12-09`,
  `backup/oswk-before-remerge-2026-12-09`, `backup/m77s-before-remerge-2026-12-09`,
  `backup/<change>-final-draft-1-2026-12-09` (three).
- `~/.local/state/coding-harness/night/2026-12-07-a/routes-implement-attempt1-2026-12-09.patch`.
- Loop records with backups under `~/.local/state/coding-harness/stage2/<change>@<hash>/`.
- No worktree was removed. Scratch worktree `wq1m-head` lies in the session scratchpad (temporary).

## ADR numbers planned

0027 model registry, 0028 kit boundary, 0029 night-launcher, 0030 review-fewer-rounds,
0031 runner-modules (each takes the next free number when its pull request opens).

## Lessons for AGENTS.md (proposed, not written)

- Never run `check_frontmatter_current.py --stamp` while a merge of main is open; stamp a named
  file by hand and check `git diff --cached --name-only <main-commit> | wc -l`.
- A final draft after spec-review round three leaves existing `[DETAIL]` lines word for word and
  adds none.
- `prepare-loop` refuses on a run with history; a later round uses the run's own availability id
  (readable in the job record under `~/.local/state/coding-harness/jobs/`).
