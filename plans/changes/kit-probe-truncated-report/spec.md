---
title: "Spec — kit-probe-truncated-report"
status: draft
implementation_status: partial
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-15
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

1. When pytest leaves no `junit.xml`, the normal probe blocks with one finding identifying the report as missing; this finding replaces the empty-case finding.
   *Refuted by:* The probe passes, also or only reports the empty case set, or emits a traceback.
2. When `junit.xml` exists but cannot be opened, read or parsed as XML (a zero-byte file, a cut file and a denied read among them), the normal probe blocks with one finding that identifies the report as unreadable and gives the text of the error the probe met while reading it; this finding replaces the empty-case finding.
   *Refuted by:* The probe passes, also or only reports the empty case set, leaves out the error text, or emits a traceback.
3. When a report is missing or unreadable, the finding states pytest's exit code as the child process returned it; for a negative code it also names the signal by its number (`-9` is signal 9).
   *Refuted by:* The code is omitted, converted or wrong, or a negative code is not identified as a signal.
4. When a report is missing or unreadable, the finding shows pytest's standard output and standard error, each under its own label. A stream of up to 1,500 characters appears whole, a longer one as exactly its last 1,500 characters with a marker that text was left out, an empty one as a note that it is empty. Bytes that are not valid text are replaced and lose nothing else. The tails are shown unfiltered, also where pytest's own summary names a case declared in `REIST_NICHT`: the rule of `queue-test-red-in-probe`, criterion 4, that a declared case's failure detail is printed nowhere, holds for the details read from a readable report, and here there is none.
   *Refuted by:* A label is missing, a tail is wrong or longer than the limit, a cut is unmarked, an empty stream goes unmentioned, a tail is filtered, or an undecodable byte raises.
5. When `--messen` meets a missing or unreadable report, it prints the title and the detail text of the normal probe's finding on standard error, prints nothing on standard output and exits non-zero. Only the verdict's own layout around that text may differ.
   *Refuted by:* The title or detail text differs, anything appears on standard output, the exit is zero, or a traceback escapes.
6. When `junit.xml` parses as XML and holds no test case, whatever its root element is, the probe retains its existing empty-case finding.
   *Refuted by:* That report is treated as missing or unreadable, or its existing finding changes.
7. When a readable report accompanies a non-zero pytest exit, the probe judges its cases as before.
   *Refuted by:* The exit code alone blocks a run whose cases would otherwise pass, or changes the verdict for the same cases.

## Non-goals

Changing declared red-case reasons, the probe's case policy, the test suite run by pytest, or truncation of individual case failure details. A pytest process that cannot be started at all keeps today's behaviour: no run, no report and no exit code to explain.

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

[DETAIL] S2-1: the finding's detail gives the two labelled output tails first, standard output before standard error, and ends with a block of at most five lines that says again whether the report is missing or unreadable, with the read error, the exit code and the signal, because the runner keeps only the last lines of a red gate; a test checks that the last five lines of the detail hold them.
