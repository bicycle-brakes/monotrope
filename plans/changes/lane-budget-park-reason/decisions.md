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

## Q-1 · Ambiguity R2-2

asked: 2026-12-18
answer: "Fragen 5–9 (`coding-harness-363r.12`): 5b, 6a, 7b, 8b, 9a. Bitte bei diesem P3-Ticket keine weiteren Randfall-Fragen — kleine Details selbst als `[DETAIL]` entscheiden und schlicht halten." (pasted text, relayed by the orchestrating session; this row was question 5, answer b)
answered_by: maintainer
status: answered
context: |
  Topic: whether a step counts as parked for a spent budget when it ended on something else after the spent-window call.
  Intention: row R2-2 of the Opus spec review of 2026-12-18 found two readings of the spec; the plan cannot be written before one is chosen.
  Today: no park reason names a spent budget at all; a step that ends on a refused restoration, a failed save or a failed fallback review exits 1 and quotes the failed call in its `failed:` line.
  Repository change: the runner writes the cause file only when the step itself ends on the spent-window call; in the three other cases the lane parks with the exit-code reason.
  Architecture change: none; the term "ending failure" is narrowed.
  Options shown: (a) it counts as a budget park, so the session may lift it; (b) "Es zählt nicht als Budget-Parken. Der Schritt endete an etwas anderem, das Parken bleibt bei dir."

In the context of steps that fail on a spent budget window and then end on a refused restoration, a failed save or a failed fallback review, facing a rule that lets the session lift a budget park by itself, we decided that such a step is not a budget park and gets no cause file, to achieve that a stop meant for a person is never lifted under night-run rule 1, accepting that these lanes wait for the maintainer although the budget was the first cause. — 2026-12-18

## Q-2 · Ambiguity R2-3

asked: 2026-12-18
answer: "Fragen 5–9 (`coding-harness-363r.12`): 5b, 6a, 7b, 8b, 9a. Bitte bei diesem P3-Ticket keine weiteren Randfall-Fragen — kleine Details selbst als `[DETAIL]` entscheiden und schlicht halten." (pasted text, relayed by the orchestrating session; this row was question 6, answer a)
answered_by: maintainer
status: answered
context: |
  Topic: whether the sentence `You've hit your limit · resets …`, without a limit name, counts as a limit sentence.
  Intention: row R2-3 of the Opus spec review of 2026-12-18 found two readings of the spec; the plan cannot be written before one is chosen.
  Today: the six measured samples all name a limit (`5-hour`, `weekly`); the draft spec did not say whether a name is required.
  Repository change: the recognition and the cause file accept the sentence with or without a limit name.
  Architecture change: none.
  Options shown: (a) the bare form counts too, shown reason: "Sonst erkennt der Runner eine leicht andere Meldung nicht, und die Spur wartet unnötig auf dich."; (b) only a named limit counts.

In the context of a vendor sentence measured only with a limit name, facing a recognition that must be strict to avoid false budget parks, we decided that the bare form `You've hit your limit · resets …` counts too, to achieve that a slightly different vendor message is still recognised and the lane does not wait needlessly, accepting a form that was not measured on this machine. — 2026-12-18

## Q-3 · Ambiguity R2-4

asked: 2026-12-18
answer: "Fragen 5–9 (`coding-harness-363r.12`): 5b, 6a, 7b, 8b, 9a. Bitte bei diesem P3-Ticket keine weiteren Randfall-Fragen — kleine Details selbst als `[DETAIL]` entscheiden und schlicht halten." (pasted text, relayed by the orchestrating session; this row was question 7, answer b)
answered_by: maintainer
status: answered
context: |
  Topic: which credentials are removed from the limit sentence before it is printed and recorded.
  Intention: row R2-4 of the Opus spec review of 2026-12-18 found two readings of the spec; the plan cannot be written before one is chosen.
  Today: `run_work_model` scrubs a failed call's output only with the key its caller passes; the phase-6 review, the spec review and a keyless explore pass none.
  Repository change: the sentence is scrubbed with every credential the runner can read, on every route, before it reaches the failure message, the cause file or a park reason.
  Architecture change: none; the existing `scrub` and `secret_values` are used.
  Options shown: (a) only the key passed to the call, as today; (b) every credential the runner can read, shown: "Das ist etwas mehr Code, dafür landet sicher kein Schlüssel im Protokoll."

In the context of a vendor sentence that is copied into a log line, a file in the jobs directory and the lanes file, facing routes that pass no key to the scrubbing, we decided that every credential the runner can read is scrubbed from the sentence, to achieve that no key lands in a log or a mark, accepting somewhat more code. — 2026-12-18

## Q-4 · Ambiguity R2-5

asked: 2026-12-18
answer: "Fragen 5–9 (`coding-harness-363r.12`): 5b, 6a, 7b, 8b, 9a. Bitte bei diesem P3-Ticket keine weiteren Randfall-Fragen — kleine Details selbst als `[DETAIL]` entscheiden und schlicht halten." (pasted text, relayed by the orchestrating session; this row was question 8, answer b)
answered_by: maintainer
status: answered
context: |
  Topic: which exit status the driver means when it decides whether a failed step is a budget park.
  Intention: row R2-5 of the Opus spec review of 2026-12-18 found two readings of the spec; the plan cannot be written before one is chosen.
  Today: `start_step` returns 1 both for a job whose record shows the exit `1` and for a lost job, a job that failed to start and a record it cannot read.
  Repository change: the driver records the budget reason only when the job's record is finished with the recorded exit `1`; every other outcome keeps today's reason even when a cause file exists.
  Architecture change: none.
  Options shown: (a) the driver's own code 1 counts, a lost job with a cause file included; (b) only a recorded exit 1 counts, a lost job is its own failure.

In the context of a driver that turns several different job outcomes into the code 1, facing a cause file that a runner may have written before its job was lost, we decided that only a recorded exit `1` counts, to achieve that a lost job stays its own failure for a person to look at, accepting that such a lane is not lifted under night-run rule 1 although the budget was spent. — 2026-12-18

## Q-5 · Ambiguity R2-6

asked: 2026-12-18
answer: "Fragen 5–9 (`coding-harness-363r.12`): 5b, 6a, 7b, 8b, 9a. Bitte bei diesem P3-Ticket keine weiteren Randfall-Fragen — kleine Details selbst als `[DETAIL]` entscheiden und schlicht halten." (pasted text, relayed by the orchestrating session; this row was question 9, answer a)
answered_by: maintainer
status: answered
context: |
  Topic: whether the two places that shorten a failure message today may cut the addition.
  Intention: row R2-6 of the Opus spec review of 2026-12-18 found two readings of the spec; the plan cannot be written before one is chosen.
  Today: the phase-6 language notice cuts the message at 300 characters and a quoted line of the draft's attempt block at 500.
  Repository change: both cuts stay; at these two places the addition may be shortened. The park reason comes from the cause file and is always whole.
  Architecture change: none.
  Options shown: (a) today's cut stays and the addition may be shortened there; (b) the addition must always stand whole, so the cut or the order of the parts changes.

In the context of two notices in `findings.md` that shorten a failure message, facing an addition that can fall under the cut when the standard-error detail is long, we decided that the cuts stay as they are, to achieve the smallest change, accepting that these two notices may show only part of the addition while the park reason is always whole. — 2026-12-18

With the answer the maintainer stated for this bead: no further edge-case questions; small details are decided by the agent as `[DETAIL]` with a reason, and the change stays plain. Only a BLOCKER or a real change of what he decided goes back.

## Decided by the agent

[DETAIL] Scope: this change records the reason; it resumes nothing. The bead names a self-resume at renewal as optional. The maintainer's answer Q-5 of routes-without-codex (2026-12-15) kept a mechanism that parks and resumes by itself out of scope, and Q-13 (2026-12-18) gave the lifting of a budget park to the orchestrating session. Building the self-resume would reopen Q-5, which is the maintainer's to do, so it is a non-goal here and stays available as a change of its own.

[DETAIL] The runner recognises the failure, the driver only records it. `research.md` ("Measured by the orchestrating sub-agent") shows that the limit sentence arrives on the standard output of the failed Claude call, that only the runner holds that output, and that the job log does not contain it. The one place that sees every Claude work call is `run_work_model` in `scripts/stage2.py` (house rule 9: one choke point). The driver therefore learns the fact from the runner and never searches a log or a saved answer for it.

[DETAIL] What counts as a spent budget window: a Claude work call that ended with a non-zero exit and whose whole standard output, without the whitespace around it, is one line that begins `You've hit your `, continues with a limit name ending in ` limit`, then ` · resets ` and a non-empty rest. The six samples of `research.md` have exactly this form (five name the 5-hour limit, one the weekly limit). The limit name is left open, so a limit of another name in the same sentence is recorded too, in the vendor's own words; the mark says which limit it was, and whether a mark may be lifted stays with night-run rule 1 and the session. Anything else is not recognised and keeps today's exit-code reason: a missed recognition costs what every budget failure costs today (the session reads the saved answer), while a false one could get a lane cleared that failed for another cause, so the form is strict.

[DETAIL] The vendor's sentence is kept verbatim in the mark and in the runner's failure line. It carries the one thing the session needs in order to act on night-run rule 1, the time the window renews, and its wording (twelve-hour clock, the time zone in parentheses, a date for the weekly form) is the vendor's; parsing it into a timestamp would add a second way to be wrong and is needed only by a self-resume, which is a non-goal.

[DETAIL] The runner's exit status stays 1. The run report, the job list and the driver already read 1 as a failed step, and a spent window is a failed step; a new exit code would have to be taught to each of them and would carry no reset time.

[DETAIL] The lanes file keeps its schema. `park_reason` stays the one field of a parked lane, and the reason is a fixed opening followed by the vendor's sentence. Today no program reads the reason back (`research.md`); a field of its own belongs to the change that first needs to read it by program, the self-resume.

[DETAIL] The runner names the spent window for every verb, not only for the three the driver starts. Night-run rule 1 also names the draft, which a session starts by hand, and the rule's present wording points the session to the job log; with the sentence in the runner's failure line that pointer becomes true for every Claude work call. The spec review keeps its retry and its declared fallback, which rule 1 excludes from parking: there the sentence appears in the retry notice and nothing else changes.

[DETAIL] Class `bounded`. The change adds one recognised failure cause to an existing stop of the lane driver and one sentence to an existing failure line of the runner; it changes no ADR (ADR 0021's lane-driver amendment already says that a failed step stops the lane with a park mark the orchestrator clears), no route and no decision of the maintainer. The bead's description names no class; the orchestrating session was told so.

## Decided after the first spec-review round (2026-12-18)

The cheap first round (job `20261218T115634Z-4018fd`, five passes of `deepseek-v4.1-flash`, 17 rows) found four faults of the draft, each named by several passes. All rows are taken and worked into the spec; the choices are details of mechanics and are recorded here with their reasons.

[DETAIL] Where the sentence appears (rows F1-1, F1-3, F2-1, F3-1, F4-2, F5-2, F5-3): the addition is part of the call-failure message that `run_work_model` raises, and nothing else changes. Every text the runner builds from that message today carries it in its present place and on its present stream; a failed call the runner is silent about today stays silent, and no notice moves to standard error. Reason: one change at the choke point reaches every verb, and a new line per caught call would change the output of steps that succeed.

[DETAIL] Scrubbed, then unchanged (rows F1-2, F2-2, F3-2, F4-1, F5-1): the limit sentence is the failed call's standard output after the runner's credential scrubbing, which `run_work_model` already applies to that output; the recognition reads the scrubbed text, and "unchanged" in the spec means that scrubbed line. The earlier paragraph's "verbatim" is meant in this sense. Reason: no path may carry a known credential into a log, a job record or the lanes file, and the scrubbed text is the only one the runner keeps of a failed call.

[DETAIL] Only a program that ended by itself (row F1-4): a call killed by a signal or stopped by a time limit is not a spent-window failure, whatever it printed. Reason: all six measured samples ended with exit status 1 at once; a kill has a cause of its own, which the existing messages name.

[DETAIL] The carrier is the step's own job record (row F4-3): the runner writes an optional field `failure_cause` (`kind` `claude-budget-window`, `sentence`) into the record `HARNESS_JOB_RECORD` names, and the driver reads it from the record of the job it started. Reason: the runner already writes into that record (`jobs.register_group`) and the driver already reads the step's exit status from it; the record is schema-validated JSON written by code (house rule 11), and it belongs to exactly one step, so an earlier failure of the same change cannot reach a later step's mark. A file beside the loop record would be keyed by change and would need its own rule for when it is cleared.

[DETAIL] The model clause is dropped and the document edit is narrowed (rows F2-3, F4-4, F5-4): criterion 13 no longer says that rule 1 names no model; it says the existing test stays unedited and green, which pins the same thing for the covered part of the rule. The Definition of Done names rule 1 and the module description of `scripts/lanes.py` and no other paragraph: the paragraph on the driver's stops already says that the driver parks a lane on failure and reports the reason, and stays true.

## Decided by the orchestrating session after the Opus spec-review round (2026-12-18)

[DETAIL] R2-1: the cause travels in a file of its own beside the job record, `<job id>.cause`, and `SCHEMA` in `scripts/jobs.py` stays untouched. Decided by the orchestrating session on 2026-12-18 and relayed to the sub-agent that runs this lane; it replaces the paragraph above that made the carrier an optional field of the job record (row F4-3). Reason: the jobs directory is shared by every checkout on the machine and each reader validates a record against its own copy of the schema, which refuses unknown members, so a field in the shared record would make that record unreadable for every checkout without this change, and one unreadable record stops every lane of such a checkout until `prune` deletes it 14 days later (row R2-1).

[DETAIL] The file's name ends in `.cause`, not in `.cause.json`. Measured in `scripts/jobs.py` at `a751dbb79` (2026-12-18): every scan of the jobs directory is either the glob `*.json` in `read_all` (line 665) or the glob `*.log` of the orphan-log sweep in `prune` (line 697). `prune` (line 680), `list_jobs` (line 741), `report_jobs` (line 755), `stop` (line 826) and `_active_now` behind `wait` (line 881) reach the directory only through `read_all`, as does the driver (`scripts/lanes.py`, `drive`, line 529); `_wait_until`, `stop` and `start_step` (`scripts/lanes.py`, line 471) otherwise open only `<id>.json` by name, and the wrapper (`wrap`, lines 594 to 601) opens only its own record, its `<id>.env` and its log. A file named `<job id>.cause.json` would therefore be taken for a record with the id `<job id>.cause`, fail validation and stop the lanes exactly as row R2-1 describes; a file named `<job id>.cause` is seen by none of these readers. The jobs directory already keeps JSON under a name that does not end in `.json` (`<id>.env`). One consequence: the `prune` of a checkout without this change deletes only `.json`, `.log`, `.env` and `.json.lock` (line 693) and leaves the cause file behind; the `prune` of this change removes such an orphan after the keeping time, as it does for a log (criterion 7).

[DETAIL] Unreadable credentials (follows Q-3): when the runner cannot read its credentials, it cannot scrub the output in full, so the call is not treated as a spent-window failure and its message stays as today. Reason: the plain and safe side; the lane then parks with the exit-code reason, as every budget failure does today.

[DETAIL] The skip record above stays as the record of phase 1a; the five questions arose from the spec review, not from an interview.

## Decided after the second spec-review round (2026-12-18)

The Opus review of job `20261218T180820Z-7b56c6` left four rows. Rows R3-1, R3-3 and R3-4 (`[AMBIGUITY]` and `MINOR`) are answered as `[DETAIL]` lines in the spec's Open decisions section; row R3-2 (`MAJOR`) needs no spec change and is answered here. Under the maintainer's word for this bead nothing goes back to him.

[DETAIL] R3-2: the wording of night-run rule 1 that criterion 13 asks for says three more things, none of which is a new criterion. First, for a step the lane driver started, the park mark is the only key: the session lifts a mark whose reason names the spent window and no other, and it never reads a job log to lift a mark whose reason is only an exit code. Second, for a step a session started by hand the pointer is the runner's `failed:` line in the job log, and the rule says how to read it: the cause stands only when the line begins `failed: claude call failed: exit 1; the Claude budget window is spent (` and ends with the sentence and its closing parenthesis; a line that carries more after that sentence (a failed save), more before it (a refused restoration) or no sentence is a stop for a person. For a `draft` the place is the attempt block in `findings.md`. Third, nothing else of rule 1 changes. Reason: the spec's refutations of criterion 13 do not forbid this text, the plan's test pins it, and it keeps the three cases of Q-1 and Q-4 with the maintainer without a new criterion. The review stays current because the spec body gains only the single-line answers above.
