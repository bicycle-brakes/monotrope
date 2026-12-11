---
title: "Session handover — 2026-12-11 evening: claude-bddh after night run 2026-12-10-a"
category: handover
created: 2026-12-11
updated: 2026-12-11
direction: framework->framework
provenance: ai-drafted-reviewed
produced_by:
  kind: llm-session
  name: claude-code
  version: "2026-12-11"
tags: [handover, lanes, tracker-grooming]
target_ref: 79d769e4b
status: pending
session: "claude-code/e5cfaeec-41bf-4374-9ee1-aa1a415175f5"
review:
  status: pending
  approved_by: null
  approved_at: null
---

# Resume here

> **Who wrote this file:** the session `claude-bddh-coding-harness` (transcript `e5cfaeec-41bf-4374-9ee1-aa1a415175f5`), on 2026-12-11 at about 17:05 UTC. It took over the watch and night roles of night run 2026-12-10-a at about 13:40 UTC. Their handovers are `2026-12-11-watch-end-run-2026-12-10-a.md` (PR #550) and `2026-12-11-night-end-claude-run-2026-12-10-a.md` (PR #549), both still open at the time of writing. The maintainer stopped tracker writes by this session at 17:05 UTC ("bitte schreibe nicht mehr in den tracker"), so the next session is the one writer.

**Two phase-6 reviews are still running at handover.** Both were started by this session, and nobody has read their results yet:

1. **#547 time limits** (bead `coding-harness-yv9i.7`, lane `runner-call-time-limits`, head `9ae789e5f`): job `20261211T164657Z-2dc809`.
2. **Pi pin** (bead `coding-harness-r2cn`, lane `pi-pin-1-8-0`, head `47b06fb9a`): job `20261211T164912Z-a7d834`.

Read each result with `python3 scripts/jobs.py list` and the job log under `~/.local/state/coding-harness/jobs/`. Then commit the appended phase-6 block in the lane's `findings.md` and push it. All four lane worktrees were clean and pushed at 17:05 UTC.

## The next steps

1. **#547: maintainer's decision "a mit Auflage"** (interview, 2026-12-11; recorded as a note on `coding-harness-yv9i.7`).
   - The normal queue path stays refused for good, because the historical `disagree` marks on L1-3, L4-1 and L5-3 are never rewritten.
   - If the running phase 6 has no open row, every row is `agree` and CI is green: first read whether the gaps of L1-3 and L4-1 were closed by later rounds, and write the result into the PR. Only then enqueue with `scripts/enqueue_pr.py 547 --maintainer`.
   - An open gap means no enqueue and a report to the maintainer.
   - This was the fourth phase-6 round of this lane. Two rounds this afternoon each found a new MAJOR, both taken and repaired:
     - the timeout recovery kept model text: repair r7, `7cbc783a8`;
     - a draft timeout loses its record after an unsafe-directory refusal: repair r8, `9ae789e5f`, Origin `fix-r1`.
2. **Pi pin.**
   - The repair of 2026-12-11 is committed as `e3a743a92`. The runner named two hand steps on the held `model-endpoints.yaml`, and both were already done:
     - L1-1: the `grund` lines already name 1.9.0;
     - L6-4: the test now compares with the merge base.
   - The first phase 6 stopped in `make verify` on the `finding-duplicates` gate, because the L2-3 cell read `duplicate of L1-1 (taken):`. It was fixed by hand in `47b06fb9a`.
   - After a clean phase 6, the maintainer enqueues. The stub `tests/test_pi_pin_1_8_0.py` still needs `git rm` before merge (finding L1-4: the model has no delete tool, and the orchestrator's `git rm` is denied).
3. **Supervisor skeleton** (bead `coding-harness-a6ns.10`, lane `supervisor-skeleton`):
   - All five review lenses ran. Round 5 is committed as `1a6a13cc9`.
   - 22 rows from rounds 1–5 are untriaged in `~/.local/state/coding-harness/stage2/supervisor-skeleton@daa14948/loop.md`.
   - Triage, then repair (a test job).
4. **6swr research** (bead `coding-harness-6swr`, lane `research-blocking-items`, class feature):
   - The swarm run `bc7098fb` is committed as `b9d5e5c3e`.
   - `check_research_handoff.py --change research-blocking-items` lists **88 pending items**: 77 decision, 9 disagreement, 1 neighbour contradicts, 1 neighbour split. This is the very problem the bead is meant to remove.
   - This session's proposal was put to the maintainer and is unanswered: read the 88, fold duplicates, ask only the real decisions (estimated 10–15) in interview form, and confirm the rest as one collected recommendation.
   - The research ran with `XDG_STATE_HOME` set by hand to the shared research state folder under `/Users/Shared/` (bead `coding-harness-nxdy`).

## Decisions of the maintainer in this session (2026-12-11, verbatim answers)

Each one is also recorded as a bead note, except where marked.

| Question | Answer | Recorded on |
| --- | --- | --- |
| Lanes: "kannst du noch eine dritte lane belegen?", then "lasse 3 lanes laufen" | three lanes | — (this file) |
| Open lane for bead 6swr, class? | "ja, mit feature" | the lane itself (`research.md` header `class: feature`) |
| 1/10: how #547 enters the queue | "a mit Auflage" | `coding-harness-yv9i.7` |
| 2/10: two test jobs at once? | "a" (allowed while the verify lock reports enough memory); recommendation was b | `coding-harness-bw73.5`, `coding-harness-oag7` |
| 3/10: tools call system python3 | "a" (P1 bug) | `coding-harness-nysb` raised to P1; duplicate `coding-harness-qpoj` closed |
| P1 cap 15: move seven beads to P2 | "ja, setze die sieben auf P2" | the seven beads (`8etv`, `psfl`, `242c`, `2arx`, `a6ns.5`, `a6ns.11`, `a6ns.13`), each with "back to P1 once …" |
| P2 grooming, six packages | "ja, setze Paket N so um" for N = 1…6 | each bead touched |

Questions 4–10 of the ten-question interview were **not asked**; the maintainer switched to the P2 grooming after question 3. The list, as put to him:

- 4: take `mimo-v2.6-flash` out of the review pools until bead `dulf` is solved;
- 5 and 6: `s3kf` coverage storage and class;
- 7 and 8: `vg9` stage 2;
- 9: `bw73.5` where the morning list and the rule text go;
- 10: one handover per run.

## Tracker state (measured 2026-12-11 about 17:00 UTC, `tools/bd list`, epics not counted)

- **P1: 15** (the maintainer's cap). **P2: 83** (was 311 before the grooming). **P3: 255.**
- Grooming: **28 beads closed**, each with its reason in the close reason, several with `--force` because a closed or open blocker was still linked. **200 beads moved P2 → P3**, each with a note "P2 -> P3 … back to P2 when it is needed".
- Finding from the grooming: many parked lanes keep work branches 1,778–2,773 commits behind `origin/main` (eight measured; last commits 2026-11-14 to 2026-11-24, 2–20 own commits each). Reason: `main` grows by about 90 commits a day (5,151 commits but 385 first-parent merges since 2026-10-15), and nothing merges main into parked branches. Beads: `coding-harness-4lve` (parked branches follow main), `coding-harness-xq5p` (merge verb, P1).
- `coding-harness-r2cn` (Pi pin, the night's priority) is P2 in the tracker. Not changed.
- The trust-pyramid run record (bead `coding-harness-5kvq`) was checked: committed in `1d96820bf` and equal to its remote. The bead note that called it uncommitted was outdated, and a correcting note was added.

## Mistakes of this session

1. **Triage error on the Pi pin.**
   - I took L8-1 and L10-1 (`status`/`implementation_status` stale) for repair.
   - A repair may not change lifecycle fields (`scripts/stage2.py:8243`), so all three attempts of repair `d88f75` failed on "no fixed line".
   - Both rows are now `rejected` with that reason. The leftover work of attempt 3 was saved outside the repo and the tree reset; the second repair `a69dbe` then passed.
2. **No waiter after switching to three lanes.** The Pi pin repair failure at 15:35 UTC was noticed about 45 minutes late.
3. **Change folder opened on `main` in the main checkout.** `new_change.py` writes where it runs. The folder was moved into its own worktree and branch, and the main checkout restored; nothing was committed on `main`.
4. **`/workflow-start` failed** under system Python 3.9 (`No module named yaml`). The script was then run with `.venv/bin/python` on the maintainer's word. The cause is bead `coding-harness-nysb` (now P1).

Hand repairs since the takeover: 4 (rm8 reset, bundle record, L2-3 cell form, L8-1/L10-1 status). Field edits in loop records and findings: about 25.

## Working state at handover

- Background on this machine: `caffeinate -i -t 7200` started by this session at about 16:00 UTC, ending about 18:00 UTC.
- Open PRs from this session: #549 (night handover plus addendum), #550 (watch handover). This file comes as its own PR.
- State folder of the run: `~/.local/state/coding-harness/night/2026-12-10-a/` (dialogue export, scratchpad copy of the watch session).
