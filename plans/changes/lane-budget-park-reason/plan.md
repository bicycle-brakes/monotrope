---
title: "Plan — lane-budget-park-reason"
category: plan
status: draft
implementation_status: none
date: 2026-12-18
created: 2026-12-18
last_reviewed: 2026-12-18
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-363r.12
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-sonnet-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, lane-driver]
---

# Plan — lane-budget-park-reason

```text
For you:     A lane whose step died on a spent Claude budget window parks with the reason "the step failed with exit code 1: the Claude budget window is spent (<the vendor's renewal sentence>)", and the runner's failure line says the same, so night-run rule 1 has a mark to key on.
Done when:   The new tests in tests/test_stage2.py, tests/test_job_cause.py, tests/test_jobs.py and tests/test_lanes.py pass and the runner's own make verify is green.
Appetite:    3 hours of phase 4, repairs included; stop at the limit.
Not now:     A lane resuming itself at renewal, the renewal time as a timestamp, a new field in the lanes file or the job record, any change to the spec review's retry and fallback.
Pre-mortem:  suppose it failed: most likely because a verb wraps the failed call in a new exception on its way to the runner's exit, so the sentence is lost and the lane parks with only the exit code.
Starts unless you say stop.
```

## Mechanism

The runner recognises the failure at the one place every Claude work call passes (`run_work_model`) and hands the sentence to the exception; the exit handler writes it beside the job record; the lane driver reads it back. `scripts/jobs.py` changes only in what `prune` deletes (spec, "Protected areas"), so the shared code lives in a new small library instead of in it.

## Files

1. `scripts/job_cause.py` (new, library): the one definition of the limit sentence and of the cause file. `limit_sentence(text) -> str | None` returns the stripped text when it is one line of at most 200 characters of the form `You've hit your [<name> ]limit · resets <rest>`, else None. `cause_path(record: Path) -> Path` gives `<id>.cause` for `<id>.json`. `write_cause(sentence)` reads `HARNESS_JOB_RECORD` (`jobs.RECORD_ENV`), writes `{"kind": "claude-budget-window", "sentence": …}` whole or not at all (temporary file in the jobs directory, then rename; the temporary name ends in `.tmp`), and never raises or prints, like `jobs.register_group`. `read_cause(record: Path) -> str | None` returns the sentence only for a readable file with exactly the two members, the kind, and a sentence that `limit_sentence` accepts; every other state, an unreadable file included, is None and never raises.
2. `scripts/stage2.py`: `CallFailed` gains the attribute `budget_sentence` (default None, set after construction like `partial_answer`). In `run_work_model`, when `done.returncode > 0` and `secret_values()` is not empty, the whole standard output is scrubbed with `secret_values()` plus the call's key and passed to `job_cause.limit_sentence`; on a match the failure's message becomes `<today's message>; the Claude budget window is spent (<sentence>)` and `budget_sentence` is set. In `run_attempts` the failed-call ending (`raise CallFailed(ended) from error`) copies `budget_sentence` only when the saved-attempt text does not start `saving the attempt failed`; the moved-HEAD, evidence-save and restoration branches copy nothing. `_run` writes the cause file (`job_cause.write_cause`) after printing the `failed:` line of a `CallFailed` whose `budget_sentence` is set, and nowhere else. Every other text built from the message (the spec review's retry notice, the phase-6 language notice with its 300-character cut, the draft's attempt block with its 500-character cut) is left as it is and carries the addition by itself.
3. `scripts/jobs.py`: `prune` adds `.cause` to the suffixes it deletes with a record and sweeps a `*.cause` whose record is gone after the keeping time, as it does for a log. The docstring of `prune` names the cause file. `SCHEMA`, `read_all` and every other function stay as they are.
4. `scripts/lanes.py`: `start_step` keeps returning the int and gains an optional `cause` list; when the job's record is finished with the recorded exit `"1"` it reads `job_cause.read_cause` for that job's own record path and appends the sentence. `step_failure_reason(code, sentence=None)` returns `the step failed with exit code 1: the Claude budget window is spent (<sentence>).` for code 1 with a sentence and today's text otherwise. `drive` passes a list and hands the sentence on, so `park_and_stop` records the reason and the stop line prints it. The module docstring names the new stop reason.
5. `scripts/ci_gates.py` (`OHNE_AUFRUFER`): an entry for `job_cause.py` as a library of `scripts/stage2.py` and `scripts/lanes.py`.
6. `docs/WORKFLOW.md`, "Night runs", rule 1, only: the clause "the step's job log shows it, since the lane driver records only the exit code" is replaced by the new behaviour as `decisions.md` ("R3-2") words it: the driver records a spent window as the park reason with the vendor's sentence; the session lifts a mark whose reason names it and no mark whose reason is only an exit code; for a step started by hand the cause stands only when the `failed:` line begins `failed: claude call failed: exit 1; the Claude budget window is spent (` and ends with the sentence and its closing parenthesis, and for a draft the attempt block in `findings.md` is the place. The five phrases pinned by `test_night_rule_parks_the_lane_on_a_spent_claude_budget` stay, the text before the spec-review exclusion names no model, and the words "spec review" occur once.
7. Tests: `tests/test_job_cause.py` (new), `tests/test_stage2.py`, `tests/test_jobs.py`, `tests/test_lanes.py`, as the ledger names them. Stage-2 tests use the world fixture (`world.script(claude=[{"stdout": …, "exit": 1}])`, its secrets file holds credentials); lane tests extend the stand-in `jobs.py` of `tests/test_lanes.py` so that a plan entry can write the cause file named by `HARNESS_JOB_RECORD` before it exits.

## What stays untouched

`prompts/`, `templates/`, `docs/adr/`, `scripts/lanes_schema.json`, `lane-driver.yaml`, `model-registry.yaml`, `model-endpoints.yaml`, `provenance.yaml`, `decisions/`, `SCHEMA` and every job record, the existing test `test_night_rule_parks_the_lane_on_a_spent_claude_budget`, every other paragraph of `docs/WORKFLOW.md`. No step of this plan edits a held path, so the orchestrator has no bootstrap edit.

## Verification

The runner runs the targeted tests and, before phase 6, the full check detached; nothing here is run by hand before review:

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_job_cause.py tests/test_jobs.py tests/test_lanes.py
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_stage2.py -k "spent_window or cause_file or night_rule"
make verify
```

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_a_spent_window_failure_names_the_window_in_every_text_built_from_the_message — the failed: line, the retry notice or the attempt block of a spent-window call lacks the addition
- 2: not yet written tests/test_stage2.py::test_a_spent_window_failure_prints_no_new_line_and_keeps_the_cuts — a caught call prints a line it did not print before, or a notice grows past its cut
- 3: not yet written tests/test_stage2.py::test_a_failed_call_that_is_not_a_spent_window_failure_keeps_its_message — a limit sentence beside other lines, a half sentence, an exit 0 or a signal gets the addition
- 4: not yet written tests/test_stage2.py::test_a_spent_window_ending_failure_leaves_the_step_as_it_was — another exit status, a missing saved attempt or answer, or a skipped retry
- 5: not yet written tests/test_stage2.py::test_the_limit_sentence_is_scrubbed_with_every_credential_on_every_route — a credential from the secrets file stands in the failed: line or the cause file on a keyless route
- 6: not yet written tests/test_stage2.py::test_the_runner_writes_the_cause_file_only_for_the_ending_spent_window_failure — a file for an earlier attempt, a refused restoration, a failed save, a moved HEAD or a spec-review fallback, or none for the ending call
- 7: not yet written tests/test_jobs.py::test_a_cause_file_changes_nothing_for_read_all_and_prune_removes_it — read_all reports another list with a cause file, or prune leaves one behind
- 8: not yet written tests/test_lanes.py::test_a_failed_step_with_a_cause_file_parks_with_the_budget_reason — the reason is only the exit code, lacks or changes the sentence, or differs from the stop line
- 9: not yet written tests/test_lanes.py::test_a_failed_step_without_a_cause_file_parks_with_the_exit_code_reason — the budget phrase after a plain failure, or a mark after exit 2
- 10: not yet written tests/test_lanes.py::test_only_the_cause_file_of_the_started_job_counts — an earlier job's cause file parks a later step with the budget phrase
- 11: not yet written tests/test_lanes.py::test_an_invalid_cause_file_or_a_job_without_the_exit_one_keeps_the_exit_code_reason — advance refuses, raises or leaves no mark, or the budget phrase follows a bad file
- 11: not yet written tests/test_job_cause.py::test_read_cause_accepts_only_the_two_members_the_kind_and_a_limit_sentence — a third member, another kind or a text that is no limit sentence is accepted
- 12: not yet written tests/test_lanes.py::test_a_budget_park_is_a_park_like_any_other — the lanes file fails its schema, advance starts the lane, or clear leaves the mark
- 13: not yet written tests/test_stage2.py::test_night_rule_one_says_the_driver_records_the_spent_window — rule 1 still says the driver records only the exit code or lacks the mark rule and the hand-started pointer

## Explore route

Phase 1 ran through the runner's route `stage-1`, model `claude-haiku-5-5` (job `20261218T115200Z-e52bfa`, exit 0), with `--stage2-off`. Phases 2 and 3 were written by hand because the runner's `draft` verb takes no `--stage2-off` and has no working route since the Codex and GLM subscriptions ended.

## Runner route — 2026-12-18

Stage-1 route: explore · model claude-haiku-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.
