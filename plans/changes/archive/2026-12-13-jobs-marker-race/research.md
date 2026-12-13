---
title: "Research — jobs-marker-race"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-iqe7
class: bounded
neighbours: []
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# jobs marker race — Research

## Topic (bead coding-harness-iqe7)

> Class: bounded. On 2026-12-09 the full make verify before the phase-6 review of identity-window-from-anchor-date (job 20261209T221540Z-8c65d9, five lanes with jobs on the machine) failed on this one test: wait_for(marker.exists) returned, then int(marker.read_text()) raised ValueError: invalid literal for int() with base 10: '' (tests/test_jobs.py:779). The test waits for the marker file to exist, not for it to hold the PID, so it races with the grandchild's write. The lane did not touch tests/test_jobs.py or scripts/jobs.py. Wanted: the test waits for a complete PID (or the writer writes atomically), so machine load cannot turn a full verify red. One observation; the frequency is not measured.

Stage-2 call, 2026-12-12: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1607 files, 7754 commits, 12 rules.

## Runner exploration — 2026-12-12

Phase 1 for jobs-marker-race is done, with the findings below. Read-only; nothing was edited. Per the phase rules, the runner writes `research.md` and the evidence file from this output. Keep the text as it is.

## What exists today

- **The failing test.** `tests/test_jobs.py::test_stop_reparented_session_descendant` (lines 768–787) starts a parent job. The parent starts a middle process, which starts a grandchild with `start_new_session=True`. The grandchild's source (line 770) does `open(os.environ['PID_FILE'],'w').write(str(os.getpid()))`. The test calls `wait_for(marker.exists)` (line 778) and then `int(marker.read_text())` (line 779). Source: this test body.
- **The helper.** `wait_for(predicate, timeout=30.0, step=0.05)` in `tests/test_jobs.py` (line 101) polls a predicate and fails with "condition not reached in time". It has no content check. Source: `tests/test_jobs.py::wait_for`.
- **The same pattern, guarded elsewhere.** `tests/test_jobs.py` line 266 (`test_stop_…` family, the grandchild pidfile at lines 255–275) waits on `pidfile.exists() and pidfile.read_text().strip().isdigit()`. That predicate rejects an empty file, so it does not have the race. Source: the `wait_for` call at line 266 in `tests/test_jobs.py`.
- **Other `marker.exists` waits** (`tests/test_jobs.py` lines 817, 836) wait on `Path.touch()`, which creates an empty file deliberately and reads nothing, so they are not affected by partial writes.
- **Launcher.** `scripts/jobs.py::_atomic_write` (a same-directory temporary file, fsync, then rename) publishes the job *records*. The test's grandchild does not use it. Nothing in `scripts/jobs.py` writes the PID marker. Source: `scripts/jobs.py::_atomic_write` and `scripts/jobs.py::write_record`.
- **Cleanup path.** The `finally` block in the same test (lines 785–787) reads `marker.read_text()` again without a guard, under `if marker.exists()`. If the file is empty at that point, the `int()` raises inside `finally` and can hide the original failure. Source: the `finally` block of `test_stop_reparented_session_descendant`.
- **Specs.** `plans/specs/` contains no living spec that mentions `jobs.py` or detached jobs (searched for `jobs.py`, "detached job", "reparent"; no matches). The matching spec is archived: `plans/changes/archive/2026-11-26-detached-job-launcher/spec.md`. Source: that archived change folder.
- **Decision record.** `plans/changes/jobs-marker-race/decisions.md` records the interview as skipped (`status: skipped`). The reason given: the bead fixes the scope, and the maintainer ranked the timing-dependent tests as night-run item 10 on 2026-12-11. Source: that file.

## Where it lives

- Test: `tests/test_jobs.py`, `test_stop_reparented_session_descendant` and the helper `wait_for`.
- Launcher (not the defect, but the code the test exercises): `scripts/jobs.py` (`start`, `stop`, `wrap`, `_atomic_write`).
- Containment that the stop path depends on: `scripts/job_containment.py` (named in the launcher docstring; not read in this phase).

## What is unclear

- **Frequency.** Only one observation exists: the failure on 2026-12-09 (bead text, job `20261209T221540Z-8c65d9`). That job's log lies outside this worktree, so I did not read it. The bead says the lane did not touch the test or launcher; I did not verify that against git history.
- **Failure mechanics.** The race is between the grandchild's `open(..., 'w')`, which creates and truncates the file, and its later `write` and close. A reader that sees the file in that window gets `''`. This follows from the source. I did not run the test to confirm it.
- **Sibling test.** `tests/test_lanes.py` also defines a `wait_for`. I did not open it, so I cannot say whether it has the same shape.
- **Neighbours.** `neighbours: []` is kept in the header; the finder suggestion is the archived detached-job-launcher spec above. The runner decides whether to add it.

## Files a change would have to touch

- `tests/test_jobs.py`: the `wait_for` at line 778 (and the `finally` read at lines 785–787). Either the test waits for a complete integer, as line 266 already does, or the grandchild writes atomically. The bead names both options; choosing one is a decision for the next phase, not this one.
- Nothing in `scripts/` is implicated by the evidence read so far.
