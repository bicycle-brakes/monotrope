---
title: "Decisions — job-record-in-tests"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1cza
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — job-record-in-tests

## SKIP · interview

status: skipped
reason: bounded test defect with a reproduced cause (below). The maintainer made the timing-dependent tests part of night run 2026-12-11-a ("Wackelige Tests reparieren") and asked on 2026-12-12 for the beads to be worked off until 15:00 on 2026-12-13. The change stays in `tests/`; `scripts/stage2.py` is not edited while the runner split is open.

## Measured cause — by the orchestrator (2026-12-13)

The three tests are not flaky in the way the bead assumed. They fail every time the suite runs under a detached job (`scripts/jobs.py start`).

- A job sets `HARNESS_JOB_RECORD` for its command. `scripts/stage2.py::launch` calls `jobs.register_group` for each process group it starts; with the variable set, that reads the process start time with `ps` through `subprocess.run` (`scripts/job_containment.py`).
- The three tests replace `subprocess.Popen` with a double whose `communicate(timeout=None)` does not take the positional input `subprocess.run` passes, so that `ps` call raises `TypeError`.
- Measured on main's code (a worktree whose diff is under `plans/` only): the three tests inside a job, 3 failed and 3 passed (job a469fb); the same selection run directly, 6 passed. The full check of another lane run without a job is the comparison for the whole suite.
- Second effect of the same variable: every test that drives `launch` writes its short-lived process groups into the outer job's record; one job record reached 2.5 MB. Counted on 2026-12-13: the record of the full check job 20261212T223615Z-500c5c holds 27730 process-group entries (lines with `"pgid"`).

## Choice of fix — by the orchestrator (2026-12-13)

- **FX-1:** an autouse fixture in `tests/conftest.py` removes `HARNESS_JOB_RECORD` for every test, so no test inherits the outer job's record. A test that needs the variable sets it itself, as the existing job tests do. Chosen over editing the three tests because the next test that replaces `Popen` would fail the same way, and because it stops the record growth.
- **FX-2:** `HARNESS_JOB_TOKEN` stays. Job containment finds a job's processes by the token as well as by the record (`scripts/job_containment.py`), so stopping the job still ends what a test started. An earlier wording of this line named a cost that does not arise.
- **FX-3:** a guard test must go red when the fixture is removed, on a machine without a job too: it sets the variable before the fixture's own setup or drives a child pytest run with the variable set.
- The parked question why `test_a_signal_during_process_creation_leaves_no_child` also fails without a job (bead coding-harness-oag7) is not part of this change.

## Q-1 · Which cases the change must make pass

asked: 2026-12-13
answer: 'all three that failed under a job, the signal case included; its failure without a job stays parked'
answered_by: orchestrator
status: answered
context: |
  Topic: the cheap spec round showed that the spec named three affected cases and then "the affected timeout cases", leaving the signal case open.
  Intention: a full check inside a job is green again, without reopening a case the maintainer parked.
  Today: job a469fb, 2026-12-13, failed all three and only those; the signal case's trace shows the second signal arriving in the runner's kill step.
  Repository change: the problem, criteria, non-goals and Definition of Done of this change's spec.
  Architecture change: none.

Not asked of the maintainer (he is away). The choice edits no parked test and can be changed by a later pull request.

In the context of three cases failing from one inherited variable, facing a parked bead for one of them, we decided that this change owes all three under a job and nothing about that case elsewhere, so that the full check in a job can be green, accepting that a rare failure of it without a job stays with bead coding-harness-oag7. — 2026-12-13

## Evidence — 2026-12-13, run by the orchestrator

- **Affected cases inside a job** (criterion 4): job 20261213T031351Z-52096e on commit `b265d5b40`, the `-k` selection of the plan: exit 0, 6 passed, one process group in the job's record.
- **Full check inside a job** (Definition of Done): job 20261213T052551Z-1ca3d2, `make verify` started with `jobs.py start` and the record variable set: exit 0, 9506 passed, 17 skipped, one process group in the job's record. The same suite inside a job failed the three affected cases before this change.
- **Counter-check of the guard** (criterion 3): with the `delenv` line removed from the fixture by hand, `tests/test_job_record_isolation.py` ran 1 failed, 1 passed; `test_inherited_job_record_is_isolated` failed because the child tests saw the sentinel. The line was put back and nothing of the edit was committed.
