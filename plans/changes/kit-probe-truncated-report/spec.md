---
title: "Spec — kit-probe-truncated-report"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-lny3
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, kit]
class: bounded
appetite: 2
adr_files: []
---

# Spec — kit-probe-truncated-report

The kit probe explains a missing or unreadable pytest report while continuing to block (bead `coding-harness-lny3`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-14 the research found that the probe discards pytest's exit code and captured output. A missing `junit.xml` yields a generic empty-case finding, while malformed XML raises an uncaught parse exception. The interrupted-write scenario was read in code, not reproduced.

## Acceptance criteria

1. When pytest leaves no `junit.xml`, the normal probe blocks with a finding identifying the report as missing.
   *Refuted by:* The probe passes, reports only an empty case set, or emits a traceback instead.
2. When pytest leaves an empty or malformed `junit.xml`, the normal probe blocks with a finding identifying the report as unreadable.
   *Refuted by:* The probe passes, reports only an empty case set, or emits a traceback instead.
3. When a report is missing or unreadable, the finding states pytest's exit code, and a negative exit code also identifies the terminating signal by number.
   *Refuted by:* The code is omitted or wrong, or a negative code is not identified as a signal.
4. When a report is missing or unreadable, the finding shows the end of each of pytest's standard output and standard error, retaining at most 1,500 characters per stream and visibly marking each omitted prefix.
   *Refuted by:* Either stream's tail is missing or wrong, either stream exceeds the limit apart from its marker, or truncation is unmarked.
5. When `--messen` encounters a missing or unreadable report, it prints the same diagnostic on standard error, exits non-zero, and prints no case list.
   *Refuted by:* The diagnostic differs, appears only on standard output, the exit is zero, a case list appears, or a traceback escapes.
6. When a readable report contains no cases, the probe retains its existing empty-case finding.
   *Refuted by:* That report is treated as missing or unreadable, or its existing finding changes.
7. When a readable report accompanies a non-zero pytest exit, the probe judges its cases as before.
   *Refuted by:* The exit code alone blocks a run whose cases would otherwise pass, or changes the verdict for the same cases.

## Non-goals

Changing declared red-case reasons, the probe's case policy, the test suite run by pytest, or truncation of individual case failure details.

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond this change's artifacts.
- The pull request's file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes `coding-harness-lny3`, and its last commit carries `Closes-Bead: coding-harness-lny3`.
- Special runs: none.

## Open decisions

[DETAIL] Keep the last 1,500 characters of each output stream and mark any omitted prefix: the end usually contains the immediate failure and bounds the log.

[DETAIL] Use a two-hour phase-4 appetite including repairs, as a stop: this bounded change has no recorded appetite.
