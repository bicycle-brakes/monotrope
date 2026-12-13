---
title: "Decisions — job-record-in-tests"
category: decisions
status: draft
implementation_status: none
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
- Second effect of the same variable: every test that drives `launch` writes its short-lived process groups into the outer job's record; one job record reached 2.5 MB.

## Choice of fix — by the orchestrator (2026-12-13)

- **FX-1:** an autouse fixture in `tests/conftest.py` removes `HARNESS_JOB_RECORD` for every test, so no test inherits the outer job's record. A test that needs the variable sets it itself, as the existing job tests do. Chosen over editing the three tests because the next test that replaces `Popen` would fail the same way, and because it stops the record growth.
- **FX-2:** accepted cost: if a job is stopped while the suite runs, processes a test started in a session of its own are no longer named in the job's record and end by their own limits.
- **FX-3:** a guard test must go red when the fixture is removed, on a machine without a job too: it sets the variable before the fixture's own setup or drives a child pytest run with the variable set.
- The parked question why `test_a_signal_during_process_creation_leaves_no_child` also fails without a job (bead coding-harness-oag7) is not part of this change.
