---
title: "Plan — night-status"
category: plan
status: draft
implementation_status: partial
date: 2026-12-15
created: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-17
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.16
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, jobs, night-run]
---

# Plan — night-status

```text
For you:     A session waits for a job with one call and reads jobs, pull requests with checks, the queue, main, the lanes and the sessions with one more.
Done when:   Per slice, the new tests in tests/test_jobs.py and tests/test_status.py pass and make verify is green.
Appetite:    3 hours of phase 4 across both slices (1 hour slice 1, 2 hours slice 2), repairs included; stop at the limit.
Not now:     A liveness record for the watch session (decisions.md#Q-2), a watchdog process, runner progress lines.
Pre-mortem:  suppose it failed: most likely because the stand-in gh answer differs from GitHub's real one, so the github section reads "not read" in the night run.
Starts unless you say stop.
```

## Size and slices

Measured and estimated on 2026-12-15 at commit `7fd9e1cf2`:

- **Existing tests turned red.** Slice 1: none expected — no test pins the usage line or docstring of `scripts/jobs.py` (searched `tests/`), and `wait` imports nothing new, so `tests/test_kit.py::test_detached_launcher_travels_with_dependencies` stays green. Slice 2: two, measured with a stand-in script — `tests/test_ci.py::test_every_script_has_a_caller_or_a_declared_reason` and `::test_every_script_has_a_test_or_a_declared_reason` — both answered inside the slice by its `OHNE_AUFRUFER` entry and its test file (`research.md`, orchestrator addendum).
- **Changed lines, estimated.** Slice 1 about 290: `scripts/jobs.py` +90, `tests/test_jobs.py` +180, the reason texts and `docs/WORKFLOW.md` +20. Slice 2 about 800: `scripts/status.py` +330, `scripts/status_schema.json` +140, `tests/test_status.py` +310, `scripts/ci_gates.py` and `docs/WORKFLOW.md` +20.
- **Two slices, one pull request each** (`decisions.md`, first `[DETAIL]`): together about 1,100 lines exceed the ~800-line cut, and each slice fits one 60-minute implement attempt (`call_limits.implement` in `model-endpoints.yaml`). Slice 1 runs first; slice 2 starts from a fresh `origin/main` after slice 1 has merged and after `decisions.md#Q-2` is answered. An `implement` run carries out the first slice whose marker is missing: slice 1 `def wait(` in `scripts/jobs.py`, slice 2 the file `scripts/status.py`.

## Slice 1 — `jobs.py wait` (criteria 1 to 9)

1. `tests/test_jobs.py`: write the slice-1 tests of the ledger first, on the existing `state` and `detached` fixtures; a job that ends is a short `sys.executable -c` command, a running one `SLEEPER`; records for lost, failed and expired jobs are written with `jobs.new_record` and `jobs.write_record` as the existing tests do. Every blocking call runs with a bound (`--timeout` or a thread with a join limit), so a broken `wait` fails instead of hanging the suite.
2. `scripts/jobs.py`: add `wait(job_id: str | None, timeout: float | None, out=print) -> int` and a reader `log_end(path, job_id) -> list[str]` that reads only the job's own `<id>.log` in the jobs directory, as a regular file, and at most its last 64 KiB and returns the log end of `spec.md`'s terms. `wait` reads records only through `read_record`, `read_all` and `confirmed_state` (which derives the state with `effective_state`, reads a lost record a second time and keeps a running record whose process probe itself failed), never `prune`, `update_record` or `_locked`; it polls every 0.5 seconds, and before it reports a job `lost` it reads that job's record once more and reports it finished if the record now says so; the log end decodes with `errors="replace"`. Without an id it takes the ids active at the call and returns on the first reading that finds one ended; among several found in one reading it reports the earliest end time (`ended_epoch`, else `started_epoch`), ties by the smaller id. On a timeout it prints one line per awaited job still active, never before the given seconds have passed; an unreadable record is neither awaited nor named (spec `[DETAIL] O2-4`, `O2-5`). Extend `USAGE`, the module docstring (verb list and exit statuses per verb) and `main` with `wait [JOB_ID] [--timeout SECONDS]`; a missing, non-numeric, zero or negative timeout is a refusal (exit 2). The test of criterion 9 snapshots names, sizes and modification times of the state directory with an expired record present, once on an already-ended job (nothing may change) and once on an active job (only that job's own record and log may change).
3. `scripts/ci_gates.py` (`OHNE_AUFRUFER["jobs.py"]`) and `scripts/kit/manifest.yaml` (the `scripts/jobs.py` reason): name `wait` beside start, list and stop.
4. `docs/WORKFLOW.md`, "Detached runner jobs": one sentence after the paragraph's `jobs.py list` sentence — a session that waits for a job calls `python3 scripts/jobs.py wait <id>` (or without an id for the first active job to end), in the harness's background mode, instead of looping over `sleep` and `list`.
5. `plan.md`: turn the slice-1 ledger lines from "not yet written" into test entries once the tests exist.

A test that takes a fixture only for its effect (for example `state`) names it with `@pytest.mark.usefixtures(...)`, not as an unused argument: ruff ARG001 refuses the argument, and on 2026-12-15 it rejected the first attempt of implement job 20261215T184539Z-448231 for six such tests.

## Slice 2 — the status command (criteria 10 to 20)

Superseded until slice 2 reworks it: `decisions.md#Q-2` (2026-12-16) replaces the watch session's `not recorded`, the 3600-second limit, the `SESSION_RECORDS` table below and "Not now: a liveness record" with one heartbeat file written by both sessions, silent after 30 minutes (criteria 17 and 18).

1. Before slice 2's `implement` run, the orchestrator turns the ledger lines of criteria 10 to 20 back into `not yet written` entries naming `tests/test_status.py::<function>`: while slice 1 is built they stand as not-a-test entries, because the runner makes every implement attempt owe each `not yet written` test (stop report of implement job 20261215T215815Z-2166be). Then `tests/test_status.py`: write the slice-2 tests first. A stand-in `gh` is an executable script in a temporary folder that the command finds through a `--gh` option (default `gh`), the way `scripts/pr_sync.py` takes one; it prints a fixed GraphQL answer, exits 1, sleeps past the limit, or prints non-JSON, and counts its own calls in a file. Job records, a lanes file, a `next.json` and run directories are planted under a temporary `XDG_STATE_HOME`; times are set with `os.utime` and the command takes `--now` (an ISO time, for tests only) so the 24-hour and 60-minute limits are tested without sleeping.
2. `scripts/status_schema.json`: the status document — `schema_version` 1, `collected_at` (date-time), and the sections `jobs`, `github`, `lanes`, `sessions`; each section is an object with `state` (`read` or `not read`), `reason` when not read, and its rows when read. Only the types and keywords `next_step.problems_against` supports (`decisions.md`, third `[DETAIL]`); flags such as `draft` and `in merge queue` are a `flags` array of strings (spec `[DETAIL] O2-6`), each pull request also carries its base branch (`O2-3`), absent values are absent fields.
3. `scripts/status.py`: `sys.dont_write_bytecode = True` before any import; collectors for each section that catch their own failures and return a not-read section; one `gh api graphql` call with `-F owner=<owner> -F name=<name>`, both parsed from `git -C <checkout of status.py> config --get remote.origin.url` (only the three `github.com` forms of spec `[DETAIL] O2-2`; anything else makes the github section not read), pull requests read with `orderBy: {field: CREATED_AT, direction: DESC}` and `baseRefName` (`O2-3`, `O2-7`), and the query of `research.md` (orchestrator addendum), except that the head is read as `ref(qualifiedName: "refs/heads/main") { target { oid } }`; first 100 pull requests and 100 queue entries, the reported `totalCount` named when larger; timeout 60 seconds; an `errors` member or a missing or mistyped part makes the whole section not read, a null `statusCheckRollup` reads `none` and a null `mergeQueue` an empty queue; the jobs section from `jobs.read_all`, `jobs.effective_state` and `jobs.RECENT_SECONDS`; the lanes section from `lanes.read_entries`, `lanes.read_instruction` and the job rule of `lanes.drive`; the sessions section from a table `SESSION_RECORDS = {"night": "lane-watch.log"}` plus `watch` reported `not recorded`, the limit `WRITING_SECONDS = 3600`. The module keeps three functions a test can call or replace: `collect(...) -> dict`, `problems(document) -> list[str]` and `render_text(document) -> str`; `main` calls them in that order. Then validate, then render: `--json` prints the document (`json.dumps(..., indent=2, sort_keys=True)`), otherwise the text of criterion 20. Exit 0, 1 on a schema violation, 2 on a usage error.
4. `scripts/ci_gates.py`: an `OHNE_AUFRUFER["status.py"]` entry — an entry point, not a gate, for the night and watch sessions; it reads the maintainer's live state and GitHub, which no CI checkout has; `tests/test_status.py` runs it against stand-ins.
5. `docs/WORKFLOW.md`, "Detached runner jobs": one sentence naming `python3 scripts/status.py` as the one read of jobs, pull requests with checks, the merge queue, `main`, the lanes and the sessions' last writes, and `--json` for the validated document.
6. `tests/test_status.py` also holds the lane-job parity test of criterion 15: for the same planted job records, a job counts as a lane's active job in the status command exactly when `lanes.drive` skips that lane for it (run with a stand-in `start_step` that records any start).
7. `plan.md`: turn the slice-2 ledger lines into test entries once the tests exist.

## Verification

Each slice's post-run check is the runner's targeted check; before its phase 6 the full check runs detached:

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_jobs.py
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_status.py tests/test_ci.py -k "status or every_script"
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: tests/test_jobs.py::test_wait_blocks_until_the_named_job_ends — wait returns while the job runs, or omits the state or exit
- 2: tests/test_jobs.py::test_wait_on_an_ended_job_reports_at_once — wait blocks on a finished job
- 3: tests/test_jobs.py::test_wait_without_id_reports_the_first_job_to_end — wait returns on a job started after the call
- 4: tests/test_jobs.py::test_wait_without_id_and_no_active_job_refuses — wait blocks or exits other than 2
- 5: tests/test_jobs.py::test_wait_refuses_an_unknown_or_unreadable_job — wait blocks or raises on a bad id
- 6: tests/test_jobs.py::test_wait_exit_follows_the_reported_job — exit 0 for a job that finished with exit 1
- 7: tests/test_jobs.py::test_wait_timeout_exits_3_while_the_job_runs — wait blocks past the timeout
- 8: tests/test_jobs.py::test_wait_reports_a_job_whose_log_is_missing — wait raises when the log is gone
- 9: tests/test_jobs.py::test_wait_writes_nothing — wait prunes an expired record or creates a lock file
- 10: not a test — slice 2 writes its test test_text_and_json_come_from_one_valid_collection in tests/test_status.py — text and document disagree
- 11: not a test — slice 2 writes its test test_an_invalid_document_is_not_printed in tests/test_status.py — a schema-violating document is printed
- 12: not a test — slice 2 writes its test test_jobs_section_lists_active_lost_and_recent_jobs in tests/test_status.py — an active job is missing or an old one is listed
- 13: not a test — slice 2 writes its test test_github_section_comes_from_one_gh_read in tests/test_status.py — a second gh call, or a field of the stand-in answer missing
- 14: not a test — slice 2 writes its test test_a_failed_gh_read_leaves_the_other_sections in tests/test_status.py — a traceback or a missing section when gh fails
- 15: not a test — slice 2 writes its test test_lanes_section_shows_order_reason_job_and_next_step in tests/test_status.py — a lane's active job or next verb missing
- 15: not a test — slice 2 writes its test test_lane_job_rule_matches_lanes_drive in tests/test_status.py — the status command and lanes.drive disagree on a lane's active job
- 16: not a test — slice 2 writes its test test_an_invalid_lanes_file_is_not_read in tests/test_status.py — a traceback on an invalid lanes file
- 17: not a test — slice 2 writes its test test_night_session_is_read_from_the_newest_lane_watch_log in tests/test_status.py — writing for a 61-minute-old log
- 18: not a test — slice 2 writes its test test_watch_session_is_not_recorded in tests/test_status.py — the watch session gets a time from a planted notes file
- 19: not a test — slice 2 writes its test test_status_writes_nothing in tests/test_status.py — an expired job record is pruned or a file is created
- 20: not a test — slice 2 writes its test test_text_shows_at_most_five_ended_jobs in tests/test_status.py — more than five ended-job lines

## What stays untouched

`scripts/stage2.py`, `tests/test_stage2.py`, `scripts/lanes.py`, `scripts/next_step.py`, the job record schema, `scripts/machine_facts.py`, `scripts/run_report.py`, `scripts/pr_sync.py`, `scripts/enqueue_pr.py`, and every held path; neither slice has an orchestrator edit of a held path.

## Explore route

On 2026-12-15 exploration ran through the runner's route `haiku`, model `claude-haiku-5-5` (job `20261215T180822Z-e8dfc4`, exit 0), the class route for a `bounded` change, not a Stage-1 fallback. Phases 2 and 3 were written by hand with Opus 5.5 because the runner's `draft` verb has no working route since the Codex and GLM subscriptions ended (2026-12-15 and 2026-12-08; `prompts/02-spec.md`, Stage 2 off).

## Runner route — 2026-12-15

Stage-1 route: implement · model claude-sonnet-5-5 · reason: The Codex subscription ended on 2026-12-15, and the change routes-without-codex (bead coding-harness-363r.7) removes the Codex fallback; Sonnet 5.5 only, by the orchestrating session's decision.

## Runner route — 2026-12-16

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Runner route — 2026-12-17

Stage-1 route: repair · model claude-sonnet-5-5 · reason: Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex.

## Time used

2026-12-15 21:59:49–22:00:38 UTC, 49 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-15 22:35:38–23:10:37 UTC, 2099 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/ci_gates.py` is shared execution infrastructure · measured by the runner
2026-12-16 20:14:17–20:40:19 UTC, 1561 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_archive_closed_changes.py`, `tests/test_check_review_formalities.py`, `tests/test_enqueue_pr.py`, `tests/test_frontmatter_current.py`, `tests/test_job_record_isolation.py`, `tests/test_jobs.py`, `tests/test_lanes.py`, `tests/test_machine_facts.py`, `tests/test_plans_registry_branches.py`, `tests/test_pr_sync.py`, `tests/test_research_synthesis.py`, `tests/test_run_report.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_swarm.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-16 22:16:54–22:24:06 UTC, 432 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_check_review_formalities.py`, `tests/test_job_record_isolation.py`, `tests/test_jobs.py`, `tests/test_lanes.py`, `tests/test_machine_facts.py`, `tests/test_run_report.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-16 23:45:54–23:48:53 UTC, 179 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-17 00:18:23–00:21:26 UTC, 183 s — repair · attempt 1 · route stage-1 · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_atomic_test_log.py`, `tests/test_check_review_formalities.py`, `tests/test_job_record_isolation.py`, `tests/test_jobs.py`, `tests/test_lanes.py`, `tests/test_machine_facts.py`, `tests/test_run_report.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner

## Verification on the final head

Full `make verify` on `202a3b1e2` after the phase-6 repair (P6-5), job 20261216T225145Z-ebd734 (2026-12-16 22:51:45–23:16:52 UTC), run detached on a free machine: green, 9791 passed, 17 skipped · run by the orchestrating sub-agent; the commit that records this line changes only `plan.md`

Full `make verify` on `17cd8cebb` after the P6-6 repair (`1b8c38c54`) and the hand removal of the repeated route sections, job 20261217T002214Z-9b181f (2026-12-17 00:22:14–00:46:12 UTC), run detached on a free machine: green, 9793 passed, 17 skipped · run by the orchestrating sub-agent; it supersedes the run above as the final-head verification, and the commit that records this line changes only `plan.md`
