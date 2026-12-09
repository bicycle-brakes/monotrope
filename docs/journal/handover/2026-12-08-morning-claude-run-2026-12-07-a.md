---
title: "Session handover — 2026-12-08 morning: night run 2026-12-07-a, interim (written 11:55 CET, due 11:00)"
category: handover
created: 2026-12-08
updated: 2026-12-08
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Opus 5.5 and Fable 5.2, 2026-12-08"
tags: [handover, night-run, lanes, kit]
target_ref: 5f77cde8f
status: pending
session: "claude-code/session_01Jh36RFqaSx8CqRLqJT11p3"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

Night run `2026-12-07-a` (state: `~/.local/state/coding-harness/night/2026-12-07-a/`) runs until
2026-12-08 15:00 CET. The maintainer set the direction on 2026-12-07: the kit is used in
`lakeswitch-ai` by 2026-12-21 as the proof, then released as a product, and the learnings go into
data engineering (beads `coding-harness-04fj.1` proof, `coding-harness-04fj.2` transfer). Every lane
that can move without the maintainer has moved; the lanes that need the maintainer are parked with
their questions in bead notes.

**Gap:** no orchestrator activity from about 2026-12-08 02:50 to 11:54 CET (about 9 hours). The
machine stayed awake (`caffeinate` active); the wake notice arrived only at 11:54. Cause not
measured — most likely the Claude usage limit or a stalled session. Not counted as service. This
handover was due at 11:00 and is late for that reason.

## Next step

Answer the questions below one at a time, in this order; each unblocks a lane. Then the orchestrator
redrafts and brings the plan cards.

## Needed from the maintainer

1. **Kit, four questions** (bead `coding-harness-2uk`, notes of 2026-12-08; recommendations there):
   K14 update inside `monotrope/` merges or replaces; K15 where the project's gate list lives;
   K16 what the reference folder layout contains; K17 whether the runner travels in this change or in
   a follow-up right after the model registry.
2. **Plan card, the cheap first spec round** (bead `coding-harness-1ajx`, notes): veto or start.
3. **Grouped research questions, parked lanes:** `coding-harness-s3kf` T1–T6 (tests per changed
   module), `coding-harness-har2` H1–H4 (scoped phase-6 re-check), `coding-harness-vg9` M1–M5
   (runner modules). Each with a recommendation in its bead notes.
4. **Rule-set fix, `coding-harness-vxe6`:** the commit-identity check (RB-P4) reads every commit
   after its anchor on a branch, including commits made before the anchor on long-lived branches;
   every older branch that touched a decision path fails `make verify`. A decision pull request.
5. **Merge when green:** PR #518 (archive 39 finished change folders) — its CI is red; cause not yet
   read (only report-only lint lines were seen). The orchestrator looks next.
6. **The worktree list** below: which of the 13 + 18 + 52 to rescue, continue or let go. Nothing is
   removed without the maintainer's word.

## Lanes

| Lane | Bead | State at 11:55 CET |
|---|---|---|
| kit-into-instance | `coding-harness-2uk` (P1, lead) | all 93 research items closed by answers Q-1..Q-18; draft and spec-review round 1 done (23 rows, 19 settled as details); waits for K14–K17 |
| model-registry-core | `coding-harness-wq1m` (P1) | re-sliced from one-model-registry (four spec rounds there); 45 answers carried over; round 3 (the last) returned 4 rows, to settle; then the plan card |
| flash-spec-round | `coding-harness-1ajx` | final draft after round 3 committed; plan card waits for the veto |
| night-launcher | `coding-harness-a6ns.5` | N1–N9 recorded with 79 research items; draft committed; spec-review round 1 started 11:54 |
| review-fewer-rounds | `coding-harness-3rtn` (P1, carries fctf) | main merged by hand (7 hunks, 527 review-loop tests green); moved to `feat/review-fewer-rounds-2` as one commit (see vxe6); P6-1 repair failed at 02:55 CET, cause to read |
| kit-probe-red-cases | `coding-harness-f921` (P1) | fix implemented (the probe hands its interpreter down; base red, head green, measured); phase 6 found two record gaps; the complete measurement at the head ran — to be recorded, then the re-check |
| cloud-env-python-312 | `coding-harness-uxx` | implemented and hand-finished (tests moved to `tests/test_cloud_env.py`, which stays home); phase 6: 3 rows taken; repair failed at 03:04 CET, cause to read |
| affected-tests-only | `coding-harness-s3kf` (P1) | research done; parked for T1–T6 |
| review-scoped-recheck | `coding-harness-har2` | research done; parked for H1–H4 |
| runner-modules | `coding-harness-vg9` (P1) | research done; parked for M1–M5; starts after wq1m and s9r |
| stale-claims | `coding-harness-3npe` | 24 loop rows of round 1 not yet triaged |
| test-suite-speed | `coding-harness-dca4` | closed: superseded by s3kf and `coding-harness-bxxt.24` |

## Decisions recorded on 2026-12-07/08 (all in bead notes and decisions.md)

- Direction: kit proof in lakeswitch-ai by 2026-12-21, then product, then data engineering.
- Kit (kit-into-instance Q-1..Q-18): the target owns its gates and responsibilities; one manifest, the
  export manifest goes; `scripts/harness.py kit install`; update with a three-way merge now; one
  verification contract (the kit-format gate list, no special case for one project); the kit lives in
  its own visible folder `monotrope/`; the model registry lands before the runner travels; a small
  start test travels; class architectural with an ADR; Pi travels; install downloads nothing.
- Model registry (Q-37..Q-45): a recognized limit skips the endpoint; one central admission list with
  purposes as subgroups; the registry governs limits; measured limit patterns; 800-line rule per part.
- Cheap spec round (1ajx Q-9..Q-11): one OpenCode Go model in four roles plus one free pass, model and
  roles central; the orchestrator settles its ambiguities; once per change.
- Principles stated by the maintainer: no special cases for one project; central solutions; the
  mechanics travel and each repository chooses its models; reviews across model families are the core.
- P1 (10 beads): 2uk, wq1m, vg9, 04fj.1, f921, s3kf, 3ar, fctf, 3rtn, s9r.
- Runner order: wq1m, then s9r, then vg9. Verification time: s3kf, then `coding-harness-bxxt.24`.

## The kit folder monotrope/ — measured rebuild and schedule

Static count (file list from the kit manifest at `122dfd932`, contents at `origin/main` `5f77cde8f`):
145 files (129 travelling plus 17 runner modules) hold 3,011 references to repository paths, 2,107 in
code, in 76 code files; 25 scripts derive the root from their own location. Kit-owned paths keep
working when the kit tree is mirrored under `monotrope/`; the project-root accesses (git, AGENTS.md,
the gate list, the model declarations, `.claude/`) need a second root.
**Estimate, not a measurement:** about 8–10 working days for the kit folder, install with update and
the model registry first. The proof date 2026-12-21 holds only if the registry and the kit run in
parallel lanes from 2026-12-09 and the K14–K17 answers come today.

## Worktrees (measured 2026-12-08, 100 besides the main checkout)

| Group | Count | Recommendation |
|---|---:|---|
| tonight's lanes | 17 | keep |
| bead closed, commits not on main | 13 | decide one by one: rescue content or let go |
| drafts only under `plans/`, bead open | 52 | rescue the content into the bead where the branch is too old |
| code, bead open | 18 | decide one by one |

The full list with bead, distance to main and last commit is in the run state
(`worktree-safety/worktrees-for-handover.md`); uncommitted changes of 16 worktrees are saved there as
patches. Every branch is on origin.

## New beads of this run

`coding-harness-04fj.1` (the proof), `coding-harness-04fj.2` (learnings into data engineering),
`coding-harness-1nuy` (model registry part 2), `coding-harness-mwzv.7` (small changes: one spec-review
round), `coding-harness-bxxt.24` (fewer child processes per runner call), `coding-harness-vxe6`
(RB-P4 window), `coding-harness-trgp` (the commit hook stamps under the first python3 on PATH and
silently skips — five jobs failed on stale stamps until the orchestrator stamped by hand).

## Findings per model, main (`make findings-per-model REV=origin/main`, cut-off `5f77cde8f`)

| Model | Raised | Defects accepted | Questions settled | Rejected |
|---|---:|---:|---:|---:|
| cat-jam-free | 3 | 3 | 0 | 0 |
| deepseek-v4-pro | 19 | 18 | 0 | 1 |
| deepseek-v4.1-flash | 487 | 476 | 0 | 11 |
| glm-5.2 | 8 | 8 | 0 | 0 |
| glm-5.3 | 75 | 70 | 0 | 5 |
| glm-5.3-flash | 244 | 238 | 0 | 6 |
| gpt-6.1-sol | 384 | 364 | 0 | 7 |
| gpt-6.1-terra | 167 | 145 | 0 | 19 |
| hy3 | 81 | 70 | 0 | 11 |
| hy4-flash-free | 32 | 28 | 0 | 4 |
| hy4-preview | 86 | 81 | 0 | 5 |
| kimi-k2.7-code | 20 | 19 | 0 | 1 |
| kimi-k3 | 14 | 14 | 0 | 0 |
| longcat-2.0 | 74 | 71 | 0 | 3 |
| longcat-2.5-free | 13 | 11 | 0 | 2 |
| longcat-2.5-preview-free | 1 | 1 | 0 | 0 |
| mimo-v2.5 | 41 | 40 | 0 | 1 |
| mimo-v2.6-flash | 321 | 313 | 0 | 8 |
| mimo-v2.6-pro | 168 | 155 | 0 | 13 |
| minimax-m3 | 20 | 20 | 0 | 0 |
| minimax-m3.1-flash | 39 | 37 | 0 | 2 |
| qwen3.7-plus | 34 | 25 | 0 | 9 |
| qwen3.8-flash | 270 | 255 | 0 | 15 |
| step-5-preview | 10 | 10 | 0 | 0 |
| unattributed | 111 | 108 | 0 | 3 |

No unmerged change branch of this run has released phase-6 rows yet; their per-branch tables follow in the final handover.

## Addendum — 2026-12-08 12:10 CET: the gap's cause, read from the session transcript

The gap above is corrected in time and cause. The session stood still from 03:14 to 11:54 CET
(02:14Z to 10:54Z, 8 h 40 min). At the 03:14 wake the orchestrator sent one compound read-only
check (a job listing piped through awk, with a loop over the job logs); the command's own output
begins with `10:54Z`, so it did not start until then — it waited before starting. The transcript
holds no usage-limit or error record for that span. Conclusion, not directly measured: the
permission mode (auto, not `night.py`) held the command for an approval nobody could give until
the maintainer returned. "Most likely the Claude usage limit" above was a guess and is withdrawn.

Done since (maintainer, 2026-12-08: "Ja, und das muss auch auf andere harnesse übertragbar sein"):
allow rules for the plain wake check in this checkout's `.claude/settings.local.json`, and wake
checks are sent as plain commands without loops. The lasting form — a wake check every harness may
run from the one central rule list — is recorded as a requirement in beads `coding-harness-oswk`
(night allow list) and `coding-harness-a6ns.5` (one night launcher).
