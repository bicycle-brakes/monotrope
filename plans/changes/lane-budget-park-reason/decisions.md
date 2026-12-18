---
title: "Decisions — lane-budget-park-reason"
status: draft
implementation_status: none
date: 2026-12-18
last_reviewed: 2026-12-18
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-363r.12
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — lane-budget-park-reason

## SKIP · interview

status: skipped
reason: The bead states the wanted behaviour (the lane driver records a spent Claude budget window as the park reason), the maintainer's answers Q-5 and Q-13 of change routes-without-codex already settle who lifts such a mark and that no mechanism resumes a lane by itself, and the one part the bead calls optional (the driver resuming a lane at renewal) is left out as a non-goal; what remains is mechanics and detail.

## Decided by the agent

[DETAIL] Scope: this change records the reason; it resumes nothing. The bead names a self-resume at renewal as optional. The maintainer's answer Q-5 of routes-without-codex (2026-12-15) kept a mechanism that parks and resumes by itself out of scope, and Q-13 (2026-12-18) gave the lifting of a budget park to the orchestrating session. Building the self-resume would reopen Q-5, which is the maintainer's to do, so it is a non-goal here and stays available as a change of its own.

[DETAIL] The runner recognises the failure, the driver only records it. `research.md` ("Measured by the orchestrating sub-agent") shows that the limit sentence arrives on the standard output of the failed Claude call, that only the runner holds that output, and that the job log does not contain it. The one place that sees every Claude work call is `run_work_model` in `scripts/stage2.py` (house rule 9: one choke point). The driver therefore learns the fact from the runner and never searches a log or a saved answer for it; how the fact travels from the runner to the driver is the plan's choice within house rule 11 (state a program reads back is schema-validated JSON written by code).

[DETAIL] What counts as a spent budget window: a Claude work call that ended with a non-zero exit and whose whole standard output, without the whitespace around it, is one line that begins `You've hit your `, continues with a limit name ending in ` limit`, then ` · resets ` and a non-empty rest. The six samples of `research.md` have exactly this form (five name the 5-hour limit, one the weekly limit). The limit name is left open, so a limit of another name in the same sentence is recorded too, in the vendor's own words; the mark says which limit it was, and whether a mark may be lifted stays with night-run rule 1 and the session. Anything else is not recognised and keeps today's exit-code reason: a missed recognition costs what every budget failure costs today (the session reads the saved answer), while a false one could get a lane cleared that failed for another cause, so the form is strict.

[DETAIL] The vendor's sentence is kept verbatim in the mark and in the runner's failure line. It carries the one thing the session needs in order to act on night-run rule 1, the time the window renews, and its wording (twelve-hour clock, the time zone in parentheses, a date for the weekly form) is the vendor's; parsing it into a timestamp would add a second way to be wrong and is needed only by a self-resume, which is a non-goal.

[DETAIL] The runner's exit status stays 1. The run report, the job list and the driver already read 1 as a failed step, and a spent window is a failed step; a new exit code would have to be taught to each of them and would carry no reset time.

[DETAIL] The lanes file keeps its schema. `park_reason` stays the one field of a parked lane, and the reason is a fixed opening followed by the vendor's sentence. Today no program reads the reason back (`research.md`); a field of its own belongs to the change that first needs to read it by program, the self-resume.

[DETAIL] The runner names the spent window for every verb, not only for the three the driver starts. Night-run rule 1 also names the draft, which a session starts by hand, and the rule's present wording points the session to the job log; with the sentence in the runner's failure line that pointer becomes true for every Claude work call. The spec review keeps its retry and its declared fallback, which rule 1 excludes from parking: there the sentence appears in the retry notice and nothing else changes.

[DETAIL] Class `bounded`. The change adds one recognised failure cause to an existing stop of the lane driver and one sentence to an existing failure line of the runner; it changes no ADR (ADR 0021's lane-driver amendment already says that a failed step stops the lane with a park mark the orchestrator clears), no route and no decision of the maintainer. The bead's description names no class; the orchestrating session was told so.
