---
title: "Session handover — 2026-12-12 morning: night run 2026-12-11-a"
category: handover
created: 2026-12-12
updated: 2026-12-12
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Fable 5.2 then Sonnet 5.5, 2026-12-12"
tags: [handover, night-run, runner-modules, lanes]
target_ref: 3f44560a8
status: pending
session: "claude-code/2431be17-f9e7-45cf-9ce1-b23f51d3b1d4"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

**Delivery header (measured 2026-12-12 10:23–10:26 UTC with `gh pr list` and `gh pr view`, `origin/main` at `3f44560a8`):**

1. **Merged since the run started (2026-12-11 23:28 UTC): six pull requests.** Two carry code: #552 (Pi pin, 23:54) and #553 (supervisor skeleton, 2026-12-12 00:48). Four are handovers: #549 (01:35), #550 (02:09), #551 (02:48), #554 (03:41). None of the six came out of a lane this session worked.
2. **Green and waiting for the maintainer: one.** #548 (decision: admit `hy4-flash`), state CLEAN, `gates (3.12)` and `verify` green.
3. **Cycle time per finished lane:** not measured (bead `coding-harness-zaqf`). No lane of this session is finished.

**Which one rule or check can go?** The Flash first round of the spec review **for changes that touch only tests** (ADR 0016, amendment of 2026-12-08). Measured this night on three test-only fixes: the Flash round produced 22, 19 and 19 rows, each needing a settlement and a redraft; the Opus review after it found 0, 3 (none MAJOR) and 0 rows. Not measured: what Opus would have found without it, and whether the three specs would have been worse. The Flash rows did make several criteria able to fail.

## Where we are

Night run `2026-12-11-a` runs until Sunday 2026-12-13 14:00 UTC, focus the runner split (bead `coding-harness-vg9`). The split is **parked for the maintainer**: spec-review round 5 returned 11 MAJOR rows, and no cut may start before his answers and a further round. Three small test-fix lanes run beside it; a fourth lane (system `python3`) is parked with questions. No session activity between 01:46 and 10:23 UTC (see "Mistakes"). The watch session (`claude-bddh-coding-harness`) was listed as idle at 10:25 UTC.

## Next step

Finish the review loops of `commit-hook-test-locale` and `jobs-marker-race`: when the two `prepare-loop` jobs end (`20261212T102349Z-60d41e`, `20261212T102402Z-07fe71`), start `review-loop` in each lane at once with the reported id (the receipt lasts 900 s), decide the rows, run all lenses, then `repair`.

## Needed from the maintainer

In this order. The first one blocks the focus of the run.

1. **Runner split: answer the 11 MAJOR rows of spec-review round 5, then grant a further round.** Read [#555](https://github.com/bicycle-brakes/monotrope/pull/555) (ADR 0031 draft) and `plans/changes/runner-modules/decisions.md`, records Q-45 (one recommendation per row) and Q-44. Recommendation: accept Q-45 as written; the one point that changes an earlier answer is the clock (S-62): a clock module as a fourth cut. Consequence of no answer: no cut in this run.
2. **[#556](https://github.com/bicycle-brakes/monotrope/pull/556): which guard for the relaxed check rule?** Recommendation: the targeted check also runs the tests in `tests/test_stage2.py` that name the module's functions (row S-66). Consequence of the other option: the rule hardly applies during stage 1.
3. **Enqueue #548** (decision: admit `hy4-flash`). Green at 10:23 UTC.
4. **`no-system-python`: cut the change down?** Recommendation: keep only the commit hook and `/workflow-start`; the documented commands and Make recipes become a second change. Three further questions with recommendations: bead `coding-harness-nysb` and its `decisions.md`, section "Spec-review round 1 (Opus) — lane parked for the maintainer".
5. **Research dispatcher:** a child that ended by itself just before a stop is recorded `cancelled`. Keep that? Recommendation: keep. ADR 0020 decision 9 already records children still running at a stop as cancelled; only the already-ended child is open, and this run changes the test, not the dispatcher.
6. **The Saturday interview on the research-item sort (bead `coding-harness-6swr`) is today.** The draft is `~/.local/state/coding-harness/night/2026-12-11-a/6swr-sortierung-88-punkte.md`, not read by this session. No recommendation from this session.

`plans/changes/runner-modules/plan.md` is not updated to the changed spec; both draft pull requests show red checks (`gates (3.12)`, `verify`), cause not read for #556, and for #555 expected from that ledger (not verified).

## Decisions and preferences

Decided by the orchestrator without the maintainer, to be checked:

- Four lanes got class `bounded` and a skipped interview (`commit-hook-test-locale`, `no-system-python`, `jobs-marker-race`, `research-dispatch-exit-race`). For `no-system-python` that class was too small; its review showed it.
- All rows of the four Flash rounds were taken (84 rows); the settlements are in each lane's `decisions.md`.
- `research-dispatch-exit-race` changes the test only; the failure rate under load, which bead `coding-harness-9yjt` asks for, is not measured.
- `jobs-marker-race` leaves `tests/test_jobs.py::test_stop_targets_only_selected_job` alone, although its wait has the same shape (observation for a follow-up bead).
- Review-loop row L2-1 of `commit-hook-test-locale` (an empty `LC_ALL` override defeats the pin) rejected: an explicit caller value wins by criterion 3.
- Runner split: provisional text for criteria 1, 3 and 12 (Q-44, status open).

Standing from the start handover, not asked again: at most three lanes with jobs, two test jobs; no new lane that changes `scripts/stage2.py` except `runner-modules`; no question dialog at night.

## Open work and blockers

Task status lives in the tracker. State of each lane at 10:25 UTC:

| Lane (bead) | State | Next |
| --- | --- | --- |
| `runner-modules` (`coding-harness-vg9`) | parked; draft PR #555, head `55daa0e94` | maintainer's answers, further spec-review round, redraft `plan.md` |
| `runner-modules-relaxed-check` (same bead) | draft PR #556, head `b312a117e`, stacked on #555 | maintainer's answer on the guard |
| `commit-hook-test-locale` (`coding-harness-2mou`) | implemented (`e145ad763`, pushed); review-loop: three MINOR document rows taken, L2-1 rejected | remaining lenses, repair, phase 6, pull request |
| `jobs-marker-race` (`coding-harness-iqe7`) | implemented (`3f640865c`, **not pushed**); review-loop: L1-1 MINOR taken (unreadable case in the cleanup test) | remaining lenses, repair, phase 6 |
| `research-dispatch-exit-race` (`coding-harness-9yjt`) | spec reviewed, no row (`21ecd51ca`, **not pushed**); implement job `20261212T102401Z-a0d06a` running | review loop |
| `no-system-python` (`coding-harness-nysb`) | parked (`8a9e587df`, pushed); Opus round 1: 3 MAJOR, 6 ambiguity, 5 MINOR | maintainer's answers |
| `admit-hy4-flash` (`coding-harness-3q2e`) | #548 green (`08ab47cfc`) | maintainer enqueues |
| research-item sort (`coding-harness-6swr`) | parked until the Saturday interview (today) | the maintainer's interview |
| `model-registry-routes` (`coding-harness-psfl`) | parked until stage 1 of the split has merged | — |

**Data terms:** the runner warned at 01:01 UTC that the data terms of `longcat-2.0`, `glm-5.2`, `mimo-v2.5`, `mimo-v2.5-pro`, `gemini-4-argon`, `step-5-preview` and `beam-free` expire on 2026-12-14. None of the seven was in a review selection measured this night.

**Observations for beads, none created:** (1) a redraft after the Flash round set the row states to `in spec`, which `spec-review` does not read as settled (`no-system-python`, job `20261212T002907Z-3ac840`); (2) the commit hook prints `stamp_staged: not measured` on every commit on this machine — that is bead `coding-harness-nysb` itself; (3) `repair` started before all lenses ran is refused only after the job starts.

**Spec-review inventory:** measured 2026-12-12 10:25 UTC with `.venv/bin/python scripts/stage2.py --spec-review-inventory`, in the handover worktree at `3f44560a8`. Output unchanged:

```text
Spec-review inventory — changes without a current spec review:

Review missing, unreadable, stale or ambiguous:
- adr-0021-free-round-record (no qualifying spec review exists for adr-0021-free-round-record: run `python3 scripts/stage2.py spec-review adr-0021-free-round-record` first - a review qualifies as an Opus 5.5 or declared-fallback block with readable rows or the exact `No finding.` answer and its matching runner call line directly above it.)
- advance-verb (the newest qualifying spec review of advance-verb is stale: it names sha256:89e32b5c9c38a82c231774aa3a23f398ad1e2c0b85954bb68a7e9493338c973d and the spec body on disk hashes to sha256:be773e702cd3d31011fe184c79af1026a95f8c5538c8611b7b72ad4e34f3f801; the spec body changed after the review. The final draft after the third round admits one spec body edit only. The maintainer authorizes round 5 in decisions.md with a question headed `Q-<n> · Further spec-review round 5` and an answer beginning `authorized`, or the change is re-sliced.)
- architectural-interview-minimum (the newest qualifying spec review of architectural-interview-minimum is stale: a `[DETAIL]` answer was added after the review and the spec body changed in another way too; detail answers admit no other edit, not even the final draft after the third round. The maintainer authorizes round 4 in decisions.md with a question headed `Q-<n> · Fourth spec-review round` or `Q-<n> · Further spec-review round 4` and an answer beginning `authorized`, or the change is re-sliced.)
- commit-identity (the newest qualifying spec review of commit-identity is stale: a `[DETAIL]` answer was added after the review and the spec body changed in another way too; detail answers admit no other edit, not even the final draft after the third round. The maintainer authorizes round 4 in decisions.md with a question headed `Q-<n> · Fourth spec-review round` or `Q-<n> · Further spec-review round 4` and an answer beginning `authorized`, or the change is re-sliced.)
- harness-decide-adr (no qualifying spec review exists for harness-decide-adr: run `python3 scripts/stage2.py spec-review harness-decide-adr` first - a review qualifies as an Opus 5.5 or declared-fallback block with readable rows or the exact `No finding.` answer and its matching runner call line directly above it.)
- hermes-runner (no qualifying spec review exists for hermes-runner: run `python3 scripts/stage2.py spec-review hermes-runner` first - a review qualifies as an Opus 5.5 or declared-fallback block with readable rows or the exact `No finding.` answer and its matching runner call line directly above it.)
- identity-window-from-anchor-date (the newest qualifying spec review of identity-window-from-anchor-date is stale: a `[DETAIL]` answer was added after the review and the spec body changed in another way too; detail answers admit no other edit, not even the final draft after the third round. The maintainer authorizes round 4 in decisions.md with a question headed `Q-<n> · Fourth spec-review round` or `Q-<n> · Further spec-review round 4` and an answer beginning `authorized`, or the change is re-sliced.)
- kit-probe-red-cases (the newest qualifying spec review of kit-probe-red-cases is stale: a `[DETAIL]` answer was added after the review and the spec body changed in another way too; detail answers admit no other edit, not even the final draft after the third round. The maintainer authorizes round 4 in decisions.md with a question headed `Q-<n> · Fourth spec-review round` or `Q-<n> · Further spec-review round 4` and an answer beginning `authorized`, or the change is re-sliced.)
- minor-rows-do-not-hold (the newest qualifying spec review of minor-rows-do-not-hold is stale: a `[DETAIL]` answer was added after the review and the spec body changed in another way too; detail answers admit no other edit, not even the final draft after the third round. The maintainer authorizes round 4 in decisions.md with a question headed `Q-<n> · Fourth spec-review round` or `Q-<n> · Further spec-review round 4` and an answer beginning `authorized`, or the change is re-sliced.)
- model-catalog-catch-up (the newest qualifying spec review of model-catalog-catch-up is stale: it names sha256:c6d59e0ae7e21aa9eeb67560df8ae5e478ecdbe3ec2ebfe96ec04fa70ed0c753 and the spec body on disk hashes to sha256:080f1aee3ad5da0ea22b3a1cf1bd9ca88109b882312d54dad8587f96b18b006d; the spec body changed after the review. The final draft after the third round admits one spec body edit only. The maintainer authorizes round 4 in decisions.md with a question headed `Q-<n> · Fourth spec-review round` or `Q-<n> · Further spec-review round 4` and an answer beginning `authorized`, or the change is re-sliced.)
- model-registry-admission (the spec review is stale: its reviewed fingerprint or commit is in no commit in this history; commit the spec, then rerun spec-review.)
- night-allow-list (the newest qualifying spec review of night-allow-list is stale: it names sha256:0da5444c6abeedf45a86ff068ef6df3b7810c584f38b490e0067a7329ef44286 and the spec body on disk hashes to sha256:3d318f6cc45cb678315dc343ec9061168a2016df479c7915973d358f86e74393; the spec body changed after the review. The final draft after the third round admits one spec body edit only. The maintainer authorizes round 4 in decisions.md with a question headed `Q-<n> · Fourth spec-review round` or `Q-<n> · Further spec-review round 4` and an answer beginning `authorized`, or the change is re-sliced.)
- question-frontier (the newest qualifying spec review of question-frontier is stale: it names sha256:62a96f89fa8fe4ca6118aedd442e3d1d3e7b39b9a2904fa8d5006f6b12b708f3 and the spec body on disk hashes to sha256:b3e941f9e7d4a74a624fc174a124ce273c6b86457cc7ee3b727ef0fa48618b8f; the spec body changed after the review. The final draft after the third round admits one spec body edit only. The maintainer authorizes round 4 in decisions.md with a question headed `Q-<n> · Fourth spec-review round` or `Q-<n> · Further spec-review round 4` and an answer beginning `authorized`, or the change is re-sliced.)
- research-currency (no qualifying spec review exists for research-currency: run `python3 scripts/stage2.py spec-review research-currency` first - a review qualifies as an Opus 5.5 or declared-fallback block with readable rows or the exact `No finding.` answer and its matching runner call line directly above it.)
- review-fewer-rounds (the spec review is stale: its reviewed fingerprint or commit is in no commit in this history; commit the spec, then rerun spec-review.)
- review-loop-deep-a (no qualifying spec review exists for review-loop-deep-a: run `python3 scripts/stage2.py spec-review review-loop-deep-a` first - a review qualifies as an Opus 5.5 or declared-fallback block with readable rows or the exact `No finding.` answer and its matching runner call line directly above it.)
- stage2-session (no qualifying spec review exists for stage2-session: run `python3 scripts/stage2.py spec-review stage2-session` first - a review qualifies as an Opus 5.5 or declared-fallback block with readable rows or the exact `No finding.` answer and its matching runner call line directly above it. The blocks read were left out: 2026-10-07 has no matching runner call line directly above its heading.)
- swarm-test-speed (no qualifying spec review exists for swarm-test-speed: run `python3 scripts/stage2.py spec-review swarm-test-speed` first - a review qualifies as an Opus 5.5 or declared-fallback block with readable rows or the exact `No finding.` answer and its matching runner call line directly above it.)
```

## Working state and parallel-session boundary

- Main checkout `/Users/mikypiky/coding-harness`: `main` at `028a1700c`, stale; work happens only in worktrees.
- **Branches missing on origin** (saved `git worktree list` against `git branch -r` after `git fetch` without prune, 10:24 UTC; `git ls-remote` is refused at night): `tmp/repro-mrc` (scratch worktree) and `docs/readme-vision-refresh` (`fb14a30cb`). None of this run's lanes.
- **Branches whose head differs from origin:** `jobs-marker-race` and `research-dispatch-exit-race` (this run, not yet pushed because of running or just-ended jobs); `affected-tests-only`, `model-registry-admission`, `night-launcher` (older lanes, direction not read).
- **Uncommitted files**, read for this run's seven lane worktrees only: `commit-hook-test-locale` and `jobs-marker-race` each have a modified `findings.md` (runner record). The other worktrees: not read.
- **Hand edits this run:** change documents only — `decisions.md` in five lanes, the class and neighbour lines of `research.md` headers in lanes this session opened, the `Status` cells of `findings.md` rows and of the loop records, `spec.md` and `design.md` of `runner-modules`, and the two ADR drafts (0031, amendment to 0025). No production code and no test was edited by hand.
- Tracker: this session is the one writer. The watch session does not write it.
- Keep-awake: this session's `caffeinate` job runs until about Sunday 14:00 UTC; the watch session's was due to end about 08:36 UTC.

## Mistakes

1. **No wake armed after 01:46 UTC; nothing happened until 10:23 UTC (8.5 hours).** This handover, due at 09:00 local, is late. Why the session stopped was not measured.
2. `repair` started before all review lenses had run; refused, and noticed only because the watch session pointed it out.
3. A job started from the wrong worktree (`20261212T004236Z-7c7479`); refused, nothing changed.
4. Two time stamps estimated instead of read; both corrected.
5. `/workflow-start` invoked without a change name; nothing ran.
6. A cell of `design.md` stated a dependency before it was measured; measured and confirmed afterwards.

## Validation

- No test and no `make verify` was run by this session on any lane. What ran on the code are the checks inside the runner's `implement` jobs (`commit-hook-test-locale`, `jobs-marker-race`: verified and committed, attempt 1 each).
- `scripts/check_question_context.py` in `runner-modules`: 741 answered records, ok (2026-12-11, before commit `031ebdaf3`).
- CI: #548 green; #555 and #556 red (not read in detail).
- On this handover: see the pull request text.

## Addendum — 2026-12-12, watch session claude-mp

Written by the watch session `claude-mp` (transcript `1aeed087-2229-428c-8829-14ee951c1296`), which looked at the night session's Terminal screen, the runner jobs, the merge queue and `origin/main` every 20 minutes from 23:21 UTC on 2026-12-11. The night session's sections above stay as written.

**Why the night stopped (mistake 1 above, now measured).** The night session did not lose its wake; it hit the usage limit of its model. Its screen read, from the first look after its last job (02:04 UTC) to the look at 10:04 UTC, unchanged: "You've hit your Fable limit · resets 12am (Europe/Berlin)" and "Usage limit reached · set to continue automatically at 12am". The last runner job before the stop ended at 01:52 UTC; no job ran between 01:52 and 10:24 UTC. The maintainer's answer of 2026-12-11 for this case (switch the night session to Sonnet at 80 % of the window) was not carried out before the limit, and no session can switch the model of another; the run resumed only after the maintainer acted in the night window at about 10:20 UTC. The watch session sent him one push notice at 02:04 UTC and repeated the three steps (Esc, `/model sonnet`, `weiter`) in every look.

**What the watch saw during the stop (UTC).** The merge queue worked on without the night session: #552 merged at 23:54 UTC on 12-11, #553 at 00:48, #549 at 01:35, #550 at 02:09, #551 at 02:48 and #554 at 03:41 (`mergedAt` read with `gh pr view` at 10:30 UTC). `origin/main` stood at `3f44560a8` from then on. The merge-queue run of #553 took about 60 minutes (`gates` alone, against 33 minutes on the pull request); not investigated. The keep-awake of the night session (`caffeinate -i -t 139000`) was running at 08:44 UTC; the watch session's ended at about 08:36 UTC as planned. The old night session started in the worktree `supervisor-skeleton` (process 74388) stood down at 23:38 UTC on 12-11 and stayed idle; its process was still alive at 10:04 UTC.

**Watch-side mistakes.**

1. The first `/night` start was made from this session's working folder, the worktree `supervisor-skeleton`; the night profile confines a session to its start folder, so the first night session could reach no lane. Fixed by a second start from the main checkout at 23:37 UTC.
2. The bead note on `coding-harness-vg9` with the five answers of 12-12 carried "about 08:30–09:00 UTC" for answers given at about 23:00 UTC on 12-11; corrected there by the night session.
3. In one look the watch session counted 12 MAJOR rows for spec-review round 5; the night session's count (11 MAJOR, S-60 to S-82) is right.
4. The watch session did not ask the night session to arm the model switch before the limit; it read no usage meter at any point (not read).
