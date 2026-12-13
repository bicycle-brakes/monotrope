---
title: "Session handover — 2026-12-13 morning: night run 2026-12-11-a"
category: handover
created: 2026-12-13
updated: 2026-12-13
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Sonnet 5.5, 2026-12-13"
tags: [handover, night-run, runner-modules, lanes]
target_ref: 4eb3d2d33
status: pending
session: "claude-code/2431be17-f9e7-45cf-9ce1-b23f51d3b1d4"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

**Delivery header (measured 2026-12-13 07:23 UTC with `gh pr list`, `origin/main` at `4eb3d2d33`):**

1. **Merged since the last morning handover (2026-12-12 10:26 UTC): seven pull requests.** Five carry lane work: #558, #559, #560 (test and dispatcher fixes), #561, #562. One decision: #548 (`hy4-flash`). One handover: #557.
2. **Open and waiting for the maintainer or the queue: see "Needed from the maintainer".** New since midnight: #563, #564, #565, #566, #568 (draft).
3. **Cycle time per finished lane:** not measured (bead `coding-harness-zaqf`).

**Which one rule or check can go?** The review loop's `Where` and `Origin` cell format as a refusal. Tonight reviewers wrote unreadable or invalid cells in most lens rounds; each one stopped a triage, a repair or a review until the orchestrator rewrote the cell by hand, and none of those rewrites changed a finding. The runner could normalise the two cells itself. Not measured: how often a wrong cell would have hidden a real error.

## Where we are

Night run `2026-12-11-a` ends today at 14:00 UTC; from then no new job starts. Its focus, the runner split (bead `coding-harness-vg9`), is built up to the first decision pull request and then **stuck**: the review loop cannot read the lane, because three research records make its diff 102369 lines (bead `coding-harness-5lpq`). The same holds for the research hand-off lane. All other lanes moved: five pull requests are open (one of them a draft), one more lane is close. The watch session has shown `waiting` since about 02:00 UTC and has answered nothing since.

## Next step

Read the repair of `job-record-in-tests` (`grep -h -E '^(repair:|refused|failed)' ~/.local/state/coding-harness/jobs/20261213T063414Z-d813c1.log`), then run its final review and open its pull request.

## Needed from the maintainer

In this order.

1. **Runner split and research hand-off: how may the review loop read them?** (a) Merge the research records first in a small docs pull request per lane (recommended: no rule changes; the runner diff then is about 6000 lines), or (b) allow one change to `scripts/stage2.py` that leaves research records out of the lens diff (needs an exception to your lock on that file, decision Q-43; fixes it for every later change). No answer: both lanes stay as they are.
2. **[#564](https://github.com/bicycle-brakes/monotrope/pull/564) (keep the implementer's stop report): merge or not.** CI green. Its last final review had a serious row you moved into its own bead (`coding-harness-242c`); `main` was merged with conflicts and one test double was fixed by hand. If you take it, merge it **before** the runner lane: six new definitions then go into the module map (decision Q-58).
3. **[#565](https://github.com/bicycle-brakes/monotrope/pull/565) (the commit hook uses the worktree's Python): merge or not.** CI green. Rejected serious rows, among them one of the final review (`venv: MODE = local` counts as a rule).
4. **[#563](https://github.com/bicycle-brakes/monotrope/pull/563) (archive of closed changes): enqueue.** CI green. You released it on 2026-12-12; the watch session was to enqueue it and has not.
5. **[#568](https://github.com/bicycle-brakes/monotrope/pull/568) (the flaky step-budget test), draft: take it or say what to change.** Its final review found a gap in the test guard twice; the second repair could not be re-checked (the runner allows one re-check). The full check after that repair was green.
6. **[#555](https://github.com/bicycle-brakes/monotrope/pull/555) and [#556](https://github.com/bicycle-brakes/monotrope/pull/556) (the two decisions of the runner split):** nothing yet. Your written "ok" is due when the code is mergeable.
7. Later: the research hand-off pull request will be a decision pull request (it amends ADR 0020), so only you enqueue it.

## Decisions and preferences

Decided by the orchestrator without you, to be checked:

- `drift-superseded`: a successor must lie outside the folder; a chain must end at a live artefact; the spec's own bead must be closed; an unreadable successor settles nothing (decisions Q-2 to Q-4; the watch session did not object to Q-2).
- `job-record-in-tests`: all three affected test cases belong to the change (Q-1); the job's second variable `HARNESS_JOB_TOKEN` stays.
- Rejected serious review rows, each with its reason in the lane's records: `flaky-budget-test` (L2-1, L4-1, L5-1, L5-2, L5-6), `no-system-python` (L2-1, L5-1, L5-6, phase-6 P6-1), `job-record-in-tests` (L3-4, L4-2, L4-5). Those pull requests are not enqueued by the night.
- Pull request 564 merges before the runner lane (Q-58, set by the orchestrator).

Standing, not asked again: at most three lanes with jobs; no lane changes `scripts/stage2.py` except `runner-modules` and the one excepted change for bead `coding-harness-b46l`; no question dialog at night.

## Open work and blockers

Task status lives in the tracker. State of each lane:

| Lane (bead) | State at 07:23 UTC | Next |
| --- | --- | --- |
| `runner-modules` (`coding-harness-vg9`) | step 2 built, full `make verify` green (`22ace973b`), pushed; lens loop cannot read it | your answer 1 |
| `research-blocking-items` (`coding-harness-6swr`) | built, ADR 0020 amended, pushed; lens loop failed on the 45 minute round limit | your answer 1 |
| `implement-stop-report` (`coding-harness-b46l`) | #564 open, CI green | your answer 2 |
| `no-system-python` (`coding-harness-nysb`) | #565 open, CI green | your answer 3 |
| `drift-superseded` (`coding-harness-0vzd`) | #566, final review without finding, CI green, enqueued by the night at about 06:28 UTC, not yet merged | none; the queue merges it |
| `flaky-budget-test` (`coding-harness-q0l5`) | #568 draft; full check green after the last repair, final review not re-run (re-check budget spent) | your answer 5 |
| `job-record-in-tests` (`coding-harness-mm7c`, `1cza`) | five lenses done, the full check inside a job green (9506 passed, job `20261213T052551Z-1ca3d2`); repair of one row running | final review, pull request |
| archive of closed changes (`coding-harness-h3mp`) | #563 open, CI green; may conflict in `plans/INDEX.md` once #566 merges | your answer 4 |

**Data terms:** the runner warns that the data terms of `longcat-2.0`, `glm-5.2`, `mimo-v2.5`, `mimo-v2.5-pro`, `gemini-4-argon`, `step-5-preview` and `beam-free` expire on 2026-12-14.

**Beads created since the last handover:** `coding-harness-5lpq` (review loop and large records), `coding-harness-mm7c` already existed for the three failing tests and `coding-harness-1cza` is my duplicate of it, `coding-harness-fenh` (`make archive` rewrites a superseded spec), `coding-harness-ets4` (registry crash on a `supersedes` value), `coding-harness-e6e4` (two definitions of a framework checkout); earlier in the night also `bwpv`, `xynp`, `amq4`, `ug8r`, `4fvl`, `w5wi`, `0n19`, `fcnc`, `q0l5`, `h3mp`, `0vzd` (titles in the tracker).

**Drift job:** the scheduled drift job was red in all 12 runs from 2026-11-30 to 2026-12-12 (watch helper; the night checked one run). #563 removes most of its lines, #566 the twelve of the two replaced folders.

**Spec-review inventory:** measured 2026-12-13 07:23 UTC with `.venv/bin/python scripts/stage2.py --spec-review-inventory`, in the handover worktree at `4eb3d2d33`. Output unchanged:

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
- **Branches missing on origin** (`git worktree list` against `git branch -r`, 06:16 UTC; `git ls-remote` is refused at night): `tmp/repro-mrc`, `docs/readme-vision-refresh`, `fix/no-system-python-2` (empty extra worktree), `watch/addendum-2026-12-12-morning`. The local branches `fix/no-system-python-3` and `feat/research-blocking-items-2` are pushed under `fix/no-system-python` and `feat/research-blocking-items`.
- **Uncommitted files** (read for the run's lanes only): the worktrees `no-system-python` (a rejected implement attempt, six files) and `research-blocking-items` (rejected draft files, four untracked). Both can be discarded on your word; nothing on `origin` depends on them.
- **Hand edits since the last handover:** the `no-system-python` implementation finished by hand on your answer (held hook regenerated, command file patched); ADR 0020 amended and its temporary draft removed in the research lane; one test double's signature in #564; date stamps; change documents (specs, plans, decisions, findings); in the runner's loop records only unreadable `Where` and `Origin` cells and the `Broke a test` mark of rows settled by a text correction. No finding's text or severity was changed.
- Tracker: this session is the one writer.
- Keep-awake: this session's `caffeinate` job runs until about 14:00 UTC.

## Mistakes

1. Two review lenses started before the model selection was reported in the conversation.
2. The full check of one lane was run as a plain background command; `AGENTS.md` wants every `make verify` as a detached job.
3. Three tests were called flaky under load (also in a filed bead) although bead `coding-harness-mm7c` had the cause since 2026-11-26.
4. A change of folder was sent together with commands that depended on it, which produced one false alarm about lost files.
5. A time was written into a bead note from estimate, not from the clock.
6. In bead `coding-harness-fenh` a sentence about pull request 563 was wrong; corrected by a note.

## Validation

- Full `make verify` by the runner before each final review: `no-system-python` at `459ad2fdf5c0`, `drift-superseded` at `e7da55b743c5`, `flaky-budget-test` at `30eef91090c9`; all green.
- `job-record-in-tests`: full check inside a detached job green (job `20261213T052551Z-1ca3d2`, 9506 passed, 17 skipped, one process group in the job record); counter-check with the fix removed by hand, not committed: the guard test failed as it should.
- CI green at 07:23 UTC: #555, #556, #563, #564, #565, #566.
- `no-system-python`, once: `make verify` as a plain background command (green, 9346 passed).
- Not run: no live model check of any change; the lens loop on `runner-modules` and `research-blocking-items`.
- On this handover: `tests/test_feedback_channel.py`, see the pull request text.
