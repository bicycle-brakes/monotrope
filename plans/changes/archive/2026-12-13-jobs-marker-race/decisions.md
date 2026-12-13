---
title: "Decisions — jobs-marker-race"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-iqe7
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — jobs-marker-race

## SKIP · interview

status: skipped
reason: bounded test bug with a fixed scope in the bead — `tests/test_jobs.py::test_stop_reparented_session_descendant` waits for the PID marker file to exist and then reads it before the grandchild has written the PID; the bead names what is wanted (the test waits for a complete PID, or the writer writes atomically). The maintainer made the timing-dependent tests rank 10 of night run 2026-12-11-a on 2026-12-11 ("Wackelige Tests reparieren"); no choice is left for an interview.

## Flash spec round — settled by the orchestrator (2026-12-12)

Nineteen rows of the cheap first round (deepseek-v4.1-flash, five passes), all taken; they fall into five groups. Each settlement stays inside the bead's text; the Opus round reviews the result. Nothing here was run.

- **FS-1 · which side carries the fix, and the form of a PID (F5-1, F2-1, F1-4, F3-3):** both sides, each small. The grandchild's one-liner writes the PID to a temporary file in the marker's directory and renames it onto the marker path. The test reads the marker through one helper in `tests/test_jobs.py` that returns the PID only when the file's text, stripped of surrounding whitespace, consists of ASCII digits and the number is greater than 1; in every other case (absent, unreadable, empty, other text, `0`, `1`, a sign) it returns nothing. The test waits until the helper returns a PID, not until the file exists. Reason: the rename closes the window, and the helper keeps the test correct if a later edit brings a plain write back; the bead names both options and does not choose.
- **FS-2 · criteria that can go red (F1-3, F2-3, F2-4, F3-2, F4-2, F5-2, F1-5):** the criteria speak about the helper, which a test can call with a planted marker file: absent, empty, `abc`, `0`, `-1` and `1` give nothing; `4321` and `4321` followed by a newline give 4321. That test is part of the change. The rename in the grandchild has no input that fails on demand; the spec says so and the plan names it as a limit — the evidence for it is the diff.
- **FS-3 · cleanup (F1-1, F1-2, F2-2, F3-1, F4-1):** the `finally` block reads through the same helper. Without a PID it sends no signal; with one it sends the signal as today and additionally lets a `PermissionError` pass, beside the `ProcessLookupError` it already lets pass. The job itself is still ended by the fixture, as today. A PID that was reused by another process between the test's failure and the cleanup is not detected, as today; the plan names that as a limit.
- **FS-4 · what stays out (F4-3, F4-4):** no new assertion on the identity of the process behind the PID, and no change to `test_stop_targets_only_selected_job`, whose wait has the same shape. The non-goal stands; the handover and the bead carry the second point as an observation for a follow-up.
- **FS-5 · the third criterion (F2-5):** it becomes a statement about what the change keeps: the two existing assertions — the PID is running before the stop and not running after it — stay in the test unchanged. It is refuted by a diff that removes or weakens either.

## Spec-review round 1 (Opus) — settled by the orchestrator (2026-12-12)

Three rows, none MAJOR, all taken; the redraft works them into the spec and round 2 reviews the result.

- **S-1 · where the cleanup lives:** reading A. The cleanup is a module-level helper in `tests/test_jobs.py`; the `finally` block of `test_stop_reparented_session_descendant` calls it and holds no cleanup logic of its own, and the new cleanup tests call the same helper. This replaces the wording of FS-3 above ("the `finally` block reads through the same helper").
- **S-2 · the wait:** the criterion that the test waits for a PID and not for the file names the diff as its evidence, as the criteria on the rename and on the kept assertions do. No further test.
- **S-3 · signals in the cleanup tests:** the cleanup tests replace `os.kill` (pytest's `monkeypatch`) with a recorder that raises nothing, `ProcessLookupError` or `PermissionError` as the case needs. No cleanup test sends a real signal.
