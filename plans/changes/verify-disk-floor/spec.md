---
title: "Spec — verify-disk-floor"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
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

1. When a new verification admission checks disk space, it measures bytes available to the invoking user on the filesystem of the worktree being verified.
   *Refuted by:* A different filesystem or space unavailable to the user determines the reading.
2. When no disk-floor override is set or it is empty, the floor is 5 GiB (5 × 1024³ bytes).
   *Refuted by:* A different default is used.
3. When a valid disk-floor override is set, admission uses its value in GiB as the floor.
   *Refuted by:* The configured value is ignored or interpreted in another unit.
4. If the override is not a finite nonnegative number, admission refuses before protected work with a diagnostic.
   *Refuted by:* An invalid value admits work or is refused without identifying the configuration error.
5. When a readable disk measurement equals or exceeds the floor, the disk check admits the work.
   *Refuted by:* Equality or a higher reading remains blocked by the disk check.
6. While readable disk measurements remain below the floor, admission waits and reports the reading and floor, rechecking every 30 seconds.
   *Refuted by:* Work starts, the wait is silent, or a recheck uses a different interval.
7. When disk readings stay below the floor for 60 minutes from the first low reading, admission refuses before protected work and reports the floor and last reading.
   *Refuted by:* Work starts, the wait continues beyond the deadline's next check, or the diagnostic omits either value.
8. When disk space cannot be measured, admission reports the unknown reading and proceeds without a disk reading.
   *Refuted by:* An unreadable measurement silently passes or blocks work.
9. When a job waits at the disk floor, its admission output identifies disk space as the reason for waiting.
   *Refuted by:* The job output presents the wait without identifying disk space.
10. When disk admission refuses for a sustained low reading, both public verification entry points return the same resource-refusal exit status as the memory floor.
    *Refuted by:* Either entry point starts protected work or returns a different status.
11. When a protected child reuses an existing admission, it does not acquire a second disk admission.
    *Refuted by:* The nested entry waits or refuses on an additional disk measurement.

## Non-goals

Continuous disk monitoring, freeing space, monitoring other filesystems, changing the memory floor or changing admission concurrency are out of scope.

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Documents changed with the code: this spec and `plan.md`; no ADR.
- Protected areas and non-goals checked against the pull request file list.
- The pull request closes bead `coding-harness-87b0`; its last commit carries `Closes-Bead: coding-harness-87b0`.
- Special runs: none.

## Open decisions

[DETAIL] The override accepts finite nonnegative GiB values, with an empty value using the default, matching the memory override's handling of empty and invalid values; this keeps the policy adjustable and diagnosable.

[DETAIL] The phase-4 appetite is four hours including repairs; it is a reversible planning limit, not a measured estimate.
