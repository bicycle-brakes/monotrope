---
title: "Session handover — 2026-11-30 night: Claude Code (claude-mp) took over from claude-bddh, three lanes implemented, main red on expired skip deadlines"
category: handover
created: 2026-11-30
updated: 2026-12-01
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Opus 5.5, 2026-11-30"
tags: [handover, night-run, lanes, maintainer-decisions]
target_ref: 03c545f4
status: pending
session: "claude-code/3f56f196-344a-4f2a-8b7c-daa901ec58f5"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

The Claude Code session in tmux `claude-bddh` (session `9f5865da`) stopped on its weekly limit on 2026-11-28 ~15:38 CET. Its last results, the round-3 rows of two lanes, were never read. On 2026-11-29 ~20:30 CET the maintainer had the session in tmux `claude-mp` (session `3f56f196`) take over; `claude-bddh` was ended. The maintainer authorized the fourth spec-review round, asked for three parallel lanes and a heartbeat, and set the goal "work autonomously until 2026-11-30 10:00".

**`main` is red since 2026-11-30 00:00** (measured 01:50 CET on `03c545f4`): six skip deadlines in `tests/test_feedback_channel.py` expired. Bead `coding-harness-s8lf` (P0) tracks it. Draft PR #481 moves them to 2026-12-31; its full `make verify` is green (02:29 CET, `23344b9d`). Until it merges, no lane can pass the full `make verify` that phase 6 requires.

Three lanes are implemented and pushed:

- `ledger-adoption-date`, bead `coding-harness-64fa`: the gate reads its adoption date from `decisions/adoption.yaml`.
- `hooks-registered`, bead `coding-harness-5ane.24`: RB-H4, every hook script is registered and every registration runs.
- `agents-write-allowlist`, bead `coding-harness-5ane.20`: RB-A4, writing agents declare `writes:`.

Every other lane waits on a maintainer decision. No pull request merged during this session.

## Next step

1. Once #481 is merged, merge `origin/main` into the three implemented lanes. Then run phase 6 (`stage2.py review`) and open their pull requests. `hooks-registered` and `agents-write-allowlist` both raise the rule set to 8.0.0 and both raise the probe cap `DECKEL` 44 → 45. Whichever merges second takes 9.0.0 and 46 at its rebase. Both are decision pull requests (`docs/governance/regelwerk.md`), so the maintainer merges them.
2. For `hooks-registered`, set the `Origin` of loop row L1-1 to `base`, then run review-loop round 2 and phase 6. This needs the cell correction of item 2 below.
3. Settle the open questions below, then run the final draft and implement for each lane.

## Needed from the maintainer

1. **Merge draft PR #481**, which moves the six expired skip deadlines to 2026-12-31 (option 1, recommended; bead `coding-harness-s8lf`). Option 2 is to switch the tests on now; that means real work such as `docs/_INDEX.md`.
2. **Permission for a cell correction in review-loop records.** The auto-mode classifier refused (again) setting `Origin` to `base` for L1-1 in `~/.local/state/coding-harness/stage2/hooks-registered@4d293ec0/loop.md` ("Undermining Oversight"). The runner itself asks the orchestrator for this step. Rejecting rows (Status and `Broke a test` cells) was allowed. A permission rule would make the correction durable.
3. **`stage2-off-reason`** (bead `coding-harness-73gi.6`, `--stage2-off` takes a mandatory reason). After round 4, S-11 is an [AMBIGUITY]: a reason that equals a change name. Option 1 (recommended): job records always consume the flag's value; `ps` lines keep today's token rule, named as a limit in `plan.md`. Option 2: today's rule everywhere, with criterion 6 weakened. The final draft also takes S-10: the two tests that call `--stage2-off` without a value get a reason.
4. **Fourth-round lanes, now at the end of review.** The maintainer settles the [AMBIGUITY] rows in `decisions.md` as `Q-<n> · Ambiguity <row>`; recommendations are in each bead's notes:
   - `bd-trust-check` (bead `coding-harness-5ane.2`): S-22..S-25. S-25 is security-relevant: with a relative `XDG_CONFIG_HOME`, a repository could trust itself. Recommendation: ignore a relative value.
   - `stamp-day-source` (bead `coding-harness-5v6t`): S-15, S-16 (both MAJOR) and S-17.
   - `restore-keeps-runner-entries` (bead `coding-harness-7awf`): S-15..S-17.
5. **Enforcer lanes parked on scope** (audit-437 follow-ups; drafted options in the bead notes):
   - `codeowners-coverage` (bead `coding-harness-5ane.25`): `.github/CODEOWNERS` does not exist yet. Decide the rule level (recommended 4) and whether the owners file travels with the kit (recommended: no, a section in `templates/repo-settings.md` instead).
   - `commit-identity` (bead `coding-harness-5ane.21`): two BLOCKERs. Decide the time window, the path set, the allowed identities (`stage2-runner@invalid`?), the trailer duty, merge commits and the level.
   - `guard-no-silencer` (bead `coding-harness-5ane.23`): two BLOCKERs. RB-H2 asks for exit 2, while the Claude Code adapter answers exit 0 with a JSON deny; with a missing interpreter both guards let the tool run. Recommendation: raise RB-H1 and RB-H3 now, split the valve, and keep RB-H2 behind its own valve.
6. **`verify-lock-handle`** (bead `coding-harness-42em`) stays parked after round 3. Its four rows (S3-1..S3-4) are concurrency design: when an admission counts as held, and the deadlock of nested admission. They are better settled in a day session than by the orchestrator at night.
7. **Older items still open** from the 2026-11-28 morning handover (PR #478): merge PR #480 first (`enqueue_pr.py` repair), then #479 and #478.
8. **P1 cap:** 26 non-epic P1 beads (12 open, 14 in progress) plus 8 epics, against the cap of 10. Measured 2026-11-30 03:03 CET with the tracker at `03c545f4`.

## Lanes (as of 2026-11-30 03:10 CET)

| Lane | Bead | Branch head | State |
|---|---|---|---|
| `ledger-adoption-date` | `coding-harness-64fa` | `09319a5f` | Implemented by the runner (flash-repair, attempt 2, verify green on 2026-11-29). Review loop clean (its one row was rejected with evidence). Phase 6 refused: `make verify` is red on main (item 1). |
| `hooks-registered` | `coding-harness-5ane.24` | `1959a915` | Implemented: runner attempt 3 (Sonnet), plus an orchestrator hand finish of the rule-set raise and the probe reason. Loop row L1-1 fixed by hand with a red-first fixture. Waiting on item 2. |
| `agents-write-allowlist` | `coding-harness-5ane.20` | `7a03585c` | Implemented: runner tests, plus an orchestrator hand finish of the agent definitions, rule set, valves and probe reason. 156 related tests green. Review loop clean (two false rows rejected). Waiting on item 1. |
| `stage2-off-reason` | `coding-harness-73gi.6` | `d3fe8048` | Round 4 done; waiting on item 3. |
| `bd-trust-check` | `coding-harness-5ane.2` | `c0632368` | Round 4 done; waiting on item 4. |
| `stamp-day-source` | `coding-harness-5v6t` | `220e3575` | Round 4 done; waiting on item 4. |
| `restore-keeps-runner-entries` | `coding-harness-7awf` | `947a35bb` | Round 4 done; waiting on item 4. |
| `codeowners-coverage` | `coding-harness-5ane.25` | `e20a150a` | Round 1 (10 rows), parked on item 5. |
| `commit-identity` | `coding-harness-5ane.21` | `2fa0a3a9` | Round 1 (12 rows, two BLOCKERs), parked on item 5. |
| `guard-no-silencer` | `coding-harness-5ane.23` | `c5df842b` | Round 1 (8 rows, two BLOCKERs), parked on item 5. |
| `verify-lock-handle` | `coding-harness-42em` | `4de6de36` | Round 3 rows open, parked on item 6. |
| `feedback-skip-deadlines` | `coding-harness-s8lf` | `23344b9d` | Draft PR #481, `make verify` green. |

## Findings per model

Measured with `scripts/findings_per_model.py`:

- **`origin/main`** (cutoff commit `03c545f4`): the table is unchanged since the 2026-11-28 morning handover, because no pull request merged in between.
- **Branches** `fix/ledger-adoption-date` (`09319a5f`), `feat/hooks-registered` (`1959a915`) and `feat/agents-write-allowlist` (`7a03585c`): their per-model tables do not differ from `origin/main` in any line.

## Decisions and lessons of the night

- **A hand-written fourth-round grant needs the full record:** the context block with `Architecture change` and a closing decision statement (`In the context of …`). Without them, `question-context` reports NOT MEASURED, and three implement attempts of `ledger-adoption-date` went red on it. Stored as `bd remember` key `fourth-round-grant-form`.
- **Enforcer lanes for audit-437 need a hand finish.** The runner's sandbox cannot write `docs/governance/regelwerk.md`, `scripts/ramp_valves.py` or `.claude/agents/`, so implement attempts go red only on the raise that the spec reserves for the orchestrator. The raise also needs a probe reason in `scripts/kit/probe.py` (`REIST_NICHT`, cap +1), because the enforcer test stays `bestand` while the rule set travels.
- **The review loop's prompt shows a diff without `.claude/` and `docs/governance/`.** Three loop rows claimed changes were missing that the commits contain. They were rejected with the commit and test evidence.
- **The audit-437 enforcer beads `5ane.21`, `.23` and `.25` are not bounded in practice.** Each round 1 raised BLOCKERs or decisions on scope, identity or host protocol. They need the maintainer's answers before another night run takes them.
- **The runner's default Claude profile answered again from 2026-11-29 evening.** Round-3 review of `agents-write-allowlist` still fell back to DeepSeek once, after `claude call failed: exit 1`.
