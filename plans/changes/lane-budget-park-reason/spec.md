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

When a runner step fails because the Claude budget window is spent, the runner says so in its failure line and the lane driver records it as the lane's park reason, with the vendor's sentence that names when the window renews, so that night-run rule 1 has a mark to key on (bead coding-harness-363r.12). Research: `research.md`. Decisions: `decisions.md`.

## Problem

Read on `origin/main` at `a751dbb79` and on this machine's state, both on 2026-12-18 (`research.md`, "Measured by the orchestrating sub-agent").

- Night-run rule 1 (`docs/WORKFLOW.md`, "Night runs") lets the orchestrating session lift, with `clear`, the park mark of a lane whose step failed because the Claude budget window was spent, and no other park mark. The lane driver records every failed step as "the step failed with exit code N." (`scripts/lanes.py`, `step_failure_reason`), so the mark does not tell the one case from every other failure.
- The rule sends the session to the step's job log instead. The job log does not show the cause either: Claude Code prints the limit sentence on standard output and exits 1 with an empty standard error, and the runner prints only `failed: claude call failed: exit 1` (`scripts/stage2.py`, `run_work_model`, `fail`, `_run`). Three logged failures of this kind (2026-12-04, 2026-12-05, 2026-12-15) contain no limit sentence.
- For `implement` and `repair` the log names a saved answer file in the worktree's git directory, and that file holds the sentence. For the phase-6 `review`, `draft` and `explore` the failed call's standard output is saved nowhere, so the cause of such a failure cannot be read afterwards at all.

## Terms

- **Claude work call**: one start of Claude Code by the runner's `run_work_model` (`scripts/stage2.py`), on any verb.
- **Limit sentence**: one line of at most 200 characters that begins `You've hit your ` (plain apostrophe), continues with a limit name that ends in ` limit`, then ` · resets ` (U+00B7 with one space on each side) and a non-empty rest. Example: `You've hit your 5-hour limit · resets 10:50pm (Europe/Berlin)`.
- **Spent-window failure**: a Claude work call that ended with a non-zero exit status and whose whole standard output, without the whitespace around it, is a limit sentence.
- **Budget phrase**: the fixed words `the Claude budget window is spent`.
- **Exit-code reason**: the reason the driver records today for a failed step: "the step failed with exit code N.", or its signal forms (`scripts/lanes.py`, `step_failure_reason`).
- **Ending failure**: the failed call that makes the runner step end with exit status 1; an earlier failed attempt of the same step, after which the runner went on to a further attempt, is not it.

## Acceptance criteria

1. When a Claude work call is a spent-window failure, the failure text the runner prints for that call on standard error contains the budget phrase and, after it, the limit sentence verbatim, on every verb that makes Claude work calls.
   *Refuted by:* the standard error of an `implement`, `repair`, `review`, `draft` or `explore` step whose ending failure is a spent-window failure, without the budget phrase or without the limit sentence; the spec review's retry notice for such a call without them.
2. If a failed Claude work call is not a spent-window failure, the runner's failure text for it is byte for byte what it is today.
   *Refuted by:* the budget phrase printed for a failed call whose standard output holds a limit sentence beside other lines, holds the sentence's first half without ` · resets `, holds a line longer than 200 characters of that form, or is empty; the budget phrase printed for a call that ended with exit status 0.
3. When a step ends on a spent-window failure, everything else about the step stays as it is today: its exit status is 1, the attempt and the answer are saved where the verb saves them today, the worktree is restored as today, and the verb makes the same further attempts or none as today.
   *Refuted by:* another exit status; a missing saved attempt or saved answer for `implement` or `repair`; an attempt chain that is shorter or longer than for the same failure without a limit sentence; the spec review skipping its retry or its declared fallback.
4. The limit sentence is printed and recorded only after the credential scrubbing the runner applies to the other failure text.
   *Refuted by:* a credential the runner knows appearing in the printed failure text or in a park reason because it stood in the limit sentence.
5. When a step the driver started ends with exit status 1 and its ending failure is a spent-window failure, the lane's park reason is exactly `the step failed with exit code 1: the Claude budget window is spent (<limit sentence>).`, with the limit sentence of that failure in place of `<limit sentence>`, and the driver's stop line on standard error carries the same reason.
   *Refuted by:* a park reason that is only the exit-code reason after such a step; a park reason without the limit sentence or with a changed one; a stop line whose reason differs from the recorded mark.
6. If a step the driver started fails and its ending failure is not a spent-window failure, the driver records exactly today's exit-code reason, and its other outcomes stay as today: no mark after exit status 2 or a refused launch, the lane advanced after exit status 3 of `review-loop`, the signal forms for a killed step.
   *Refuted by:* the budget phrase in the park reason of a step that failed in verification, failed with another Claude error, timed out or was killed; a mark after exit status 2.
7. The park reason names a spent window only for the step that has just failed: an earlier spent-window failure of the same change, whether in an earlier attempt of the same step, in an earlier step of the lane or in a step started by hand in the same worktree, never reaches the mark of a later step that failed for another cause.
   *Refuted by:* a lane parked with the budget phrase after a step whose ending failure was not a spent-window failure, because an earlier call or step of that change was one; a lane parked with the limit sentence of an earlier failure.
8. If the driver cannot establish the cause of a failed step, because what the runner left about it is missing, unreadable or invalid, it records the exit-code reason and ends the lane's turn as it does today.
   *Refuted by:* `advance` refusing, raising or leaving the lane without a mark in that case; a park reason with the budget phrase in that case.
9. A lane parked for a spent window is a parked lane like any other: its entry is valid under `scripts/lanes_schema.json` as that file stands today, `advance` skips it and prints its reason, and `clear` lifts the mark.
   *Refuted by:* a changed `scripts/lanes_schema.json`; a lanes file the driver refuses after such a park; `clear` refusing or leaving the mark.
10. `docs/WORKFLOW.md` describes the new behaviour: night-run rule 1 says that the lane driver records a spent budget window as the park reason, with the vendor's sentence that names the renewal, and that the session lifts a mark whose reason names the spent window; it no longer says that the driver records only the exit code; for a step a session started by hand it names the runner's failure line in the job log as the place to read the cause. The five phrases of rule 1 that `tests/test_stage2.py` (`test_night_rule_parks_the_lane_on_a_spent_claude_budget`) pins stay, and the rule names no model.
    *Refuted by:* `docs/WORKFLOW.md` still containing "since the lane driver records only the exit code"; rule 1 without the statement that the driver records the reason; that test red or changed to drop one of its five phrases.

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
- `scripts/lanes_schema.json` and `lane-driver.yaml`: the lanes file's contract and the driver's central setting stay as they are (criterion 9; the setting is the maintainer's).
- `model-registry.yaml`, `model-endpoints.yaml`, `provenance.yaml`, `decisions/`: no route, admission or provenance class changes.

## Definition of Done

- `verify` green.
- Moved in the same pull request: `docs/WORKFLOW.md` ("Night runs": rule 1 and the paragraph on the lane driver's stops) and the module description of `scripts/lanes.py`; no model and no ADR.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- Bead: the pull request closes `coding-harness-363r.12`, and its last commit carries the trailer `Closes-Bead: coding-harness-363r.12` (`prompts/07-commit.md`).
- Special runs: none.

## Open decisions

None open.
