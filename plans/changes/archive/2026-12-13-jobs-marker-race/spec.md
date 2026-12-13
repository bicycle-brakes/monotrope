---
title: "Spec — jobs-marker-race"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-iqe7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, jobs]
class: bounded
appetite: 1
adr_files: []
---

# Spec — jobs-marker-race

The reparented descendant test reads its grandchild's complete PID without a marker publication race (bead `coding-harness-iqe7`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-09 one full verification failed when the test observed the PID marker before its contents were written; its frequency was not measured. On 2026-12-12, research found that `tests/test_jobs.py::test_stop_reparented_session_descendant` waits for existence before parsing, and its cleanup also parses any existing marker, so an empty marker can mask the original failure.

## Acceptance criteria

1. When the grandchild publishes its PID marker, the marker path becomes visible only after the complete PID has been written and closed.
   *Refuted by:* The writer exposes the marker path before the complete PID is written and closed; review of the writer's diff supplies the evidence.
2. When the marker is absent or unreadable, or its text after stripping surrounding whitespace is empty, contains anything other than ASCII digits, or represents 0 or 1, the marker reader returns no PID.
   *Refuted by:* A planted marker in any of these states produces a PID or an exception.
3. When the marker reader receives ASCII decimal digits representing a value greater than 1, with or without surrounding whitespace, it returns that integer.
   *Refuted by:* A planted marker containing `4321` or `4321\n` does not return 4321.
4. When the descendant test waits for its marker, it proceeds only after the marker reader returns a PID.
   *Refuted by:* Review of the test diff shows the wait proceeds on marker existence instead of a PID returned by the reader.
5. If the shared module-level cleanup helper receives no PID from the marker reader, it sends no signal to a marker-derived target.
   *Refuted by:* Cleanup attempts a signal for an absent, unreadable or invalid marker.
6. When cleanup receives a PID from the marker reader, it attempts the existing kill signal and suppresses `ProcessLookupError` and `PermissionError`.
   *Refuted by:* Cleanup omits the signal or either exception escapes and masks an earlier failure.
7. While the descendant stop test runs, its existing assertions that the PID is running before stopping the job and is no longer running after stopping it remain unchanged.
   *Refuted by:* The diff removes or weakens either assertion.

## Non-goals

Changing job launcher or containment behavior, identifying the process behind a PID, changing other marker tests including `test_stop_targets_only_selected_job`, and measuring the observed failure's frequency are outside this change. A separate follow-up can address the sibling test's similar wait.

## Protected areas

Production job launcher and containment code remain untouched because the observed race is in the test's marker protocol.

## Definition of Done

- `make verify` green, including deterministic planted-marker tests and tests of the same module-level cleanup helper called by the descendant test’s `finally` block. Cleanup tests replace `os.kill` with a recorder that returns normally or raises `ProcessLookupError` or `PermissionError`; they send no real signal.
- Documents, models and ADRs moved with code: none beyond this change's artifacts.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- Bead: the pull request closes `coding-harness-iqe7`, and its last commit carries `Closes-Bead: coding-harness-iqe7`.
- Special runs: none.

## Open decisions

[DETAIL] Use both same-directory atomic publication and a shared guarded marker reader: publication prevents partial PIDs from appearing, and the reader protects both waiting and cleanup if a later edit reintroduces a plain write. The reader accepts only stripped ASCII digits whose value exceeds 1; this avoids unsafe signal targets. Cleanup retains the fixture's existing job cleanup and does not verify PID identity; a reused PID remains an existing limit (decisions.md, Flash spec round, FS-1 and FS-3).
