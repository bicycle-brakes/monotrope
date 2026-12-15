---
title: "Spec — night-status"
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
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, jobs, night-run]
class: bounded
appetite: 3
adr_files: []
---

# Spec — night-status

A session waits for a detached job with one blocking call and reads the state of the night run — jobs, pull requests with their checks, the merge queue, the head of `main`, the lanes and the two sessions' last writes — with one read-only call (bead coding-harness-a6ns.16). Research: `research.md`. Decisions: `decisions.md`.

The change runs in two slices with a pull request each (`decisions.md`, first `[DETAIL]`): slice 1 holds criteria 1 to 9, slice 2 criteria 10 to 20.

## Problem

- **Waiting is polling.** `scripts/jobs.py` knows `start`, `list` and `stop` only (`research.md`, "What exists today"). A session that waits for a job loops over `sleep`, `jobs.py list` and `tail` of the log: in night run 2026-12-13-a the night session made 211 `sleep` and 186 `tail` calls among 4,320 tool calls (bead coding-harness-a6ns.16, measured 2026-12-15 on the run's transcripts; not re-measured here).
- **The run's state takes many calls.** No command gives jobs, pull requests, check state, the merge queue, the head of `main` and the lanes together; the watch session of the same run made 331 `gh pr list`, 163 `git fetch` and 157 `sleep` calls among 2,048 (same source). `gh pr list --json` cannot report the merge queue (`research.md`, orchestrator addendum).
- **Whether a session still works is not shown.** The maintainer asked that one command say whether the sessions are alive, with no third process (`decisions.md#Q-1`); today only the files the sessions write show it, and nobody reads them for that.

## Terms

- **Job**: one record in the job launcher's state directory (`${XDG_STATE_HOME:-~/.local/state}/coding-harness/jobs/`), read through `scripts/jobs.py`.
- **Active**: a job whose effective state (`jobs.effective_state`) is `starting` or `running`.
- **Ended**: a job whose effective state is `finished`, `failed to start` or `lost`.
- **Log end**: the last at most 20 lines of a job's log, together at most 4,000 characters; when the lines exceed that, the characters nearest the end are kept.
- **Run directory**: a directory `${XDG_STATE_HOME:-~/.local/state}/coding-harness/night/<run-id>/` (`docs/WORKFLOW.md`, "Night runs").
- **Status document**: the JSON object the status command builds in one call; `scripts/status_schema.json` declares it.
- **Section**: one of the status document's five parts — jobs, github, lanes, sessions and the collection time.
- **Not read**: a section that could not be collected carries `state: "not read"` and a one-line `reason` instead of its data.

## Acceptance criteria

Slice 1 — `jobs.py wait`.

1. When `python3 scripts/jobs.py wait JOB_ID` names an active job, the call blocks until that job has ended and then prints one line with the job id, its effective state and, for a finished job, its recorded exit, followed by the job's log end.
   *Refuted by:* a call that returns while the job is still active, a call that returns more than 5 seconds after the job's record shows it ended, or a report line without the state or the recorded exit.
2. When the named job has already ended at the call, `wait` reports it as in criterion 1 without blocking.
   *Refuted by:* a call on a finished job that takes longer than 5 seconds or prints a different report than criterion 1's.
3. When `jobs.py wait` is called without a job id, it waits for the jobs active at the moment of the call and reports, as in criterion 1, the first of them to end; a job that becomes active after the call is not waited for.
   *Refuted by:* a call that returns when a job started after it ends, or that waits until every active job has ended.
4. If `wait` is called without a job id and no job is active, it prints one line saying so and exits 2 without blocking.
   *Refuted by:* a block, or an exit other than 2.
5. If the named id is no job id, names no record, or names a record that cannot be read, `wait` prints a one-line reason and exits 2 without blocking.
   *Refuted by:* a block, an exit other than 2, or a traceback.
6. When `wait` reports a job, it exits 0 if the job finished with exit `0`, and 1 if it finished with another exit or a signal, failed to start, or was lost.
   *Refuted by:* exit 0 for a job that finished with exit 1, or exit 1 for a job that finished with exit 0.
7. When `--timeout SECONDS` is given and the awaited job is still active when it expires, `wait` prints one line naming the job as still active and exits 3.
   *Refuted by:* a call that blocks past the timeout by more than 5 seconds, or exits other than 3.
8. If a job's log cannot be read, `wait` reports the job as in criterion 1 with a one-line note in place of the log end, and its exit follows criterion 6.
   *Refuted by:* a traceback, an exit of 2, or a missing report line when the log file is absent.
9. While `wait` runs, it writes nothing: no record, log, lock file or deletion in the jobs state directory, expired records included.
   *Refuted by:* a file in the jobs state directory that is created, changed or deleted between before and after a `wait` call, with an expired record present.

Slice 2 — the status command.

10. When `python3 scripts/status.py` runs, it collects every section once and prints a short text; with `--json` it prints the status document instead. Both are built from the same collection, and the document is validated against `scripts/status_schema.json` through `next_step.problems_against` before anything is printed.
    *Refuted by:* a text and a document of one call that disagree, or a document printed although it violates the schema.
11. If the assembled status document violates its schema, the command prints the violations on standard error, prints nothing on standard output and exits 1.
    *Refuted by:* a planted invalid document that is printed, or an exit other than 1.
12. When the status command runs, the jobs section lists every active and every lost job, and every job that ended within the last 24 hours, each with its id, effective state, start time, command, and its end time and recorded exit where the record holds them.
    *Refuted by:* an active job missing from the section, a job ended 25 hours ago listed, or a finished job without its exit.
13. When the status command runs, it reads the head of `main` on origin, the open pull requests with their number, title, branch, head commit, draft flag, merge state and the check rollup state of their head, and the entries of `main`'s merge queue with position, state and pull request number, in one read through `gh`.
    *Refuted by:* a second `gh` call in one run, or a pull request, queue entry or field of this list missing from the github section when the stand-in `gh` reports it.
14. If the `gh` read fails, takes longer than 60 seconds, or answers with anything the command cannot read, the github section is not read with its reason, every other section is still collected and printed, and the command exits 0.
    *Refuted by:* a traceback, a missing jobs, lanes or sessions section, or an exit other than 0, when the stand-in `gh` exits 1, hangs or prints text that is no JSON.
15. When the status command runs, the lanes section lists the entries of the lanes file in file order, each with its change, its worktree, its park or hold reason where it has one, the id of its active job where one exists — a job whose working directory is the lane's worktree and whose command runs `stage2.py` for the lane's change, the rule `lanes.drive` uses — and the verb of its next-step instruction, `none` when there is none, or not read with the reason.
    *Refuted by:* entries out of file order, a parked lane without its reason, a lane with an active job of its change shown without the job's id, or a lane with a valid `next.json` shown without its verb.
16. If the lanes file cannot be read or violates its declaration, the lanes section is not read with the reason `lanes.read_entries` gives, and the command exits 0.
    *Refuted by:* a traceback, a missing other section, or an exit other than 0, with an invalid lanes file.
17. When the status command runs, the sessions section names the run directory whose `lane-watch.log` was modified last, its run id, and for the night session that file's modification time and `writing` when it is at most 60 minutes old, `silent` when it is older; with no run directory holding a `lane-watch.log`, the section says `no run`.
    *Refuted by:* a run chosen by name although another run's log was written later, `writing` for a log 61 minutes old, or `silent` for one 10 minutes old.
18. While no record for the watch session is declared (`decisions.md#Q-2`), the sessions section reports the watch session as `not recorded`, whatever files the run directory holds.
    *Refuted by:* a watch session entry with a time or with `writing` or `silent` while the table of session records declares no file for it.
19. While the status command runs, it writes nothing — no file, lock, record deletion, job start or Git reference — and its only call outside the local files is the one `gh` read of criterion 13.
    *Refuted by:* a file in the state directories or the repository that is created, changed or deleted by a run with expired job records present, a started job, or a `git fetch` or other network call made by the command.
20. When the status command prints its text, the text holds one header line with the collection time and the head of `main`, one line per active job, at most the 5 newest ended jobs with a count of the rest, one line per open pull request and per queue entry, one line per lane and one line per session.
    *Refuted by:* a text with 30 ended jobs in the document that prints more than 5 ended-job lines, or a text missing the count of the jobs left out.

## Non-goals

- No daemon, scheduler, watchdog process, notification or dashboard (ADR 0026's retained exclusions; `decisions.md#Q-1`: no third process). `wait` blocks only in its caller's own process.
- No change to `start`, `list` and `stop` of `scripts/jobs.py` or to the job record's schema.
- No liveness record of its own: the status command writes no heartbeat; what records the watch session waits for `decisions.md#Q-2`, and an answer that declares a file brings one table entry and a criterion edit back.
- No runner progress lines (bead coding-harness-d4ty) and no event log or cycle-time report (bead coding-harness-zaqf).
- No bundled question block for the maintainer (the second answer recorded under `decisions.md#Q-1`).
- `scripts/machine_facts.py`, `scripts/run_report.py`, `scripts/pr_sync.py` and `scripts/enqueue_pr.py` stay as they are; they keep their own reads.
- No `make` target for the status command.

## Protected areas

- `scripts/stage2.py` and `tests/test_stage2.py`: another lane rebuilds the runner's routes there (bead coding-harness-363r.7).
- `scripts/lanes.py` and `scripts/next_step.py`: read through their public functions only; neither the lane writers nor the schema engine change.
- Every path `provenance.yaml` reserves for `human-decided`, `AGENTS.md` and `tools/claude-code/`: no edit is needed, because the night profile already allows `python3 scripts/*` and `.venv/bin/python *` (`research.md`, orchestrator addendum).

## Definition of Done

- `verify` green, per slice.
- Moved in the same pull request: `docs/WORKFLOW.md`, "Detached runner jobs", names `jobs.py wait` (slice 1) and `scripts/status.py` (slice 2); the module docstring and usage line of `scripts/jobs.py`, and its reason texts in `scripts/ci_gates.py` and `scripts/kit/manifest.yaml`, name `wait` (slice 1); `scripts/ci_gates.py` declares the new script (slice 2), which the kit's catch-all rule for `scripts/` covers like `scripts/lanes.py`.
- The protected areas untouched and the non-goals unbuilt, shown by each pull request's file list.
- Bead: the pull request of slice 2 closes coding-harness-a6ns.16, and its last commit carries the trailer `Closes-Bead: coding-harness-a6ns.16` (`prompts/07-commit.md`); slice 1's pull request names the bead without closing it.
- Special runs: none.

## Open decisions

[DETAIL] The status command prints the short text by default and the status document with `--json`, both from one collection. Reason: an agent that only reads gets the short form, a program gets the validated document, and one call never pays for both.

[DETAIL] The night session's liveness is read from the modification time of `lane-watch.log`, not from the text of its last line. Reason: the line's wording is prose a session writes by hand (house rule 11), while the time the file was last written needs no parsing.

[DETAIL] `writing` means written within the last 60 minutes. Reason: the night session writes one line per 30-minute wake (`docs/WORKFLOW.md`, "Night runs"), so two missed wakes in a row mark it `silent`; the value is one constant.

[DETAIL] The head of `main` comes from the same `gh` read as the pull requests, not from a local `git fetch`. Reason: a fetch writes references, and the status command writes nothing (criterion 19).

[DETAIL] The text shows at most the 5 newest ended jobs. Reason: a night run ends dozens of jobs a day, and the text is for a reader who needs the latest; the document keeps all of the last 24 hours.

[DETAIL] Exit codes of `wait`: 0 and 1 follow the reported job (criterion 6), 2 is a refusal (criteria 4 and 5) and 3 a timeout (criterion 7). Reason: 2 already means a refusal in `scripts/jobs.py`, and a caller can tell a failed job from a refused call without reading the text.

Q-2 (`decisions.md`) is open for the maintainer and touches criterion 18 only; slice 1 does not depend on it.
