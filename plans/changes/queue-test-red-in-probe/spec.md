---
title: "Spec — queue-test-red-in-probe"
status: draft
implementation_status: done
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

**Failure detail:** the text content of every `failure` and `error` element the JUnit report holds under the case's name, in report order, each element's text cut on its own by criterion 3 and the results joined by a line break. An element whose text content is empty or only whitespace contributes its `message` attribute instead. If that is empty too, the element contributes nothing; a case whose elements all contribute nothing has no failure detail.

**The list of unexpected red cases:** the entry of the blocking verdict that names them today: the first 25 by name, then an ellipsis if there are more. Its text today, names, ellipsis and the hint about `--messen`, is called the **name block**.

## Acceptance criteria

1. When a probe run ends with unexpected red cases, the list of unexpected red cases first shows, for each of the cases the name block names, the name and under it that case's own failure detail, and then ends with the name block, unchanged. For a failed test the detail, before any cut of criterion 3, names the file and line of the failing statement as well as the assertion or exception; for a collection error, and for a test that itself asks for a failure without traceback (`pytrace=False`), it is whatever the report holds.
   *Refuted by:* A named case that has a failure detail stands without it or with another case's; of a case with a failure and a teardown error only one is shown; two bare assertions in different lines of one test give the same detail; or the list ends with anything but the name block as it reads today, so that a reader who keeps only the last lines, such as the stage-2 runner, sees fewer names than before.
2. When a case in that list has no failure detail, the list says under its name that none is available. This includes a caller that hands the verdict only pass and fail states: such a call keeps working.
   *Refuted by:* The case stands without that note, with invented text, or a call with plain pass and fail states fails.
3. When the text one element contributes to a failure detail is longer than 2,000 characters, the list shows its first 500 and its last 1,500 characters, and between them a line that says how many characters were left out. That line does not count towards the 2,000.
   *Refuted by:* More than 2,000 characters of one element's text are printed, a cut carries no such line or a wrong count, a text of exactly 2,000 characters is cut, or the end of a case's first element is left out because a second element follows it.
4. When a red case is declared in `REIST_NICHT`, the probe prints its failure detail nowhere.
   *Refuted by:* Text from a declared red case's failure detail appears in the verdict or in the output of `--messen`.
5. When the same pass and fail states are evaluated with and without failure details, the verdict blocks on the same conditions, with the same headings, counts and exit code. The list still names at most 25 cases, and a case beyond them gets neither name nor detail. The block about the coverage enforcer `BESITZER_FALL` stays as it is; if that case is an unexpected red one, its detail stands in the list only.
   *Refuted by:* A detail changes a blocking condition, a heading, a count or the exit code; a 26th case is printed; or the enforcer's block carries a detail.
6. When the probe runs with `--messen`, its output for the same states is the same text as before this change, with the same placeholder reason for each red case.
   *Refuted by:* The output of `--messen` for the same states differs in any character.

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

[DETAIL] Limit each element's text to 2,000 characters, 500 from the start and 1,500 from the end: the start holds the test's file and line, the end the assertion or exception. With at most 25 cases the list stays near 50,000 characters, or twice that if every case also fails in its teardown.

[DETAIL] Report unavailable detail explicitly: an empty JUnit failure element otherwise looks like a lost diagnostic.

[DETAIL] The probe's pytest call changes from `--tb=no` to `--tb=short`: measured on 2026-12-14, the report under `--tb=no` holds only the assertion text (`assert 2 == 1`) without file and line, and the queue test has several bare assertions that would look alike.

[DETAIL] 2026-12-14, criterion 4: the rule holds for failure details read from a readable report. When pytest leaves no report or an unreadable one, the probe shows the unfiltered tails of pytest's output, which can name a declared case (`plans/changes/kit-probe-truncated-report/spec.md`, criterion 4).
