---
title: "Spec — queue-test-red-in-probe"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-wy5q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, kit]
class: bounded
appetite: 2
adr_files: []
---

# Spec — queue-test-red-in-probe

The kit probe reports the failure evidence for an unexpected red case (bead `coding-harness-wy5q`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-14 the research found that the probe reads only each case's pass or fail state from its temporary JUnit report and deletes that report; its verdict names unexpected red cases without the assertion or error. CI run 49286212672 therefore identified a failing queue test but left its failing assertion unknown. The run's log was not read and the failure was not reproduced in the research.

## Terms

**Unexpected red case:** a failed test or collection error absent from the probe's declared-reason mapping `REIST_NICHT`.

## Acceptance criteria

1. When a probe run reports an unexpected red case with failure or error text in its JUnit report, the blocking verdict associates that case's name with its failure or error text, and for a failed test that text names the file and line of the failing statement as well as the assertion or exception.
   *Refuted by:* An unexpected failed test or collection error has text in the report but its name or text is absent or attributed to a different case in the verdict, or two bare assertions of one test give the same text.
2. When an unexpected red case has no failure or error text in the report, the blocking verdict identifies that case and states that no failure detail is available.
   *Refuted by:* The case is silent, has invented detail, or is omitted from the verdict.
3. When a case's failure detail exceeds 2,000 characters, the verdict limits its detail to the last 2,000 characters and visibly marks the truncation; the end is kept because the assertion or exception stands there.
   *Refuted by:* Longer detail is printed without a truncation marker or more than 2,000 characters of detail are printed, or the final assertion or exception line is cut away.
4. When a red case is declared in `REIST_NICHT`, its failure detail is not printed by the probe.
   *Refuted by:* A declared red case's failure text appears in normal or measurement output.
5. When the probe evaluates a case set, its blocking conditions, exit codes and case counts remain unchanged by the availability of failure detail.
   *Refuted by:* Adding or removing detail changes a verdict's blocking status, exit code or counts for the same case states.
6. When the probe runs in measurement mode, it retains its existing red-case mapping output without failure detail.
   *Refuted by:* Measurement output changes its mapping or includes a failure message.

## Non-goals

Changing the queue test, its waits, job launching or admission; diagnosing or fixing the original CI failure belongs to the separate investigation (bead `coding-harness-mhkf`). Changing declared reasons or the probe's policy is also out of scope.

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond this change's artifacts.
- The pull request's file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes `coding-harness-wy5q`, and its last commit carries `Closes-Bead: coding-harness-wy5q`.
- Special runs: none.

## Open decisions

[DETAIL] Limit each case's detail to 2,000 characters, with a separate visible truncation marker: this keeps a useful assertion while bounding each case's contribution to the CI log.

[DETAIL] Report unavailable detail explicitly: an empty JUnit failure element otherwise looks like a lost diagnostic.

[DETAIL] The probe's pytest call changes from `--tb=no` to `--tb=short`: measured on 2026-12-14, the report under `--tb=no` holds only the assertion text (`assert 2 == 1`) without file and line, and the queue test has several bare assertions that would look alike.
