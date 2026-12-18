---
title: "Research — lane-budget-park-reason"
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
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# lane budget park reason — Research

## Topic (bead coding-harness-363r.12)

> Found by the second phase-6 re-check of routes-without-codex piece 1b (row R1b-13, 2026-12-18, head 1f47701a7). Night-run rule 1 (docs/WORKFLOW.md, maintainer 2026-12-15 and 2026-12-18, decisions Q-5 and Q-13 of routes-without-codex) lets the orchestrating session lift, with clear, a park mark for a spent Claude budget window once the window has renewed. The lane driver never records that reason: a failed step is parked through park_and_stop(change, step_failure_reason(code)), which writes 'the step failed with exit code N.' (scripts/lanes.py:438-444, 582). Nothing in code checks the window either. Wanted: the driver recognises a budget-window failure and records it as the park reason; optionally it resumes such a lane itself at renewal (the mechanism Q-5 kept out of routes-without-codex). Until then the session reads the reason from the step's job log, as the rule's wording says after piece 1b.

Stage-2 call, 2026-12-18: explore · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-haiku-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1747 files, 8443 commits, 12 rules.

## Runner exploration — 2026-12-18

Research for `lane-budget-park-reason`, ready to append to `research.md`. Nothing was written; I only read files.

**Neighbours:** `plans/changes/routes-without-codex/spec.md` (active; source of Q-5 and Q-13), `plans/changes/night-status/spec.md` (active; touches `scripts/lanes.py`), `plans/changes/archive/2026-12-13-advance-verb/spec.md` (archived; owns the lane driver's park, clear and hold verbs, criteria 14, 16, 36).

### What exists today

- **The park mark is code.** `scripts/lanes.py`, `park(change, reason)` sets `entry["park_reason"]`. `park_and_stop(change, reason)` calls `park` and prints the stop. `scripts/lanes_schema.json` declares `park_reason` as a non-empty string.
- **A failed step is recorded only by exit code.** `scripts/lanes.py`, `step_failure_reason(code)` returns "the step failed with exit code N." (or the signal and 128+ variants). In `drive()` (the `if code != 0:` branch), this goes to `park_and_stop`. The driver never reads the step's output or job log.
- **Nothing in `lanes.py` mentions a budget or a window.** A grep of `scripts/lanes.py` for budget, window, renew and usage limit finds no such check. The only budget-related words there are in `step_failure_reason`'s generic text.
- **Refusals are not parks.** `drive()` returns `STOPPED` with no park mark for exit 2 and for a launch refusal. `park_and_stop` is used for real failures.
- **Clearing is code too.** `scripts/lanes.py`, `clear_command(change)` removes `park_reason`, `report_id` and `acknowledged_report_id`. `hold_command` sets `park_reason` to a free-text reason. `advance_lane()` skips any lane whose `park_reason` is set and prints it on standard error.
- **Rate-limit detection exists elsewhere, not for budgets.** `scripts/stage2.py`, `_RATE_LIMITED` and `rate_limited(outcome)` classify free-model 429 and unavailable errors during free review rounds. It does not identify a spent Claude budget window, and nothing feeds it into `lanes.py`.
- **The rule text is in `docs/WORKFLOW.md`, "Night runs", rule 1 (around lines 2849–2857).** It says a step that fails because the plan's budget window is spent parks the lane, which goes on when the window renews. It also says the orchestrating session lifts the mark with `clear` once the window has renewed, reading the reason from the step's job log, "since the lane driver records only the exit code", and names it in the handover. The same file, around lines 3028–3033 and 3042–3043, carves this one exception out of "the session never clears a park mark" and out of "the run ends when all remaining work is parked".
- **The decisions behind it are in `plans/changes/routes-without-codex/decisions.md`.** Q-5 (answered 2026-12-15, "Warten und fortsetzen (Empfohlen)") sets the wait-and-continue rule and states that a runner mechanism that parks and resumes by itself is not in its scope. Q-13 (answered 2026-12-18, "Ja") lets the orchestrating session lift a budget park with `clear`, and says "nothing in code checks the reason; the rule is the only guard."

### What is unclear

- **Whether the job log holds the budget message.** The rule assumes the step's job log shows a spent budget window. I did not read `scripts/jobs.py`, the job state directory, or a real log, so I cannot say what text a budget failure leaves behind or where the log is stored.
- **How a budget failure looks from the Claude call.** I found no code that recognises a Claude five-hour budget message, and no documented example of its wording.
- **When the window renews.** Nothing in the repository says how the session learns that a window has renewed. The rule only says "once the window has renewed".
- **The topic's claim about phase 6 and row R1b-13** (`plans/changes/routes-without-codex/findings.md`). I confirmed Q-13 and the rule text, but did not check the row R1b-13 entry itself.

### Files a change would touch

- `scripts/lanes.py`: `drive()` (the non-zero step branch), `step_failure_reason`, and a new recognition step for a budget-window failure. Also `park_and_stop`, if the reason is recorded differently.
- `scripts/lanes_schema.json`: only if the park reason gets a new field. A new field is not required by the topic.
- `scripts/jobs.py` or the job record: only if the budget message is to be read from the job log rather than from the step's output.
- `tests/`: the lane-driver tests (exit-code park, refusal without park, clear, hold). None were opened in this run.
- `docs/WORKFLOW.md`, "Night runs" rule 1 and lines 3028–3043: the topic's "optional resume at renewal" would change this rule. The current rule says the session lifts the mark, not the code.
- `plans/changes/routes-without-codex/decisions.md`: Q-5 keeps the resume mechanism out of scope. Any change that builds it reopens Q-5, so that is a decision and not a detail.

## Measured by the orchestrating sub-agent — 2026-12-18

Added by the sub-agent that runs this lane (Claude Code, `claude-fable-5-2`), from its own reading of the code at `origin/main` `a751dbb79` and of this machine's state on 2026-12-18. It answers the first two points the runner's exploration left unclear. The explorer could not read the job state directory or a worktree's git directory; both lie outside the worktree.

### How the runner's Claude route reports a failed call

- **One function starts Claude Code for a work call.** `scripts/stage2.py`, `run_work_model`: `claude -p … --output-format text` through `launch`, which captures standard output and standard error. Its callers are `explore`, the attempt chain of `implement` and `repair`, `draft`, the phase-6 `review` (the verdict call, the marks call and the language retry) and the spec review.
- **A non-zero exit becomes one sentence.** `run_work_model` raises `fail("claude", done, f"exit {done.returncode}", key)` and stores the scrubbed standard output on the exception as `partial_answer`. `fail` prints the last 40 lines of standard error and appends the last non-empty standard-error line to the message in parentheses. Standard output is not printed and is not part of the message.
- **The sentence reaches the job log through `_run`.** `scripts/stage2.py`, `_run`: a `CallFailed` prints `failed: <message>` on standard error and returns 1. The runner's other exit codes are 2 (a refusal), 3 (`CLEAN_CODE`, a finished loop) and 4 (`STOP_CODE`, a stop the attempt itself reported). A failed Claude call has no exit code of its own.
- **Only `implement` and `repair` keep the standard output.** `run_attempts` saves each attempt's answer, a failed call's `partial_answer` included, through `save_answer_evidence` when the verb passes `retain_answer` (repair) or `stop_report` (implement). The file is `attempt-<n>-<token>.md` under `stage2/attempts/<change>/` in the worktree's own git directory, and the job log names its path ("the attempt's protected answer is saved at …"). The phase-6 `review`, `explore`, `draft` and the spec review do not save a failed call's standard output: `partial_answer` is dropped when the exception reaches `_run`.

### What a spent budget window looks like on this machine

- **In saved answers: one line, on standard output.** Of 403 saved answer files in the git directories of this repository's worktrees (2026-12-18), six hold exactly one line of this form and nothing else:

  | Saved (UTC) | Change | Verb, attempt | The whole file |
  |---|---|---|---|
  | 2026-11-14 18:47 | flaky-swarm-leak-test | attempt 3 | `You've hit your 5-hour limit · resets 10:30pm (Europe/Berlin)` |
  | 2026-12-04 02:07 | review-fewer-rounds | attempt 3 | `You've hit your 5-hour limit · resets 4:40am (Europe/Berlin)` |
  | 2026-12-04 04:11 | review-fewer-rounds | attempt 3 | `You've hit your 5-hour limit · resets 9:40am (Europe/Berlin)` |
  | 2026-12-04 21:56 | review-fewer-rounds | repair, attempt 3 | `You've hit your 5-hour limit · resets 12:40am (Europe/Berlin)` |
  | 2026-12-05 17:01 | research-synthesis | repair, attempt 3 | `You've hit your weekly limit · resets Dec 8 at 1pm (Europe/Berlin)` |
  | 2026-12-15 18:54 | night-status | implement, attempt 1 | `You've hit your 5-hour limit · resets 10:50pm (Europe/Berlin)` |

  The apostrophe is the plain ASCII one and the separator is U+00B7 with one space on each side (read from the bytes of the 2026-12-15 file). A seventh sample of the weekly form was reported to this lane by the orchestrating session on 2026-12-18 ("You've hit your weekly limit · resets Dec 20 at 12am (Europe/Berlin)"); it was not read from a file. Search pattern over the saved answers: `hit your`, `usage limit`, `limit reached`, `weekly limit`, `session limit`, `out of extra usage`, `rate_limit`, `429`; the three other files it matched are ordinary answers that mention such words.
- **In the job log: only the exit code.** Three of the six failures have a job log (the job state directory begins on 2026-12-04 13:05 UTC): jobs `20261204T215631Z-fb659c`, `20261205T170107Z-3f6fea` and `20261215T185348Z-ece487`. Each log's failure line reads `failed: claude call failed: exit 1; the attempt is saved at refs/stage2/attempts/…`, with no parenthesised standard-error detail and no standard-error tail before it, and each ended with exit 1. None of the three logs contains the limit sentence; each contains the path of the saved answer file that does. So standard error was empty in these three calls, and the statement of night-run rule 1 that "the step's job log shows it" holds only indirectly: the log shows the path, and only for `implement` and `repair`.
- **Across all job logs.** Of 1,602 job logs (2026-12-18), a search for the pattern above matches one, a pytest run whose test names contain the words. Fifteen logs contain `claude call failed`: seven are spec-review retries (`claude call failed: exit 1`, reason not recoverable from the log), two name an unrecognised model on standard error, five are `implement` or `repair` failures with `exit 1` and no detail (three of them are the limit failures above; the other two, `research-synthesis` implement on 2026-12-05 and `runner-modules` implement on 2026-12-12, have no saved answer that was read here), and one is an `explore` failure with `exit 1` and no detail.
- **Not measured.** No sample of a spent window during a phase-6 `review`, a `draft` or an `explore` call was found; that those verbs would log only `claude call failed: exit 1` follows from the code above, not from a log. Other limit sentences Claude Code may print (for a model-specific limit or exhausted extra usage) were not seen on this machine. Whether standard error is always empty for a spent window is known only for the three logged calls.

### What the driver has in hand when a step fails

- `scripts/lanes.py`, `start_step` launches the step through `scripts/jobs.py start`, reads the job id from the launcher's `started <id>` line, polls the job record and returns only the exit status; the id, and with it the path of the job's log (`<id>.log` beside the record in `jobs.state_dir()`), is dropped on return.
- `drive` maps the status: 3 after `review-loop` ends the lane as advanced, 2 and a refused launch stop without a mark, every other non-zero status parks through `step_failure_reason`. Exit 4 is parked as "the step failed with exit code 4."
- The driver starts only the verbs `lane-driver.yaml` allows: `repair`, `review`, `review-loop`, `prepare-loop`, `implement`. Of these, `implement`, `repair` and `review` call Claude through `run_work_model`.
- `tests/test_lanes.py` pins the sentence "failed with exit code 1" in four places and reads the mark through its `park_reason` helper; `tests/test_stage2.py`, `test_night_rule_parks_the_lane_on_a_spent_claude_budget` pins five phrases of night-run rule 1 in `docs/WORKFLOW.md`, among them none of the clause about the job log.
- No program other than `scripts/lanes.py` reads `park_reason` (grep over `scripts/`, 2026-12-18).
