---
title: "Findings — night-status"
category: findings
status: draft
implementation_status: none
date: 2026-12-15
created: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-17
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.16
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: pi, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — night-status

Stage-2 call, 2026-12-15: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8265 commits, 12 rules.
Stage-2 call, 2026-12-15: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8265 commits, 12 rules.
Stage-2 call, 2026-12-15: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8265 commits, 12 rules.
Stage-2 call, 2026-12-15: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8265 commits, 12 rules.
Stage-2 call, 2026-12-15: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1730 files, 8265 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-15

Flash round record: {"fingerprint": "sha256:0ffb0ab3fdb56765a841badc503aa9de25675ae805f7ae9aaf5cf8dfb13d135f", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F1-5", "F1-6", "F1-7", "F1-8", "F1-9", "F1-10", "F1-11", "F1-12", "F1-13", "F1-14", "F1-15", "F2-1", "F2-2", "F2-3", "F2-4", "F2-5", "F2-6", "F2-7", "F2-8", "F2-9", "F3-1", "F3-2", "F3-3", "F3-4", "F3-5", "F3-6", "F3-7", "F3-8", "F3-9", "F3-10", "F4-1", "F4-2", "F4-3", "F4-4", "F4-5", "F4-6", "F4-7", "F4-8", "F4-9", "F4-10", "F4-11", "F4-12", "F4-13", "F4-14", "F5-1", "F5-2", "F5-3", "F5-4", "F5-5", "F5-6"]}

- pass 1 (ambiguity): 15 rows
- pass 2 (testability): 9 rows
- pass 3 (contradiction): 10 rows
- pass 4 (gap): 14 rows
- pass 5 (role-free): 6 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | base | spec.md Terms "Ended"; AC 12 and its refutation | Terms define `Ended` as finished, failed to start or lost, so AC 12's "every active and every lost job, and every job that ended within the last 24 hours" alongside the refutation "a job ended 25 hours ago listed" splits two ways for a lost job whose wrapper died 25 hours ago. Reading (a): "every lost job" is unconditional, so the lost job is listed (and the refutation's sentence would call that same output a failure). Reading (b): lost jobs are filtered by the 24-hour rule like other Ended jobs, so an old lost job is omitted. Input: a `running` record whose wrapper is gone and whose `started_epoch` is 25 hours old. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 12 and Terms "End time": every job other than an active one is listed only when its end time, the start time for a record without one, lies within 24 hours | — |
| F1-2 | [AMBIGUITY] | SPEC | base | spec.md AC 12; `scripts/jobs.py` `read_all`, `effective_state` | AC 12 lists "every job that ended within the last 24 hours", but the timestamp that decides "ended within" is unstated for jobs with no `ended_epoch` (lost records have `ended_at`/`ended_epoch` null; a stale `starting` record becomes lost with neither set). Reading (a): use `ended_epoch` failing back to `started_epoch`, so a job started 26 hours ago and derived lost now is outside the window. Reading (b): use the moment `effective_state` derives `lost` (now), so that same job is inside the window. The two select different sets of lost rows. (pass: ambiguity) | deepseek-v4.1-flash | taken — Terms "End time": ended_epoch, else started_epoch, decides the 24-hour window | — |
| F1-3 | [AMBIGUITY] | SPEC | base | spec.md AC 12 (status text AC 20); Terms "Ended" | AC 20 says the text prints "at most the 5 newest ended jobs with a count of the rest", and Terms define lost jobs as Ended, so it is undecided whether lost jobs are part of the "ended jobs" that consume the 5 slots and are counted in "the rest" or are printed only as active/lost lines outside that group. Reading (a): lost jobs are Ended and may be among the 5 newest, and an omitted lost job counts in "the rest". Reading (b): "ended jobs" means finished jobs only; lost jobs are shown separately or only in the document. Input: document with 5 finished jobs and 1 lost job; the text differs in whether the lost job is printed or counted. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 20: the 5 lines take ended and unreadable jobs by end time, lost ones included, and the rest are counted | — |
| F1-4 | MAJOR | SPEC | base | spec.md AC 12; `scripts/jobs.py` `read_all` returns `(id, None)` for an unreadable record | Hole: AC 12 says the jobs section lists every active, every lost and every recently ended job, but does not say what happens to a job record in the jobs state directory that cannot be read (`read_all` yields `(id, None)`). An implementer must invent one of: skip the record silently, include its id with a `not read` note, or mark the whole jobs section `not read`. Input: a truncated or invalid JSON file in the jobs state directory beside valid records; the resulting section, schema and exit code are unspecified. (pass: ambiguity) | deepseek-v4.1-flash | taken — Terms "Unreadable job" and criterion 12: a record read_all cannot read is listed with its id and state unreadable | — |
| F1-5 | [AMBIGUITY] | SPEC | base | spec.md AC 3 | AC 3 says `wait` without an id reports "the first of them to end", but with several active jobs at the call it is undecided how "first" is decided when two of them end between two polls, or when one is finished and one is derived lost in the same interval without an `ended_epoch` to order by. Reading (a): order by each record's `ended_epoch` and report the smallest (lost records having no time). Reading (b): report the first one the polling loop observes changed from active. Input: active jobs A and B, both ending within the poll interval, or A finishing while B's wrapper dies; the reported job id differs. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 3: the first reading that finds one ended; among several, the earliest end time, ties by the smaller id | — |
| F1-6 | [AMBIGUITY] | SPEC | base | spec.md AC 3, AC 7 | AC 7 says on timeout `wait` "prints one line naming the job as still active", and AC 3 lets `wait` run without a job id, where no single "awaited job" exists. Reading (a): timeout without an id names one still-active job (the first found or some chosen job) and exits 3. Reading (b): timeout without an id lists every still-active job or prints a generic line without a job id. Input: `jobs.py wait --timeout 1` with two active jobs that both outlive the timeout; the printed line differs, and in reading (b) "naming the job" is not met. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 7: on a timeout one line per awaited job still active, exit 3, with or without an id | — |
| F1-7 | [AMBIGUITY] | SPEC | base | spec.md AC 7 | AC 7 defines the timeout only "when `--timeout SECONDS` is given", leaving invalid values undecided. Reading (a): a negative, zero, fractional or non-numeric `SECONDS` is refused with a one-line reason and exit 2 like AC 5's refusals. Reading (b): zero or negative immediately expires the timeout (exit 3), and a non-numeric value exits with an uncaught traceback or argparse exit 2. Input: `jobs.py wait ID --timeout -5` and `--timeout abc`; exit code and output differ. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 5: a missing, non-numeric, zero or negative timeout is a refusal with exit 2 | — |
| F1-8 | [AMBIGUITY] | SPEC | base | spec.md AC 15; `scripts/lanes.py` `read_instruction` | AC 15's trailing "or not read with the reason" can attach either to the per-lane next-step verb or to the whole lanes section. Reading (a): when a lane's `next.json` exists but is unreadable or schema-invalid (`read_instruction` returns problems), that lane still appears with its change and worktree and its verb shown as not read with the reason. Reading (b): such a lane makes the entire lanes section `state: "not read"` with that reason (which AC 16 reserves for an invalid lanes file). Input: valid lanes file, one lane with malformed `next.json`, one without `next.json`; the section shape differs. (pass: ambiguity) | deepseek-v4.1-flash | taken — Terms "Not read" and criterion 15: a lane whose next.json cannot be used keeps its fields and shows its next step as not read with the reason | — |
| F1-9 | [AMBIGUITY] | SPEC | base | spec.md AC 16; `scripts/lanes.py` `read_entries` (missing file returns `[]`) | AC 16 says "If the lanes file cannot be read or violates its declaration, the lanes section is not read with the reason `lanes.read_entries` gives", while `read_entries` treats a missing lanes file as an empty list rather than an error. Reading (a): no lanes file yields an empty lanes section (no `not read`), because `read_entries` raises no reason. Reading (b): a missing lanes file "cannot be read", so the section is `not read` with a reason the implementation must invent. Input: a machine with no `lanes.json` in state; the section and its state differ. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 16: a missing lanes file reads as no lanes, not as not read | — |
| F1-10 | [AMBIGUITY] | SPEC | base | spec.md AC 14 | AC 14 triggers `not read` when `gh` "answers with anything the command cannot read", which leaves a GraphQL response carrying both `data` and an `errors` array (or a partial document with one pull request's fields nulled) undecided. Reading (a): the answer contains errors or nulls, so the github section is not read with its reason and the exit is 0. Reading (b): the readable fields are shown, missing fields omitted, since the answer parsed as JSON. Input: stand-in `gh` prints `{"data": {...partial...}, "errors": [...]}`; the github section differs. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 14: an errors member or a missing or mistyped part makes the whole github section not read | — |
| F1-11 | [AMBIGUITY] | SPEC | base | spec.md AC 13 | AC 13 requires "the check rollup state of their head" for every open pull request, but a head commit with no checks has no rollup state (`statusCheckRollup` is null or absent in GraphQL). Reading (a): the field is omitted (absent, as `decisions.md`'s `[DETAIL]` says for an unreadable field) or shown as `none`. Reading (b): the pull request is shown with an empty string or the whole github section is not read. Input: a pull request whose head commit has no status checks; AC 13's refutation ("field ... missing ... when the stand-in `gh` reports it") cannot decide this case. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 13: a head without a check rollup reads none | — |
| F1-12 | [AMBIGUITY] | SPEC | base | spec.md AC 14, AC 20 | AC 20 requires the text's header line to carry "the collection time and the head of `main`", while AC 14 requires that on a failed `gh` read the github section is not read and the text is still printed and exits 0. The header's content in that case is undecided. Reading (a): the header omits the head or prints a `not read` marker with the github reason. Reading (b): the header prints a placeholder such as `unknown` or `-`. Input: stand-in `gh` exits 1; the header line differs. (pass: ambiguity) | deepseek-v4.1-flash | rejected — duplicate of F4-9: the header prints main not read | — |
| F1-13 | [AMBIGUITY] | SPEC | base | spec.md AC 17, AC 18, AC 20 | AC 17 says that with no run directory holding a `lane-watch.log` "the section says `no run`", AC 18 says the sessions section reports the watch session as `not recorded`, and AC 20 says the text has "one line per session". It is undecided whether a `no run` section still carries the watch session's `not recorded` entry. Reading (a): the sessions section is just `no run` with no session entries. Reading (b): it shows `no run` plus a watch session entry `not recorded` (two lines in the text). Input: empty night state directory with Q-2 unanswered. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 17: no run carries no session entry; criterion 18 holds only when a run directory is found | — |
| F1-14 | [AMBIGUITY] | SPEC | base | spec.md AC 9 and its refutation; AC 1 | AC 9's refutation checks "a file in the jobs state directory that is created, changed or deleted between before and after a `wait` call", but a successful `wait` on an active job (AC 1) covers exactly the interval in which the job's own wrapper updates that job's record (`finish`) and appends to its log in the jobs state directory. Reading (a): only changes made by the `wait` process itself count, so the test must use an already-ended job or ignore the awaited job's own record and log. Reading (b): any change between before and after refutes AC 9, making AC 1 and AC 9 mutually unsatisfiable for an active job. Input: `wait` on an active job that finishes during the call. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 9: the awaited job's own record and log changed by its wrapper are not the call's; on an ended job nothing may change | — |
| F1-15 | [AMBIGUITY] | SPEC | base | spec.md AC 15 | AC 15 gives a lane "the id of its active job where one exists", defined by the `lanes.drive` rule (cwd is the lane's worktree, command runs `stage2.py` for the lane's change), but does not say what happens when more than one active job matches that rule (for example two started jobs for the same change and worktree, or one `starting` and one `running`). Reading (a): pick one by an unstated order (newest start, job id, or directory order). Reading (b): report all matching ids, or the lane as having no single active job. Input: two active job records both matching one lane's worktree and change; the lane's job id field differs. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 15: a lane lists every active job id of its change | — |
| F2-1 | [AMBIGUITY] | SPEC | spec-review | criteria 15 and 16 | "the verb of its next-step instruction, `none` when there is none, or not read with the reason" admits two readings: (A) an unreadable or invalid `next.json` makes the whole lanes section `not read` with the reason, or (B) only that lane's verb is shown as not read with the reason while the other lanes list normally; `lanes.read_instruction` returns `(None, problems)` for an invalid `next.json` and `(None, [])` for an absent one, so "none when there is none" also splits between "no `next.json`" and "invalid `next.json`". Each reading produces a different lanes section; criterion 16 covers only an invalid lanes file. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F1-8: a lane's unusable next.json is a lane-level not read | — |
| F2-2 | [AMBIGUITY] | SPEC | spec-review | criterion 7 with criterion 3 | Criterion 7 says "the awaited job" and "names the job as still active", while criterion 3 waits without a job id for whichever active job ends first. The spec does not say what `--timeout` does without a job id: (A) the timeout runs on the any-active wait and on expiry prints a line naming which job or jobs as still active and exits 3, or (B) `--timeout` without a job id is refused with exit 2. Different output and exit. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F1-6: the timeout covers the awaited set, one line per job still active | — |
| F2-3 | [AMBIGUITY] | SPEC | spec-review | criterion 20 with criterion 14 | Criterion 20 requires the header line to hold the collection time and the head of `main`; criterion 14 requires the text to be printed with exit 0 when the `gh` read fails. When the github section is `not read`, the spec does not say whether the header omits the head, prints a placeholder, or carries the reason. Different header lines. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F4-9: the header prints main not read | — |
| F2-4 | [AMBIGUITY] | SPEC | spec-review | criterion 20 and Terms ("Ended") | Terms defines End as finished, failed to start or lost, but lost and failed-to-start records may hold no end time (`ended_epoch` null). "at most the 5 newest ended jobs with a count of the rest" admits readings: (A) order by end time, treating a missing end time as oldest; (B) order by start time; (C) list lost jobs outside the five or outside the count. Each produces a different text when a lost job is among the recent jobs. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F1-3: ended jobs are ordered by end time, lost ones included | — |
| F2-5 | [AMBIGUITY] | SPEC | spec-review | criterion 12 | `jobs.read_all` yields unreadable records as `(id, None)` and `jobs.visible` lists them as state `unreadable`, but criterion 12 asks each listed job for id, effective state, start time and command. The spec does not say whether unreadable records are omitted from the jobs section or included with state `unreadable` and missing fields. Two different jobs sections. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F1-4: unreadable records are listed as unreadable | — |
| F2-6 | [AMBIGUITY] | SPEC | spec-review | criterion 13 | "the open pull requests" and "the entries of `main`'s merge queue" in one `gh` read: a GraphQL query needs a page size. Reading (A) is every open pull request and queue entry, which for more than the page limit needs pagination and so a second `gh` call that the same criterion's refuting case forbids; reading (B) is a fixed, implementation-chosen cap, with what happens beyond the cap unstated. Different github sections once the cap is exceeded. (pass: testability) | deepseek-v4.1-flash | taken — criterion 13: at most 100 pull requests and 100 queue entries, and the reported total named when there are more | — |
| F2-7 | MINOR | SPEC | spec-review | criterion 12 | The refuting case "a job ended 25 hours ago listed" does not identify a failing input because the same criterion requires "every lost job"; a lost job whose start or end was 25 hours ago is correctly listed under the criterion itself. The refuting input needs to exclude lost jobs to be unambiguous. (pass: testability) | deepseek-v4.1-flash | rejected — duplicate of F1-1: the refutation now names a finished or lost job whose end time is 25 hours old | — |
| F2-8 | MINOR | SPEC | spec-review | criterion 10 | The refuting input "a text and a document of one call that disagree" cannot be produced by the command: one call prints either the text or, with `--json`, the document, never both. The comparison requires two calls, whose collection times necessarily differ, or instrumentation of the build path; the criterion does not state a failing input that a black-box test can supply. (pass: testability) | deepseek-v4.1-flash | taken — criterion 10: the text is rendered from the validated document alone, refuted on a fixed document handed to the rendering | — |
| F2-9 | MINOR | SPEC | spec-review | criterion 11 | The refuting input "a planted invalid document" is not reachable through any input to `python3 scripts/status.py`, since the command itself constructs the document; the criterion does not name the injection point (builder, collector or schema file) needed to make the assembled document violate its schema, so the test must invent one. (pass: testability) | deepseek-v4.1-flash | taken — criterion 11: the refutation names a test that replaces the collection with a document carrying an undeclared field | — |
| F3-1 | [AMBIGUITY] | SPEC | spec-review | Criterion 19 with Terms Active/Ended and criterion 12 | Criterion 19 says the status command's only call outside the local files is the one `gh` read, but to report effective state (Terms Active/Ended, criterion 12) the command calls `jobs.effective_state`, which runs a `ps` subprocess per job via `job_containment.process_start`. The literal reading forbids `ps` and makes criterion 12 unimplementable; the refutation names only network calls and `git fetch`, suggesting only network is meant. Two plausible readings, opposite implementations. (pass: contradiction) | deepseek-v4.1-flash | taken — criterion 19: reading the local process table for the effective state is a local read; only network calls are limited to the one gh read | — |
| F3-2 | [AMBIGUITY] | SPEC | spec-review | Criterion 20 with criterion 14 | Criterion 20 requires the text header to hold the head of `main`; criterion 14 says that when the `gh` read fails, hangs or is unreadable the github section is not read and the text is still printed with exit 0. The spec does not say what the header shows for the head of `main` in that case: omitted, a placeholder, or the not-read reason. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F4-9: the header prints main not read | — |
| F3-3 | [AMBIGUITY] | SPEC | spec-review | Criterion 16 with criterion 15 | `lanes.read_entries` returns an empty list for a missing lanes file (its docstring, Q-24), while criterion 16 says the lanes section is not read if the lanes file cannot be read. A missing lanes file therefore has two readings: an empty lanes section, or `not read` with a reason. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F1-9: a missing lanes file reads as no lanes | — |
| F3-4 | [AMBIGUITY] | SPEC | spec-review | Criterion 15 with Terms 'Not read' | For a lane whose `next.json` exists but is invalid, `lanes.read_instruction` returns `(None, problems)`. Criterion 15 says the lane gets the verb of its instruction, `none` when there is none, or not read with the reason, but Terms defines `Not read` only as a section-level `state: "not read"` with a reason. It is ambiguous whether an invalid instruction yields verb `none`, drops the lane, or makes the whole lanes section not read, and a per-lane `not read` has no declared shape. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F1-8: Terms "Not read" now covers a lane's next step | — |
| F3-5 | MAJOR | SPEC | spec-review | Criterion 11 | Criterion 11 is refuted by 'a planted invalid document that is printed', but the spec provides no seam by which a test can plant an invalid assembled document into the command, which builds and validates its own document. The builder must invent a mechanism (environment variable, injected schema path, internal hook) the spec is silent about, and without one the criterion cannot go red. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F2-9: the collection is replaced by the test | — |
| F3-6 | MINOR | SPEC | spec-review | Criterion 10 | The refutation 'a text and a document of one call that disagree' cannot be constructed: one invocation prints either the text or the document (`--json`), never both, so no single call yields both outputs to compare. Comparing two calls does not test 'built from the same collection' against a changed state. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F2-8: the rendering is tested on a fixed document | — |
| F3-7 | [AMBIGUITY] | SPEC | spec-review | Criterion 3 and criterion 7 | Criterion 3 reports 'the first of them to end' among jobs active at the call, with no tie-break when two end in the same poll interval or at the same moment. Criterion 7's timeout speaks of 'the awaited job' singular; with no job id several jobs are awaited, so it is ambiguous whether `--timeout` applies to the set and which job the one line names. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F1-5 and F1-6: tie-break and timeout set are fixed | — |
| F3-8 | MAJOR | SPEC | spec-review | Criterion 12 | Criterion 12 lists active, lost and recently ended jobs, but says nothing about unreadable job records (`jobs.read_all` yields `None` records and `jobs.visible` and `report_jobs` expose them as unreadable). The builder must decide whether they appear with an unreadable marker or are omitted, and criterion 12's refutation cannot catch either choice. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F1-4: unreadable records are listed as unreadable | — |
| F3-9 | [AMBIGUITY] | SPEC | spec-review | Criterion 13 | Criterion 13 requires each open pull request's check rollup state, but a pull request whose head has no checks has a null `statusCheckRollup`, and `decisions.md` says the schema has no null type and an unreadable field is written as absent with a reason. It is ambiguous whether such a PR carries the field absent with a reason, an empty state, or something else, and how criterion 13's refutation counts it. (pass: contradiction) | deepseek-v4.1-flash | rejected — duplicate of F1-11: a missing rollup reads none | — |
| F3-10 | MINOR | SPEC | spec-review | Criterion 13 with research.md addendum | The spec asks for the head of `main` on origin, while the researched GraphQL read takes `defaultBranchRef.target.oid` and the merge queue of `branch: "main"`. If the repository's default branch is not `main`, the two readings produce different commits and queue data. (pass: contradiction) | deepseek-v4.1-flash | taken — criterion 13: the head is read by the branch name main, not as the default branch | — |
| F4-1 | [AMBIGUITY] | SPEC | base | spec.md criterion 7 with criterion 3 | Timeout without a job id has two readings. Criterion 3 makes `wait --timeout SECONDS` await all jobs active at the call; criterion 7 says an expired timeout prints one line "naming the job as still active". Reading (a): one active job (or the first/oldest) is named; reading (b): every active job is named on the one line (or the call reports the first-to-end semantics differently). Input: two active jobs and `--timeout 5`, both still active at expiry. The spec fixes neither which job is named nor whether the exit is 3 for the set; a test pinning the line or exit differs. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-6: one line per awaited job still active | — |
| F4-2 | MAJOR | SPEC | base | spec.md criterion 7 | Hole: the spec does not rule invalid `--timeout` values. `--timeout` with no value, a non-numeric value, `0`, or a negative number has no stated behaviour (refusal with exit 2 and a one-line reason, exit 3 immediately, or no timeout). The implementer must invent this while building, and the exit code collides with the refusal codes of criteria 4 and 5 if the tool's own argument parser is left to decide. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-7: invalid timeouts are refused with exit 2 | — |
| F4-3 | [AMBIGUITY] | SPEC | base | spec.md criterion 15; Terms ("Not read") | "the verb of its next-step instruction, `none` when there is none, or not read with the reason" admits two readings when one lane's `next.json` is unreadable or invalid: (a) only that lane's verb field is `not read` with the reason while the lane is still listed with its change, worktree and reason; (b) the whole lanes section becomes `state: "not read"`, as Terms define "Not read" only as a section state, hiding every other lane. Input: two valid lanes and one whose `next.json` is malformed JSON; the two readings produce different lanes sections and different tests. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-8: a lane-level not read | — |
| F4-4 | MAJOR | SPEC | base | spec.md criterion 12; `scripts/jobs.py` `report_jobs` | Hole: the spec does not rule a job record that cannot be parsed or validated in the jobs state directory (record is `None`, which `read_all` yields and `report_jobs` lists as `state: "unreadable"`). Criterion 12 names only active, lost and recently ended jobs with id, state, start time, command, end time and exit; it does not say whether an unreadable record is omitted, listed as `unreadable` with the missing fields absent, or turns the jobs section `not read`. Input: one corrupt `.json` record beside a valid job. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-4: unreadable records are listed as unreadable | — |
| F4-5 | [AMBIGUITY] | SPEC | base | spec.md criterion 16; `scripts/lanes.py` `read_entries` | Criterion 16 says a lanes file that "cannot be read or violates its declaration" makes the lanes section `not read` with the reason `lanes.read_entries` gives. But `read_entries` returns `[]` for a missing lanes file (its own docstring cites Q-24) and gives no reason. Reading (a): a missing lanes file is an empty lanes list, exit 0, no reason. Reading (b): it counts as "cannot be read", so the section is `not read` with a reason the implementation must invent. Input: a fresh state directory with no `lanes.json`. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-9: a missing lanes file reads as no lanes | — |
| F4-6 | [AMBIGUITY] | SPEC | base | spec.md criterion 12 and its refutation | "lists every active and every lost job, and every job that ended within the last 24 hours" admits two readings for an old lost job. Reading (a): every lost job is listed regardless of age (a job lost 3 days ago appears). Reading (b): lost jobs are listed only within the same 24-hour window, as `report_jobs` does (lost older than 24 hours from start dropped). The refutation "a job ended 25 hours ago listed" contradicts reading (a) for a lost job. Input: a running record whose wrapper is gone and whose start is 25 hours old. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-1: lost jobs follow the 24-hour window by end time | — |
| F4-7 | [AMBIGUITY] | SPEC | base | spec.md criterion 13; decisions.md (third `[DETAIL]`) | "the check rollup state of their head" leaves a head with no checks undecided. The GraphQL `statusCheckRollup` is null or absent when a pull request has no checks, and the schema engine has no null type (decisions.md says an unreadable field is written absent with a reason). Reading (a): the rollup field is omitted (with or without a reason) for that pull request. Reading (b): it carries a fixed string such as `none` or `pending`. Reading (c): the whole github section is `not read` because the answer could not be read. Input: an open pull request whose head commit has zero check runs; the readings yield different documents and different stand-in-`gh` tests. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-11: a missing rollup reads none | — |
| F4-8 | [AMBIGUITY] | SPEC | base | spec.md criterion 14 | "answers with anything the command cannot read" does not settle a partial GraphQL answer. Input: stand-in `gh` exits 0 with a JSON body holding `errors` plus partial `data` (for example `mergeQueue` null because main has no merge queue, while pull requests and head are present). Reading (a): any error or unreadable member makes the whole github section `not read` with its reason. Reading (b): readable parts (head, pull requests) are kept and only the unreadable part is omitted with a reason, as decisions.md's "a field that cannot be read is written as absent with a reason" suggests. The section contents differ. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-10: partial answers make the section not read; a null merge queue reads as empty | — |
| F4-9 | MAJOR | SPEC | base | spec.md criterion 20 with criterion 14 | Hole: the text format when a section is `not read` is not ruled. Criterion 20 requires the header line to hold the collection time and the head of `main`, but when the github read fails (criterion 14) the head of `main` does not exist; the spec does not say what the header prints for it, nor whether a `not read` section contributes a line of its own (its name and reason) or no lines at all. Input: `gh` exits 1 in text mode; the implementer must invent the header and any section lines. (pass: gap) | deepseek-v4.1-flash | taken — criterion 20: the header prints main not read, and a not-read or no-run section prints one line with its reason | — |
| F4-10 | MINOR | SPEC | base | spec.md criterion 13 | "merge state" admits two readings: GraphQL `mergeStateStatus` (the research addendum's field: CLEAN, BLOCKED, DIRTY, ...) or `mergeable` (MERGEABLE, CONFLICTING, UNKNOWN). The two fields give different values for the same pull request, and a test with a stand-in `gh` pins one field name in the query. (pass: gap) | deepseek-v4.1-flash | taken — criterion 13 names mergeStateStatus | — |
| F4-11 | [AMBIGUITY] | SPEC | base | spec.md criteria 17 and 18 | When no run directory holds a `lane-watch.log`, criterion 17 says the sessions section says `no run`, while criterion 18 says the watch session is reported `not recorded` "whatever files the run directory holds". Reading (a): with no run, the section still has a watch-session entry `not recorded` (and no night-session entry). Reading (b): with no run, the section carries only `no run` and no session entries at all. Input: a night state directory with no run directory; the two readings produce different sessions sections. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-13: no run carries no session entry | — |
| F4-12 | MINOR | SPEC | base | spec.md criterion 15; `scripts/lanes.py` `drive` | Criterion 15 names "the id of its active job" singular, but the matching rule (lane worktree and `stage2.py` for the lane's change) can match more than one active job (for example a stale record and a new one). The spec does not say which id is shown (first in read order, newest, or all ids), and `lanes.drive` only skips the lane on a match without exposing a selection. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F1-15: every matching job id is listed | — |
| F4-13 | MINOR | SPEC | base | spec.md criterion 1 with criterion 6 | Criterion 1 asks for "for a finished job, its recorded exit", while criterion 6 distinguishes "finished with another exit or a signal". For a job finished by a signal the record's exit may not be the plain exit code (or absent); the spec does not say whether the report line shows the negative exit, the signal number, or no exit field. Input: a job whose wrapper recorded a signal death. (pass: gap) | deepseek-v4.1-flash | taken — Terms "Recorded exit" and criterion 1: the report shows the record's exit text, signal 15 included | — |
| F4-14 | MINOR | SPEC | base | spec.md criterion 10 and criterion 11 refutations | Criterion 10's refutation "a text and a document of one call that disagree" cannot be produced from the command's output: one call prints either the text or the JSON, never both, so comparing them requires an internal seam (two calls do not prove the same collection, and criterion 10 itself says each call collects once). Criterion 11's "planted invalid document" likewise needs a way to make the collector produce an invalid document, which the spec does not define (no injection point or test hook is named); as written both refutations are statements of intent unless the implementation adds an unspecified seam. (pass: gap) | deepseek-v4.1-flash | rejected — duplicate of F2-8 and F2-9: both refutations now name their seam | — |
| F5-1 | [AMBIGUITY] | SPEC | base | spec.md AC 15, AC 16 | AC 15 ends "…and the verb of its next-step instruction, `none` when there is none, or not read with the reason." Reading A: "not read with the reason" attaches to the verb field, so one lane whose `next.json` is unreadable or invalid (`lanes.read_instruction` returns problems) is still listed, with its verb shown as not read plus the reason and the rest of the section intact. Reading B: it attaches to the whole section, like the Terms entry "Not read", so one bad `next.json` makes the whole lanes section `state: "not read"`. AC 16 covers only the lanes file, and AC 15's refutation only a valid `next.json`; the two readings differ in what the lanes section contains. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F1-8: a lane-level not read | — |
| F5-2 | [AMBIGUITY] | SPEC | base | spec.md AC 13 | AC 13 requires each open pull request's "check rollup state of their head" and refutes a PR or field missing "when the stand-in `gh` reports it". A PR whose head has no checks reports `statusCheckRollup: null` in GraphQL (research.md, orchestrator addendum). Reading A: a null rollup is a present field with no state, so it is recorded as a sentinel (e.g. `none`/empty) or the PR still carries the field. Reading B: the field is absent with a reason, as the decisions' "absent with a reason" rule uses for unread values. The schema forbids null, and the refutation could make B fail. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F1-11: a missing rollup reads none | — |
| F5-3 | [AMBIGUITY] | SPEC | base | spec.md AC 20, AC 14, AC 16, AC 17 | AC 20 fixes the text's lines: a header "with the collection time and the head of `main`", one line per PR/queue entry/lane/session. Reading A: when a section is `not read` (AC 14 for github, AC 16 for lanes), the text prints a line naming the section and its reason in place of its data, and the header shows a placeholder for the missing head of `main`. Reading B: the not-read reason lives only in the JSON document; the text simply omits those lines and the header omits the head. Likewise for AC 17's `no run`: A prints one session line saying `no run`, B prints zero session lines. The readings differ in the text's lines and in what AC 20 counts. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F4-9 and F1-13: not-read and no-run sections print one line | — |
| F5-4 | [AMBIGUITY] | SPEC | base | spec.md AC 7, AC 3 | AC 7 says that on timeout `wait` "prints one line naming the job as still active". AC 3 allows `wait` without a job id, where several jobs active at the call may all still be active when the timeout expires. Reading A: timeout prints one line per still-active job. Reading B: it prints a single line naming some one job (first, or all ids on that line). Also unstated: the exit and message for a malformed, zero or negative `--timeout` value; AC 5 covers only a bad job id, so the implementer must invent it (exit 2 refusal or usage, or another code). (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F1-6 and F1-7: timeout set and invalid values are fixed | — |
| F5-5 | [AMBIGUITY] | SPEC | base | spec.md AC 13 | AC 13 requires "the open pull requests … and the entries of `main`'s merge queue" in "one read through `gh`", and is refuted by "a second `gh` call in one run". Reading A: one fixed GraphQL page (the connection's default or a chosen `first`) is the one read; PRs or queue entries beyond that page are not returned, so "every open pull request" fails for more than a page without any criterion going red. Reading B: "every" requires cursor pagination, which can only be more `gh` calls and so refutes AC 13 itself. The spec names no page bound and no behaviour when the connection has more entries. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F2-6: one page of 100 with the total named | — |
| F5-6 | MINOR | SPEC | base | spec.md AC 12 | AC 12 lists "every active and every lost job, and every job that ended within the last 24 hours", but a job record that cannot be read (`jobs.read_all` returns `(id, None)`, as `report_jobs` reports) is in none of these groups. The spec does not say whether an unreadable record appears in the jobs section (with what fields or reason) or is silently omitted, so whoever builds it must decide. (pass: role-free) | deepseek-v4.1-flash | rejected — duplicate of F1-4: unreadable records are listed as unreadable | — |

Stage-2 call, 2026-12-15: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1731 files, 8267 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-15

Spec fingerprint: sha256:c7617bac16cbe859fad10129560154d3f9fdbf45c082bdec7242bfca7dffc87f

Spec review commit: 8a257548731cc8b229df495b1242455e12857733

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O-1 | [AMBIGUITY] | SPEC | spec-review | spec.md criterion 20 with Terms "End time" and "Unreadable job"; criteria 10 and 12 | Criterion 20 prints "the 5 ended or unreadable jobs with the latest end time". Terms define end time only from a record's `ended_epoch` or `started_epoch`. An unreadable job has no record, so it has no end time. Criterion 12 gives it only an id and the state `unreadable`, and criterion 10 renders the text from the document alone. Reading (a): an unreadable job is ranked by its record file's modification time, the way `jobs.prune` and `jobs.report_jobs` age unreadable files. That needs a time field the document does not list, and an old unreadable file falls into the count of the rest. Reading (b): unreadable jobs get a fixed rank, either always among the printed lines (Terms: "never silently left out") or always counted last. Input: a document with 30 jobs that ended within the last hour and one unreadable record written 10 days ago. Under (a) it is counted, under (b-first) it is printed, under (b-last) it is counted. The document's shape also differs between (a) and (b). | Opus | taken — criterion 20: every unreadable job gets a line of its own and is never counted into the rest | — |
| O-2 | MAJOR | SPEC | base | spec.md criterion 20; criterion 10's refutation; Open decisions, first `[DETAIL]` | Criterion 20 fixes how many lines the text has but not what a line holds. No criterion says a pull-request line carries its check rollup, merge state or draft flag. None says a job line carries its state or recorded exit, a lane line its next step, active job ids or park reason, or a session line `writing`/`silent` and the time. Criterion 10's refutation only checks that the text names nothing the document lacks. So a text of bare identifiers (`#12`, a job id, a change name) passes criteria 10 and 20. Yet the text is the default output that the `[DETAIL]` gives to "an agent that only reads". The builder must invent every line's fields. No criterion goes red for a pull-request line without its check state, which is the fact the Problem says the watch session polled `gh pr list` for. | Opus | taken — criterion 20 names the fields of each line kind, the pull request's check rollup state included | — |
| O-3 | MINOR | SPEC | base | spec.md criteria 1, 3, 6 and 12; Terms "Active"/"Ended"; `scripts/jobs.py` `effective_state`, `wrap` | `effective_state` combines a record read earlier with a `ps` check made now. The wrapper writes `finish` and then exits at once. So a record read as `running` just before `finish`, followed by a liveness check just after the wrapper's exit, gives `lost` for a job that finished. The spec does not say whether a `lost` reading must be confirmed by re-reading the record before `wait` reports it or the status command lists it. Without that, `wait` reports `lost` and exits 1 for a job recorded as finished with exit 0, which is criterion 6's refutation. This happens only in a timing window that none of the listed refutation cases constructs. The builder must decide whether to re-read. | Opus | taken — Terms "Ended": a job is judged lost only when its record, read again after the process check, still holds no end | — |
| O-4 | MINOR | SPEC | base | spec.md criterion 1 and its refutation; criterion 3 | The only timing refutation is "more than 5 seconds after the job's record shows it ended". A lost job's record never shows an end: `lost` is derived from the wrapper being gone, or from a `starting` record older than 30 s. Two implementations get through: one that watches only the record's `state` blocks forever on a job whose wrapper died, and one that checks liveness every ten minutes reports it late. Neither "returns while the job is still active", so no listed refutation goes red. The refuting input would be a `running` record whose wrapper process is killed, then `wait` on its id. The spec gives no bound after which that call must have returned. | Opus | taken — criterion 1: wait returns within 5 seconds after the awaited job's wrapper process is gone | — |
| O-5 | [AMBIGUITY] | SPEC | base | spec.md Terms "Log end"; criteria 1 and 8; `scripts/jobs.py` `wrap` (log opened `ab`) | The wrapper writes the command's raw bytes to the log, and they need not be UTF-8. "Log end" counts lines and characters, and criterion 8 covers a log that "cannot be read". Reading (a): a log whose bytes do not decode cannot be read, so the report carries criterion 8's one-line note instead of the log end. Reading (b): the bytes are decoded with replacement, and the last 20 lines and 4,000 characters are shown. Input: a finished job whose log ends with a line containing byte 0xff. Under (a) the call prints the note; under (b) it prints the tail with a replacement character. A strict decode that does neither raises the traceback criterion 8 forbids. | Opus | taken — Terms "Log end" decodes with replacement; criterion 8 refutes a traceback on the byte 0xff | — |
| O-6 | MINOR | SPEC | base | spec.md criteria 13 and 19; `scripts/enqueue_pr.py` (owner and name from `gh repo view`) | The one `gh` read must name a repository (`repository(owner:, name:)`), but the spec says only "on origin", not how owner and name are found. The existing route (`enqueue_pr.py`) asks `gh repo view`, which is a second `gh` call and criterion 13 forbids it. The alternatives are `gh`'s `{owner}`/`{repo}` placeholders or parsing `git remote get-url origin`. The placeholders follow gh's default-repository choice, which ranks a remote named `upstream` above `origin`. The spec also does not say whether the repository is that of the current directory or that of the checkout holding `scripts/status.py`. These differ when the command runs from another directory. The builder must pick, and each pick reads a different repository in some setup. | Opus | taken — criterion 13: the repository is the one the origin remote of the checkout holding scripts/status.py names, read locally | — |
| O-7 | MINOR | SPEC | base | spec.md criterion 15; Protected areas (`scripts/lanes.py`); `scripts/lanes.py` `drive` | Criterion 15 matches jobs to lanes by "the rule `lanes.drive` uses". That rule exists only inline in `drive`: cwd resolved to the worktree, `Path(command[1]).name == "stage2.py"`, `command[3] == change`. No public function exposes it, and the protected areas leave `lanes.py` untouched. So `status.py` must hold a second copy of the rule. The spec does not say what keeps that copy equal to `drive`'s, as `tests/test_lanes.py` pins `record_dir` to `stage2.record_dir`. After a later change to `drive`'s rule, the status command lists different active jobs than the ones the driver skips on, and no test goes red. | Opus | taken — criterion 15: a parity test runs the status command's lane-job rule and lanes.drive on the same records | — |
| O-8 | [AMBIGUITY] | SPEC | base | spec.md criterion 19 and its refutation ("a file in ... the repository ... created") | Importing `jobs`, `lanes`, `venv_guard`, `next_step` and PyYAML writes `__pycache__` files under `scripts/` and `.venv/` in the checkout, unless the script turns bytecode writing off before its first import. `scripts/jobs.py` does this for its readers ("readers of the records ... write nothing"). Reading (a): "the repository" means tracked files, so ignored caches do not count and nothing has to be done. Reading (b): any file under the checkout counts, so `status.py` must set `sys.dont_write_bytecode` before any import. Input: a fresh clone with no `__pycache__` and one run of `python3 scripts/status.py`. Under (b) that run refutes criterion 19 unless bytecode writing is off; under (a) it passes. | Opus | taken — criterion 19 counts bytecode under scripts/ and ignored caches as written files | — |

Stage-2 call, 2026-12-15: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1731 files, 8269 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-15

Spec fingerprint: sha256:06462c54ae4ac86c5c7479fb142b4b5768334ea186a6f8f8107216999fb11821

Spec review commit: 229c407401585002b8e6afbdf8239fc50056cb4a

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O2-1 | [AMBIGUITY] | SPEC | spec-review | spec.md criterion 15 and its refutation; Open decisions, last `[DETAIL]`; `scripts/lanes.py` `drive` (lines 529-542) | `drive` reads the records from `jobs.read_all()` in file-name order. If it meets an unreadable record before any match, it returns `stopped` and never tests the later records. Otherwise it returns at the first matching active job and names only that one. Criterion 15 asks for "the ids of every active job of the lane". It also refutes "a job the status command lists as a lane's active job while `lanes.drive` does not skip that lane for it". Reading (a): the per-record test is held equal. That test is: active state, `cwd` resolving to the worktree, `command[1]` named `stage2.py`, `command[3]` the change. The status command lists every matching job, whatever else the directory holds. The parity test can then only probe record sets with one matching job and no unreadable record, because only there does `drive`'s outcome show the test. Reading (b): `drive`'s outcome is held equal. Then the second of two matching jobs must not be listed, because `drive` never skips for it. That contradicts the refutation "shown with fewer ids". Also, while one record is unreadable, no lane lists any job. Input: one corrupt record whose name sorts first, plus one running job J of lane L. Under (a) lane L shows J; under (b) it shows no active job. | Opus | in spec — [DETAIL] O2-1 in the spec's Open decisions | — |
| O2-2 | [AMBIGUITY] | SPEC | spec-review | spec.md criterion 13, second paragraph; Open decisions, `[DETAIL]` on the `origin` remote; `tools/claude-code/night.py` `parse_origin_url` | The spec does not say which origin URLs "name a GitHub repository". Reading (a): only host `github.com` counts. An SSH host alias (`git@github-work:owner/repo.git`) or a GitHub Enterprise host makes the github section not read. Reading (b): any URL that parses to host, owner and name counts, as `parse_origin_url` accepts any host, and the query goes to that host. A GitHub Enterprise origin is then read, and an alias reaches `gh` and fails under criterion 14. The spec also does not say how the URL is read: the raw `remote.origin.url` value and `git remote get-url origin` differ when a `url.<base>.insteadOf` rule rewrites it. Both count as "read from that checkout's Git configuration". Input: origin `https://ghe.example.com/owner/repo.git`. Under (a) the section is not read; under (b) it is read from that host. | Opus | in spec — [DETAIL] O2-2 in the spec's Open decisions | — |
| O2-3 | [AMBIGUITY] | SPEC | base | spec.md criterion 13 ("the open pull requests"); criterion 20 | The head and the merge queue are explicitly those of `main`. For the pull requests, the spec does not say whether that means all open pull requests or only those whose base is `main`. Reading (a): every open pull request, whatever its base. Reading (b): only pull requests whose base is `main`, the branch the head and the queue describe. Input: an open pull request whose base is another feature branch, such as a stacked slice. Under (a) it is listed with its merge state and check rollup; under (b) it is missing from the document and the text. Criterion 13's refutation ("missing when the stand-in `gh` reports it") follows whatever query is built, so it settles nothing. | Opus | in spec — [DETAIL] O2-3 in the spec's Open decisions | — |
| O2-4 | [AMBIGUITY] | SPEC | base | spec.md criteria 3, 4 and 7; Terms "Unreadable job" ("never silently left out") | Criteria 3, 4 and 7 count only active jobs. An unreadable record has no state, so nothing says what `wait` without a job id does with one, even though it may hide a running job. Reading (a): an unreadable record is not active and is ignored. With only a corrupt record present, criterion 4 applies: one "no job is active" line, exit 2, and the record is not mentioned. Reading (b): the Term's "never silently left out" also binds `wait`. Then the no-active line and criterion 7's timeout lines name each unreadable record. A refusal is a third option: `lanes.drive` stops when it meets an unreadable record. Input: the jobs directory holds one corrupt record and nothing else. Under (a) the call prints only that no job is active; under (b) it names the corrupt record. | Opus | in spec — [DETAIL] O2-4 in the spec's Open decisions | — |
| O2-5 | MINOR | SPEC | base | spec.md criterion 7 and its refutation; criterion 1's refutation | Criterion 7 cannot go red for a timeout reported too early. Its refutations are: blocking past the timeout by more than 5 seconds, an exit other than 3, and a missing still-active line. Take `wait --timeout 60 ID` on a job that runs for ten minutes. An implementation that prints the still-active line and exits 3 after one second passes all three. Criterion 1's "a call that returns while the job is still active" cannot catch it either, because every timeout is such a return. | Opus | in spec — [DETAIL] O2-5 in the spec's Open decisions | — |
| O2-6 | MINOR | SPEC | base | spec.md criterion 13; decisions.md, third `[DETAIL]` (the schema uses only the engine's types); `scripts/next_step.py` `_type_ok` | The schema engine supports only integer, string, array and object, and raises `InvalidNextStep` on any other type, `boolean` included. Criterion 13 puts each pull request's draft flag, a boolean on GitHub, into the document that `--json` hands to programs. The spec settles the null cases (`none` for a missing rollup, an empty queue) but not this boolean. The builder has to invent its form: a string value, a key present only on drafts, or an untyped `enum`. Each choice gives a program reading `--json` a different field for a pull request that is not a draft. | Opus | in spec — [DETAIL] O2-6 in the spec's Open decisions | — |
| O2-7 | MINOR | SPEC | base | spec.md criteria 13 and 20; Open decisions, `[DETAIL]` on 100 pull requests and queue entries | With more than 100 open pull requests or queue entries, the builder has to decide two things. First, which 100 are kept. The spec names no order for the query, so the connection's default order decides whether the newest pull requests (the ones a night run opens) are dropped. Second, whether the text shows the reported total. Criterion 20 lists the header and the row lines but not the "more than 100" note that criterion 13 puts in the document. Input: a stand-in answer with 150 open pull requests. The default text may then print 100 lines with no sign that 50 are missing. | Opus | in spec — [DETAIL] O2-7 in the spec's Open decisions | — |

Stage-2 call, 2026-12-15: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1731 files, 8270 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +5 -1
> - `plans/changes/night-status/plan.md` +9 -9
> - `scripts/ci_gates.py` +1 -1
> - `scripts/jobs.py` +144 -3
> - `scripts/kit/manifest.yaml` +1 -1
> - `tests/test_jobs.py` +252 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_jobs.py:1124:47: ARG001 Unused function argument: `state`
>      |
> 1124 | def test_wait_blocks_until_the_named_job_ends(state: Path, monkeypatch, capsys) -> None:
>      |                                               ^^^^^ ARG001
> 1125 |     """Fault: wait returns while the job runs, omits the state or the recorded exit (`signal 15` included), or
> 1126 |     reports a job lost whose record shows it finished (criterion 1)."""
>      |
>
> tests/test_jobs.py:1153:47: ARG001 Unused function argument: `state`
>      |
> 1153 | def test_wait_on_an_ended_job_reports_at_once(state: Path, capsys) -> None:
>      |                                               ^^^^^ ARG001
> 1154 |     """Fault: wait blocks on a finished job or prints another report than the one for a job that ends
> 1155 |     during the call (criterion 2)."""
>      |
>
> tests/test_jobs.py:1166:55: ARG001 Unused function argument: `state`
>      |
> 1166 | def test_wait_without_id_reports_the_first_job_to_end(state: Path, monkeypatch, capsys) -> None:
>      |                                                       ^^^^^ ARG001
> 1167 |     """Fault: wait returns when a job started after the call ends, waits for every active job, or among two jobs
> 1168 |     found ended in one reading reports the later one (criterion 3)."""
>      |
>
> tests/test_jobs.py:1205:52: ARG001 Unused function argument: `state`
>      |
> 1205 | def test_wait_without_id_and_no_active_job_refuses(state: Path, capsys) -> None:
>      |                                                    ^^^^^ ARG001
> 1206 |     """Fault: wait without an id blocks or exits other than 2 when no job is active (criterion 4)."""
> 1207 |     code, out, err = call_wait(capsys)
>      |
>
> tests/test_jobs.py:1239:45: ARG001 Unused function argument: `state`
>      |
> 1239 | def test_wait_exit_follows_the_reported_job(state: Path, capsys) -> None:
>      |                                             ^^^^^ ARG001
> 1240 |     """Fault: exit 0 for a job that finished with exit 1 (or a signal, failed start, lost), or exit 1 for a
> 1241 |     job that finished with exit 0 (criterion 6)."""
>      |
>
> tests/test_jobs.py:1259:50: ARG001 Unused function argument: `state`
>      |
> 1259 | def test_wait_timeout_exits_3_while_the_job_runs(state: Path, capsys) -> None:
>      |                                                  ^^^^^ ARG001
> 1260 |     """Fault: wait blocks past the timeout, comes back earlier than the given seconds, exits other than 3 or
> 1261 |     names only one of two awaited jobs (criterion 7)."""
>      |
>
> Found 6 errors.
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/night-status/attempt-1-20261215T184639538010Z-06ddf647.md
> ```

Stage-2 call, 2026-12-15: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1731 files, 8270 commits, 12 rules.

Stage-2 call, 2026-12-15: implement · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason The Codex subscription ended on 2026-12-15, and the change routes-without-codex (bead coding-harness-363r.7) removes the Codex fallback; Sonnet 5.5 only, by the orchestrating session's decision · leak check clean over 1731 files, 8273 commits, 12 rules.

Stage-2 call, 2026-12-15: implement · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason The Codex subscription ended on 2026-12-15, and the change routes-without-codex (bead coding-harness-363r.7) removes the Codex fallback; Sonnet 5.5 only, by the orchestrating session's decision · leak check clean over 1731 files, 8275 commits, 12 rules.

> Attempt 1 (stage-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_jobs.py::test_wait_blocks_until_the_named_job_ends` (not yet written)
> `tests/test_jobs.py::test_wait_exit_follows_the_reported_job` (not yet written)
> `tests/test_jobs.py::test_wait_on_an_ended_job_reports_at_once` (not yet written)
> `tests/test_jobs.py::test_wait_refuses_an_unknown_or_unreadable_job` (not yet written)
> `tests/test_jobs.py::test_wait_reports_a_job_whose_log_is_missing` (not yet written)
> `tests/test_jobs.py::test_wait_timeout_exits_3_while_the_job_runs` (not yet written)
> `tests/test_jobs.py::test_wait_without_id_and_no_active_job_refuses` (not yet written)
> `tests/test_jobs.py::test_wait_without_id_reports_the_first_job_to_end` (not yet written)
> `tests/test_jobs.py::test_wait_writes_nothing` (not yet written)
> `tests/test_status.py::test_a_failed_gh_read_leaves_the_other_sections` (not yet written)
> `tests/test_status.py::test_an_invalid_document_is_not_printed` (not yet written)
> `tests/test_status.py::test_an_invalid_lanes_file_is_not_read` (not yet written)
> `tests/test_status.py::test_github_section_comes_from_one_gh_read` (not yet written)
> `tests/test_status.py::test_jobs_section_lists_active_lost_and_recent_jobs` (not yet written)
> `tests/test_status.py::test_lane_job_rule_matches_lanes_drive` (not yet written)
> `tests/test_status.py::test_lanes_section_shows_order_reason_job_and_next_step` (not yet written)
> `tests/test_status.py::test_night_session_is_read_from_the_newest_lane_watch_log` (not yet written)
> `tests/test_status.py::test_status_writes_nothing` (not yet written)
> `tests/test_status.py::test_text_and_json_come_from_one_valid_collection` (not yet written)
> `tests/test_status.py::test_text_shows_at_most_five_ended_jobs` (not yet written)
> `tests/test_status.py::test_watch_session_is_not_recorded` (not yet written)
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/night-status/attempt-1-20261215T215922634873Z-444cf5d4.md
> ```

Stage-2 call, 2026-12-15: implement · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason The Codex subscription ended on 2026-12-15, and the change routes-without-codex (bead coding-harness-363r.7) removes the Codex fallback; Sonnet 5.5 only, by the orchestrating session's decision · leak check clean over 1731 files, 8279 commits, 12 rules.

> Attempt 1 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +4 -1
> - `plans/changes/night-status/plan.md` +9 -9
> - `scripts/ci_gates.py` +1 -1
> - `scripts/jobs.py` +117 -3
> - `scripts/kit/manifest.yaml` +1 -1
> - `tests/test_jobs.py` +231 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_jobs.py`.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/ci_gates.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 118 lines of this gate left out …]
> ........................................................................ [ 85%]
> ........................................................................ [ 86%]
> ........................................................................ [ 87%]
> ........................................................................ [ 87%]
> ........................................................................ [ 88%]
> ........................................................................ [ 89%]
> ........................................................................ [ 89%]
> ........................................................................ [ 90%]
> ........................................................................ [ 91%]
> ........................................................................ [ 92%]
> ........................................................................ [ 92%]
> ........................................................................ [ 93%]
> ........................................................................ [ 94%]
> ........................................................................ [ 95%]
> ........................................................................ [ 95%]
> ........................................................................ [ 96%]
> ........................................................................ [ 97%]
> ........................................................................ [ 98%]
> ........................................................................ [ 98%]
> ...........................................F............................ [ 99%]
> .............................................                            [100%]
> =================================== FAILURES ===================================
> _____________ test_setup_timeout_stops_and_reports_step_and_limit ______________
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> lane = Lane(main=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-c6p49lko/pytest-of-mikypiky/p...456b51nyzwyfjptgm40000gn/T/verify-run-c6p49lko/pytest-of-mikypiky/pytest-1/popen-gw0/test_setup_timeout_stops_and_r0'))
>
>     def test_setup_timeout_stops_and_reports_step_and_limit(lane: Lane) -> None:
>         started = time.monotonic()
>         proc, worktree = lane.add_worktree(HARNESS_LANE_SETUP_TIMEOUT="2", STUB_MAKE_SLEEP="6")
>         elapsed = time.monotonic() - started
>         assert proc.returncode == 0, proc.stderr
> >       assert elapsed < 6, f"the overdue step ran on for {elapsed:.1f}s"
> E       AssertionError: the overdue step ran on for 9.1s
> E       assert 9.096805916167796 < 6
>
> tests/test_worktree_setup_hook.py:423: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=69601) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:30489: DeprecationWarning: This process (pid=69601) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_worktree_setup_hook.py::test_setup_timeout_stops_and_reports_step_and_limit
> 1 failed, 9747 passed, 17 skipped, 6 warnings in 1055.70s (0:17:35)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 151293 earlier lines left out …]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/night-status/attempt-1-20261215T220248680361Z-0ca4c176.md
> ```

Stage-2 call, 2026-12-15: implement · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason The Codex subscription ended on 2026-12-15, and the change routes-without-codex (bead coding-harness-363r.7) removes the Codex fallback; Sonnet 5.5 only, by the orchestrating session's decision · leak check clean over 1731 files, 8282 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1731 files, 8285 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8286 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1731 files, 8286 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1731 files, 8287 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1731 files, 8288 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1731 files, 8288 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1731 files, 8288 commits, 12 rules.

Loop restarted: 2026-12-16 after round 2 — superseded record night-status@3da9ff51 (rounds 1–2, archived at ${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2-superseded/night-status@b955c3e2@2026-12-16T17-49-32Z/night-status@3da9ff51), audit calls 5 — decisions.md#Q-3: rounds 1 and 2 ran before PR #588 and refused 19 of 19 rows for a missing path:line; the maintainer released a fresh run

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8331 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8332 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8332 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8332 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8332 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8332 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8332 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8332 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8332 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8332 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8332 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8338 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8338 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8339 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8341 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8344 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8344 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8344 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8344 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8344 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8344 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8344 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8344 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8345 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8345 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8345 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8345 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1736 files, 8347 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1736 files, 8347 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8347 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1736 files, 8347 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1736 files, 8348 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1736 files, 8348 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1736 files, 8349 commits, 12 rules.

Stage-2 call, 2026-12-16: repair · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1736 files, 8352 commits, 12 rules.

Runner restoration, 2026-12-16: repair · attempt 1 · route stage-1 — lifecycle fields: plans/changes/night-status/plan.md, plans/changes/night-status/spec.md — unchanged

## Phase 6 — Opus 5.5 reviewer agent, 2026-12-16

Reviewer: Claude Opus 5.5 through Claude Code's read-only `reviewer` agent, started by the orchestrating session in a fresh context without the author's reasoning, in place of the runner's Codex review (the Codex subscription ended on 2026-12-15; until piece 1a of routes-without-codex is merged, phase 6 runs through this agent); it ran no tests. Recorded here by hand by the orchestrating sub-agent from the findings the orchestrating session relayed; the reviewer's F-1 to F-5 are rows P6-1 to P6-5.

What it checked, by reading: slice 1 of the change (criteria 1 to 9, `jobs.py wait`) against `spec.md`, `plan.md` and `decisions.md`, in `scripts/jobs.py`, `tests/test_jobs.py`, the lane driver's use of `effective_state` in `scripts/lanes.py`, and the recorded verification in `plan.md`. It found no BLOCKER and no MAJOR.

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MINOR | MAINT | fix-r1 | scripts/jobs.py:847 | The log check `target.parent != state_dir().resolve()` admits any file in the jobs directory, such as another job's log or a `<id>.env` file holding the caller's environment, so `wait` can print a file that is not the awaited job's log. Remedy: compare with `state_dir().resolve() / f"{job_id}.log"`, pass the job id into `log_end`, and add a sibling-file case to `test_wait_reads_only_its_own_log`. Mechanism: log-check-admits-siblings; Choke point: scripts/jobs.py:847 | opus-5.5-reviewer-agent | fixed — tests/test_jobs.py::test_wait_reads_only_its_own_log |  |
| P6-2 | MINOR | SPEC | fix-r1 | scripts/jobs.py:380, scripts/jobs.py:781, plans/changes/night-status/spec.md:99, scripts/lanes.py:472 | `effective_state` now uses `_unprobed` for every caller (`list`, `report_jobs`, `lanes.drive` and the lane driver's wait loop, which has no deadline), and `_named_path` changed `stop`'s refusal text, against the non-goal that `start`, `list` and `stop` do not change. Remedy (decision of the orchestrating session): keep the non-goal; confine the ps-failure probe to `confirmed_state` as `wait` uses it, restore `effective_state` and `stop`'s refusal text to main's behaviour, keep `test_wait_keeps_waiting_when_ps_fails` green, and add a test that `list` and `effective_state` under a failing ps behave as on main. Mechanism: shared-state-rule-changed-for-one-verb; Choke point: scripts/jobs.py:380 | opus-5.5-reviewer-agent | fixed — tests/test_jobs.py::test_list_and_effective_state_under_a_failing_ps_stay_as_before, tests/test_jobs.py::test_stop_refusal_text_of_a_bad_id_stays_as_before |  |
| P6-3 | MINOR | SPEC | fix-r1 | scripts/jobs.py:916, scripts/jobs.py:924 | Exit 1 when an awaited record turns unreadable and no awaited job is left has no line in the spec. Remedy: one single-line `[DETAIL]` in `spec.md` recording the L5-3 resolution. Mechanism: unspecified-exit-for-mid-wait-loss | opus-5.5-reviewer-agent | fixed — not a test — one single-line [DETAIL] P6-3 in the spec's Open decisions records that wait exits 1 when no awaited record stays readable |  |
| P6-4 | MINOR | MAINT | base | plans/changes/night-status/spec.md:4, plans/changes/night-status/plan.md:5 | `spec.md` and `plan.md` still declare `implementation_status: none` although slice 1 is built. Remedy: set both to `partial` by hand as the last step after the runner's final attempt, regenerate `plans/INDEX.md`, and check `plans_registry.py --check`. Mechanism: lifecycle-field-stale | opus-5.5-reviewer-agent | fixed — not a test — the orchestrator sets implementation_status to partial in spec.md and plan.md by hand after the runner's last attempt |  |
| P6-5 | MINOR | MAINT | base | plans/changes/night-status/plan.md:115 | The full `make verify` ran on `b99226897`, not on the head the pull request will carry. Remedy: after the repair, run the full `make verify` on the final head and record it in `plan.md`. Mechanism: verify-not-on-head | opus-5.5-reviewer-agent | fixed — not a test — the orchestrator runs the full make verify on the final head and records the job and result in plan.md |  |

Reviewed commit: c33038a8c2b89977c0e081f25d360d4919247f9e

Phase 6 verdict: Opus 5.5 reviewer agent, 2026-12-16

Stage-2 call, 2026-12-16: repair · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1741 files, 8359 commits, 12 rules.

Runner restoration, 2026-12-16: repair · attempt 1 · route stage-1 — lifecycle fields: plans/changes/night-status/plan.md, plans/changes/night-status/spec.md — unchanged

## Phase 6 re-check — Opus 5.5 reviewer agent, 2026-12-17

Reviewer: Claude Opus 5.5 through Claude Code's read-only `reviewer` agent, started by the orchestrating session in a fresh context, in place of the runner's Codex re-check (the Codex subscription ended on 2026-12-15); it ran no tests and no git. Recorded here by hand by the orchestrating sub-agent from the result the orchestrating session relayed. The full commit id of the first block's `Reviewed commit:` line was written out in the same edit; that block's short form was not one the readers take.

What it checked, by reading: the five rows P6-1 to P6-5 and the repair diff `c33038a8c..667653b0f`: `scripts/jobs.py:852` and the sibling-log and sibling-env cases for P6-1; `effective_state` as on main, the ps probe only in `confirmed_state` and `stop`'s invalid-id text as on main for P6-2; `spec.md:162` against the code for P6-3; the lifecycle fields for P6-4; the job record and log of verify job 20261216T225145Z-ebd734 (`202a3b1e2`, 9791 passed, 17 skipped, VERIFY GREEN) for P6-5. It did not confirm that the tree stayed clean during that run, nor that commit `667653b0f` alone changes only `plan.md` (its measured range `c33038a8c..667653b0f` spans the repair).

All five rows P6-1 to P6-5 are resolved; it reported no new finding above NIT. Its three NIT notes, and how each is settled by the orchestrating session's decision of 2026-12-17:

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| N-1 | NIT | MAINT | fix-r1 | scripts/jobs.py:801, scripts/jobs.py:789, plans/changes/night-status/decisions.md:135 | `stop` reports an unreadable record through `_no_record`, which collapses whitespace in the error, unlike main's raw `{error}`; reachable only by a corrupt or hand-written record with an unknown multi-line field name; the decisions entry said `stop`'s refusal text returned to main without naming this. | opus-5.5-reviewer-agent | rejected — accepted remainder, no further code repair (orchestrating session, 2026-12-17); named in decisions.md and in the pull request under what could break |  |
| N-2 | NIT | MAINT | fix-r2 | plans/changes/night-status/plan.md:42 | Plan step 2 still names `log_end(path) -> list[str]` and says `wait` reads states through `effective_state`; the code has `log_end(path, job_id)` and `confirmed_state`. | opus-5.5-reviewer-agent | fixed — not a test — orchestrator hand edit e98eaf7f0 of plan.md step 2 | no — not a test |
| N-3 | NIT | MAINT | fix-r2 | scripts/jobs.py:379, scripts/jobs.py:380 | `effective_state` keeps a leftover local `pid` from the first repair; the behaviour is main's. | opus-5.5-reviewer-agent | rejected — accepted remainder, no further code repair (orchestrating session, 2026-12-17); named in decisions.md and in the pull request under what could break |  |

Reviewed commit: 667653b0ffd2cf67a275c811a122ce62a823c16a

The commits after it that record this re-check, the N-2 hand edit and the release of the loop rows touch only files under `plans/`.

Phase 6 verdict: Opus 5.5 reviewer agent, 2026-12-17
