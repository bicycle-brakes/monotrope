---
title: "Decisions — kit-probe-truncated-report"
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
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — kit-probe-truncated-report

## SKIP · interview

status: skipped
reason: A bounded fix of one tool's error message; the bead coding-harness-lny3 names the fault and the wanted behaviour. On 2026-12-14 the maintainer gave it the third lane of the night run once pull request 584 is merged (answer "Ja", read 21:02 UTC in the watch session's window and relayed by it); 584 merged at 21:18 UTC.

## Decided by the agent

[DETAIL] "Report" means the file `junit.xml` that pytest writes for the probe, not the failure texts that `_cut` shortens.

[DETAIL] Read in the installed pytest on 2026-12-14 (`_pytest/junitxml.py`, `LogXML.pytest_sessionfinish`): the report is opened and written only when the session ends. A run killed earlier leaves no file; a run killed during that write leaves an empty or cut file. So the missing report is the likely case and the cut one the rare case, and the change covers both.

[DETAIL] In both cases the probe blocks with a finding that says the report is missing or unreadable, names pytest's exit code and shows the end of pytest's standard error and standard output, cut with a visible note. No traceback leaves the probe. A number below zero is named as the signal that ended the run.

[DETAIL] `--messen` gives the same reason on standard error and ends with a non-zero exit code; it never prints a list of entries from a run without a readable report.

[DETAIL] Unchanged: a readable report with no test case keeps today's finding; a readable report with a non-zero exit code is judged by its cases as today, because red cases are expected in the probe.

[DETAIL] What the probe blocks on does not grow weaker: a missing or unreadable report blocks today and blocks after the change.
