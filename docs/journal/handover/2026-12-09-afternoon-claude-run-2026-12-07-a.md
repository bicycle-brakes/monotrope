---
title: "Session handover — 2026-12-09 afternoon: night run 2026-12-07-a, end of run (due 15:00 CET)"
category: handover
created: 2026-12-09
updated: 2026-12-09
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Fable 5.2, 2026-12-09"
tags: [handover, night-run, lanes, model-registry, review-loop]
target_ref: 41b0fb1f7
status: pending
session: "claude-code/session_01Jh36RHLiv5EWpHkzMoQvVm"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

Night run `2026-12-07-a` ends at 2026-12-09 15:00 CET (14:00 UTC). State:
`~/.local/state/coding-harness/night/2026-12-07-a/`, one line per wake in `lane-watch.log`. All
figures below were read on 2026-12-09 between 13:45 and 13:50 UTC against `origin/main`
`41b0fb1f7`. This file continues the morning handover of the same day
(`2026-12-09-morning-claude-run-2026-12-07-a.md`, merged as #524); what that file says is not
repeated here.

**The goal was not reached in full.** Three pull requests of the run merged today (#523
runner-caller-profile, #525 night-allow-list, #524 the morning handover); two more are in the
merge queue (#526, #527). Seven lanes are in work with a job running each. Two open P1 beads are
neither queued, parked nor waiting on a named bead: `coding-harness-yv9i.6` (spec review: one
further round per maintainer record) and `coding-harness-h9a7` (the meaning of the phase-6
agree/disagree mark) — both are in active work, see the lane table.

**The pattern of the day:** every whole-change phase-6 re-check drew at least one new MAJOR from
code no repair had touched (model-registry-admission, flash-spec-round, review-scoped-recheck
today; runner-caller-profile and night-allow-list before). Three beads carry the answer, see
"Decided with the maintainer today".

No gap since the morning handover: wakes at 11:43, 11:48, 12:20, 12:43, 12:49, 13:06, 13:19,
13:36 and 13:45 UTC.

## Next step

1. Serve the seven running jobs (`python3.12 scripts/jobs.py list`); the table says what follows
   each.
2. Watch #526 and #527 merge; then merge `origin/main` into the lanes that conflict — **without**
   `check_frontmatter_current.py --stamp` during the merge.
3. When review-scoped-recheck (bead `coding-harness-har2`) is merged: start
   `coding-harness-8etv`, then `coding-harness-6g4w`.

## Needed from the maintainer

1. **Muse Ember 1.1 Free** (OpenCode Go, released 2026-12-09): no terms are published — the model
   is missing from the privacy table of `https://opencode.ai/docs/go` (read 13:45 UTC). The
   endpoint's model list says `training: false`, `zdr: false`, `limited_regions: true`. No probe
   was sent: the repository's probe refuses a model without an admission record. Open question,
   asked in chat and not answered: a bead "admit Muse Ember 1.1 Free to the free swarm once its
   terms are published" — yes or no?
2. **model-registry-routes** will be a decision pull request: it edits the admission change's plan
   (criterion 20 of model-registry-admission becomes a not-a-test entry, because spec detail S-12
   removes the parity test) and the held `model-registry.yaml` is converted by the orchestrator
   after phase 6. The agent path of `enqueue_pr.py` refuses a diff that touches two change
   folders.
3. Still open from the morning: the wording of bead `coding-harness-2nsp` (acceptance note of the
   free stage).

## Lanes, as read at 13:46 UTC

| Lane (bead) | Head | Running job | Then |
| --- | --- | --- | --- |
| model-registry-admission (`coding-harness-wq1m`) | `4c38f0ee0` | repair `39fed4` of phase-6 row F-1 (blank or non-string terms source passes) | `review` (re-check) |
| model-registry-routes (`coding-harness-psfl`) | `cfeae4bc1` | review-loop round 1 `ef573d` | triage, repair, further rounds |
| review-scoped-recheck (`coding-harness-har2`) | `083b3a24a` | repair `833465` of phase-6 rows F-1, F-2 (MAJOR), F-3 (MINOR) | `review` (re-check) |
| flash-spec-round (`coding-harness-1ajx`) | `313ac4d8e` | repair `ffdaee` of re-check row F-1 (pass admission not checked again at dispatch) | `review` (re-check); it is this lane's fourth |
| identity-window-from-anchor-date (`coding-harness-vxe6`) | `a41fa18ae` | repair `b27975` of loop rows L2-4, L2-5, L2-6 | loop round 3 with id `fe13aea6…3b47` |
| spec-review-further-rounds (`coding-harness-yv9i.6`) | `9a0542937` | review-loop round 3 `8ae2ee` | triage or `review` |
| phase6-mark-meaning (`coding-harness-h9a7`) | `6b6f97681` | implement `c8c5ad` | `prepare-loop`, loop |

Waiting, with the bead named in their notes: night-launcher (`coding-harness-a6ns.5`) on
`coding-harness-yv9i.6`; `coding-harness-a6ns.8` and `.9` on `a6ns.5`; `coding-harness-a6ns.6` on
`a6ns.9`; `coding-harness-vg9` on `coding-harness-psfl`; `coding-harness-s3kf` on
`coding-harness-vg9`; `coding-harness-fctf` on `coding-harness-har2` and `coding-harness-3rtn`;
`coding-harness-04fj.1` and `coding-harness-3ar` on `coding-harness-2uk`; `coding-harness-8etv`
on `coding-harness-har2`.

## Pull requests

- **#523** runner-caller-profile — merged 12:11 UTC. **#525** night-allow-list — merged 12:49 UTC.
  **#524** morning handover — merged 13:26 UTC. All three were enqueued with
  `scripts/enqueue_pr.py <n> --maintainer` on the maintainer's explicit request in chat ("Die
  offenen PRs mergen"), restated as a comment on each pull request first. #523 and #525 could not
  take the agent path: their released loop rows carry `disagree — <the fault is fixed>` marks
  (bead `coding-harness-h9a7`).
- **#526** `docs(agents): the P1 cap is 15 beads` — in the queue, same mode, on "Bitte PR #526
  mergen".
- **#527** `docs(workflow): the full verify before phase 6 is the one review runs itself` — in the
  queue, same mode, on "Bitte PR #527 mergen".

## Decided with the maintainer today

- **Ten-question interview** (records in the lanes' `decisions.md`): model-registry-routes Q-48
  (trio size: the existing layout during the transition), Q-49 (fourth spec-review round
  authorized), Q-50 (`--seats` may replace every seat, the pinned one included);
  review-scoped-recheck Q-5 (ADR answer corrected to yes), Q-6 (exactly one further loop round
  after the repair); model-registry-admission Q-50 (ADR 0027 travels with the first slice);
  `docs/governance/regelwerk.md` 13.0.0 as shown; `AGENTS.md` row 2a for the further spec-review
  round; phase6-mark-meaning Q-1 (P1, worked next).
- **"Ich möchte keine unnötigen make verify Läufe."** The orchestrator starts no full
  `make verify` by hand before `review` or `repair`; #527 puts that into `docs/WORKFLOW.md`.
- **Bead `coding-harness-8etv`**, rewritten and raised to P1: a green full verify counts for
  exactly that tree, CI on the pushed commit counts as proof, at most three re-checks. Kept
  small on purpose.
- **Bead `coding-harness-6g4w`** (new, P2): after the first whole-change phase 6 every re-check
  reads only the repair and the same mechanism, also after a MAJOR; earlier phase-6 rows are
  handed over, loop rows are not. It overturns criteria 2 and 13 of review-scoped-recheck, amends
  ADR 0017 and needs five interview records. Starts after `har2` and `8etv`.
- **P1 cap 15** (#526). Open P1 beads without epics at 13:45 UTC: 11.

## New beads of the afternoon

- `coding-harness-dt11` — a stray `.ruff_cache/` in a lane worktree stopped a repair twice (scope
  check, then the leak check on the cache file). Local workaround: `.ruff_cache/` in the shared
  `.git/info/exclude` of this machine.
- `coding-harness-cseo` — the loop reviewer of review-scoped-recheck read a diff cut off at 4000
  of 62765 lines inside `research.md` and reported "no implementation visible"; all three rows
  rejected.
- `coding-harness-6g4w` — see above.

## Orchestrator steps by hand since the morning

- **model-registry-routes:** round-4 spec rows S-27 to S-31 settled as detail lines; eight ruff
  findings of the third implement attempt fixed; the admission plan's ledger entry for the removed
  parity test; four older seat tests in `tests/test_stage2_research_availability.py` name the
  endpoint of an ambiguous model (detail S-30) and the excluded-model case expects the usage
  refusal; **hand acceptance of the implementation** after two runs ended "no work done" (commit
  `cfeae4bc1` carries the evidence: 221 passed in the four related test files, ruff and ledger
  clean; `tests/test_stage2.py` as a whole not run). Backup branch
  `backup/psfl-before-wip-2026-12-09`.
- **flash-spec-round:** merge of `origin/main` without stamp (`deb54b224`; conflicts: the
  `updated:` date of `docs/WORKFLOW.md`, `plans/INDEX.md` regenerated). Backup branch
  `backup/1ajx-before-merge-2026-12-09`.
- **Phase-6 rows are decided in `findings.md` by hand:** `triage` takes loop ids only. The Status
  cell becomes `taken — <reason>` and the Origin cell `base` before `repair` accepts the row (done
  for model-registry-admission, flash-spec-round, review-scoped-recheck).
- **identity-window-from-anchor-date:** partial repair work saved as
  `~/.local/state/coding-harness/night/2026-12-07-a/identity-repair-attempt-2026-12-09.patch`,
  then discarded before the restart.
- **phase6-mark-meaning:** `decisions.md` Q-1 written from the maintainer's answer; spec rounds 1
  to 3 answered inside Q-1 (S-1 to S-9).
- **Held files:** `AGENTS.md` (P1 cap, #526) and `docs/WORKFLOW.md` (#527), each as its own pull
  request on the maintainer's word.

## Orchestrator faults since the morning

- First claimed that review-scoped-recheck would end the chain of MAJOR re-checks; its criterion 2
  keeps the whole-change re-check after any non-MINOR row. Corrected in chat before a decision
  was taken on it.
- First reported Muse Ember 1.1 Free as absent from the Go catalog (one fetch, 13:29 UTC, 33
  models); a second fetch and the endpoint's own list showed it. Cause of the difference not
  measured.
- Started two repairs on undecided phase-6 rows and one with Origin `phase-6`; each was refused
  by the runner before any model call.

## Kept, not removed

All lane worktrees, the handover worktrees of this day, `p1-cap-15`, `verify-by-review-only`; the
backup branches named above and in the morning handover; the patches under the run's state
directory.

## Lessons for AGENTS.md (proposed, not written)

- No `check_frontmatter_current.py --stamp` while a merge of main is open (unchanged from the
  morning).
- After every `draft`: `grep -c '^\[DECISION\]'` on the spec before the next verb.
- A phase-6 row is decided in `findings.md` (Status `taken — …`, Origin `base` or `fix-r<N>`);
  `triage` is for loop rows.
- A later loop round on a run with history takes the run's first availability id.
