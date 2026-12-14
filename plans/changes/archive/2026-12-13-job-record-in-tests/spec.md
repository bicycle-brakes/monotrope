---
title: "Spec — job-record-in-tests"
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1cza
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, tests]
class: bounded
appetite: 1
adr_files: []
---

# Spec — job-record-in-tests

Tests do not accidentally register their subprocesses in the detached job that runs the suite (bead `coding-harness-1cza`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-13 three test cases failed under a detached job and passed directly, all from the inherited `HARNESS_JOB_RECORD`: with it set, `stage2.launch` reads each new process's start time with `ps` through `subprocess.run`. Two timeout cases (`test_a_timeout_kills_the_whole_process_group`, `test_a_timeout_does_not_wait_for_an_escaped_descendant`) replace `subprocess.Popen` with a double that cannot serve that call; `test_a_signal_during_process_creation_leaves_no_child[True-SIGTERM]` signals on every process creation, so the extra `ps` delivers a second signal. The same inheritance grows the outer job record with the suite's short-lived processes: one full run recorded 27730 groups (`decisions.md`, measured cause and Q-1).

## Acceptance criteria

The three cases named above are **the affected cases**.

1. When a test function starts while `HARNESS_JOB_RECORD` is set in the suite's environment, the variable is absent for that test from before its own fixtures run until the test ends, also after the test undoes its own patches (`monkeypatch.undo()`), and after the test the suite's value is back.
   *Refuted by:* a test or one of its own fixtures sees the inherited value, also after undoing its patches, or the value is gone for good after a test.
2. When a test or one of its own fixtures sets `HARNESS_JOB_RECORD`, the code it invokes reads that value.
   *Refuted by:* the value is absent or replaced after it was set.
3. A test of the suite starts a child pytest run under the real `tests/conftest.py` with `HARNESS_JOB_RECORD` set to a sentinel, so that removing the isolation turns that test red also when the suite itself runs outside a job.
   *Refuted by:* with the isolation removed, an ordinary direct run of the suite stays green.
4. When the affected cases run under a detached job, they pass, and after the run that job's record lists exactly one process group, the job's own command.
   *Refuted by:* an affected case fails because of the inherited record, or the record lists a second group.

## Non-goals

- Looking for other causes of `test_a_signal_during_process_creation_leaves_no_child` failing (bead `coding-harness-oag7`); only its failure through the inherited record is in scope. A failure of it from another cause, in a special run or in `make verify`, is named in the pull request with that bead and the run is repeated; it does not refute a criterion.
- Changing production process launch, job containment, or the timeout test doubles.
- `HARNESS_JOB_TOKEN`, the job's other variable, stays as it is: test processes still carry it, so stopping the job still ends them; only the record no longer lists their groups.
- Code that runs outside a test function (module or session fixtures, collection) is not isolated.

## Protected areas

Production code remains untouched because the measured cause is inherited test environment state.

## Definition of Done

- `make verify` green, run as `python3 scripts/jobs.py start -- make verify`.
- Documents, models and ADRs moved with code: none beyond the change artifacts.
- The pull request file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes `coding-harness-mm7c`, the older bead on this defect (with its own commit carrying `Closes-Bead: coding-harness-mm7c`), and its duplicate `coding-harness-1cza`, in the last commit.
- Special runs: the affected cases under a detached job; the pull request names its commit and the number of groups in the job's record.

## Open decisions

[DETAIL] O2-1: bead coding-harness-4nty was already closed as a duplicate of coding-harness-mm7c (note of 2026-12-07 on that bead); this change closes nothing more for it.
[DETAIL] Use one hour as the phase-4 appetite: the change is limited to a shared fixture and its regression; the limit is a stop, not an estimate.
