---
title: "Session handover — 2026-12-08 afternoon: night run 2026-12-07-a, interim before a restart (run extended to 2026-12-09 15:00 CET)"
category: handover
created: 2026-12-08
updated: 2026-12-08
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Fable 5.2, 2026-12-08"
tags: [handover, night-run, lanes, kit, model-registry]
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

Night run `2026-12-07-a` (state: `~/.local/state/coding-harness/night/2026-12-07-a/`) continues. The
maintainer extended it on 2026-12-08 to **Wednesday 2026-12-09, 15:00 CET**, and decided that this
session ends at 15:00 CET on 2026-12-08 and the run restarts in a fresh session through `night.py`
(asks become denies, so no command waits hours for an approval). Detached jobs keep running across
the restart; lane state is in `lanes.txt`, one line per wake in `lane-watch.log`, task state in
Beads.

The maintainer answered ten questions in chat on 2026-12-08 (table below). The two that shape the
schedule: the kit travels **complete, with the runner, in one change**, and **scope goes before the
date** — the proof in `lakeswitch-ai` may start after 2026-12-21.

**Stall, not counted as service:** 2026-12-08 03:14 to 11:54 CET (8 h 40 min). Read from the session
transcript: a compound check command waited for an approval before it started. No usage limit is
recorded for that span. The morning handover's first guess is withdrawn in its addendum.

## Next step

The new session reads `lanes.txt` and `lane-watch.log`, re-arms the 30-minute wake and a keep-awake,
and serves the jobs listed under "Running at the hand-over". Order of the runner work stays: model
registry (now two slices), then isolated attempts (`coding-harness-s9r`), then runner modules
(`coding-harness-vg9`).

## Needed from the maintainer

1. **Set the goal again in the new session** — the text is in the chat of 2026-12-08 (run until
   2026-12-09 15:00 CET; handovers 2026-12-09 11:00 and 15:00 CET).
2. **Merge** (CI read at 14:12 CET):
   - PR #520 — kit probe hands its interpreter down (bead `coding-harness-f921`); phase 6 clean;
     CI green.
   - PR #521 — cloud setup installs and keeps Python 3.12 only (bead `coding-harness-uxx`); CI red
     on one timing test the change does not touch
     (`test_a_terminated_runner_kills_its_running_programs`, 1 failed, 8,578 passed); the failed
     job was re-run at 14:13 CET, result not read. It
     holds one decision: the orchestrator rejected phase-6 row P6-4 (keep an environment built with
     copied executables), because keeping it would run a file inside the checkout, which the fixed
     row P6-3 forbids. Comment in the PR to weigh it the other way.
   - PR #518 — archive of 39 closed change folders; its CI failure (three tests read archived
     folders at the active path) is fixed in `b4f49ef31`; CI green.
   - PR #519 — the morning handover with its addendum; CI green.
3. **Bead `coding-harness-b46l`** (runner loses the stop report of an implement attempt): P2 because
   of the cap of ten P1 beads. Raise it if it should jump the queue; it cost the model-registry lane
   most of two days.
4. **Decisions the orchestrator took as details and that deserve a look** (all in the named
   `decisions.md`, all changeable there):
   - kit, round 3: S-50 (the probe passes the working tree to install as an unreferenced commit),
     S-53 (a pending file is resolved by removing its `.kit-incoming` companion), S-54 (a locally
     edited file the new kit deletes);
   - kit, round 2: S-40 (which files are the project's declarations under `monotrope/config/` —
     the existing file names are kept: `gates.yaml`, `model-registry.yaml`, `model-endpoints.yaml`,
     `harness-limits.yaml`, `research-swarm-limits.yaml`, `provenance.yaml`);
   - model registry: the re-slice into two changes (below);
   - ADR numbers: 0027 model registry, 0028 kit, 0029 night launcher — three changes had claimed
     0027.
5. **Night launcher, seven grouped questions M1–M7** (bead `coding-harness-a6ns.5`, notes of
   2026-12-08, each with a recommendation): whether this change builds the watchdog, the fields of
   the host admission file, the writable places when one session serves several lanes, the start
   forms, Pi's guard, whether a night session may edit the admission file and the profile, and
   where the two files live before the kit layout exists.
6. **Still parked with grouped questions in bead notes** (unchanged since the morning handover):
   `coding-harness-s3kf` T1–T6, `coding-harness-har2` H1–H4, `coding-harness-vg9` M1–M5,
   `coding-harness-vxe6` (commit-identity window), `coding-harness-a6ns.7` (protecting launcher and
   hook files — a security question, new today), and the worktree list of the morning handover.
7. **Terms readings run out:** eleven Go models in `model-endpoints.yaml` carry
   `valid_until: 2026-12-14` (read on branch `feat/model-registry-core`, 2026-12-08).

## The maintainer's answers of 2026-12-08

| # | Topic | Answer | Recorded as |
|---|---|---|---|
| 1 | What update does inside the kit folder | three-way merge, never replace | kit-into-instance Q-19 |
| 2 | Folder layout | one folder `monotrope/` with `kit/` (kit-owned), `config/` (project's declarations), `work/` (project's changes, decisions, ADRs, handovers) | Q-20 |
| 3 | The runner | travels in the kit change, not in a follow-up | Q-21 |
| 4 | This repository | moves to the same layout in the kit change, as its last and separate pull request | Q-22 |
| 5 | Model registry | fourth spec-review round authorized | model-registry-core Q-46 |
| 6 | Cheap first spec round | starts beside the model registry; fourth round authorized | flash-spec-round Q-12 |
| 7 | Hosts at night | build for all five, enable a host only with its recorded proof | night-launcher Q-15 |
| 8 | Sandbox | one night profile for all hosts; sandbox mandatory where a host has one; "test Claude soon" | Q-16, bead `coding-harness-a6ns.6` (P1) |
| 9 | Watchdog | one host-neutral watchdog in the repository | Q-17 |
| 10 | Date or scope | scope goes before 2026-12-21 | kit-into-instance Q-23 |

Also on 2026-12-08: allow rules for the plain wake-check commands in this checkout's
`.claude/settings.local.json` ("and it must carry over to other harnesses" — recorded as a
requirement in beads `coding-harness-oswk` and `coding-harness-a6ns.5`: the central rule list knows
deny and ask today, no allow).

## Lanes

| Lane | Bead | State at 14:15 CET | Next |
|---|---|---|---|
| model-registry-admission | `coding-harness-wq1m` | First slice of the model registry, opened today. Draft accepted by hand (20 criteria, appetite 16 h); the two superseded folders are archived on the branch; spec-review round 1 job `1f0f9d` running. | settle rows, at most three rounds, implement |
| model-registry-routes | `coding-harness-psfl` | Second slice; bead only, no folder yet. P2 because of the P1 cap. | open after the first slice's spec stands |
| kit-into-instance | `coding-harness-2uk` | Three spec-review rounds done (23, 17, 14 rows), all settled; plan card in the bead notes (appetite 40 h). | implement **waits** for both registry slices to merge |
| flash-spec-round | `coding-harness-1ajx` | Implemented and committed (`80d0f496b`, Codex, second attempt); review-loop round 1 job `4a04d9` running. | decide rows, repair, phase 6; the declaration goes to the registry's reserved place |
| night-launcher | `coding-harness-a6ns.5` | Q-15, Q-16, Q-17 recorded; round 2 of the spec review opened 14 rows, three of them BLOCKER, because the redraft had not turned the three answers into criteria. | **parked** for M1–M7; then redraft and round 3 |
| stale-claims | `coding-harness-3npe` | 15 of 16 taken rows fixed (`b054f8e7e`), `make verify` green (job `7a6046`, 1,636 s). | **L1-9 by hand**: tracker writes with `--if-assignee` plus an amendment of ADR 0005 (held path, decision PR); then loop round 2 |
| review-fewer-rounds | `coding-harness-3rtn` | The four tests the merge of main broke are fixed (`0e6e43d69`). Repair of P6-1 failed a fourth time; attempt saved as `3rtn-repair-attempt-3.patch`. | a design question first (bead notes): do the legacy ladder's guarantees move to the declared policy or go with the ladder |
| night-allow-list | `coding-harness-oswk` | Row L2-2 repaired with the maintainer's git subcommand list (Codex, first attempt); phase-6 review job `5b835a` running. | decide rows, PR |
| advance-verb | `coding-harness-z40g` | The maintainer's answer of 2026-12-06 recorded as Q-29; criterion 8 and plan step 6 revised; F-3 repaired (Codex, first attempt); phase-6 review job `4f8ca9` running. | decide rows, PR |
| runner-caller-profile | `coding-harness-m77s` | The measurement the maintainer asked for is done (below); round 1 decided (8 taken, 4 duplicates); the third repair attempt accepted by hand (`84c24bd03`); full `make verify` job `684875` running. | row statuses, loop round 2, phase 6 |
| kit-probe-red-cases | `coding-harness-f921` | PR #520, CI green | merge |
| cloud-env-python-312 | `coding-harness-uxx` | PR #521, CI re-running | merge |

**Runner caller profile, measured 2026-12-08** (Claude Code 2.1.336, Haiku 5.5): the runner's three
Claude calls already carry `--restricted --safe-mode --strict-mcp-config`. With them, a call on a
logged-in profile succeeds, starts no hook and has no instruction file in its context; without them
the `SessionStart` hook runs and the model quotes the personal instructions. The maintainer's option
B (login only) holds as the code stands. Not measured: an instruction file inside the profile
directory itself, and settings keys other than hooks. Details:
`plans/changes/runner-caller-profile/research.md` on `feat/runner-caller-profile`.

## Running at the hand-over

Read the truth with `python3.12 scripts/jobs.py list`; logs under
`~/.local/state/coding-harness/jobs/<id>.log`.

| Job | What | Then |
|---|---|---|
| `20261208T124055Z-4a04d9` | review-loop round 1 of `flash-spec-round` | decide the rows in the loop record, `repair` |
| `20261208T131059Z-1f0f9d` | spec-review round 1 of `model-registry-admission` | settle rows in `decisions.md`, redraft, round 2 |
| `20261208T130820Z-5b835a` | phase-6 review of `night-allow-list` | decide rows; a clean verdict means PR |
| `20261208T130821Z-4f8ca9` | phase-6 review of `advance-verb` | decide rows; a clean verdict means PR |
| `20261208T125554Z-684875` | `make verify` on `runner-caller-profile` | set the eight taken rows to `fixed` with their tests; correct the status of L1-1 (a relative value stays resolved against the startup directory, as the spec says; the existence check covers the hazard) |

State of 14:15 CET. Anything that changed until 15:00 CET stands in `lane-watch.log`.

## What this session learned — rules for the next one

1. **No draft after the third spec-review round.** The runner then admits `[DETAIL]` lines in the
   spec's "Open decisions" section and no other change of the body; every version since the review
   counts, so restoring the body does not help. A draft after round three costs a fourth round the
   maintainer must authorize. This happened twice today (model registry, cheap spec round).
2. **A detail line answers only a row whose Severity cell is exactly `MINOR` or `[AMBIGUITY]`.** A
   MAJOR row is settled in `decisions.md` and `plan.md`; a detail line for it would make the review
   stale with no round left.
3. **A carried-over record headed "Fourth spec-review round" releases a round in the new folder.**
   When a change is re-sliced, reword that heading in the copy (done in `model-registry-admission`).
4. **An implement attempt that ends in a minute or two with "no work done" has written a stop
   report the runner throws away** (bead `coding-harness-b46l`). Read it before anything else:
   create a throwaway worktree at the branch head, give it a real `.venv/` directory with links
   into the lane's environment, and run the wrapper
   `repro_any.py <worktree> <out-dir> <change>` (a copy is in the run state directory); it wraps
   `stage2.run_work_model` and keeps prompt and answer. Both stop reports of today are saved in the
   run state directory.
5. **Held inputs come first and completely.** The first stop report of today named registry entries
   that earlier details had promised before the attempt and the orchestrator had not written.
6. **Wake checks are plain commands:** `python3.12 scripts/jobs.py list` alone, `tail -n 3` on one
   job log, Read for `lanes.txt`. No loops, no command substitution.
7. **`make verify` through the job launcher:** start it as `env -u HARNESS_JOB_RECORD make verify`;
   otherwise three timing tests fail on the leaked variable (bead `coding-harness-mm7c`).
8. **A re-sliced change's old folders are archived on the new branch** as
   `plans/changes/archive/<date>-<name>`: as active folders they claim the same ADR as the new
   change, which the interview-minimums gate refuses in one diff; in an archived plan every
   unwritten ledger entry must become a "not a test" entry. No document states this rule yet.
9. **A draft that the runner rejects for "more than one new ADR file"** on a branch that already
   carries an ADR draft: the change amends that ADR and writes no second one; leftovers of earlier
   attempts of the same job stay in the tree and must be removed by hand.
10. **Before every commit in a worktree:** `.venv/bin/python scripts/check_frontmatter_current.py
   --stamp`, and prefix the commit with `PATH=$PWD/.venv/bin:$PATH` (bead `coding-harness-trgp`).

## Model registry — why it is two changes now

`model-registry-core` (the first re-slice of `one-model-registry`) used its four spec-review rounds.
Its implement step then stopped three times without a change. The captured answers: first, the
held registry lacked the `stage1` route set, the reviewer and probe limits and the spike paths
(added in `914ce6392`, values read from the code); second, with the inputs complete, the model
judged the part too large for one attempt that edits files and runs nothing — every call path of
`scripts/stage2.py` and four modules, nineteen ledger tests, 214 old route names in 15 test files,
over 800 changed lines by its own estimate. The maintainer's rule Q-44 already splits at 800 lines,
but the runner rejects an attempt that lacks any ledger test, so the first of two pull requests
could not be built inside one folder.

- `model-registry-admission` (bead `coding-harness-wq1m`, branch `feat/model-registry-admission`,
  started from `feat/model-registry-core` so the held inputs travel): registry reader and
  validation, the one shared admission decision, the readers of the endpoint list's purpose
  subgroups. No verb changes its route. A test states that the registry's values equal the runner's
  constants.
- `model-registry-routes` (bead `coding-harness-psfl`): every verb and swarm role takes route,
  limits and fallbacks from the registry.
- Part 2 (`coding-harness-1nuy`) and the kit (`coding-harness-2uk`) depend on both.

Held-file edits on these branches, for the maintainer's merge: `model-registry.yaml` (new),
`model-endpoints.yaml` (each Go model carries its purposes; additive), `provenance.yaml` (the
registry is human-decided). On `feat/review-fewer-rounds-2`: the review-loop pools lose the eight Go
models main's catalog had dropped.

## Date estimate for the kit proof (2026-12-08; an estimate, not a measurement)

Before the re-slice of 2026-12-08: model registry to its merge 2 to 3 working days, kit with runner 5 to 7.
The re-slice adds a second spec and review cycle for the registry: 3 to 5 working days for both
slices now. Kit proof in `lakeswitch-ai` therefore not before about 2026-12-22 to 2026-12-28, with
the holidays in between. The maintainer's rule is scope before date.

## New beads of 2026-12-08

- `coding-harness-a6ns.6` (P1) — test Claude Code's own sandbox in an unattended run.
- `coding-harness-a6ns.7` (P2) — protect launcher and hook files against edits by an agent.
- `coding-harness-b46l` (P2) — the runner loses the stop report of an implement attempt.
- `coding-harness-psfl` (P2) — model registry, second slice.

Eleven P1 beads at 14:15 CET; the cap is ten. `coding-harness-f921` closes with PR #520.

## Worktrees of this session that hold no work

`scratchpad/repro-mrc` (branch `tmp/repro-mrc`) is the orchestrator's diagnostic copy for the stop
reports; it holds runner records only and was not removed, because no worktree is removed without
the maintainer's word. The scratchpad lies under the system's temporary directory.
