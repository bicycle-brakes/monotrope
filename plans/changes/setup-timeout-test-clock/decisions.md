---
title: "Decisions — setup-timeout-test-clock"
category: decisions
status: draft
implementation_status: none
date: 2026-12-16
created: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-bxxt.25
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — setup-timeout-test-clock

## SKIP · interview

status: skipped
reason: bounded test bug with its scope fixed in the bead — one test of `tests/test_worktree_setup_hook.py` asserts on wall-clock time around a real 2 s setup limit and turned a full `make verify` red under machine load; the bead names the remedy (independence from machine load, as pull request 568 does for the step-budget test) and leaves no choice that changes behavior for anyone. The maintainer was not asked about this change's content. On 2026-12-16 he asked the orchestrating session to fill one more lane ("kannst du eine weitere lane belegen") and decided that the check-chain beads come right after the Codex replacement; the orchestrating session picked this bead for that lane.

## Flash spec round — settled by the orchestrator (2026-12-16)

Fourteen rows of the cheap first round (deepseek-v4.1-flash, five passes); thirteen taken, one in part rejected. They fall into five groups. The redraft by hand works each settlement into `spec.md`; the Opus round reviews the result. Nothing here was run.

- **FS-1 · where the process ids are written (F1-1, F2-1, F3-1, F4-3, F5-1):** the `make` stub appends its shell's id to a record of its own (`make-pid`) as its first action, before the simulated start delay, so the slow-machine run has ids to check and criterion 2 is not vacuous there.
- **FS-2 · which process counts (F4-1):** the stub also records the id of the long `sleep` it waits on, so a hook that signals only the stub's shell and leaves the sleep running is refuted. A zombie no longer runs and counts as gone: the orphaned sleep is reaped by the system, not by the hook, and a check that read a zombie as alive would bring back a dependence on the machine's speed.
- **FS-3 · no upper time bound (F1-2, F2-2, F5-2, F4-4 in part):** the timeout tests bound the elapsed time of `git worktree add` from above nowhere and do not sleep; a new criterion 5 says so. Rejected part of F4-4: a guard against a hook that never returns stays out of scope (new non-goal); no test of this file has one, and the targeted and full test runs keep their own limits.
- **FS-4 · two tests, both in the suite (F3-2, F4-2):** the fast case stays as the rewritten `test_setup_timeout_stops_and_reports_step_and_limit`; the simulated slow machine is one new test beside it; both run in `make verify`, neither is gated by the environment.
- **FS-5 · the slow machine's lower bound and the stderr scope (F2-3, F1-3):** the `bd` stub sleeps 4 s, so the simulated run lasts at least 7 s from fixed sleeps alone (2 s limit, 1 s grace, 4 s), and the slow-machine test may assert at least 6 s without depending on a measured baseline. Only the two timeout tests of this change carry the hook's stderr in their messages; the no-Perl tests stay as they are (non-goal).

## Spec review round 1 — settled by the orchestrator (2026-12-16)

Four Opus rows, all taken; each changes the spec, so a second round reviews the redraft. Nothing here was run.

- **R1-1 · no check waits on the stub's progress (S-1):** the fast case requires neither the stub's start record nor a number of process ids; an id the stub never wrote is not checked. The slow-machine test runs in two stalls, one before the stub's first record (the window of the bead's "make venv never started") and one after its ids, so both windows are exercised on every run.
- **R1-2 · the overdue sleep (S-3):** reading B. The overdue stub sleeps 60 s in both tests. With 6 s, a correct hook would turn the test red whenever the Perl parent handled its own alarm more than 4 s late, which is again a race with the scheduler; a hook that arms a wrong alarm value is caught by `test_trust_check_does_not_consume_setup_budget`, which asserts the value the Perl call receives. A stop late inside the Perl script itself is no longer detected in seconds; that is the accepted cost of dropping the time bound.

## Spec review round 2 — settled by the orchestrator (2026-12-16)

Four Opus rows, all taken; S-6 is MAJOR and changes the spec, so a third round reviews the redraft.

- **R2-1 · the stopping proof without records (S-5, S-6, S-7):** process ids written by the stub can prove a stop only when the stub got far enough to write them, which is again a race with the limit. The redraft hands a pipe's write end to `git worktree add` alone; every process started under the hook inherits it, and once all of them are gone, a read on the other end returns end-of-file. A scratch probe on 2026-12-16 (not committed) showed: with the hook as it is, no writer was left after the return, both for a stub that ran and for one stalled before its first record; with an alarm handler that exits without signalling or reaping the step, a writer was left in both cases. The stub's process-id records and the stall after them are dropped; the slow-machine test keeps the one stall before the first record.
- **R2-2 · exit status and summary (S-8):** both checks stay in the timeout tests and are named in criterion 3.

## Spec review round 3 — settled by the orchestrator (2026-12-16)

The third and last reviewed round: three Opus rows, none a BLOCKER. S-9 and S-10 (`[AMBIGUITY]`) are answered by one `[DETAIL]` line each in the spec's Open decisions, which keeps this review current; S-11 (MAJOR) needs no spec edit and is held by the plan, which makes both timeout tests share one helper carrying every check, and named there as a limit. No further round is needed, so none is asked of the maintainer.

## Spec review round 4 — settled by the orchestrator (2026-12-18)

The fourth round, released by Q-3: four Opus rows, none a BLOCKER. S-12, S-13 and S-15 (`[AMBIGUITY]`) are answered by one `[DETAIL]` line each in the spec's Open decisions (readings B, A, A), which keeps this review current; S-14 (MAJOR) needs no spec edit and is held by the plan: the writer wait is one function with its limit as a parameter, and the positive control calls it with a limit of 0 s, so the branch that reports a writer at the limit is under test. Measured before the commit on 7cfb27ffb: with only the three eligible answers added, `review_admission` admits; with an S-14 line or a body edit added as well, it asks the maintainer to settle S-12 or to authorize round 5. No further round is needed, so none is asked.

## Loop record corrections

[DETAIL] L1-3 (review-loop round 1, taken — not a test): its Origin cell in the local loop record was changed from `change` to `base` by the orchestrating session by hand on 2026-12-17, under the maintainer's standing consent of 2026-12-16 for setting a taken row's Origin to `base` while no repair round has run in the loop (until bead coding-harness-mwzv.14 is merged); no repair had run, one cell changed — 2026-12-17
[DETAIL] L2-1 (review-loop round 2, taken — guard test): its Origin cell in the local loop record was changed from `change` to `base` by the orchestrating session by hand on 2026-12-17, under the maintainer's standing consent of 2026-12-16 for setting a taken row's Origin to `base` while no repair round has run in the loop (until bead coding-harness-mwzv.14 is merged); no repair had run, one cell changed — 2026-12-17
[DETAIL] L2-2 (review-loop round 2): its Where cell in the local loop record was changed by the orchestrating session by hand on 2026-12-18, allowed once by the maintainer that day ("Ja, einmalig"), from `` `tests/test_worktree_setup_hook.py:434` (check asserted at `tests/test_worktree_setup_hook.py:448`; the non-reaped writers originate in `.beads/hooks/post-checkout:16`) `` to `tests/test_worktree_setup_hook.py:434 tests/test_worktree_setup_hook.py:448 .beads/hooks/post-checkout:16` (the same three places); a single cell changed — 2026-12-18
[DETAIL] L3-4 (review-loop round 3, taken — not a test): its Origin cell in the local loop record was changed from `change` to `base` by the orchestrating session by hand on 2026-12-18, under the maintainer's standing consent of 2026-12-16 for setting a taken row's Origin to `base` while no repair round has run in the loop (until bead coding-harness-mwzv.14 is merged); no repair had run, one cell changed — 2026-12-18
[DETAIL] L4-1 (review-loop round 4, taken — guard test): its Origin cell in the local loop record was changed from `change` to `base` by the orchestrating session by hand on 2026-12-18, under the maintainer's standing consent of 2026-12-16 for setting a taken row's Origin to `base` while no repair round has run in the loop (until bead coding-harness-mwzv.14 is merged); no repair had run, one cell changed — 2026-12-18
[DETAIL] L1-3, L2-1, L3-4, L4-1 (hand repair bee8ed8f6, Q-1): the orchestrating session booked their Status and Broke-a-test cells in the local loop record by hand on 2026-12-18 after a backup, as docs/WORKFLOW.md "Hand repairs by the orchestrator" prescribes: L1-3 and L3-4 `fixed — not a test — orchestrator hand edit bee8ed8f6` with `no — not a test`; L2-1 `fixed — guard test — tests/test_worktree_setup_hook.py::test_test_pipe_reports_a_running_child` and L4-1 `fixed — guard test — tests/test_worktree_setup_hook.py::test_setup_timeout_holds_on_a_slow_machine`, each with the mark `yes — guard test — ` and its test; full verify 20261218T002919Z-45b1a5 on bee8ed8f6 green (9743 passed, 17 skipped); review-loop then reported "the loop is finished: round 5 was clean" — 2026-12-18
[DETAIL] P6-1 (phase 6, Opus 5.5, call e7dd658b0c60): its Origin cell in findings.md was changed from `change` to `fix-r1` by the lane's sub-agent on 2026-12-18 at the orchestrating session's request, allowed once by the maintainer that day in the session's dialog ("Ja, einmalig (Empfohlen)"), because the positive control it names came in with the hand repair of the loop rows; a single cell changed — 2026-12-18

## Planted-fault runs (2026-12-18)

[DETAIL] Planted-fault runs against the committed timeout tests at `59eea193e` (scratch test, not committed, importing `tests/test_worktree_setup_hook.py` and replacing only the hook text it copies): an alarm handler that neither signals nor reaps the step turned `test_setup_timeout_stops_and_reports_step_and_limit` and `test_setup_timeout_holds_on_a_slow_machine` red on "a process of the overdue step still runs", and an alarm armed with 0 seconds turned the fast test red on "git waited for the overdue step"; three of three red, 69 s in all; this also shows that the test pipe reaches the step through Git, the hook and Perl, including during the stall before the stub's first record — 2026-12-18

## Q-1 · The loop repair of L1-3, L2-1, L3-4 and L4-1 is finished by hand

asked: 2026-12-18
answer: "Ja"
answered_by: maintainer
status: answered
context: |
  Topic: the loop repair of rows L1-3 (helper docstring overstates what the test pipe shows), L2-1 (positive control that the pipe reaches a live child), L3-4 (a red run leaves the stub's processes running) and L4-1 (the slow test shows the bd sleep only through a record written before it).
  Intention: close the four taken rows before phase 6 without a third runner attempt.
  Today (read on 6b7fadd49, 2026-12-18): two runner attempts failed: job 20261217T234745Z-0fd8f6 exit 1 on the answer form (markup after the test names), job 20261217T235238Z-4b3c81 exit 1 on ruff ARG001 (an unused `pass_fds` argument); attempt 1's cleanup killed a pid read from a file with `pkill -P` and `kill`, which can hit a reaped and reused pid.
  Repository change: the orchestrator's sub-agent for this lane (Claude Opus 5.5) applies attempt 1's saved tree patch, takes from attempt 2 only the stricter `bd-slept == ["slept"]` check and its comment, replaces the cleanup by a guarded group kill, adds the planting branch the slow test needs as a guard test, and proves the result by targeted runs; the orchestrating session books the four rows in the loop record.
  Architecture change: none.

The maintainer answered "Ja" in the orchestrating session's chat to "Soll ich die Reparatur im Setup-Test von Hand fertigstellen, mit abgesichertem `kill`, statt einen dritten Runner-Versuch zu starten?". Kill condition of the cleanup (`_end_overdue_make`): it signals nothing unless the test pipe still had a writer, so a green run sends no signal; even then it sends SIGKILL only to the process group the make stub's own shell leads, and only after `ps` shows that pid alive (not a zombie), leading its own group and running this lane's stub file; a reaped and reused pid fails that check. The positive control sends no signal at all: its child is the expected leftover of a green run and ends after its sleep. Left open: the residual window between the `ps` check and the signal, in which the group's last process could end and its id be reused by a new group leader within microseconds.

In the context of two failed runner repairs of four test-only rows, facing a cleanup that could signal a reused pid, we decided to finish the repair by hand from attempt 1's patch with a guarded group kill, to achieve the rows' fixes before phase 6, accepting a hand repair and a hand booking of the loop record. — 2026-12-18

## Hand-repair proof runs (2026-12-18)

Targeted runs on 6b7fadd49 plus the uncommitted hand repair of `tests/test_worktree_setup_hook.py`, 2026-12-18 from 00:07 UTC, load average 6.00 at the start; no full verify by hand.

```text
$ for i in 1 2 3; do env -u STAGE2_PLANT_FAULT LC_ALL=C .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_worktree_setup_hook.py | tail -1; done
55 passed in 38.13s
55 passed in 37.34s
55 passed in 37.86s

$ env STAGE2_PLANT_FAULT=1 LC_ALL=C .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_worktree_setup_hook.py::test_test_pipe_reports_a_running_child
E       AssertionError: the test pipe did not reach the running child: lane setup: start: ...
1 failed in 0.41s        (exit 1)
$ env -u STAGE2_PLANT_FAULT LC_ALL=C .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_worktree_setup_hook.py::test_test_pipe_reports_a_running_child
1 passed in 0.39s

$ env STAGE2_PLANT_FAULT=1 LC_ALL=C .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_worktree_setup_hook.py::test_setup_timeout_holds_on_a_slow_machine
E           AssertionError: the slow bd stub did not finish its sleep: lane setup: start: ...
1 failed in 3.26s        (exit 1)
$ env -u STAGE2_PLANT_FAULT LC_ALL=C .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_worktree_setup_hook.py::test_setup_timeout_holds_on_a_slow_machine
1 passed in 7.27s
```

A scratch probe (not committed; it imports the test module) showed the kill condition: with the hook's alarm handler stripped of its kill and reap, `_end_overdue_make` sent exactly one SIGKILL, to the stub's group, and no process of that group was left; after a green run it ran no command and sent no signal; with `make-pid` naming a live process that is not this lane's stub, it sent nothing (3 passed in 6.11s).

## Phase-6 hand repair of L3-4 and L1-3 (2026-12-18)

The phase-6 verdict (Opus 5.5, call e7dd658b0c60, reviewed commit bd7e8a5ec) marked L1-3 and L3-4 `disagree`. The orchestrating session decided on 2026-12-18 that the lane's sub-agent (Claude Opus 5.5) repairs both by hand in the test file; the re-check is the runner's `review`.

- L3-4: `_end_overdue_make` now also ends the stub's group when its leader is gone but a member still runs (a hook that kills only the stub's shell leaves its `sleep 60`). Kill condition, unchanged in substance: no signal unless the test pipe still had a writer, so a green run sends none; then SIGKILL only to the group the stub's shell was started to lead, and only after `ps` shows a live member of that group that belongs to this lane (`_lane_owns`: its command names this lane's stub file, or it is a `sleep <n>` whose working directory, read with `lsof`, lies inside this lane's directory). The window between that check and the signal stays, as named in Q-1.
- L1-3 (b): the pipe read now drains what is in the pipe and decides on end of file alone. No process of this file writes into the inherited descriptor (the hook redirects only descriptors 0 to 2, and no stub knows the descriptor's number), so the old single-byte read had no false-red path in practice; one would need a process writing to a descriptor number it never opened. The drain removes even that.
- L1-3 (a) and P6-1: the two `[DETAIL]` lines the orchestrating session asked for are held back, uncommitted: with them, `review_admission` reports the spec review stale ("The final draft after the third round admits one spec body edit only"), which would need the maintainer's round-4 authorization; `detail_body_transition` alone classes the edit as detail-only.

```text
$ (scratch probe, not committed, importing the test module) pytest .../cleanup-probe/test_cleanup_probe.py
6 passed in 8.57s
  red run (alarm handler without kill and reap): one SIGKILL to the stub's group, nothing of the group left
  green run: no command run, no signal
  make-pid naming a live `sleep 30` group leader outside the lane: no signal
  hook that kills only the shell: the shell is gone, its `sleep` lives on in the group; one SIGKILL to that group, nothing left
  data written into the pipe, no writer left: writer_left is False
  data written into the pipe, a writer still open: writer_left is True

$ for i in 1 2 3; do env -u STAGE2_PLANT_FAULT LC_ALL=C .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_worktree_setup_hook.py | tail -1; done
55 passed in 36.39s
55 passed in 35.37s
55 passed in 35.45s

$ env STAGE2_PLANT_FAULT=1 ... tests/test_worktree_setup_hook.py::test_test_pipe_reports_a_running_child
E       AssertionError: the test pipe did not reach the running child: ...
1 failed in 0.31s
$ env -u STAGE2_PLANT_FAULT ... tests/test_worktree_setup_hook.py::test_test_pipe_reports_a_running_child
1 passed in 0.28s
$ env STAGE2_PLANT_FAULT=1 ... tests/test_worktree_setup_hook.py::test_setup_timeout_holds_on_a_slow_machine
E           AssertionError: the slow bd stub did not finish its sleep: ...
1 failed in 3.24s
$ env -u STAGE2_PLANT_FAULT ... tests/test_worktree_setup_hook.py::test_setup_timeout_holds_on_a_slow_machine
1 passed in 7.24s
```

Runs from 2026-12-18 02:00 UTC on 929dba563 plus the uncommitted repair, load average 1.48 at the start.

[DETAIL] Follow-up the same day: `_lane_owns` returns False when `lsof` cannot be started, so a red run on a machine without `lsof` keeps its own assertion message instead of an `OSError` from the cleanup; reruns after it: probe 6 passed in 9.19s, the whole file 55 passed three times (34.85s, 34.87s, 35.09s), the guard legs red then green for `test_test_pipe_reports_a_running_child` (0.32s, 0.28s) and `test_setup_timeout_holds_on_a_slow_machine` (3.23s, 7.24s) — 2026-12-18

## Q-2 · Phase-6 row P6-1 and the spec half of loop row L1-3 are settled here, not in the spec

asked: 2026-12-18
answer: 'option (c): keep the spec body as reviewed and settle P6-1 and L1-3 (a) in decisions.md'
answered_by: orchestrator
status: answered
context: |
  Topic: phase-6 row P6-1 (MINOR: the Definition of Done's diff check does not name the positive control `test_test_pipe_reports_a_running_child`) and part (a) of the phase-6 `disagree` mark on loop row L1-3 (the Test pipe term at spec.md line 36 still claims that a writer is left exactly while a process runs).
  Intention: close both without a fourth spec-review round.
  Today (measured 2026-12-18 on 929dba563): two `[DETAIL]` lines in the spec's Open decisions pass `detail_body_transition` as detail-only, but `review_admission` then answers "the newest qualifying spec review of setup-timeout-test-clock is stale: it names sha256:9f1d5a47973e3541825b26b3f4c19291b7171c2ed96986ba821026fd061f52d3 and the spec body on disk hashes to sha256:9c1d99696befde349e4c689b13b054cde66f88151ccee3ec0f23acbd0f7d695c; the spec body changed after the review. The final draft after the third round admits one spec body edit only. The maintainer authorizes round 4 in decisions.md with a question headed `Q-<n> · Fourth spec-review round` or `Q-<n> · Further spec-review round 4` and an answer beginning `authorized`, or the change is re-sliced."; the spec is frozen after spec-review round 3.
  Repository change: this entry; spec.md stays as reviewed. The reading below holds for P6-1 and L1-3 (a); the code half of L1-3 and the L3-4 cleanup are repaired by hand in 0cae226ce and 1894ef308.
  Architecture change: none.

The reading that holds, in the words of the two lines that were not added to the spec:

- P6-1: the positive control `test_test_pipe_reports_a_running_child` belongs to the change, as the control that criterion 2's pipe proof needs (the test pipe reaches a live child under the hook); the Definition of Done's diff check reads "no test other than the two timeout tests and this control changes", and the control's assertion message may carry the hook's stderr as theirs do.
- L1-3 (a): the Test pipe term is read as what the check can show: a writer left after the return means that some process still holds its inherited write end (data in the pipe is drained and counts for nothing); the reverse does not hold for a step that closed that descriptor and runs on, and the positive control shows that the write end reaches a live child under the hook.

Not asked of the maintainer: the reading narrows the spec to what the reviewed tests already show and changes no criterion; P6-1's Origin cell is the maintainer's to set.

In the context of a phase-6 row and a disagree mark that both ask for spec text, facing a spec frozen after its third review round, we decided to settle both in decisions.md with the reading quoted above, to achieve a closed phase-6 row without a fourth spec-review round, accepting that the spec body keeps its wider wording and points here only through this entry. — 2026-12-18

## Q-3 · Fourth spec-review round

asked: 2026-12-18
answer: 'authorized — "Gleich klug — Du gibst die vierte Spezifikationsprüfrunde frei"'
answered_by: maintainer
status: answered
context: |
  Topic: the remaining window of the writer check: the test reads the test pipe once, without blocking, right after `git worktree add` returns (spec [DETAIL] S-10), so a step process the hook has killed but whose exit the kernel has not finished yet still counts as a writer; loop rows L2-2, L3-1 and L3-2 named it and were rejected because the window was accepted.
  Intention: close the window now instead of keeping it as a named limit, and give the spec text the two readings Q-2 had to park outside the frozen spec.
  Today (read on 675fe1ac7, 2026-12-18): the spec allows one body edit after round three and it is spent; criterion 5 says the timeout tests wait for no fixed time; S-10 chose the immediate read.
  Repository change: the writer check waits for end of file on the test pipe after the return, ending at once when the last writer is gone, with an emergency limit of about 30 s that ends red with a clear message, never green; criterion 5, S-10 and the Test pipe term change with it; the positive control and the one-way reading of the Test pipe term from Q-2 become spec text, so Q-2's reading moves into the spec; spec-review round 4 runs through the runner.
  Architecture change: none.

The maintainer chose the long-term solution in the session's dialog on 2026-12-18 ("Gleich klug") and with it released a fourth spec-review round: the check does not test against time; it waits until every process has gone, seen as end of file on the pipe, returning at once when all writers are gone, with a generous upper bound only as an emergency brake.

In the context of a writer check that reads once and can see a killed process whose exit has not finished, facing a spec frozen after round three, we decided to replace the immediate read by a wait for end of file with an emergency limit and to review the spec a fourth time, to achieve a stop proof without a timing window, accepting a fourth review round and a wait of up to 30 s in a red run. — 2026-12-18

## Hand change: the writer wait (2026-12-18)

The orchestrating session decided on 2026-12-18 that the writer wait of Q-3 is written by hand, with proof runs, and that the whole-change phase-6 re-check follows, not `implement` with a new review loop. Reasons: the maintainer already chose a hand finish for this change's repair on 2026-12-18 after two failed runner attempts (Q-1); the change is about 15 lines in one test file; the phase-6 re-check reads the whole change on Opus; a new five-lens loop for it costs more than the risk it covers. `repair` could not run in any case: the phase-6 release consumed the loop record.

Written by the lane's sub-agent (Claude Opus 5.5) on e5e13bfc0: `_writer_wait(read, limit)` reads the test pipe with `select` until end of file and reports a writer when the limit runs out; `_add_worktree_with_pipe` takes the limit as `wait` (default `WRITER_WAIT_LIMIT`, 30 s); the timeout tests' message at the limit names it ("… when the writer wait's emergency limit of 30s ran out"), and `make-woke` is read after the wait (`[DETAIL] S-12`); the positive control calls the same function with `wait=0` (S-14). No `time.sleep`; no other test changes.

```text
$ for i in 1 2 3; do env -u STAGE2_PLANT_FAULT LC_ALL=C .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_worktree_setup_hook.py | tail -1; done
55 passed in 35.80s
55 passed in 36.74s
55 passed in 35.09s

$ env STAGE2_PLANT_FAULT=1 ... tests/test_worktree_setup_hook.py::test_test_pipe_reports_a_running_child
E       AssertionError: the test pipe did not reach the running child: ...
1 failed in 0.30s
$ env -u STAGE2_PLANT_FAULT ... tests/test_worktree_setup_hook.py::test_test_pipe_reports_a_running_child
1 passed in 0.28s
$ env STAGE2_PLANT_FAULT=1 ... tests/test_worktree_setup_hook.py::test_setup_timeout_holds_on_a_slow_machine
E           AssertionError: the slow bd stub did not finish its sleep: ...
1 failed in 3.20s
$ env -u STAGE2_PLANT_FAULT ... tests/test_worktree_setup_hook.py::test_setup_timeout_holds_on_a_slow_machine
1 passed in 7.23s

$ PYTHONPATH=tests .venv/bin/python -m pytest -q -p no:cacheprovider .../cleanup-probe/test_cleanup_probe.py .../cleanup-probe/test_wait_probe.py
11 passed in 18.93s
  S-14 fault (a wait that takes "no data yet" for end of file, monkeypatched in): the positive control fails on "did not reach the running child"; without it, the control passes
  a planted staying writer (a child holding the write end for 10 s) with a limit of 0.5 s: the wait ends after 0.5 to 2 s reporting a writer
  a writer that ends after 1 s, default limit: the wait ends after 0.9 to 3 s with end of file, not at the limit
  a hook whose alarm handler neither signals nor reaps, limit patched to 3 s: the fast timeout test fails on "emergency limit of 3s ran out" within 20 s, and the cleanup leaves nothing of the stub's group
  the six cleanup and drain probes of 2026-12-18 still pass, with short limits where a writer stays
```

Runs from 2026-12-18 17:02 UTC on e5e13bfc0 plus the uncommitted change, load average 2.20 at the start; the probes are scratch files, not committed. `ruff check` and `ruff format --check` clean.
