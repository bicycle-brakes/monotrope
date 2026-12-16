---
title: "Plan — setup-timeout-test-clock"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-bxxt.25
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-16", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, tests]
---

# Plan — setup-timeout-test-clock

```text
For you:     A full make verify no longer goes red on the setup-timeout test when another lane loads the machine.
Done when:   The rewritten test and a new slow-machine test pass, and planted hook faults (waits for the step, leaves it running) turn them red.
Appetite:    1 hour for phase 4, including repairs; stop at the limit.
Not now:     The hook itself and the other wall-clock checks in the same test file.
Pre-mortem:  suppose it failed: most likely because a check still waits on the stub starting within the 2 s limit.
Starts unless you say stop.
```

## Steps and files

1. `tests/test_worktree_setup_hook.py`, the stubs:
   - `MAKE_STUB`: right after the `-C` line, append its own process id (`echo $$`) to `$STUB_RECORD_DIR/make-pid`, then, when `STUB_MAKE_START_DELAY` is set, `sleep` that long; only then the existing start record. The rest stays.
   - `BD_STUB`: when `STUB_BD_SLEEP` is set, `sleep` that long before the exit.
2. `tests/test_worktree_setup_hook.py`, one helper `_assert_overdue_make_stopped(lane, proc, worktree)` used by both tests below, every message carrying `proc.stderr`: exit 0; `lane.record("make-woke") == []`; for each id in `lane.record("make-pid")`, `kill -0` fails (if it succeeds, kill that id and fail); `lane.record("make")` is `[]` or `[f"{worktree}|venv"]`; no "not started" in stderr; exactly one failure line, containing `make venv timed out`, matching `\b2s\b` and naming `lane.log(worktree)`; no record of `install`, `python` or `pi`; one summary line (`_results`).
3. `tests/test_worktree_setup_hook.py::test_setup_timeout_stops_and_reports_step_and_limit`, rewritten under its name: `lane.add_worktree(HARNESS_LANE_SETUP_TIMEOUT="2", STUB_MAKE_SLEEP="60")`, then the helper. No `time.monotonic`, no `time.sleep`.
4. `tests/test_worktree_setup_hook.py::test_setup_timeout_holds_on_a_slow_machine`, new, after it: the same call plus `STUB_MAKE_START_DELAY="60"` and `STUB_BD_SLEEP="3"`; the helper; then `lane.record("make") == []` (the stub never wrote its start record), `lane.record("bd")` not empty, and the elapsed time of `git worktree add` at least 6 s — a lower bound that only grows under load, showing the old 6 s bound would have been crossed.

Targeted verification: `.venv/bin/python -m pytest tests/test_worktree_setup_hook.py -q`

Full verification: `python3 scripts/jobs.py start -- make verify`

Do not touch `.beads/hooks/post-checkout`, the `_clock_env` shims, or the other tests of the file (`test_without_perl_*` keep their own time bounds). Phase 1 was written by hand on 2026-12-16 by the orchestrating session's sub-agent (model `claude-opus-5-5`), not through the runner's explore route. This bounded change has no design phase.

## Criterion ledger

- 1: tests/test_worktree_setup_hook.py::test_setup_timeout_stops_and_reports_step_and_limit — a hook that waits for the overdue step: the stub's end marker exists at the return
- 2: tests/test_worktree_setup_hook.py::test_setup_timeout_stops_and_reports_step_and_limit — a hook that leaves the step running: the recorded process id still exists
- 3: tests/test_worktree_setup_hook.py::test_setup_timeout_stops_and_reports_step_and_limit — a failure line without step, limit or log, a "not started" report, or a later step's record
- 4: not yet written tests/test_worktree_setup_hook.py::test_setup_timeout_holds_on_a_slow_machine — a check that demands the stub's start record or bounds the elapsed time from above

## Time used
