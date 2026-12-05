---
title: "Session handover — 2026-12-04 morning: Claude Code night run 2026-12-03-a"
category: handover
created: 2026-12-04
updated: 2026-12-04
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Opus 5.5, 2026-12-04"
tags: [handover, night-run, lanes]
target_ref: 85c55bbbc
status: pending
session: "claude-code/claude-bddh-coding-harness"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

Night run `2026-12-03-a` goes on until 14:00 CET on 2026-12-04. It took over the
Antigravity session of the evening before. Merged since then: PR #495, #497 and
#499. One new decision pull request is ready (#500), one repaired pull request
waits for its merge (#493). Seven changes wait for an answer from the maintainer;
every question stands with context and recommendation in its bead. The run lost
about 30 minutes (04:14 to 04:41 CET) and about 3 hours (06:31 to 09:41 CET) to
the Claude usage limit.

## Next step

Read "Needed from the maintainer" from the top. Number 1 and 2 are commands,
number 3 has a deadline.

## Needed from the maintainer

1. **Merge PR #493** (document gates before the first model call,
   `coding-harness-yv9i.3`): CI green. It fell out of the queue once because of a
   test on `main`; the test is adapted.
2. **PR #500** (five read-only agents carry no shell, `coding-harness-5ane.22`):
   CI green. Apply the rule edit first; the tested patch is in the pull request
   and in `~/.local/state/coding-harness/night/2026-12-03-a/rb-a2.patch`.
3. **Deadline 2026-12-08, implement stops** (`coding-harness-wq1m`, one model
   registry): `implement` checks the Z.ai terms before any route and refuses once
   they have expired. Recommended: a small change of its own before that day.
   The other questions of this bead can wait.
4. **Who writes the rule-set edit on a decision branch?** One answer frees
   `coding-harness-5ane.25` (CODEOWNERS) and `coding-harness-5ane.21` (identity of
   commits on decisions). Recommended: the orchestrator commits exactly the planned
   edit, the merge stays yours.
5. **Where does the silencer test stop?** (`coding-harness-5ane.23`, hooks must not
   swallow errors.) Recommended: deliberate hiding is a named limit.
6. **Lane driver** (`coding-harness-z40g`): three allowed steps can never arrive.
   Recommended: leave them unreachable for now.
7. **Readable research** (`coding-harness-0yui`): two questions about a missing file.
8. **Night allow list and `/night`** (`coding-harness-oswk`): two questions. Its pull
   request decides what unattended sessions may do, so you merge it.
9. **Markdown gate** (`coding-harness-3rtn`, fewer review rounds): as decided it would
   turn almost every pull request red (826 errors on that branch alone).
   Recommended: not for `plans/changes/` and not for line length.
10. **One night launcher for every harness** (`coding-harness-a6ns.5`): research
    complete, five questions.
11. **LakeSwitch pilot expires 2026-12-15** (`coding-harness-3ar`): the replacement is
    not built; moving the date needs a decision pull request in lakeswitch-ai.

## Decisions and preferences

- 2026-12-03, maintainer: the night run continues until 14:00 CET; three idle sessions
  were closed; Claude Code holds the tracker alone.
- 2026-12-03, maintainer: `night.py` must work for Claude Code, Codex, OpenCode,
  Antigravity and Pi (`coding-harness-a6ns.5`).
- 2026-12-03, maintainer: fewer review rounds in two steps; the reviewer without a
  fixed role follows as `coding-harness-y67f`.
- This run used auto mode instead of `night.py`. The reason given at the start was
  wrong; `coding-harness-oswk` carries the correction.
- The orchestrator edited neither `decisions/gates.yaml` nor
  `docs/governance/regelwerk.md`.

## Open work and blockers

Task status stays in Beads. P1 count at 09:45 CET: 10 beads without epics (cap 10).

- **Running:** `coding-harness-har2.1` (findings name their mechanism), phase-6
  re-check 5; every earlier re-check found one or two parsing cases, all repaired.
  `coding-harness-3rtn`, repair of one finding of lens 2 of 5; lenses 3 to 5 and
  phase 6 follow. Two findings without a line number wait in its bead notes.
- **Not started:** `coding-harness-s9r` (isolate writing attempts) waits until the open
  runner pull requests have merged (#493).
- **New beads:** `coding-harness-a6ns.5`, `coding-harness-y67f`, `coding-harness-j8bl`
  (the runner never writes the hand instruction).
- The commit hook runs the system Python 3.9 and does not stamp dates; put
  `.venv/bin` first on the PATH before a commit.

## Working state and parallel-session boundary

- Main checkout: branch `main`, not updated since 2026-12-02.
- State of the run: `~/.local/state/coding-harness/night/2026-12-03-a/` (`lanes.txt`
  names every lane, its worktree and its next step).
- Pushed branches waiting for answers: `feat/one-model-registry`,
  `feat/guard-no-silencer`, `feat/advance-verb`, `feat/research-synthesis`,
  `feat/codeowners-coverage`, `feat/night-launcher`, `feat/night-allow-list`.
- The session in tmux `claude-bddh-coding-harness` writes the tracker until 14:00 CET.

## Validation

- `make verify` green before each phase-6 review: `9b44c9c92` (#500), `86acd9af4`
  (`guard-no-silencer`), `62fae821d` (`advance-verb`), `329460196` (`review-mechanism`).
- `review-fewer-rounds`: the last full run had three red load-sensitive tests (green
  alone, three times); later repairs were tested in parts only.

### Findings per model

`origin/main` @ `85c55bbbc`, 2026-12-04 09:45 CET:

| Model | Raised | Defects accepted | Questions settled | Rejected |
|---|---:|---:|---:|---:|
| cat-jam-free | 3 | 3 | 0 | 0 |
| deepseek-v4-pro | 19 | 18 | 0 | 1 |
| deepseek-v4.1-flash | 433 | 423 | 0 | 10 |
| glm-5.2 | 8 | 8 | 0 | 0 |
| glm-5.3 | 75 | 70 | 0 | 5 |
| glm-5.3-flash | 199 | 195 | 0 | 4 |
| gpt-6.1-sol | 384 | 364 | 0 | 7 |
| gpt-6.1-terra | 123 | 109 | 0 | 11 |
| hy3 | 81 | 70 | 0 | 11 |
| hy4-flash-free | 32 | 28 | 0 | 4 |
| hy4-preview | 86 | 81 | 0 | 5 |
| kimi-k2.7-code | 20 | 19 | 0 | 1 |
| kimi-k3 | 14 | 14 | 0 | 0 |
| longcat-2.0 | 74 | 71 | 0 | 3 |
| longcat-2.5-free | 13 | 11 | 0 | 2 |
| longcat-2.5-preview-free | 1 | 1 | 0 | 0 |
| mimo-v2.5 | 41 | 40 | 0 | 1 |
| mimo-v2.6-flash | 282 | 274 | 0 | 8 |
| mimo-v2.6-pro | 168 | 155 | 0 | 13 |
| minimax-m3 | 20 | 20 | 0 | 0 |
| minimax-m3.1-flash | 35 | 33 | 0 | 2 |
| qwen3.7-plus | 28 | 20 | 0 | 8 |
| qwen3.8-flash | 188 | 180 | 0 | 8 |
| step-5-preview | 10 | 10 | 0 | 0 |
| unattributed | 111 | 108 | 0 | 3 |

Unmerged branches that gained rows this night, as the difference to `origin/main`
(`read-only-agents-no-shell`: to its merge base `732af4e9e`):

| Branch | Model | Raised | Defects accepted | Questions settled | Rejected |
|---|---|---:|---:|---:|---:|
| `test/read-only-agents-no-shell` @ `cca356b82` | deepseek-v4.1-flash | +1 | +1 | 0 | 0 |
| | gpt-6.1-terra | +1 | 0 | 0 | 0 |
| | mimo-v2.6-flash | +1 | +1 | 0 | 0 |
| | qwen3.8-flash | +1 | +1 | 0 | 0 |
| `feat/guard-no-silencer` @ `b3b5d7a86` | deepseek-v4.1-flash | +3 | +3 | 0 | 0 |
| | gpt-6.1-terra | +7 | +3 | 0 | 0 |
| | mimo-v2.6-flash | +1 | +1 | 0 | 0 |
| | qwen3.8-flash | +4 | +4 | 0 | 0 |
| `feat/review-mechanism` @ `a7550ca39` | deepseek-v4.1-flash | +4 | +4 | 0 | 0 |
| | glm-5.3-flash | +2 | +2 | 0 | 0 |
| | gpt-6.1-terra | +4 | +4 | 0 | 0 |
| | mimo-v2.6-flash | +1 | +1 | 0 | 0 |
| | qwen3.8-flash | +1 | +1 | 0 | 0 |
| `feat/advance-verb` @ `2b8b87206` | deepseek-v4.1-flash | +2 | +2 | 0 | 0 |
| | glm-5.3-flash | +2 | +2 | 0 | 0 |
| | gpt-6.1-terra | +3 | +2 | 0 | 0 |
| | mimo-v2.6-flash | +2 | +2 | 0 | 0 |
| | qwen3.8-flash | +4 | +4 | 0 | 0 |

`feat/review-fewer-rounds` has released no rows yet.

## Addendum 2026-12-04 14:10 CET: end of run 2026-12-03-a

The run reached its target end. This addendum was written ten minutes late.

- **`coding-harness-har2.1`** (findings name their mechanism) is parked since 10:16 after
  six phase-6 reviews; `make verify` green on `a7550ca39`. Question: which spellings of a
  location the runner must count. Recommended: the spec names them.
- **`coding-harness-5ane.21`** (real identity on decision commits) is parked after
  spec-review round 3. It needs answers to S-23, S-24 and S-25 and to number 4 above.
- **`coding-harness-3rtn`** (fewer review rounds): lenses 1 to 3 of 5 are repaired
  (`2ef28a40a`, pushed). Lens 4 found nine helper functions that only tests call, so
  several criteria looked met without taking effect. Nine rows are taken; the repair had
  not started at 14:05, because two rows still lacked a decision. After it: lens 5,
  phase 6, decision pull request.
- **Pull requests:** #493, #500 and #501 are open and were green at 14:05.
- The maintainer asked for a new night run until Saturday, 2026-12-05, 14:00 CET. It is
  run `2026-12-04-a`.
