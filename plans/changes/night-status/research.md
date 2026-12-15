---
title: "Research — night-status"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.16
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# night status — Research

## Topic (bead coding-harness-a6ns.16)

> Class: bounded.
>
> Why (measured 2026-12-15 on the transcripts of night run 2026-12-13-a, unique tool calls): the night session made 4,320 tool calls, 3,561 of them shell commands, among them 744 grep, 300 date, 211 sleep and 186 tail; the watch session made 2,048, among them 331 gh pr list, 163 git fetch and 157 sleep. The built-in search tool was used 0 times. The night session was compacted 13 times, the watch session 5 times, and both reported wrong counts. scripts/jobs.py knows start, list and stop only.
>
> What: (1) `jobs.py wait` blocks until a named job, or any running job, has ended and prints its exit code and the end of its log; (2) one read-only status command prints, in one call and as schema-validated JSON plus a short text, the running and recently ended jobs, the open pull requests with their check state, the merge queue, the head of origin/main and the lanes (scripts/lanes.py). House rule 11 (code before prose). Related: coding-harness-d4ty, coding-harness-zaqf.

Stage-2 call, 2026-12-15: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1727 files, 8262 commits, 12 rules.

## Runner exploration — 2026-12-15

Research for `night-status` (bounded class, one Haiku explorer). Everything below is what I read in this worktree; the numbers from the transcripts are carried over from the change's topic and I did not verify them.

## What exists today

- **The job launcher, `scripts/jobs.py`.** The module docstring documents three verbs: `start`, `list [--all]` and `stop JOB_ID`. There is no `wait` verb and no status verb. Exit codes are 0 success, 1 failed start, 2 refusal, 3 stop signalled but not yet recorded. (`scripts/jobs.py`, module docstring; `main`.)
- **Records.** Each job has a JSON record validated against `SCHEMA` in `scripts/jobs.py` and published by `write_record` / `update_record` under a file lock. States are `STATES = ("starting", "running", "finished", "failed to start")`. `effective_state` derives `lost` for a running record whose wrapper is gone, or a starting record older than `STALE_START_SECONDS`. The end of a job is written only by the wrapper, in `wrap` (`finish`). Records and logs live under `state_dir()` (`${XDG_STATE_HOME:-~/.local/state}/coding-harness/jobs`) and are pruned after 14 days by `prune`.
- **Read helpers already in `scripts/jobs.py`.** `read_all`, `visible`, `render_row` and `list_jobs` serve `list`. `report_jobs` returns read-only rows (running, lost and unreadable jobs) for the run report and machine facts, and never prunes or writes. `read_record` and `validate` are the readers any new verb would use.
- **Process identity.** `alive` and `process_start` check that a pid still belongs to the recorded start time. `scripts/job_containment.py` owns finding and ending a job's processes; `stop` calls only into it.
- **Logs.** The wrapper writes the command's stdout and stderr into the record's `log` file (`wrap`, `Popen` with `stdout=log`). The path is in the record field `log`.
- **Tests.** `tests/test_jobs.py` covers start, list, stop, lost jobs, schema validation, failed starts, log capture and pruning (for example `test_list_reports_running_job`, `test_completion_retains_real_exit_status`, `test_records_are_schema_validated_and_atomic`). I found no test name that mentions `wait` or a status command.
- **Lanes.** `scripts/lanes.py` holds the lanes file, its lock and `drive` / `advance_lane`. It exposes functions such as `read_entries`, `find_entry` and `advance_command`. It is the source the topic names for the "lanes" part of the status output. Its state directory is `state_dir()` in that file.
- **Machine facts.** `scripts/machine_facts.py` already has a `jobs_field` (line 211) that reads jobs through `run`. It is a second, text-rendering reader of job state beside `report_jobs`.
- **Merge queue and pull request state.** `scripts/enqueue_pr.py`, `scripts/pr_sync.py`, `scripts/ci_gates.py` and `scripts/merge_guard.py` already read pull request or check state (for example `enqueue_pr.py`, where check nodes are read with `status` and `conclusion`). I did not establish whether any of them exposes a read-only "open pull requests and merge queue" view that a status command could reuse.
- **Design history.** `plans/changes/archive/2026-11-26-detached-job-launcher/` (status accepted, implementation done) documents the launcher. Its `design.md` names a set of night-run non-goals, which I did not read in full. Its `decisions.md` is the place to check what the launcher was declared not to do.
- **Doctrine.** `docs/WORKFLOW.md`, section "Night runs" (around line 2826), states the night-run rules the status output would serve. `AGENTS.md` states house rule 11 (code before prose) and the rule that night runs stay plain (no dashboard, no board).

## Where it lives

- `scripts/jobs.py` (launcher, records, `list`, `stop`, `report_jobs`)
- `scripts/job_containment.py` (process finding and ending)
- `scripts/lanes.py` (lanes file and lane state)
- `scripts/machine_facts.py` (`jobs_field`, a text reader of job state)
- `scripts/enqueue_pr.py`, `scripts/pr_sync.py`, `scripts/ci_gates.py`, `scripts/merge_guard.py` (pull request and merge-queue reads)
- `tests/test_jobs.py`, `tests/test_lanes.py`, `tests/test_machine_facts.py`
- `plans/changes/night-status/research.md` (this file; the skeleton still says "empty until it has run")
- `docs/WORKFLOW.md` §"Night runs"; `plans/changes/archive/2026-11-26-detached-job-launcher/`

## What the topic in research.md states, and what I did not check

The topic says the night session made 4,320 tool calls, 3,561 of them shell commands (744 grep, 300 date, 211 sleep, 186 tail), and the watch session 2,048 (331 `gh pr list`, 163 `git fetch`, 157 sleep). It says both sessions were compacted and that the built-in search tool was used 0 times. These come from transcripts of night run 2026-12-13-a outside this worktree. I did not open them, so these counts are **not verified** here.

The handover `docs/journal/handover/2026-12-15-run-end-run-2026-12-13-a.md` confirms the night-run pattern the topic describes: lanes idle while waiting for the maintainer, and questions held in the handover. It does not state the call counts.

## What is unclear

- **Beads `coding-harness-d4ty` and `coding-harness-zaqf`,** named as related in the topic: I did not read them. They live in the tracker under `.beads/`, which I did not open. Not found in tracked files; not read in the tracker.
- **Whether `wait` should reuse `report_jobs`, `visible` or `read_record`,** or add its own polling. Nothing in the repository settles that; it is a design question, not an explore finding.
- **The night-run non-goals** in the archived launcher design: I did not read them in full, so I cannot say whether a status command or a blocking `wait` is among them.
- **Whether the pull-request reads in `scripts/enqueue_pr.py` and `scripts/pr_sync.py` can be shared** by a read-only status command without a side route (house rule 9). I did not trace their call sites.
- **Whether the `lanes` output has a read-only accessor** that does not start a driver. I saw `read_entries` and `find_entry`, but did not check whether they take locks that would block a status read.

## Which files a change would have to touch

Per the topic: `scripts/jobs.py` (a `wait` verb; a status verb or a status reader), `tests/test_jobs.py` (tests for both), and probably `scripts/lanes.py` and the pull-request readers for the status fields. Whether `scripts/machine_facts.py` should move onto the same reader is not established by this exploration.

Two lines of the existing `research.md` are not part of the findings and stay as the maintainer wrote them: the provenance note in its frontmatter (`provenance: human-written`) and the Stage-2 call record. Whoever appends these findings sets `provenance` to `ai-drafted-reviewed` and adds `produced_by:` and `review:`, as the note says.
