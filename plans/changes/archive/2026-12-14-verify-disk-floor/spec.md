---
title: "Spec — verify-disk-floor"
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
tags: [spec, verification]
class: bounded
appetite: 4
adr_files: []
---

# Spec — verify-disk-floor

Verification admission checks free space before protected work starts (bead coding-harness-87b0). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-11-01 a full disk stopped four lane jobs and verification, including temporary-file creation. As researched on 2026-12-13, admission checks memory but has no disk floor (`research.md`, “The incident” and “Memory floor”).

## Acceptance criteria

The disk floor is a second gate of the admission and behaves like the memory floor in everything the criteria below do not set differently (`decisions.md`, Q-1 and Q-2).

Terms: **disk reading** is the free space, available to the invoking user, of the filesystem that holds the working directory of the process taking the admission. **Override** is the environment variable `HARNESS_VERIFY_DISK_FLOOR`, a number of GiB (1 GiB = 1024³ bytes). The **entry points** are the command-line interfaces of `scripts/verify_lock.py` and `scripts/verify_run.py`.

1. A new admission takes a disk reading after the memory gate admits it, while it holds its slot and before protected work starts.
   *Refuted by:* protected work starts without a disk reading, or the reading comes from another filesystem than that of the working directory.
2. With the override absent or empty the floor is 5 GiB; with a finite number of at least 0 it is that many GiB; the override reaches local child checks as the memory floor's override does.
   *Refuted by:* another default, another unit, or a child check that falls back to the default while the parent had an override.
3. An override that is neither empty nor a finite number of at least 0 refuses the new admission with a diagnostic naming the variable, with the exit status of an invalid memory floor.
   *Refuted by:* work is admitted, the variable is not named, or an entry point returns another status. A nested entry that reuses an admission parses nothing.
4. A reading at or above the floor admits.
   *Refuted by:* equality or a higher reading waits or refuses.
5. While the reading is below the floor, the admission waits, rechecks at the memory gate's interval and logs on every recheck one line that names free disk, the reading and the floor, both in GiB with one decimal.
   *Refuted by:* work starts, a recheck passes without that line, or the line omits disk, the reading or the floor.
6. When the reading has stayed below the floor for the memory gate's deadline, counted from the first low disk reading, the admission refuses at the first check at or past that time, before protected work, naming the floor and the last reading, with the exit status of a memory floor refusal at both entry points.
   *Refuted by:* work starts, the wait continues past that check, a value is missing, or an entry point returns another status.
7. An unreadable disk reading, the first or a later one, is logged as unknown and admits.
   *Refuted by:* an unreadable reading blocks, or passes silently.
8. The disk wait is part of the admission's wait wherever the memory wait is: the published wait, the recorded duration and the extension of a caller's time limit.
   *Refuted by:* a wait at the disk floor counts against the caller's step limit or is missing from the recorded wait.
9. A nested entry that reuses an admission takes no disk reading.
   *Refuted by:* a nested entry waits or refuses on disk.

## Non-goals

Continuous disk monitoring, freeing space, monitoring other filesystems (also that of a `verify_run.py --root` on another volume than the working directory), changing the memory floor or changing admission concurrency are out of scope.

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Documents changed with the code: the module docstring of `scripts/verify_lock.py`, the admission text in `docs/WORKFLOW.md` (which today says free disk space is not checked), this spec and `plan.md`; no ADR.
- Tests use the override or an injected reader, never the machine's real free space, and tests that shorten the memory gate's interval and deadline stay green.
- Protected areas and non-goals checked against the pull request file list.
- The pull request closes bead `coding-harness-87b0`; its last commit carries `Closes-Bead: coding-harness-87b0`.
- Special runs: none.

## Open decisions

[DETAIL] The override accepts finite nonnegative GiB values, with an empty value using the default, matching the memory override's handling of empty and invalid values; this keeps the policy adjustable and diagnosable.

[DETAIL] The phase-4 appetite is four hours including repairs; it is a reversible planning limit, not a measured estimate.
