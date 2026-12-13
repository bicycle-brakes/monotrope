---
title: "Research — research-dispatch-exit-race"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-9yjt
class: bounded
neighbours: []
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# research dispatch exit race — Research

## Topic (bead coding-harness-9yjt)

> 2026-11-25 ~21:00 (session 9200c6b1): failed once inside the full make verify before phase 6 of worktree-setup-hook (load average about 9, several runner calls and verify runs in parallel); three direct reruns passed in 0.2 s each. Measure the failure rate under load and fix the timing assumption at its root.

Stage-2 call, 2026-12-12: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1619 files, 7773 commits, 12 rules.

## Runner exploration — 2026-12-12

## Research: research-dispatch-exit-race (bead coding-harness-9yjt)

Read-only exploration. I edited nothing and ran no command. Sources are file and symbol, as the protocol asks.

### What exists today

- **The dispatcher** is `scripts/stage2_research_dispatch.py`, symbol `dispatch()`. It runs one stage with provider-wide queues, a `gate` and `launcher` supplied by the caller, and returns a `DispatchResult` whose `exit_code` is 2 for a security refusal, 1 for a stage failure or stop, and 0 otherwise. The docstring says it writes no files and knows no models.
- **The exit-code rule** is in the tail of `dispatch()`: `security.is_set()` gives 2; a callback failure or a required slot whose outcome is not `ok` gives 1. The code is computed after every worker has signalled completion through the `finished` semaphore, so the final code does not depend on thread order.
- **Cancellation** is in `supervise()` and `_stop_and_reap()`. When `stop` is set, a running child is terminated, and this is recorded as outcome `cancelled` even when the child exited by itself a moment earlier. The code path is `supervise()`: after `communicate(timeout=TICK)` times out, it checks `stop.is_set()` and calls `_stop_and_reap()` without first checking the return code.
- **The refusal path** is in `launch_next()`: a blocked gate calls `security.set()` and `stop.set()`, then finishes the slot as `refused`.
- **The failing test** is `tests/test_stage2_research_dispatch.py`, function `test_security_exit_overrides_incomplete_exit` (the file header names the module). It runs two slots on the same provider `"go"` (`make_slot` default). The slot `fails` launches `sys.exit(3)`. The slot `bad` has a gate that calls `time.sleep(0.2)` and then returns `blocked=True`. It asserts `outcome == "failed"` for `fails` and `exit_code == 2`.
- **Caller:** `scripts/stage2_research_run.py` calls `dispatch(` (around line 1744) and branches on `result.exit_code == 2` (around line 1762). It does not depend on the outcome label of a single slot.
- **Plan index:** `plans/INDEX.md` lists both `changes/research-dispatch-exit-race/decisions.md` and `research.md` as draft, linked to coding-harness-9yjt.
- **Decision on file:** `plans/changes/research-dispatch-exit-race/decisions.md` records the interview as skipped (bounded, fixed scope). It also says the lane parks and the question goes to the maintainer if the cause is found in production code and not in the test.

### Where the unclear part lies

- **Likely cause (from reading, not measured):** the test's ordering depends on `time.sleep(0.2)`. Both slots share one provider queue with two workers. Worker A pops `fails` first and launches its child; worker B then holds `gate_lock` for 0.2 s and sets `stop`. If the child has not exited within 0.2 s, which is plausible when Python start-up is slow under load, `supervise()` classifies it as `cancelled` and the assertion `outcome == "failed"` fails. The exit code stays 2 either way, which matches the bead's note that the failure was on the assertion under load.
- **Not verified:** I have not run the test under load, so I cannot give a failure rate. The bead asks for that measurement. Reading the code gives the mechanism, not the frequency.
- **Open question for the park clause:** the dispatcher labels a child that exited on its own, just before a stop, as `cancelled`. That is a design choice visible in `supervise()` (the F-34 comment covers the group kill, not this case). The test's assertion relies on it being `failed`. If the maintainer wants a child that has already exited to keep its own outcome, that is a production change, and under `decisions.md` the lane parks and the question goes to the maintainer. I have not decided that question.
- **Not surveyed:** other timing-dependent tests in `tests/` that the 2026-12-11 night-run note mentions. The bead names only this one test.

### Files a change would have to touch

- `tests/test_stage2_research_dispatch.py`: `test_security_exit_overrides_incomplete_exit` (remove the wall-clock wait; have the `bad` gate wait for the `fails` slot to reach a terminal state, for example through `on_terminal`, or for its child to exit).
- `scripts/stage2_research_dispatch.py` only if the maintainer decides the self-exited-child classification in `supervise()` should change. That is the park case.
- `plans/changes/research-dispatch-exit-race/research.md` and `decisions.md`: the runner's write, not this explorer's.

### Neighbours

The header carries `neighbours: []`. Files that mention the dispatcher or research swarm dispatch and may be relevant (existence only, contents not read): `plans/changes/archive/2026-11-06-research-swarm/spec.md`, `plans/changes/archive/2026-12-07-research-swarm-resume/research.md`. The runner decides which of these become neighbours.
