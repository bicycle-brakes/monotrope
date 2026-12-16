---
title: "Research — setup-timeout-test-clock"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-bxxt.25
class: bounded
neighbours: [plans/changes/archive/2026-12-07-worktree-setup-hook-race/spec.md]
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-16", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research, tests]
---

# setup timeout test clock — Research

Phase 1 written by hand by a sub-agent of the orchestrating session on 2026-12-16, on `origin/main` at `28bcc4735`. The runner's explore verb was not used: on the night of 2026-12-15 its Haiku exploration produced nothing for a bounded change, and the orchestrating session asked for this phase by hand. Every statement names its source; what was not read is listed at the end.

## Topic (bead coding-harness-bxxt.25)

> Class: bounded.
>
> Why (measured 2026-12-15 by the sub-agent of the change night-status, bead coding-harness-a6ns.16): `tests/test_worktree_setup_hook.py::test_setup_timeout_stops_and_reports_step_and_limit` failed in the runner's full make verify (job 20261215T220149Z-5f742a: 9,747 passed, 1 failed, "the overdue step ran on for 9.1s", limit below 6 s) and so refused an implement attempt that touches neither the hook nor its test. In the worktree with the attempt's code 2 of 7 runs were red (once the timeout, once "make venv never started") at a machine load of about 4.7; later 6 of 6 green at a load of 1.35. A second lane was running at the time. A red run on the base commit was not observed.
>
> What: the test measures real elapsed time under load. Make it independent of machine load (a controlled clock or a bound that does not race the scheduler), the way bead coding-harness-q0l5 and pull request 568 treat the step-budget test. With two lanes per night this test can refuse any attempt that triggers a full verify.

## What exists today

- **The test** (`tests/test_worktree_setup_hook.py::test_setup_timeout_stops_and_reports_step_and_limit`, "Criterion 11 (worktree-setup-hook-race, criteria 3 and 4)"). It runs `git worktree add` through the fixture `lane` with `HARNESS_LANE_SETUP_TIMEOUT=2` and `STUB_MAKE_SLEEP=6`, and asserts, in this order: exit 0; `elapsed < 6` seconds of wall time around the whole `git worktree add` ("the overdue step ran on for …"); the `make` stub's record equals `<worktree>|venv` ("make venv never started"); no "not started" in stderr; exactly one `LANE SETUP FAILED:` line naming `make venv timed out`, `2s` and the log path; no record of `install`, `python` or `pi`; one summary line. It then sleeps until 7.5 s after its start and asserts that the stub never wrote `make-woke` ("the overdue step was not stopped").
- **The stub** (`tests/test_worktree_setup_hook.py::MAKE_STUB`). A `/bin/sh` script: it records `<pwd>|<args>` into `$STUB_RECORD_DIR/make` as its first real command, then with `STUB_MAKE_SLEEP` runs `sleep` in the foreground and afterwards appends `woke` to `make-woke`. It records no process id of its own (it records child ids only for `STUB_MAKE_CHILD` and `STUB_MAKE_STUBBORN`).
- **The hook under test** (`.beads/hooks/post-checkout`, function `_ls_step`, Perl one-liner `_ls_perl`). With Perl on `PATH`, each step runs under `perl -e "$_ls_perl" <seconds left> <command…>`: Perl forks, the child takes its own process group and `exec`s the command; the parent arms `alarm <seconds>` and waits. On the alarm it sends TERM to the group, sleeps 1 s unconditionally, sends KILL, reaps the child with `waitpid`, prints `lane setup: stopped after <t>s` and exits 124. `_ls_step` reports `<label> timed out at the <limit>s setup limit` when the exit is 124 and `date +%s` has reached the deadline; later steps are then skipped (`_ls_stopped`). The first step receives the whole limit (`_ls_left=$_ls_limit`); the deadline is set after the trust check (`_lane_setup`).
- **Fixed time inside one timeout run.** From the hook: 2 s alarm plus the unconditional 1 s sleep of the alarm handler, so about 3 s of the test's 6 s bound are spent by design; the rest of the bound covers Git's own checkout, the trust check (`git rev-parse`, `git merge-base`), the `bd` stub and every process start.
- **Measured margin (2026-12-16, this worktree at `28bcc4735`, no other job running, load about 2).** A scratch probe (not committed) importing the test module's fixture timed `git worktree add` three times: the timeout run took 3.17–3.26 s, a run with a fast setup 0.21–0.30 s, a run without setup 0.06–0.09 s. The failing run's 9.1 s is therefore about 6 s of overhead beyond the fixed 3 s, roughly twenty times the usual overhead.
- **The failing run.** The night-status worktree's findings (`plans/changes/night-status/findings.md` on branch `feat/night-status`, read in that worktree, not changed) quote the traceback: `assert elapsed < 6` failed with `9.096805916167796` on xdist worker `gw0`; the whole suite took 1055.70 s (`1 failed, 9747 passed, 17 skipped`). The job's own log (`~/.local/state/coding-harness/jobs/20261215T220149Z-5f742a.log`) holds only the runner's summary lines.
- **Reproduction attempts (2026-12-16, scratch scripts, not committed; every load process was started and stopped by this session).** All green: 5 of 5 single runs without added load; 10 of 10 single runs beside 48 CPU-bound loops (load average 51); 10 of 10 beside 24 loops of process starts and `git status` (load average about 45); 4 of 4 runs of the whole test file with 12 xdist workers beside those 24 loops (load average up to 61). The failure was not reproduced on this machine today; the bead's own counts (2 of 7 red at load about 4.7) stand as the only observation of it.
- **Three wall-clock dependencies in the test** (read from the test's code):
  1. `elapsed < 6` bounds the whole `git worktree add`, including work the limit does not govern (checkout, trust check, `bd`, process starts). A slow machine crosses it with a correctly working hook — the observed failure.
  2. `lane.record("make") == [<worktree>|venv]` requires the stub to start and write its record within the 2 s alarm. If the process start takes longer, the hook correctly stops a step that never got going and still reports `make venv timed out`, but the test fails with "make venv never started". The same message also appears for any other path that never runs `make` (for example a skipped setup), because the assertion message does not carry the hook's stderr; which of the two the bead's second red run was is not established.
  3. The final `time.sleep` to 7.5 s and the `make-woke` check depend on the stub having started early: a stub that started more than 1.5 s late and was not stopped would write `woke` after the check, so this part can miss a real fault under load (a false green, not a false red). It also costs about 4.3 s of sleep in every run.
- **Controlled-clock precedent in the same file.** `tests/test_worktree_setup_hook.py::_clock_env` puts `git`, `date` and `perl` shims first on `PATH` for a direct hook call; the `perl` shim (`CLOCK_PERL_STUB`) records the alarm it was given and runs the step without one. It serves `test_trust_check_does_not_consume_setup_budget` and `test_a_step_never_started_names_the_step_that_used_the_budget`. Because that shim never fires an alarm, it cannot show that an overdue step is stopped; only the real Perl wrapper does that.
- **Precedent elsewhere.** Draft pull request #568 ("the step-budget test runs on a controlled clock", bead coding-harness-q0l5, read with `gh pr view 568`, not changed) rewrites a scheduler test in `tests/test_stage2.py` so that gates and admission are doubles on a fake clock and asserts the allowance each gate receives. There the code under test is Python and accepts injected doubles; the hook here is a shell script whose limit is enforced by a real `alarm`.
- **Neighbouring wall-clock tests in the same file, outside the bead.** `test_without_perl_a_hanging_step_still_stops` bounds elapsed time at 20 s for a stub sleeping 30 s; `test_without_perl_the_watchdog_ends_the_steps_children` and `test_without_perl_a_child_ignoring_term_is_killed` sleep 1 s before checking a child id; `test_setup_finishes_before_worktree_add_returns` uses a 1 s stub sleep without a time bound. None of them is named by the bead or by its observed failures.

## Where it lives

- Test and stubs: `tests/test_worktree_setup_hook.py` (`MAKE_STUB`, `Lane`, `lane`, `_failures`, `_results`, `test_setup_timeout_stops_and_reports_step_and_limit`, `_clock_env`).
- Hook: `.beads/hooks/post-checkout` (`_ls_perl`, `_ls_step`, `_lane_setup`). `.beads/` is a held path for runner attempts (`prompts/03-plan.md`, "Held paths go to the orchestrator").
- Origin of the test's criteria: `plans/changes/archive/2026-12-07-worktree-setup-hook-race/spec.md`, criteria 3 (`make venv` over the budget is reported as timed out at the configured limit) and 4 (later steps do not run).

## What is unclear

1. Whether the bead's "make venv never started" run was an alarm that fired before the stub wrote its record, or a run in which the hook never started `make` at all; the assertion message did not carry stderr, and that run's output was not read (it is not in the repository).
2. Whether the 9.1 s run's 6 s of overhead sat in Git, in the hook's own calls or in the Perl wrapper's start; nothing in the traceback times the parts.

## Files a change would have to touch

`tests/test_worktree_setup_hook.py` (the test and, for a process-id record, `MAKE_STUB`). The hook (`.beads/hooks/post-checkout`) is not needed for any of the three dependencies above, since each lies in the test's assertions; whether it is touched is for the spec to decide.

## What I did not read

- The output of the bead's two red runs in the night-status worktree (2 of 7) beyond the bead's text.
- `scripts/stage2.py`'s verify path and the xdist setup beyond `Makefile`'s `pytest tests/ -q -n auto` line.
- The archived change `2026-12-07-worktree-setup-hook-race` beyond its spec's acceptance criteria.
