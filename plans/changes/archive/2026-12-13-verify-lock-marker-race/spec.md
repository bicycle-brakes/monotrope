---
title: "Spec — verify-lock-marker-race"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-tw6g
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, verification]
class: bounded
appetite: 1
adr_files: []
---

# Spec — verify-lock-marker-race

The shared test probe publishes a complete child process ID when its start marker appears (bead `coding-harness-tw6g`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-12 a continuous integration run failed when a test read an empty start marker after waiting only for its existence (`decisions.md`, interview skip). The shared probe writes the marker directly, so the file can exist before its process ID is written (`tests/test_verify_lock.py`, commit `798dbe884`). The assertion behind the 2026-10-31 failure is unknown; the same cause is not established (`research.md`).

## Acceptance criteria

1. When `RECORD_BODY` in `tests/test_verify_lock.py` publishes `PROBE_STARTED`, the destination appears in one step containing exactly the decimal process ID of that probe, staged beside the destination under a name unique to that probe.
   *Refuted by:* The destination is observable empty, partial, with extra characters, or with another process ID; or concurrent probes use the same staging path.
2. When this change is applied, no existing test function, wait, or assertion in `tests/test_verify_lock.py` is edited.
   *Refuted by:* The diff edits any existing test function, wait, or assertion.
3. When the regression runs the real `RECORD_BODY` with test-supplied instrumentation around publication, it observes the step that creates the destination and checks the destination at every publication step as absent or containing exactly the probe's decimal process ID.
   *Refuted by:* The regression passes with the current direct write, sees an incomplete destination, fails to observe the step that creates the destination, or finishes without the correct process ID at the destination.
4. When the pull request describes this change, it states that the twenty requested load runs were not made in this change, that the cause of the 2026-10-31 failure is not established, and that follow-up bead `coding-harness-0n19` tracks those outstanding investigations.
   *Refuted by:* Either limitation or the follow-up bead is missing or contradicted in the pull request body.

## Non-goals

- Establishing the cause of the 2026-10-31 failure or measuring the failure rate before and after under load; the interview skip excludes the twenty-run measurement from this change; follow-up bead `coding-harness-0n19` tracks this work and the unexplained failure.
- Changing any waits or timeouts, including test helpers, or inline marker writers that publish flags.
- Changing production admission, lock ownership, signal behavior, or the probe's output-interval format.

## Protected areas

Production verification code remains untouched: the measured defect is in the shared test probe's start marker publication. Existing test functions, waits and assertions remain untouched.

## Definition of Done

- The deterministic regression fails against the current direct write and passes after the fix; `make verify` is green.
- Documents, models and ADRs moved with code: none beyond the change artifacts.
- The orchestrator reads the diff to check that existing test functions, waits and assertions remain untouched; the file list shows production code remains untouched.
- The orchestrator checks that the pull request body records both limitations and the follow-up bead in criterion 4.
- The pull request closes `coding-harness-tw6g`; its last commit carries `Closes-Bead: coding-harness-tw6g`.
- Special runs: none.

## Open decisions

[DETAIL] Use one hour as the phase-4 appetite: this is a bounded change to one shared test probe and its regression test; the limit is a stop, not an estimate.

[DETAIL] S-4: criterion 3 holds for every run of the regression, the one against the current direct write included: the instrumentation splits that write's open from its write, so the red against today's probe is an observed empty destination and not only a creation step that was never seen.

[DETAIL] S-5: the staging name contains the probe's own process ID; the orchestrator reads the diff for this, because no run here makes two probes collide on a fixed name reliably.
