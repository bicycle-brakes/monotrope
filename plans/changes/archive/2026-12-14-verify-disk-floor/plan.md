---
title: "Plan — verify-disk-floor"
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-87b0
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, verification]
---

# Plan — verify-disk-floor

```text
For you:     Verification waits when the worktree filesystem has too little free space.
Done when:   Isolated tests cover disk readings, waiting and refusal, and make verify is green.
Appetite:    4 hours of phase 4 including repairs; stop at the limit.
Not now:     Continuous monitoring, freeing space, other filesystems or changes to memory and concurrency policy.
Pre-mortem:  suppose it failed: most likely because the check measured a different filesystem from the worktree.
Starts unless you say stop.
```

## Files and steps

1. In `scripts/verify_lock.py`, add an injectable user-available disk measurement, `HARNESS_VERIFY_DISK_FLOOR` in GiB, validation, and a disk gate under the existing admission; use the existing 30-second polling and 60-minute deadline semantics, log waiting and unknown readings, and map sustained resource refusal to exit 3. Preserve nested admission reuse and include disk waiting in the published wait time.
2. In `scripts/verify_run.py`, pass the actual verification root (including `--root`) to admission and report disk refusal with exit 3; ensure the direct admission entry also measures its invoking worktree. Preserve existing memory and slot behavior.
3. In `tests/test_verify_lock.py`, add the isolated tests in the ledger, including a distinct worktree and state filesystem, equality, invalid values, unknown readings, deadline, recovery, nested reuse and both public entry points. Stub disk readings in existing tests where necessary so they do not depend on the host's free space. In `tests/test_jobs.py`, isolate disk readings in admission probes and exercise a detached job's wait output.
4. In `plans/changes/verify-disk-floor/plan.md`, replace ledger markers as tests land and record phase-4 time. No held path needs an implementation edit. The orchestrator owns any required registry regeneration, not the implementation attempt.

Deviation recorded on 2026-12-13 (implementation): step 2 and the old ledger line 1 asked to pass the verification root (including `--root`) to admission. The accepted spec (criterion 1, Non-goals; `decisions.md` Q-2) measures the process's working directory and puts a `--root` on another volume out of scope, so no root is passed; `scripts/verify_run.py` only changes its exit mapping. The ledger below is renumbered to the spec's nine criteria.

Explore fallback recorded on 2026-12-13: route `haiku`, model `claude-haiku-5-5`; the research record does not state why this route was used.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_verify_lock.py tests/test_jobs.py
PYTHON=.venv/bin/python3 make verify
```

Run the full verification through `python3 scripts/jobs.py start -- env PYTHON=.venv/bin/python3 make verify`; the runner owns the full verification and commit. Do not edit the machine-facts reporter, memory reader or unrelated cleanup behavior.

## Criterion ledger

- 1: tests/test_verify_lock.py::test_disk_floor_measures_verification_worktree — another filesystem than the working directory's is read, or reserved blocks count as available.
- 2: tests/test_verify_lock.py::test_disk_floor_default — unset or empty configuration uses another floor.
- 2: tests/test_verify_lock.py::test_disk_floor_override — configured GiB is ignored, misread or not passed to local children.
- 3: tests/test_verify_lock.py::test_disk_floor_invalid_override — invalid, negative or nonfinite input starts work, lacks a diagnostic or returns another status.
- 4: tests/test_verify_lock.py::test_disk_floor_equality_admits — equal or higher readings wait.
- 5: tests/test_verify_lock.py::test_disk_floor_waits_and_recovers — low space starts work, lacks a report or fails to recheck at 30 seconds.
- 5: tests/test_jobs.py::test_job_reports_disk_floor_wait — the detached job's output does not identify disk as the reason.
- 6: tests/test_verify_lock.py::test_disk_floor_deadline_refuses — sustained low space starts work, exceeds the deadline or omits diagnostic values.
- 6: tests/test_verify_lock.py::test_disk_floor_refusal_exit_at_public_entries — either entry returns a different status or starts work.
- 7: tests/test_verify_lock.py::test_disk_floor_unknown_proceeds — an unreadable measurement blocks or is silent.
- 8: tests/test_verify_lock.py::test_disk_floor_waits_and_recovers — the disk wait is missing from the published admission wait.
- 9: tests/test_verify_lock.py::test_nested_admission_reuses_disk_check — a nested entry measures or waits again.

## Runner route — 2026-12-13

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-13 08:10:00–08:48:12 UTC, 2291 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/verify_lock.py` is shared execution infrastructure · measured by the runner
2026-12-13 10:47:21–11:11:39 UTC, 1458 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-13 11:12:07–11:35:12 UTC, 1385 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-13 11:35:38–11:59:09 UTC, 1410 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/verify_lock.py` is shared execution infrastructure · measured by the runner
