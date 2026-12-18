---
title: "Spec — lane-budget-park-reason"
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
tags: [spec, lane-driver]
class: bounded
appetite: 3
adr_files: []
---

# Spec — lane-budget-park-reason

When a runner step fails because the Claude budget window is spent, the runner says so in its failure message and in a small file beside its job record, and the lane driver records it as the lane's park reason, with the vendor's sentence that names when the window renews, so that night-run rule 1 has a mark to key on (bead coding-harness-363r.12). Research: `research.md`. Decisions: `decisions.md`.

## Problem

Read on `origin/main` at `a751dbb79` and on this machine's state, both on 2026-12-18 (`research.md`, "Measured by the orchestrating sub-agent").

- Night-run rule 1 (`docs/WORKFLOW.md`, "Night runs") lets the orchestrating session lift, with `clear`, the park mark of a lane whose step failed because the Claude budget window was spent, and no other park mark. The lane driver records every failed step as "the step failed with exit code N." (`scripts/lanes.py`, `step_failure_reason`), so the mark does not tell the one case from every other failure.
- The rule sends the session to the step's job log instead. The job log does not show the cause either: Claude Code prints the limit sentence on standard output and exits 1 with an empty standard error, and the runner prints only `failed: claude call failed: exit 1` (`scripts/stage2.py`, `run_work_model`, `fail`, `_run`). Three logged failures of this kind (2026-12-04, 2026-12-05, 2026-12-15) contain no limit sentence.
- For `implement` and `repair` the log names a saved answer file in the worktree's git directory, and that file holds the sentence. For the phase-6 `review`, `draft` and `explore` the failed call's standard output is saved nowhere, so the cause of such a failure cannot be read afterwards at all.

## Terms

- **Claude work call**: one start of Claude Code by the runner's `run_work_model` (`scripts/stage2.py`), on any verb.
- **Limit sentence**: one line of at most 200 characters that begins `You've hit your ` (plain apostrophe), continues either with the word `limit` at once or with a non-empty limit name, one space and the word `limit`, then ` · resets ` (U+00B7 with one space on each side) and a non-empty rest. Examples: `You've hit your 5-hour limit · resets 10:50pm (Europe/Berlin)` and `You've hit your limit · resets 3pm (Europe/Berlin)`.
- **Spent-window failure**: a Claude work call whose program ended by itself with a positive exit status and whose whole standard output, after the full credential scrubbing and without the whitespace around it, is a limit sentence. A call killed by a signal or stopped by a time limit is not one, and neither is a call whose output the runner cannot scrub in full because it cannot read its credentials. **The limit sentence of the failure** is that scrubbed line; wherever this spec says the sentence is carried "unchanged", it means this scrubbed line, byte for byte.
- **Full credential scrubbing**: the runner's `scrub` with every credential the runner can read (the list `secret_values` gives, and the key passed to the call when there is one), on every route, the routes that pass no key included.
- **Budget phrase**: the fixed words `the Claude budget window is spent`.
- **Call-failure message**: the message of the failure `run_work_model` raises for a failed call: today `claude call failed: exit <N>`, followed by the last standard-error line in parentheses when there is one.
- **Exit-code reason**: the reason the driver records today for a failed step: "the step failed with exit code N.", or its signal forms (`scripts/lanes.py`, `step_failure_reason`).
- **Ending failure**: the failed call on which the runner step itself ends with exit status 1. A failed call after which the runner went on (a further attempt, a retry, a fallback, a notice) is not it. A step that ends on something else that happened after the failed call is not ended by the call either, although its `failed:` line may quote the call's message: a refused restoration, a failed save of the attempt or of the answer evidence, a failed fallback review.
- **Job record**: the record `scripts/jobs.py` keeps for one detached job (`<job id>.json` in the jobs state directory, validated against `SCHEMA` in `scripts/jobs.py`); a runner step inside a job finds its own record through `HARNESS_JOB_RECORD`, as `jobs.register_group` does today.
- **Cause file**: the file `<job id>.cause` in the jobs state directory, beside the job record of the same id: the record's file name with `.cause` in place of `.json`. Its content is one JSON object with exactly two members: `kind`, the string `claude-budget-window`, and `sentence`, a limit sentence. A file with other content is an invalid cause file. The job record and its schema know nothing of it.

## Acceptance criteria

1. When a Claude work call is a spent-window failure, its call-failure message is today's message followed by `; the Claude budget window is spent (<limit sentence>)`, with the limit sentence of the failure unchanged in place of `<limit sentence>`. Every text the runner prints or writes from that message today carries the addition, in the place and on the stream it uses today: the `failed:` line on standard error when the call is the step's ending failure, the spec review's retry notice on standard output, a phase-6 language notice and an attempt's diagnostics in `findings.md`.
   *Refuted by:* the `failed:` line of an `implement`, `repair`, `review`, `draft` or `explore` step whose ending failure is a spent-window failure, without the addition; the spec review's retry notice for such a call without it; an addition whose sentence differs from the scrubbed standard output, outside the two cut places of criterion 2.
2. The runner prints no new line and moves no existing text to another stream for a spent-window failure: a failed call the runner prints nothing about today stays silent. Where the runner shortens the message today (the phase-6 language notice, cut at 300 characters, and a quoted line of the draft's attempt block, cut at 500), the cut stays and may shorten the addition.
   *Refuted by:* a line on standard error or standard output that names the spent window for a caught call (an earlier attempt of `implement`, `repair` or `draft`, the second Opus call of a spec review before a successful fallback) where today nothing is printed for that call; the spec review's retry notice on standard error; a language notice or a quoted attempt-block line longer than today's cut.
3. If a failed Claude work call is not a spent-window failure, its call-failure message is byte for byte what it is today.
   *Refuted by:* the budget phrase in the message of a failed call whose standard output holds a limit sentence beside other lines, holds the sentence's first half without ` · resets `, holds a line of that form longer than 200 characters, or is empty; the budget phrase for a call that was killed by a signal or stopped by a time limit after printing a limit sentence; the budget phrase for a call that ended with exit status 0.
4. When a step ends on a spent-window failure, everything else about the step stays as it is today: its exit status is 1, the attempt and the answer are saved where the verb saves them today, the worktree is restored as today, and the verb makes the same further attempts or none as today.
   *Refuted by:* another exit status; a missing saved attempt or saved answer for `implement` or `repair`; an attempt chain that is shorter or longer than for the same failure without a limit sentence; the spec review skipping its retry or its declared fallback.
5. A credential the runner can read never reaches the call-failure message, the cause file or a park reason through the limit sentence: it stands there as the scrubbing replaces it.
   *Refuted by:* a failed call on any route, a keyless `review` or spec-review call included, whose standard output carries inside the sentence a credential from the runner's secrets, with that credential readable in the `failed:` line, in the cause file or in the lanes file.
6. When a runner step that runs inside a detached job ends with exit status 1 and its ending failure is a spent-window failure, the runner writes the cause file of its own job, with the limit sentence of that failure, whole or not at all, before it exits. In every other case it writes no cause file. Outside a job, or when the file cannot be written, the step ends as it does today, with the same exit status and output.
   *Refuted by:* such a step leaving no cause file, a cause file with another sentence or a partly written one; a cause file for a step that succeeded, was refused, or failed with another ending failure, an earlier spent-window attempt of the same step included; a cause file for a step that ended on a refused restoration, a failed save or a failed fallback review after a spent-window call; a step that fails or prints something new because `HARNESS_JOB_RECORD` is unset or the jobs directory cannot be written.
7. A cause file changes nothing for any reader of the jobs directory that does not know it, a checkout without this change included: `SCHEMA` in `scripts/jobs.py` and every job record stay as they are today, and the file's name ends in neither `.json` nor `.log`, the only two patterns by which `scripts/jobs.py` scans the directory (`read_all`, and the orphan-log sweep of `prune`). With this change `prune` deletes a cause file together with its record, and a cause file whose record is gone once it is older than the keeping time, as it does for a log.
   *Refuted by:* a changed `SCHEMA` or a job record with a new member; with a cause file in the jobs directory, `read_all` of `scripts/jobs.py` as it stands at `a751dbb79` returning another list than without the file, so that `jobs.py list`, `jobs.py wait`, `scripts/run_report.py` or `lanes.py advance` of such a checkout reports an unreadable record; a cause file that outlives the pruning of its record by a checkout with this change.
8. When the record of the job the driver started for a step is finished with the recorded exit `1` and that job has a valid cause file, the lane's park reason is exactly `the step failed with exit code 1: the Claude budget window is spent (<limit sentence>).`, with the file's `sentence` unchanged in place of `<limit sentence>`, and the driver's stop line on standard error carries the same reason.
   *Refuted by:* a park reason that is only the exit-code reason after such a step; a park reason without the sentence or with a changed one; a stop line whose reason differs from the recorded mark.
9. If a step the driver started fails and its job has no cause file, the driver records exactly today's exit-code reason, and its other outcomes stay as today: no mark after exit status 2 or a refused launch, the lane advanced after exit status 3 of `review-loop`, the signal forms for a killed step.
   *Refuted by:* the budget phrase in the park reason of a step that failed in verification, failed with another Claude error, timed out or was killed; a mark after exit status 2.
10. The driver reads the cause only from the cause file of the job it started for the step that has just failed; no other job's file, no job record, no log and no saved answer decides the reason.
    *Refuted by:* a lane parked with the budget phrase after a step whose own job has no cause file, because an earlier job of that change or worktree has one; a lane parked with the sentence of an earlier job.
11. If the cause file of the job the driver started cannot be read or is invalid, or the job's record does not show a finished job with the recorded exit `1` although a cause file is present (a lost job, a job that failed to start, a record that cannot be read, another exit), the driver records the exit-code reason it records today for that outcome and ends the lane's turn as today.
    *Refuted by:* `advance` refusing, raising or leaving the lane without a mark in that case; a park reason with the budget phrase in that case, for example after a cause file whose `kind` is `other`, that lacks `sentence`, carries a third member, or whose `sentence` is not a limit sentence.
12. A lane parked for a spent window is a parked lane like any other: its entry is valid under `scripts/lanes_schema.json` as that file stands today, `advance` skips it and prints its reason, and `clear` lifts the mark.
    *Refuted by:* a changed `scripts/lanes_schema.json`; a lanes file the driver refuses after such a park; `clear` refusing or leaving the mark.
13. Night-run rule 1 in `docs/WORKFLOW.md` describes the new behaviour: it says that the lane driver records a spent budget window as the park reason, with the vendor's sentence that names the renewal, and that the session lifts a mark whose reason names the spent window; it no longer says that the driver records only the exit code; for a step a session started by hand it names the runner's `failed:` line in the job log as the place to read the cause. The test `test_night_rule_parks_the_lane_on_a_spent_claude_budget` (`tests/test_stage2.py`) stays as it is and stays green.
    *Refuted by:* `docs/WORKFLOW.md` still containing "since the lane driver records only the exit code"; rule 1 without the statement that the driver records the reason; that test red or edited.

## Non-goals

- The driver or the runner resuming a parked lane when the window renews, and any check of whether a window has renewed. The maintainer's answers Q-5 and Q-13 of change routes-without-codex stand: the session lifts the mark. A change of its own brings a self-resume back, after the maintainer reopens Q-5.
- Reading the renewal time out of the limit sentence as a timestamp, and a field of its own for it in the lanes file.
- Which model takes a step, and whether a further attempt follows a spent-window failure. The routes are the matter of change routes-without-codex.
- The spec review's retry and fallback ("When Opus fails"), which night-run rule 1 excludes.
- Rate limits and outages of other endpoints (the review loop's `rate_limited`), and limit messages of other programs than Claude Code.
- Rewriting park marks that exist when this change merges.
- Which verbs the driver may start (`lane-driver.yaml`).

## Protected areas

- `prompts/` and `templates/`: runner-held paths; this change needs no text there.
- `docs/adr/`: human-decided; ADR 0021's lane-driver amendment already covers a failed step's park mark and is not edited.
- `scripts/lanes_schema.json` and `lane-driver.yaml`: the lanes file's contract and the driver's central setting stay as they are (criterion 12; the setting is the maintainer's).
- The job record, its schema (`SCHEMA` in `scripts/jobs.py`) and every existing file of the jobs directory: the cause travels in a file of its own (criterion 7), and `scripts/jobs.py` changes only in what `prune` deletes.
- `model-registry.yaml`, `model-endpoints.yaml`, `provenance.yaml`, `decisions/`: no route, admission or provenance class changes.

## Definition of Done

- `verify` green.
- Moved in the same pull request: night-run rule 1 in `docs/WORKFLOW.md` (criterion 13) and the module description of `scripts/lanes.py`, which lists the driver's stops; no other paragraph of `docs/WORKFLOW.md`, no model and no ADR.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- Bead: the pull request closes `coding-harness-363r.12`, and its last commit carries the trailer `Closes-Bead: coding-harness-363r.12` (`prompts/07-commit.md`).
- Special runs: none.

## Open decisions

[DETAIL] R3-1: in both cases the step ended on something else than the failed call (the moved HEAD that the runner refuses to build on, the failed save of the attempt), so it is not an ending failure and writes no cause file, as the term already says for a failed save; reason: this keeps a stop that is meant for a person out of rule 1, as the maintainer decided for the other cases.
[DETAIL] R3-3: an empty list of credentials from `secret_values` counts as "cannot read": the call is then not a spent-window failure and its message and mark stay as today; reason: the plainest check, on the safe side; a missed recognition costs what every budget failure costs today.
[DETAIL] R3-4: a `draft` has no ending failure that is a call (it ends on "the draft failed after the allowed attempts"), so it writes no cause file, and the `draft` clause of criterion 1 is read against the draft's attempt block in `findings.md`, which carries the addition within the cut of criterion 2; reason: that block is the only place where a failed draft call is recorded.

The maintainer's answers of 2026-12-18 to rows R2-2 to R2-6 of the first Opus review are worked into the terms and criteria above (`decisions.md`, Q-1 to Q-5).
