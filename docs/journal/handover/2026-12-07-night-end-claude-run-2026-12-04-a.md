---
title: "Session handover — 2026-12-07 noon: end of Claude Code night run 2026-12-04-a"
category: handover
created: 2026-12-07
updated: 2026-12-07
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Opus 5.5, 2026-12-07"
tags: [handover, night-run, lanes]
target_ref: fdfd0c697
status: pending
session: "claude-code/claude-bddh-coding-harness"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

Night run `2026-12-04-a` ends at 14:00 CET on Monday 2026-12-07 (extended by the
maintainer on 2026-12-06). No job runs. Every lane that could move without the
maintainer stands at a pull request. Merged since the last handover: #500, #502,
#503, #504, #505, #506, #507, #508 and #509. Five pull requests wait for the
maintainer (below). The run stood still three times: the Claude usage limit
(2026-12-07 00:55 to 03:08 CET), 05:09 to 07:03 CET (no heartbeat ran; cause not
measured, most likely the limit again), and 07:26 to 08:08 CET (the orchestrator
did not restart the job watcher after a job ended).

## Next step

Read "Needed from the maintainer" from the top: five merges, then the open answers.

## Needed from the maintainer

1. **Merge** (each green, each a decision pull request unless marked):
   - #511 `model-catalog-catch-up` (`coding-harness-xzjs`): eight unreachable Go
     models leave the declaration; five terms re-read (training from the console
     column you pasted on 2026-12-06).
   - #512 `minor-rows-do-not-hold` (`coding-harness-fyf8`): a detail answer to a
     MINOR or [AMBIGUITY] row keeps the spec review current.
   - #513 `question-frontier` (`coding-harness-e4zd`): the frontier question rule;
     **the AGENTS.md sentence in its body is yours to apply** (AGENTS.md is
     human-written).
   - #514 `codeowners-coverage` (`coding-harness-5ane.25`): RB-M7 blocks; rule set
     12.0.0.
   - #510 `research-synthesis` (`coding-harness-0yui`), **a draft**: cut at the
     doubled appetite (16 h); the open row P6-R1 went to `coding-harness-n387`.
2. **Answers**, each recorded in its bead's notes:
   - `coding-harness-3npe` (stale claims, lane `stale-claims`): S-27, does a resumed
     lane's age count from its latest claim (recommended: yes); S-34, is a recorded
     branch missing on origin a stale claim at once (recommended: yes). S-26 is
     answered (A). Then: final draft, implement.
   - `coding-harness-wq1m` (one model registry): S-26 agent frontmatter models,
     S-27 kit-probe keys with model ids, S-28 the `--seats` override (recommended:
     A each). Then: final draft. Note S-29: the draft fallback is still GLM and the
     Z.ai subscription ends 2026-12-08; this change builds a Sonnet fallback.
   - `coding-harness-a6ns.5` (one night launcher): N1 to N9.
   - Asked in chat, not yet answered: `coding-harness-x8q6` (how the nine routing
     ADRs move to Q-records), `coding-harness-gji9` (the September architecture
     overview — the orchestrator's revised recommendation is a living system map,
     generated from the repository), and whether #510 is accepted as cut.
3. `plans/changes/night-allow-list/research.md` still names a home path with the
   user name four times.

## Decisions and preferences

Recorded on 2026-12-06 and 2026-12-07 (bead notes and decisions.md records):

- Every central YAML travels into a receiving repository as a skeleton and is
  defined there (`coding-harness-coaa`).
- Model catalog changes are no beads: one source, a `catalog-sync` verb, a lean
  catalog pull request (`coding-harness-zypf`, P1); `xzjs` was the last catalog bead.
- The appetite never parks a lane: at 1x it doubles and the question goes to the
  15:00 block for information; at 2x the change is cut to a draft pull request.
- `coding-harness-har2` (phase-6 re-check scoped to the repair) is pulled forward,
  next after `stale-claims`.
- The work-in-progress limit follows the configured lane count (more than 3 at
  times); the maintainer's explicit order may exceed it once, with a reason.
- Questions are asked one at a time in chat when the maintainer asks so; no dialogs.

## Open work and blockers

| Lane | Bead | State |
|---|---|---|
| stale-claims | `coding-harness-3npe` stale claims, WIP limit (P1) | spec-review round 3 done; waits for S-27, S-34 |
| one-model-registry | `coding-harness-wq1m` | spec-review round 3 done; waits for S-26 to S-28 |
| runner-caller-profile | `coding-harness-m77s` | answer B recorded (2026-12-06); next: measure whether Claude Code separates login from settings, triage 11 MINOR rows |
| night-allow-list | `coding-harness-oswk` | answer A recorded; next: repair L2-2 with an explicit git subcommand list |
| advance-verb | `coding-harness-z40g` | answer A recorded; next: plan step 6, criterion 8, repair F-3 |
| review-fewer-rounds | `coding-harness-3rtn` | answer recorded (the `review_loop` section travels with the kit, a missing section refuses); next: kit skeleton, code to criterion 5 |
| isolated-attempts | `coding-harness-s9r` | ready since #504 merged |
| night-launcher | `coding-harness-a6ns.5` | waits for N1 to N9 |
| verify-slots | `coding-harness-42em` | 11 conflicts with main, which already admits by slots; compare before any merge |

New beads of this run worth knowing: `coding-harness-fbv8` (no begun work is lost:
push every lane commit, WIP-commit at park and session end), `coding-harness-zbqm`
(the frontmatter gate re-stamps every file a merge of main brings in),
`coding-harness-cvde` (two `test_ci` cases are red in the kit probe on main,
locally), `coding-harness-1qm5` (the owners file becomes a decision path),
`coding-harness-n387` (one shared validation for the research evidence readers),
`coding-harness-x56e` (unmerged `pi-neutral-paths` branch), and the five beads of
`coding-harness-eh3w`. On 2026-12-06 the run closed 12 beads already merged or
superseded and reset 27 stale in-progress beads to open (their branches kept).

## Working state and parallel-session boundary

- State of the run: `~/.local/state/coding-harness/night/2026-12-04-a/`
  (`lanes.txt`, `lane-watch.log`).
- Every lane branch of this run is pushed; no worktree of the run holds
  uncommitted work.
- The session in tmux `claude-bddh-coding-harness` writes the tracker until 14:00
  CET today; after that nobody does.

## Addendum — 2026-12-07 13:35 CET

- The maintainer ordered #510 to #514 merged (via a Haiku sub-agent, no
  `--admin`). #511, #512 and #513 stand in the merge queue (13:33 CET); #514
  joins once its CI is green. Re-check their state before acting on item 1 above.
- #510 was red: its branch was behind main, and the gate `finding-duplicates`
  read the deferral wording of row P6-R1 as a malformed duplicate. Main is merged
  into the branch and P6-R1 reads `open`, with a note that the follow-up bead
  `coding-harness-n387` carries it (the draft pull request lists open findings by
  the appetite rule). `make verify` on that tree was still running at 13:35 CET;
  if it is green the branch is pushed and #510 is marked ready for review.
- The maintainer allowed the orchestrator to apply the AGENTS.md sentence of #513:
  #516 carries it. It keeps the bead-notes sentence of the same bullet, which the
  #513 proposal would have dropped.
- `coding-harness-3npe` S-27 answered: yes, a resumed lane's age counts from its
  latest claim. Still open there: S-34 (a recorded branch missing on origin is a
  stale claim at once; recommended yes), asked in chat as question 4 of 10.

## Addendum — 2026-12-07 13:57 CET

**Next step for the next session:** put the P6-R1 fix into #510 before it merges
(maintainer, 2026-12-07): `read_sidecar` refuses an envelope that holds both
inline records and a sidecar reference, so runner, census and handoff gate refuse
alike, the runner before any model call; with a red/green test; then CI, then the
merge. The code of the three readers is not read yet, only the finding.

- #510: main merged, P6-R1 reads `open`, pushed at `32f1df88d` and marked ready;
  local `make verify` hit the 15-minute limit with no gate red so far.
- #516 waits for CI; a Haiku sub-agent enqueues it on the maintainer's order.
- Answers recorded in bead notes: `coding-harness-3npe` S-34 C (a missing branch
  is its own finding, the lane is not parked) — all its questions answered, next
  the final draft; `coding-harness-wq1m` S-26 A, S-27 A, S-28 A revised (`--seats`
  only for one run and only registry models with valid terms) — all answered,
  next the final draft; `coding-harness-x8q6` B (the nine routing ADRs are
  rewritten into Q-records and archived; the maintainer merges that);
  `coding-harness-gji9` A (a generated, tested system map).

## Validation

`make verify` green before the last phase-6 review of each open pull request:
#511 at `0bcedfd8c`, #512 at `618ee735e`, #513 at `eec92a2b2`, #514 at `98ae6ed38`,
#510 at `5985b7d06`. The scheduled CI drift job "Plans hygiene" on main was red on
2026-12-05 14:28 (not re-measured since).

### Findings per model

`origin/main` @ `fdfd0c697`, 2026-12-07 13:15 CET (`scripts/findings_per_model.py`):

| Model | Raised | Defects accepted | Questions settled | Rejected |
|---|---:|---:|---:|---:|
| cat-jam-free | 3 | 3 | 0 | 0 |
| deepseek-v4-pro | 19 | 18 | 0 | 1 |
| deepseek-v4.1-flash | 461 | 450 | 0 | 11 |
| glm-5.2 | 8 | 8 | 0 | 0 |
| glm-5.3 | 75 | 70 | 0 | 5 |
| glm-5.3-flash | 219 | 215 | 0 | 4 |
| gpt-6.1-sol | 384 | 364 | 0 | 7 |
| gpt-6.1-terra | 146 | 128 | 0 | 15 |
| hy3 | 81 | 70 | 0 | 11 |
| hy4-flash-free | 32 | 28 | 0 | 4 |
| hy4-preview | 86 | 81 | 0 | 5 |
| kimi-k2.7-code | 20 | 19 | 0 | 1 |
| kimi-k3 | 14 | 14 | 0 | 0 |
| longcat-2.0 | 74 | 71 | 0 | 3 |
| longcat-2.5-free | 13 | 11 | 0 | 2 |
| longcat-2.5-preview-free | 1 | 1 | 0 | 0 |
| mimo-v2.5 | 41 | 40 | 0 | 1 |
| mimo-v2.6-flash | 301 | 293 | 0 | 8 |
| mimo-v2.6-pro | 168 | 155 | 0 | 13 |
| minimax-m3 | 20 | 20 | 0 | 0 |
| minimax-m3.1-flash | 35 | 33 | 0 | 2 |
| qwen3.7-plus | 28 | 20 | 0 | 8 |
| qwen3.8-flash | 222 | 214 | 0 | 8 |
| step-5-preview | 10 | 10 | 0 | 0 |
| unattributed | 111 | 108 | 0 | 3 |

Unattributed findings: 783 rows of archived changes name no model; the script
lists them.
