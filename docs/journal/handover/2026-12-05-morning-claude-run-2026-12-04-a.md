---
title: "Session handover — 2026-12-05 morning: Claude Code night run 2026-12-04-a"
category: handover
created: 2026-12-05
updated: 2026-12-05
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "Opus 5.5, 2026-12-05"
tags: [handover, night-run, lanes]
target_ref: 4fd4ad61d
status: pending
session: "claude-code/claude-bddh-coding-harness"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

## Where we are

Night run `2026-12-04-a` goes on until 14:00 CET on Sunday 2026-12-06 (extended by
the maintainer on 2026-12-04). Four pull requests are green and wait for the
maintainer's merge: #500, #502, #503 and #504. Eight changes wait for an answer from
the maintainer; each question stands with context and recommendation in its bead.
Three lanes run. The run lost time to the Claude usage limit (2026-12-04 23:14 to
2026-12-05 00:44 and 05:05 to 05:44 CET), to a question dialog that blocked the run
(2026-12-04 about 15:27 to 19:48 CET), and between 08:18 and 10:44 CET on
2026-12-05 no lane moved (cause not measured).

**New on 2026-12-05 07:24 CET:** Z.ai answers `unrecognized_model` for
`glm-5.3-flash`. `implement` and small `explore` calls on `main` fail without the
`--stage2-off` switch. PR #504 removes that route; until it merges, the run uses the
switch with that reason.

## Next step

Read "Needed from the maintainer" from the top. Number 1 has a deadline.

## Needed from the maintainer

1. **Merge #504** (`implement-without-zai`, bead `coding-harness-364q`, implement on
   Sonnet then Codex): needed before 2026-12-08, and since 2026-12-05 already needed
   for a normal `implement`.
2. Merge #500 (`read-only-agents-no-shell`, RB-A2 names the test that keeps
   read-only agents without a shell), #503 (`guard-no-silencer`, guard hooks are
   never silenced and start no other program) and #502 (`review-mechanism`,
   findings name their mechanism). #500 and #503 both raise the rule-set version
   (9.0.1 and 10.0.0); whichever merges second needs its version line merged.
   The enqueue of #502 without `--maintainer` was refused by the permission
   classifier on 2026-12-05 04:03; the run does not retry it.
3. Answers, each in its bead's notes with options and a recommendation:
   - `coding-harness-5ane.21` (commit identity): may the orchestrator write the
     `commit_identity_anchor` line in `decisions/adoption.yaml` on the branch?
     Recommended: yes. Asked in chat.
   - `coding-harness-m77s` (runner uses the caller's Claude profile): the profile
     also carries the personal CLAUDE.md, settings and hooks into every runner call
     (review row L1-8). Recommended: B, only the login, measured first.
   - `coding-harness-a6ns.5` (one night launcher): nine grouped questions N1-N9 for
     79 research items. Recommended: A for each.
   - `coding-harness-3rtn` (fewer review rounds): P6-1, a missing section counts as
     legacy. Recommended: yes. Also the AGENTS.md and README.md text in its PR.
   - `coding-harness-z40g` (advance verb): `release-loop` has no use. Recommended: A.
   - `coding-harness-oswk` (night allow list): L2-2, `Bash(git *)` allows aliases and
     `-c`. Recommended: A, an explicit list of git subcommands.
   - `coding-harness-5ane.25` (CODEOWNERS coverage): S-14, S-15, S-18.
     Recommended: A.
   - `coding-harness-wq1m` (one model registry): seven readings of spec-review round
     2. Recommended: A for each.
4. `plans/changes/night-allow-list/research.md` still names a home path with the
   user name four times; the run redacted it in the findings only.

## Decisions and preferences

- The maintainer works on the phone: links, no terminal commands; questions in chat
  only, never in a dialog; a recommendation that "Ja" accepts, plus two
  alternatives.
- The orchestrator may commit the planned rule-set edit on decision branches; the
  merge stays the maintainer's.

## Open work and blockers

| Lane | Bead | State |
|---|---|---|
| research-synthesis | `coding-harness-0yui` readable research synthesis | new tests green by hand; 15 older swarm tests red; implement restarted on Sonnet |
| minor-rows-do-not-hold | `coding-harness-fyf8` small rows do not hold a lane | spec-review round 1 answered as details, redrafted; round 2 running |
| model-catalog-catch-up | `coding-harness-xzjs` model list catches up with the catalog | drafted; spec-review round 1 running |
| commit-identity | `coding-harness-5ane.21` | review round 1 (25 rows) untriaged; waits for the anchor answer |
| runner-caller-profile | `coding-harness-m77s` | review round 1 (12 rows); waits for L1-8 |
| night-launcher | `coding-harness-a6ns.5` | Q-1 to Q-5 recorded; waits for N1-N9 |
| isolated-attempts | `coding-harness-s9r` | ready once #504 merges |

## Working state and parallel-session boundary

- State of the run: `~/.local/state/coding-harness/night/2026-12-04-a/`
  (`lanes.txt`, `lane-watch.log`).
- The session in tmux `claude-bddh-coding-harness` writes the tracker until
  Sunday 14:00 CET.

## Validation

- `research-synthesis` at `wip` commit of 2026-12-05 10:48 CET: full suite 15 failed,
  7916 passed (measured 2026-12-05 10:20 CET).
- `commit-identity` rule edit: 303 tests of the touched files pass.

### Findings per model

`origin/main` @ `4fd4ad61d`, 2026-12-05 10:50 CET:

| Model | Raised | Defects accepted | Questions settled | Rejected |
|---|---:|---:|---:|---:|
| cat-jam-free | 3 | 3 | 0 | 0 |
| deepseek-v4-pro | 19 | 18 | 0 | 1 |
| deepseek-v4.1-flash | 437 | 427 | 0 | 10 |
| glm-5.2 | 8 | 8 | 0 | 0 |
| glm-5.3 | 75 | 70 | 0 | 5 |
| glm-5.3-flash | 204 | 200 | 0 | 4 |
| gpt-6.1-sol | 384 | 364 | 0 | 7 |
| gpt-6.1-terra | 124 | 110 | 0 | 11 |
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
| qwen3.8-flash | 196 | 188 | 0 | 8 |
| step-5-preview | 10 | 10 | 0 | 0 |
