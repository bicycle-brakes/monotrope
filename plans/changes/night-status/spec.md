---
title: "Spec — night-status"
status: draft
implementation_status: partial
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-16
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
- **Ended**: a job whose effective state is `finished`, `failed to start` or `lost`. A job is judged `lost` only when its record, read again after the process check, still holds no end; a record that meanwhile shows `finished` is finished.
- **End time**: a job's recorded `ended_epoch`, or its `started_epoch` when the record holds no end time (a lost job and a stale start hold none); the 24-hour window, the order of ended jobs and the choice among jobs that ended together all use it.
- **Unreadable job**: a file in the jobs state directory that `jobs.read_all` yields without a record; it is shown with its id and the state `unreadable`, never silently left out.
- **Recorded exit**: the `exit` text of a finished job's record, as the record holds it — a number such as `0` or `1`, or `signal 15`.
- **Log end**: the last at most 20 lines of a job's log, decoded as UTF-8 with undecodable bytes replaced, together at most 4,000 characters; when the lines exceed that, the characters nearest the end are kept.
- **Run directory**: a directory `${XDG_STATE_HOME:-~/.local/state}/coding-harness/night/<run-id>/` (`docs/WORKFLOW.md`, "Night runs").
- **Status document**: the JSON object the status command builds in one call; `scripts/status_schema.json` declares it.
- **Section**: one of the status document's four data parts — jobs, github, lanes and sessions — beside its collection time.
- **Not read**: a section that could not be collected carries `state: "not read"` and a one-line `reason` instead of its data; a lane whose next-step instruction cannot be read keeps its other fields and carries its next step as not read with the reason.

## Acceptance criteria

Slice 1 — `jobs.py wait`.

1. When `python3 scripts/jobs.py wait JOB_ID` names an active job, the call blocks until that job has ended and then prints one line with the job id, its effective state and, for a finished job, its recorded exit, followed by the job's log end.
   *Refuted by:* a call that returns while the job is still active, a call that returns more than 5 seconds after the job's record shows it ended or after its wrapper process is gone, a job reported `lost` whose record shows it finished, or a report line without the state, or without the recorded exit (`signal 15` included) of a finished job.
2. When the named job has already ended at the call, `wait` reports it as in criterion 1 without blocking.
   *Refuted by:* a call on a finished job that takes longer than 5 seconds or prints a different report than criterion 1's.
3. When `jobs.py wait` is called without a job id, it waits for the jobs active at the moment of the call and reports, as in criterion 1, the first of them it finds ended; when one reading finds several ended, it reports the one with the earliest end time, ties broken by the smaller job id. A job that becomes active after the call is not waited for.
   *Refuted by:* a call that returns when a job started after it ends, that waits until every active job has ended, or that, given two jobs found ended in one reading, reports the one with the later end time.
4. If `wait` is called without a job id and no job is active, it prints one line saying so and exits 2 without blocking.
   *Refuted by:* a block, or an exit other than 2.
5. If the named id is no job id, names no record, or names a record that cannot be read, or if `--timeout` is given without a value or with a value that is not a positive number of seconds, `wait` prints a one-line reason and exits 2 without blocking.
   *Refuted by:* a block, an exit other than 2, or a traceback, for `wait nonsense`, `wait --timeout 0`, `wait --timeout -5` or `wait --timeout abc`.
6. When `wait` reports a job, it exits 0 if the job finished with recorded exit `0`, and 1 if it finished with another recorded exit or a signal, failed to start, or was lost.
   *Refuted by:* exit 0 for a job that finished with exit 1, or exit 1 for a job that finished with exit 0.
7. When `--timeout SECONDS` is given and every awaited job — the named one, or without an id each job active at the call — is still active when it expires, `wait` prints one line per awaited job naming it as still active and exits 3.
   *Refuted by:* a call that blocks past the timeout by more than 5 seconds, exits other than 3, or, without an id and with two awaited jobs, prints a line for only one of them.
8. If a job's log cannot be read, `wait` reports the job as in criterion 1 with a one-line note in place of the log end, and its exit follows criterion 6.
   *Refuted by:* a traceback, an exit of 2, or a missing report line when the log file is absent; or a traceback or a missing log end when the log holds the byte 0xff.
9. While `wait` runs, it creates, changes and deletes nothing in the jobs state directory — no record, log or lock file, and no expired record removed; the changes the awaited job's own wrapper makes to that job's record and log are not the call's.
   *Refuted by:* with an expired record present, a file other than the awaited job's own record and log that is created, changed or deleted between before and after a `wait` call, or, on a job that had already ended, any file at all.

Slice 2 — the status command.

10. When `python3 scripts/status.py` runs, it collects every section once into one status document, validates it against `scripts/status_schema.json` through `next_step.problems_against`, and then prints either the text, rendered from that document alone, or, with `--json`, the document itself.
    *Refuted by:* for a fixed document handed to the text rendering, a text that names a job, pull request, queue entry, lane or session the document lacks or leaves out one criterion 20 requires; or a text or document printed before validation.
11. If the status document violates its schema, the command prints the violations on standard error, prints nothing on standard output and exits 1.
    *Refuted by:* a run whose collection a test replaces with a document carrying a field the schema does not declare, which prints that document or the text, or exits other than 1.
12. When the status command runs, the jobs section lists every active job, every other job whose end time lies within the last 24 hours, and every unreadable job; each readable job with its id, effective state, start time and command, and its end time and recorded exit where the record holds them.
    *Refuted by:* an active job missing, a finished or lost job whose end time is 25 hours old listed, a lost job started 3 hours ago missing, a finished job without its recorded exit, or a corrupt record beside valid ones that is left out or empties the section.
13. When the status command runs, it reads in one read through `gh` the head commit of the branch `main` on origin (by that name, not the default branch), the open pull requests with their number, title, branch, head commit, draft flag, merge state (`mergeStateStatus`) and the check rollup state of their head — `none` when the head has no rollup — and the entries of `main`'s merge queue with position, state and pull request number; it asks for at most 100 pull requests and 100 queue entries, and when GitHub reports more, the section says so with the reported total.
    The repository is the one the `origin` remote of the checkout holding `scripts/status.py` names, read from that checkout's Git configuration without a network call; an `origin` that names no GitHub repository makes the github section not read.
    *Refuted by:* a second `gh` call in one run, a read of another repository than `origin` names when the current directory lies elsewhere or a remote `upstream` exists, a pull request, queue entry or field of this list missing when the stand-in `gh` reports it, a pull request with a null rollup that is dropped or empties the section, or a stand-in answer with 150 open pull requests whose section does not name the total.
14. If the `gh` read fails, takes longer than 60 seconds, or answers with an `errors` member or with any part of the shape criterion 13 reads missing or of the wrong type, the whole github section is not read with its reason, every other section is still collected and printed, and the command exits 0; a merge queue GitHub reports as null reads as an empty queue.
    *Refuted by:* a traceback, a missing jobs, lanes or sessions section, a github section with partial data, or an exit other than 0, when the stand-in `gh` exits 1, hangs, prints text that is no JSON, or prints `data` together with `errors`.
15. When the status command runs, the lanes section lists the entries of the lanes file in file order, each with its change, its worktree, its park or hold reason where it has one, the ids of every active job of the lane — a job whose working directory is the lane's worktree and whose command runs `stage2.py` for the lane's change, the rule `lanes.drive` uses — and its next step: the verb of its next-step instruction, `none` when the lane has no `next.json`, or not read with the reason `lanes.read_instruction` gives for one it cannot use.
    *Refuted by:* entries out of file order, a parked lane without its reason, a lane with two active jobs of its change shown with fewer ids, a lane with a valid `next.json` shown without its verb, or a malformed `next.json` that hides the lane or empties the section; or, for the same job records, a job the status command lists as a lane's active job while `lanes.drive` does not skip that lane for it, or the reverse.
16. If the lanes file cannot be read or violates its declaration, the lanes section is not read with the reason `lanes.read_entries` gives, and the command exits 0; a missing lanes file is read as no lanes.
    *Refuted by:* a traceback, a missing other section, or an exit other than 0, with an invalid lanes file; or a `not read` section when no lanes file exists.
17. When the status command runs, the sessions section names the run directory whose `lane-watch.log` was modified last, its run id, and for the night session that file's modification time and `writing` when it is at most 60 minutes old, `silent` when it is older; with no run directory holding a `lane-watch.log`, the section's state is `no run` and it holds no session entry.
    *Refuted by:* a run chosen by name although another run's log was written later, `writing` for a log 61 minutes old, `silent` for one 10 minutes old, or a session entry beside `no run`.
18. While no record for the watch session is declared (`decisions.md#Q-2`) and a run directory is found, the sessions section reports the watch session as `not recorded`, whatever files the run directory holds.
    *Refuted by:* a watch session entry with a time or with `writing` or `silent` while the table of session records declares no file for it.
19. While the status command runs, it writes nothing — no file (bytecode under `scripts/` included), lock, record deletion, job start or Git reference — and makes no network call besides the one `gh` read of criterion 13; reading the local process table to derive a job's effective state is a local read.
    *Refuted by:* a file in the state directories or under the checkout, ignored caches included, that is created, changed or deleted by a run with expired job records present, a started job, or a `git fetch` or other network call made by the command.
20. When the status command prints its text, the text holds one header line with the collection time and the head of `main` (or `main not read` when the github section is not read); one line per active job and one per unreadable job; at most the 5 ended jobs with the latest end time, with a count of the rest; one line per open pull request and per queue entry; one line per lane; one line per session; and for a section that is not read or holds no run, one line naming the section and its reason or `no run` in place of its rows. A job line holds the id, the effective state, the start time and, for a finished job, the recorded exit; a pull-request line the number, the branch, the draft flag where set, the merge state and the check rollup state; a queue line the position, the state and the pull request's number; a lane line the change, the park or hold reason where set, the active job ids and the next step; a session line the role, `writing`, `silent` or `not recorded`, and the last write time where read.
    *Refuted by:* a text with 30 ended jobs in the document that prints more than 5 ended-job lines or misses the count of the rest, an unreadable job counted into the rest instead of printed, a header without `main not read` when the github section is not read, a not-read section that prints no line, or a line without one of the fields named for its kind — a pull-request line without its check rollup state, for one.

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

[DETAIL] One `gh` read asks for at most 100 open pull requests and 100 queue entries and names the reported total when there are more. Reason: criterion 13 allows one call, and pagination needs more; on 2026-12-15 three pull requests were open (`research.md`, orchestrator addendum).

[DETAIL] The head of `main` is read by the branch name `main`, not as the default branch. Reason: the merge queue is read for `main` too, so both describe the same branch.

[DETAIL] A head without a check rollup reads `none`, and a null merge queue reads as an empty queue. Reason: both are states GitHub reports, not failures; the schema has no null type.

[DETAIL] A lane lists every active job of its change, and a lane whose `next.json` cannot be used shows that next step as not read while its other fields stay. Reason: the status command reports what it finds and hides nothing; one bad file must not blank the other lanes.

[DETAIL] The repository is read from the `origin` remote of the checkout that holds `scripts/status.py`, not through `gh`'s default-repository choice. Reason: `gh` prefers a remote named `upstream`, and a second `gh` call to ask is excluded by criterion 13.

[DETAIL] The status command's lane-job rule is a copy of the rule inline in `lanes.drive`, held equal by a test that runs both on the same records. Reason: `scripts/lanes.py` is protected here; moving the rule into a public function of it is a change of its own.

[DETAIL] O2-1: The per-record rule is held equal (reading a): the status command lists every active job that matches a lane, and the parity test probes record sets with one matching job and no unreadable record, where `lanes.drive`'s outcome shows its rule.

[DETAIL] O2-2: Only an origin on the host `github.com` counts — `git@github.com:<owner>/<name>[.git]`, `ssh://git@github.com/<owner>/<name>[.git]` or `https://github.com/<owner>/<name>[.git]` — read as the raw `remote.origin.url` value; any other host, alias or form makes the github section not read.

[DETAIL] O2-3: Every open pull request is listed whatever its base (reading a), and the document carries each one's base branch; a text line names the base when it is not `main`.

[DETAIL] O2-4: For `wait`, an unreadable record is not active and is not waited for or named (reading a); the status command lists it (criterion 12).

[DETAIL] O2-5: A timeout report comes no earlier than the given seconds after the call, and the test of criterion 7 asserts that elapsed time as well as the 5-second upper bound.

[DETAIL] O2-6: The draft flag is the string `draft` in the pull request's `flags` array, absent for a pull request that is not a draft; the same array carries `in merge queue`.

[DETAIL] O2-7: The query reads the open pull requests newest first by creation time and the queue entries by position; when GitHub reports more than were read, the text prints one line naming each reported total.

[DETAIL] L3-4: The answer to Q-2 (`decisions.md#Q-2`, 2026-12-16: one heartbeat file written by both sessions, silent after 30 minutes without an entry) supersedes criteria 17 and 18, the 60-minute threshold, the liveness non-goal and the closing line below that calls Q-2 open, until slice 2 reworks them.

[DETAIL] P6-3: A record that turns unreadable during a `wait` is named in one line and no longer awaited; when no awaited job is left, `wait` exits 1 (the resolution of review finding L5-3; a record unreadable at the call stays the refusal of criterion 5, exit 2).

Q-2 (`decisions.md`) is open for the maintainer and touches criterion 18 only; slice 1 does not depend on it.
