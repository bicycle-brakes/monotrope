---
title: "Plan — setup-timeout-test-clock"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-18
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

All edits in `tests/test_worktree_setup_hook.py`:

1. `MAKE_STUB`: right after the `-C` line, when `STUB_MAKE_STALL_FIRST` is set, `sleep` that long; everything after it stays. `BD_STUB`: when `STUB_BD_SLEEP` is set, `sleep` that long before the exit.
2. `Lane.git` and `Lane.add_worktree` take a keyword `pass_fds` (default `()`) and hand it to `subprocess.run`; every other call stays as it is.
3. A helper `_add_worktree_with_pipe(lane, **extra)`: `os.pipe()`, `lane.add_worktree(pass_fds=(write,), **extra)`, close the write end, then the writer wait (spec Terms, changed in spec-review round 4, decisions Q-3): read the read end until end of file, draining any data, with `select` up to an emergency limit of 30 s; end of file means no writer is left, the limit means one is; close the read end; return the process, the worktree path and whether a writer was left. The wait is one function whose limit is a parameter (30 s for the timeout tests); the positive control calls the same function with a limit of 0 s, the single read spec `[DETAIL] S-10` keeps for it, so its branch that reports a writer at the limit is exercised (spec-review row S-14). `make-woke` is read after the wait (`[DETAIL] S-12`), and the wait blocks with `select`, no `time.sleep` (`[DETAIL] S-13`). A red run ends the stub's process group through `_end_overdue_make`, under the kill condition in decisions Q-1.
4. A helper `_assert_overdue_make_stopped(lane, proc, worktree, writer_left)`, every message carrying `proc.stderr`: exit 0; `lane.record("make-woke") == []`; `writer_left` is false; `lane.record("make")` is `[]` or `[f"{worktree}|venv"]`; no "not started" in stderr; exactly one failure line, containing `make venv timed out`, matching `\b2s\b` and naming `lane.log(worktree)`; no record of `install`, `python` or `pi`; exactly one summary line (`_results`).
5. `test_setup_timeout_stops_and_reports_step_and_limit`, rewritten under its name: `_add_worktree_with_pipe(lane, HARNESS_LANE_SETUP_TIMEOUT="2", STUB_MAKE_SLEEP="60")`, then the helper. No `time.monotonic`, no `time.sleep`.
6. `test_setup_timeout_holds_on_a_slow_machine`, new, after it: the same call (`STUB_MAKE_SLEEP="60"` kept, spec `[DETAIL] S-9`) plus `STUB_MAKE_STALL_FIRST="60"` and `STUB_BD_SLEEP="4"`, timed with `time.monotonic`; the helper; then, as proof that the simulation took effect, `lane.record("make") == []`, `lane.record("bd")` not empty, and an elapsed time of at least 6 s (a lower bound from fixed sleeps; load only raises it). No `time.sleep`.
7. `test_test_pipe_reports_a_running_child`, the positive control (spec Terms): `STUB_MAKE_CHILD="60"` and no setup limit must leave a writer; its planted fault withholds the write end from `git`.

Targeted verification: `.venv/bin/python -m pytest tests/test_worktree_setup_hook.py -q`

Full verification: `python3 scripts/jobs.py start -- make verify`

Do not touch `.beads/hooks/post-checkout`, the `_clock_env` shims, or the other tests of the file (`test_without_perl_*` keep their own time bounds). Phase 1 was written by hand on 2026-12-16 by the orchestrating session's sub-agent (model `claude-opus-5-5`), not through the runner's explore route. This bounded change has no design phase. Named limit (decisions.md, R1-2): a stop that comes late inside the Perl script itself is no longer detected in seconds. Named limit (findings S-11): criterion 4's refutation does not itself name a slow-machine test that leaves a check out; the plan holds it instead, since both timeout tests call `_assert_overdue_make_stopped`, and the slow test adds only its own proof that the simulation took effect.

## Criterion ledger

- 1: tests/test_worktree_setup_hook.py::test_setup_timeout_stops_and_reports_step_and_limit — a hook that waits for the overdue step: the stub's end marker exists at the return
- 2: tests/test_worktree_setup_hook.py::test_setup_timeout_stops_and_reports_step_and_limit — a hook that leaves the step running: the writer wait reaches its emergency limit
- 3: tests/test_worktree_setup_hook.py::test_setup_timeout_stops_and_reports_step_and_limit — a non-zero exit, a failure line without step, limit or log, a "not started" report, a later step's record, or not one summary line
- 4: tests/test_worktree_setup_hook.py::test_setup_timeout_holds_on_a_slow_machine — a check that demands a record of the stub or bounds the elapsed time from above, or a stub that ignores its stall
- 5: not a test — the review reads both timeout tests for an upper bound on elapsed time or a `time.sleep`

## Runner route — 2026-12-16

Stage-1 route: implement · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-18

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-18

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Time used

2026-12-16 17:34:23–17:36:13 UTC, 109 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_worktree_setup_hook.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-17 23:49:11–23:50:52 UTC, 101 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-17 23:54:05–23:54:44 UTC, 39 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
