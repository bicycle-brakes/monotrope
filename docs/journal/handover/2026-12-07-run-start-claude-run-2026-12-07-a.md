---
title: "Session handover — 2026-12-07 afternoon: night run 2026-12-07-a starts (24 h, until 2026-12-08 14:07 CET)"
category: handover
created: 2026-12-07
updated: 2026-12-08
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Opus 5.5, 2026-12-07"
tags: [handover, night-run, lanes]
target_ref: fe48e78bb
status: pending
session: "claude-code/session_01Jh36RFqaSx8CqRLqJT11p3"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

Night run `2026-12-07-a` started on 2026-12-07 at 14:07 CET and runs 24 hours,
until 2026-12-08 14:07 CET (maintainer, 2026-12-07). It follows run
`2026-12-04-a` (handover `2026-12-07-night-end-claude-run-2026-12-04-a.md`,
PR #515). The maintainer chose three lanes: `coding-harness-0yui`,
`coding-harness-wq1m` and `coding-harness-3npe`.

## Next step

At each wake: read `lanes.txt`, check the three runner jobs with
`python3.12 scripts/jobs.py list`, and serve the next authorised action of each
lane.

## Run state

- Run id `2026-12-07-a`; state directory
  `~/.local/state/coding-harness/night/2026-12-07-a/` (`lanes.txt`, `busy/`,
  `lane-watch.log`).
- Orchestrator: Claude Code (Opus 5.5) in tmux `claude-bddh-coding-harness`,
  permission mode auto (not `night.py`). This session is the only tracker writer.
- Wake: a harness background job `sleep 1800`, re-armed at every wake.
  Keep-awake: a harness background job `caffeinate -i -t 86400`. Handles are in
  `lanes.txt`.

## Lanes at the start

| Lane | Bead | Started | Next authorised action |
|---|---|---|---|
| research-synthesis | `coding-harness-0yui` (bounded) | runner `repair` for phase-6 row P6-R1 (job `20261207T130840Z-98c06c`) | red/green test, verify, phase-6 re-check, enqueue #510 |
| stale-claims | `coding-harness-3npe` (bounded) | answers S-26 A, S-27 yes, S-34 C recorded in `decisions.md` (`75e9f8fe7`); runner `draft` (job `20261207T130752Z-e8dfdf`) | spec review, implement, review loop, phase 6, pull request |
| one-model-registry | `coding-harness-wq1m` (architectural) | answers S-26 A, S-27 A, S-28 A (revised) recorded in `decisions.md`; runner `draft` (job `20261207T130817Z-12ea12`) | spec review, then the plan card, which waits for the maintainer's veto |

Side item: #512 (`minor-rows-do-not-hold`) fell out of the merge queue on a
`plans/INDEX.md` conflict after #511 merged; main was merged in with
`scripts/pr_sync.py merge-main` (`5f1f36439`) and pushed; it is enqueued once CI
is green. #513 and #514 stand in the merge queue (13:08 UTC); #516 waits for CI.

Queue when a lane frees (priority order): `coding-harness-har2` (pulled forward),
`coding-harness-n387`, `coding-harness-s9r`, `coding-harness-fbv8`.

## Needed from the maintainer

- P1 count: 12 non-epic P1 beads at 2026-12-07 13:10 UTC
  (`tools/bd list --priority 1`), above the cap of 10 in AGENTS.md. The
  maintainer allowed 12 on 2026-12-07 ("Ich erlaube 12") as a one-time
  exception ("12 nur jetzt"): the cap in AGENTS.md stays 10; no new bead enters
  P1 until the count is back at 10.
- #510 merges after the P6-R1 repair (maintainer, 2026-12-07); the maintainer
  merges decision pull requests.
