---
title: "Findings — stale-claims"
category: findings
status: draft
implementation_status: none
date: 2026-12-06
created: 2026-12-06
last_reviewed: 2026-12-06
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-3npe
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-06"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — stale-claims

Stage-2 call, 2026-12-06: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1433 files, 6817 commits, 12 rules.

Stage-2 call, 2026-12-06: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1436 files, 6818 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-06

Spec fingerprint: sha256:1fc2e18fd82a4c07c207a05429587974e76b4091c27e5fbe43f9e8a2ee179a92

Spec review commit: 910194b0e358076a0433a7719b7ab5ac053b0c0a

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md AC1 ("associated branch"); scripts/plans_registry.py:230-234, 285-307 | Reading A reuses the existing branch search: a bead's branch is any origin branch that contains a plans/changes artefact with `bead: <id>`. Once a change folder reaches origin/main, origin/main and every branch forked from it after that carry the bead. Their tips are always fresh, so the bead is never reported. A lane whose branch is only local and not yet pushed has no origin branch, so it is reported as branchless straight away. Reading B uses the one branch the lane was created on, recorded by name or by new_change.py, and checks the local or the origin copy. Then every legacy in-progress bead with no recorded branch is reported as branchless. The two readings report different beads from the same tracker. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md AC1 ("no commit for at least seven days"); Open decisions [DETAIL] | The age has several readings. It could be the branch tip's date, which a merge from main or a fork with no commits of its own sets to main's date. Or it could be the date of the last commit not on main. It could be the committer date, which a rebase resets, or the author date. A day could mean 7×24 h or seven calendar dates, and the spec names no time zone. For example, a commit at 2026-11-29 23:00 checked at 2026-12-06 09:00 is stale under calendar dates but not under 168 h. The refutation tests only 6 and 8 days, so no input checks the exactly-seven boundary that the [DETAIL] fixes. | Opus | in spec | — |
| S-3 | MAJOR | SPEC | base | spec.md AC2; docs/WORKFLOW.md:2589-2600 | No code handles a wake. A wake is a fixed order of steps that the orchestrating model follows, and the `lanes.py` the workflow mentions does not exist in scripts/. The spec does not say where the wake reports stale claims. It could be the lane-watch.log summary, which is limited to "exactly one UTC summary line", the run's handover file, or the session output. It also does not say whether the report repeats at every 30-minute wake or appears once per run. Without a named report, no input or state can produce "missing from the wake report for the same data", so AC2 cannot go red. | Opus | in spec | — |
| S-4 | MINOR | SPEC | base | spec.md AC1, AC3 | The spec does not say whether the check fetches origin before it reads branches. Without a fetch, a branch pushed yesterday from another checkout looks old and is falsely reported as stale. With a fetch while offline, it is undefined whether the failed fetch is a "failed branch read" to report or whether the cached refs are used. The spec also does not name the tracker source: the live `bd list` or the bead export that new_change.py reads, which can be out of date or missing in a worktree. | Opus | in spec | — |
| S-5 | [AMBIGUITY] | SPEC | base | spec.md Terms ("Parked lane"), AC4; docs/WORKFLOW.md:2485-2499, 2523, 2593-2594 | The workflow uses "park" for several things: a lane taken off the watch list for a maintainer decision, a pull request parked for the maintainer, a feature or architectural change parked after phase 1, appetite parking, and a denied step. The term "removed from active supervision pending a later resumption" fits all of them. Reading A: only the night routine's lane-off-the-watch-list parking resets the bead. Day lanes abandoned when a session ends, which is the cause the topic names, are then never reset. Reading B: every such park resets the bead. Beads whose pull request waits for the maintainer then go back to open. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md AC4, AC7, Open decisions ("genaue Erkennung wird für die Umsetzung … festgelegt"); docs/WORKFLOW.md:2487-2488 | After parking, the bead is open and looks the same as an open bead nobody has started. First consequence: `tools/bd ready` lists it again. The night run pulls ready beads by priority, so the next lane can restart the bead that was just parked. The spec does not say whether parked beads are held out of the ready list. Second consequence: AC7 has to name parked lanes, and under the recommended option B count them, but the spec leaves the parked marker to be decided during the build. No case can be constructed for "the refusal omits the parked lanes". Third gap: the spec does not say whether the parked bead keeps the assignee that `--claim` set. If it does, ADR 0005 refuses a later claim by another actor without `--force`. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md AC6 ("sole supported entry point"); decisions.md:22-26; docs/WORKFLOW.md:819-824; scripts/new_change.py:270-271 | Reading A follows decisions.md ("only scripts/new_change.py sets in_progress"): every in_progress write goes through new_change.py. The §3 item 5 claim `tools/bd update <id> --claim --actor <session>` then has to go. A parked lane can never be set in progress again, because new_change.py refuses a folder that already exists. Reading B: the rule applies only to new lanes. §3 claims and resumed lanes then still set in_progress elsewhere, outside the limit in AC7. Neither the spec nor the criteria say how a parked lane resumes or whether resuming counts against the limit. | Opus | in spec | — |
| S-8 | MAJOR | SPEC | base | spec.md AC6; scripts/new_change.py:18-23, 185-208 | Today new_change.py creates no branch or worktree and does not write the tracker. It requires the current tree to be on some branch already. It also avoids `bd` on purpose, because CI has no `bd`. The spec does not say whether it should create a branch in the current worktree, create a new worktree (the spec defines a lane as a worktree), or claim the branch it is already on. It is also silent on the branch name, the claim actor, whether `tools/bd dolt push` runs, and how the script behaves in CI or tests without `bd`. The refutation covers a claim left without branch and folder. It does not cover a branch and folder left without a claim when the tracker write fails after them. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | base | spec.md AC7 ("applicable work-in-progress limit"); decisions.md:31, 41; docs/WORKFLOW.md:2488 | decisions.md defines the limit as "the configured lane count plus as many parked lanes". Reading A: one combined cap of 2N on in-progress plus parked beads. With no parked lanes, 2N lanes may then run, twice the configured count. Reading B: two caps, N in progress and N parked. The (N+1)th in-progress lane is then refused even with no parked lane. The spec states neither formula. It also does not say where N is configured, what its value is, or who changes it. The night routine runs two lanes, the topic says three, and Q-1 says the number may be more than 3 at times. So no input can be constructed for "ordinary creation proceeds at the limit". The spec's own open A/B [DECISION] does not settle this. | Opus | in spec | — |
| S-10 | MAJOR | SPEC | base | spec.md AC7, Protected areas, Non-goals; Problem bullet 1 | The spec does not say which in-progress beads count against the limit. It could be every in-progress bead in the tracker, including other sessions' and humans' claims and the 29 legacy claims. Or it could be only lanes created through new_change.py. Under the first reading, with 29 beads in progress on 2026-12-06, new_change.py would refuse every new lane from the merge on. The protected areas forbid rewriting tracker data during implementation, and the non-goals forbid parking on age alone. The spec names no transition step. | Opus | in spec | — |
| S-11 | [AMBIGUITY] | SPEC | base | spec.md AC8 ("oldest lane", "on the bead", "visibly") | "Oldest" could mean the earliest lane creation or claim, the oldest bead, or the branch whose last commit is oldest. Each picks a different lane to park. "Records its reason on the bead" could mean the new lane's bead or the parked lane's bead. "Visibly" does not say where: a tracker note, the handover, or the command output. | Opus | in spec | — |
| S-12 | MAJOR | SPEC | base | spec.md AC4, AC8, Non-goals bullet 3; docs/adr/0005-workers-claim-their-own-bead.md:88-92; docs/WORKFLOW.md:821-823 | The spec does not say how the maintainer's explicit order reaches new_change.py in a form a script can check. If any session can pass a flag, a script cannot tell an exception made without the order from one made with it, so that part of AC8 cannot go red. Parking the oldest lane (AC8), and parking by the night orchestrator (AC4), writes to a bead another actor has claimed. ADR 0005 has every worker write carry `--if-assignee`, which refuses such writes, and house rule 4 limits a non-first session to its own bead. The spec does not say who performs this write, what happens when the write is refused, or whether the oldest lane may be one a live session is still working in. | Opus | in spec | — |
| S-13 | [AMBIGUITY] | SPEC | base | spec.md AC5 ("a handover"); tools/claude-code/hooks/handover.sh:174, 321-322; tools/claude-code/skills/handover/SKILL.md:38-39; docs/WORKFLOW.md:2545-2549 | Reading A is the session handover, the hook and the skill. It already runs `bd list --status in_progress` and lists every bead as title and ID, so AC5 holds before any change and the code cannot make it go red. Reading B is the night run's handover file under docs/journal/handover/, which the orchestrating model writes. Under that reading AC5 is an instruction change that can only be tested as document text. | Opus | in spec | — |

Stage-2 call, 2026-12-06: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1436 files, 6820 commits, 12 rules.

Stage-2 call, 2026-12-06: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1436 files, 6821 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-06

Spec fingerprint: sha256:5efcbd822d7e31750d27b7dbf0951ae481712448a87ab8a51e5072cf4f434fba

Spec review commit: 49678b601db9f61379f0b8debd10052bb37a0b2b

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-14 | [AMBIGUITY] | SPEC | base | spec.md Terms ("Parked lane", "N"), AC11, AC12 | The Terms define "parked" in two ways. "Parked lane" is an in-progress bead whose lane has no running job and which the orchestrator stops working. Under "N", parked lanes are open beads labelled `parked`. Reading A follows the label. AC12's refusal then lists open `parked` beads, which are lanes to resume instead. The 2N cap counts in-progress beads plus open `parked` beads. Reading B follows the first term. AC12 then lists idle in-progress beads, which are lanes that could be parked to make room. "In-progress plus parked" then counts in-progress beads only, because parked lanes are a subset of them. The same tracker gives different refusal lists and different totals under the two readings. | Opus | in spec | — |
| S-15 | [AMBIGUITY] | SPEC | base | spec.md Terms ("Age"), AC1, AC3, AC4 | The recorded `feat/<name>` branch may not exist on origin. Either the lane has not pushed yet, or the branch was deleted after a merge. The spec does not say whether new_change.py pushes the branch. Reading A: a missing branch has "no such commit", so the age runs from the time the bead entered in progress. The bead is flagged only after 168 h. Reading B: the branch data "cannot be read", so AC4 applies. The check then reports a failure, not a result, for every lane that has not pushed yet. A further open point: does a local `refs/heads/feat/<name>` count when origin has none? AC3's fetch suggests only origin refs count. | Opus | in spec | — |
| S-16 | MAJOR | SPEC | base | spec.md Terms ("Age": "since the bead entered in progress"), AC1, AC7, AC14; research.md "What is unclear" | The spec names no source for the time a bead entered in progress. research.md found no such field: the export strips `heartbeat_at` and `lease_expires_at`, and no script reads `updated_at`. The implementer has to pick one, and each choice behaves differently. bd's `updated_at` moves with every note or handover comment, so a stale claim that got a comment looks fresh. The events journal is unverified. A time that new_change.py writes into a note would not exist for older claims. Branchless beads have no age either, so AC7 cannot show their age and AC14 cannot place them in the oldest-first order. Without a source, no fixture can produce "a bead with no own commits, 168 h in progress". | Opus | in spec | — |
| S-17 | [AMBIGUITY] | SPEC | base | spec.md AC2 ("maintainer status"); docs/WORKFLOW.md:2546-2549, 2589-2600 | "Maintainer status" appears nowhere in the workflow. A wake writes two things: exactly one UTC summary line in `lane-watch.log`, and the run's handover file under docs/journal/handover/. Reading A: the stale claims go into the run's handover file, which is a committed record updated at each wake. Reading B: they go into the session's message to the maintainer at each wake, which is not kept anywhere. Under either reading, a wake is a step order that the orchestrating model follows, and `lanes.py` does not exist. So "the wake omits a stale claim" can only happen in a live night run. Unless AC2 is read as a check on the WORKFLOW text, no test input makes it go red. | Opus | in spec | — |
| S-18 | MAJOR | SPEC | base | spec.md Terms ("Parked lane"), AC5; docs/WORKFLOW.md:2593-2596 | AC5 is conditional: "When an authorised writer parks a lane". No criterion requires that a lane the orchestrator stops working actually gets parked. That covers the end of a session, a night lane taken off the watch list for a maintainer question, and a denied step. The spec also names no command or step for an ordinary park. new_change.py only resumes, and it parks only as part of an exception. If neither the WORKFLOW nor the handover skill ever tells anyone to park, AC5 still holds, and the cause the topic names (claims left behind when a session ends) stays untouched. The implementer must invent both the mechanism and the place in the session-end and wake procedures where it is called. | Opus | in spec | — |
| S-19 | [AMBIGUITY] | SPEC | base | spec.md AC14 ("oldest eligible lane"), AC15 ("the oldest lane still has a running job") | "Eligible" is not defined. Example: lane L1 is the oldest and has a running job; lane L2 is idle. Reading A: eligibility excludes lanes with a running job and lanes the invoker may not write. The exception then parks L2 and starts the new lane, and AC15's second clause can never fire. Reading B: every in-progress lane is eligible. L1 is the oldest, AC15 applies, and the exception refuses to start the new lane. The same state starts the lane under A and refuses it under B. | Opus | in spec | — |
| S-20 | MAJOR | SPEC | base | spec.md AC15, Terms ("Parked lane"); scripts/jobs.py:358-367; docs/WORKFLOW.md:2600-2606 | The spec does not say how new_change.py tells that a lane "has a running job". A jobs.py record holds only its command and its working directory, with no lane or bead. Busy markers exist only in a night run's state directory. A day session working in a worktree leaves neither. The implementer must invent the test. The obvious one, a jobs.py record whose working directory is the worktree, treats a lane with a live interactive session as idle, and the exception then parks it under that session. Until the term is defined, no input can be built for "a new claim despite a running job". | Opus | in spec | — |
| S-21 | MAJOR | SPEC | base | spec.md AC5, AC9, AC13, Non-goals bullet 3, Open decisions; AGENTS.md:55-62; docs/adr/0005-workers-claim-their-own-bead.md:88-92 | Under house rule 4, a non-first writing session writes exactly two things: its claim and its handover comment. The non-goals keep that rule. Yet the spec has new_change.py write more: a `branch:` note, removal of the `parked` label on resume, the reason on two beads, and a parking write on another bead. The spec does not say what the script does in a non-first session. It could write anyway. It could skip the note, and the new bead is then reported as "no branch recorded" at once. Or it could refuse. The spec also does not say how the script learns whether it is the first session; the rule is "stated, not enforced". bd refuses only on an `--if-assignee` mismatch, and the spec does not name the claim actor. AC15 covers only a write that is refused, so an unauthorised parking that bd accepts turns no criterion red. | Opus | in spec | — |
| S-22 | MAJOR | SPEC | base | spec.md Terms ("N"), AC11; decisions.md Q-1; AGENTS.md:59; docs/WORKFLOW.md:2488 | The spec does not say where N is configured, what its default is, or how it is raised "at times" (decisions.md Q-1). Several numbers already exist: `writing_sessions_per_repository` (default 2, ADR 0006), the night rules' two hard-coded lanes, and the topic's "at most 3". With three beads in progress, a start is refused when N=2 and accepted when N=3. AC11's refutation needs a concrete N, and the implementer has to invent both its home and its value. | Opus | in spec | — |
| S-23 | MAJOR | SPEC | base | spec.md AC10, AC6, AC11, AC12; scripts/new_change.py:236-243 | Without bd, AC10 skips the tracker write, but the spec does not say what happens to the limit and to resume. Today new_change.py reads the bead export, which can be missing in a worktree or behind the live tracker. The limit could be counted from that export, or skipped with a notice. `--resume` could proceed and leave the `parked` label in place, which turns AC6 red, or it could refuse. The spec also does not say whether the stale check and the limit read the live `bd list` or the export. That choice decides whether a claim made minutes ago counts. | Opus | in spec | — |
| S-24 | MINOR | SPEC | base | spec.md AC9; scripts/new_change.py:268-274 | Suppose the claim fails after the worktree, the `feat/<name>` branch and the change folder exist. AC9 allows two outcomes: remove them, or leave them and report the failure. The spec does not choose. If they are left, a rerun runs into the existing worktree path, branch and folder, and the spec gives no way to retry. | Opus | in spec | — |
| S-25 | MINOR | SPEC | base | spec.md AC13, AC14 | Three cases are open. First, `--over-limit` is given when no limit blocks. AC14 reads as parking a lane anyway, and the spec does not say whether the flag is refused, ignored or obeyed. Second, only the 2N cap blocks and fewer than N beads are in progress. Parking the oldest lane does not lower the in-progress-plus-parked total, so the exception parks a lane and still ends at 2N+1. Third, after parking, the bead is open and drops out of the handover's in-progress list. The spec does not say from which record the handover reads the exception, or for how long it keeps showing it. | Opus | in spec | — |

Stage-2 call, 2026-12-06: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1436 files, 6822 commits, 12 rules.

Stage-2 call, 2026-12-07: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1436 files, 6823 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-07

Spec fingerprint: sha256:d84d685de53faa5b1fde261cdd6512bf3e28a274f155e123f6c102a5950eef20

Spec review commit: c3d90f975166980c0dfb7b724a3633b8520aae1f

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-26 | [AMBIGUITY] | SPEC | base | spec.md:50 (AC6), spec.md:79 (AC20); AGENTS.md:55-59 | A non-first writing session resumes a parked bead. AC20 refuses only parking and over-limit, so resume is allowed, but it limits the tracker write to the session's own claim and one note with the branch and time. AC6 requires the `parked` label to be removed. Reading A: removing the label counts as part of the claim. The session removes it, and AC20's "writes other tracker data" sees a third write. Reading B: the write limit wins. The label stays on a bead that is now in progress, and AC6 goes red. The same resume leaves a different tracker state under each reading, and one of the two criteria fails under either. | Opus | in spec | — |
| S-27 | [AMBIGUITY] | SPEC | base | spec.md:35 (Terms "Age"), spec.md:77 (AC19), spec.md:50 (AC6), spec.md:66 (AC14) | AC19 has every claim write a note with `in_progress_since`, and resume is a claim. A bead that is parked and later resumed therefore carries two such lines, but the Age term reads "the claim note". Example: a lane with no commit of its own is resumed after three weeks. Reading A: the first time counts. The lane is stale the moment it resumes and is the oldest eligible lane, so the next exception parks it (AC14). Reading B: the latest time counts, the resume restarts the clock, and the lane is fresh. A related consequence holds under both readings: a branch with commits of its own takes its age from the commit date. A lane resumed after three weeks whose last commit is three weeks old is therefore flagged stale at once and is first in line for parking. | Opus | in spec | — |
| S-28 | MAJOR | SPEC | base | spec.md:36 (Terms "eligible … writable by the invoker"), spec.md:79 (AC20), spec.md:66-68 (AC14, AC15); AGENTS.md:60-61; tools/claude-code/hooks/beads-start.sh:11-19, 74; docs/adr/0005-workers-claim-their-own-bead.md:88-92 | The spec does not say how `new_change.py` decides that its invoker is a non-first writing session, or that a bead is "writable by the invoker". It also does not name the actor the claim is written under. House rule 4 is stated, not enforced. The only existing test is in beads-start.sh: it reads the session id from the hook input and counts any other live session in a sibling worktree as "not the writer", which is a different rule from "started first". The two natural ways to fill this in behave differently. (a) "Writable" means the assignee is the invoker's actor. Claims carry `--actor <session>`, so a lane claimed in an earlier session is never eligible and AC14 parks nothing. The spec does not say whether an exception with no eligible lane is refused: AC15 names only a refused park, or a running job on every lane. (b) "Writable" means the invoker is the first writer. The exception then parks beads held by other actors, which ADR 0005 refuses without `--force`. Until the test is named, no fixture can be built for "a non-first session parks". | Opus | in spec | — |
| S-29 | MAJOR | SPEC | base | spec.md:34 (Terms "Parked lane"), spec.md:71 (AC16), spec.md:79 (AC20), spec.md:29 (Problem), spec.md:92 (Non-goals) | A non-first writing session ends with its lane idle. AC16 has its session-end procedure call `--park`, and AC20 refuses that call. The first writer parks only lanes it stops working in its own session, and the Non-goals do not allow parking on age alone. No criterion or procedure names who parks this lane afterwards, or how the ending session asks for it. The claim stays in progress indefinitely and counts against N; only the stale check flags it, after 168 hours. That is the cause the Problem names. The implementer has to invent who parks the lane, and when. | Opus | in spec | — |
| S-30 | MAJOR | SPEC | base | spec.md:33 (Terms "Lane"), spec.md:48-50 (AC5, AC6), spec.md:58 (AC10), spec.md:83 (AC22); decisions.md S-1 | `--park <bead>` and `--resume <bead>` take only a bead id. The spec does not say what either does when the bead has no `branch:` note. Three cases produce such a bead: a legacy claim, a claim skipped because the tracker was unavailable (AC10), and a claim that failed after the worktree, branch and folder already existed (AC22). AC22 still expects `--resume` to retry the claim. When parking such a bead, AC5 requires a note that names the branch, and S-1 rules out the origin branch search. Parking therefore has three outcomes: it refuses, guesses a branch, or writes a note without one, which turns AC5 red. A refusal under AC15 blocks every exception whose oldest eligible lane is a legacy claim. `--resume` has no change name from which to derive `feat/<name>`, the worktree or the folder. AC6's "existing recorded branch" does not exist in these cases. | Opus | in spec | — |
| S-31 | MINOR | SPEC | base | spec.md:73 (AC17), spec.md:56 (AC9), spec.md:83 (AC22) | The spec does not say whether `new_change.py` commits the new change folder and the re-rendered index before the immediate push, or pushes a branch identical to `origin/main` with the folder left uncommitted in the worktree. With a commit, the lane has a commit of its own from the start, its age counts from that commit, and `new_change.py` takes on making commits. Without one, an empty branch reaches origin and the folder stays local. The spec also says nothing about a failed push: whether the claim still goes ahead, whether the worktree, branch and folder stay, and whether `--resume` retries the push. AC22 covers only a failed claim. | Opus | in spec | — |
| S-32 | MINOR | SPEC | base | spec.md:66 (AC14), spec.md:52 (AC7), spec.md:64 (AC13), spec.md:77 (AC19); tools/claude-code/hooks/handover.sh:174 | The spec does not say where the session handover finds an exception and a parking. A parked bead is open, so it drops out of AC7's in-progress list. The reason is a free-text note, and AC19 fixes a form only for the branch and time lines, so the handover hook would have to recognise an exception note that has no defined form. The spec also does not say how long the exception is shown: only in the handover of the session that used it, or in every handover while the new bead stays in progress. AC14's refutation, "the handover omits the exception", names no particular handover, so no test can tell which one has to show it. | Opus | in spec | — |
| S-33 | MINOR | SPEC | base | spec.md:46 (AC4), spec.md:81 (AC21), spec.md:40 (AC1) | AC21 says what the limit and resume do without `tools/bd`, but not what the stale check does. Two behaviours fit the text. The check falls back to the bead export with the lag notice, or it reports a tracker read failure under AC4. The same state then gives either a list of stale claims or a failure line at session start. The spec also does not say whether the check reads the live tracker or the export when `bd` is present. That decides whether a claim made minutes earlier, and its claim note, are visible to the check. | Opus | in spec | — |
| S-34 | [AMBIGUITY] | SPEC | base | spec.md:75 (AC18), spec.md:40 (AC1), spec.md:42 (AC2), spec.md:52 (AC7) | Example: a recorded branch is missing on origin, and its `in_progress_since` is less than 168 hours old. Reading A: "missing on origin" is one of the stale claims. The `lane-watch.log` summary counts it, and the handover marks it stale. Reading B: it is a separate report next to the stale list. The bead becomes stale only when its fallback age reaches 168 hours, so the handover shows it unmarked and the summary count leaves it out. AC2's refutation, "count differs from the shared check", then compares different numbers depending on the reading. | Opus | in spec | — |

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1436 files, 6899 commits, 12 rules.

Stage-2 call, 2026-12-07: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1436 files, 6908 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1440 files, 6918 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1440 files, 6918 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1440 files, 6918 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1440 files, 6918 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1440 files, 6918 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1440 files, 6918 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1440 files, 6918 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1440 files, 6919 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1440 files, 6919 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1440 files, 6919 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1440 files, 6919 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1440 files, 6919 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1440 files, 6920 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1440 files, 6920 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1440 files, 6921 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1440 files, 6922 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1440 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1440 files, 6923 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-08

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L1-9 — `docs/adr/0005-workers-claim-their-own-bead.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L1-9 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/stale-claims@2bd067b3/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1440 files, 6975 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/stale-claims/plan.md, plans/changes/stale-claims/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/stale-claims/attempt-1-20261208T110936914745Z-0097346b.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1440 files, 6977 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/stale-claims/plan.md, plans/changes/stale-claims/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/stale-claims/attempt-2-20261208T110936914745Z-0097346b.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1440 files, 6978 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +27 -5
> - `harness-limits.yaml` +2 -1
> - `plans/changes/stale-claims/research.md` +2 -9
> - `scripts/bead_render.py` +28 -2
> - `scripts/ci_gates.py` +3 -2
> - `scripts/kit/manifest.yaml` +2 -2
> - `scripts/new_change.py` +141 -63
> - `scripts/render_beads_export.py` +7 -4
> - `scripts/stale_claims.py` +72 -57
> - `tests/test_handover_entry.py` +58 -15
> - `tests/test_kit.py` +15 -4
> - `tests/test_new_change_claims.py` +13 -6
> - `tests/test_stage2.py` +4 -4
> - `tests/test_stale_claims.py` +4 -5
> - `tests/test_stale_claims_repairs.py` +396 -0
> - `tests/test_workflow_entry.py` +3 -1
> - `tools/claude-code/README.md` +6 -0
> - `tools/claude-code/hooks/beads-start.sh` +21 -0
> - `tools/claude-code/hooks/handover.sh` +28 -0
> - `tools/claude-code/skills/handover/SKILL.md` +12 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/stale-claims/plan.md, plans/changes/stale-claims/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `tests/test_handover_entry.py`, `tests/test_stale_claims_repairs.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ........................................F............................... [ 84%]
> .............                                                            [100%]
> =================================== FAILURES ===================================
> ______ test_the_tracker_is_read_through_the_one_access_point[preset-read] ______
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5766/popen-gw4/test_the_tracker_is_read_throu0')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x1094e5a30>
> case = 'preset-read'
>
>     @pytest.mark.parametrize("case", ["preset-read", "preset-opens-a-lane", "copy-is-not-read", "registry-same-render"])
>     def test_the_tracker_is_read_through_the_one_access_point(
>         tmp_path: Path, monkeypatch: pytest.MonkeyPatch, case: str
>     ) -> None:
>         world = make_world(tmp_path, monkeypatch, bd=False)
>         if case == "preset-read":
>             world.bead(OLD, "in_progress")
>             report = stale_claims.assess(world.repo)
> >           assert not report.errors and [c.bead for c in report.claims] == [OLD], report.errors
> E           AssertionError: ['age not read: coding-harness-old1 has neither a claim time nor updated_at']
> E           assert (not ['age not read: coding-harness-old1 has neither a claim time nor updated_at'])
> E            +  where ['age not read: coding-harness-old1 has neither a claim time nor updated_at'] = Report(claims=[Claim(bead='coding-harness-old1', title='title of coding-harness-old1', assignee='', branch=None, age=N...ay lag behind the live tracker'], errors=['age not read: coding-harness-old1 has neither a claim time nor updated_at']).errors
>
> tests/test_stale_claims_repairs.py:62: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_stale_claims_repairs.py::test_the_tracker_is_read_through_the_one_access_point[preset-read]
> 1 failed, 84 passed in 11.87s
>
> Standard error, last lines:
> Exception ignored in atexit callback: <function cleanup_numbered_dir at 0x107ece660>
> Traceback (most recent call last):
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 372, in cleanup_numbered_dir
>     try_cleanup(path, consider_lock_dead_if_created_before)
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 341, in try_cleanup
>     maybe_delete_a_numbered_dir(path)
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 293, in maybe_delete_a_numbered_dir
>     rm_rf(garbage)
>   File "<repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 168, in rm_rf
>     shutil.rmtree(str(path), onexc=onerror)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 759, in rmtree
>     _rmtree_safe_fd(stack, onexc)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 674, in _rmtree_safe_fd
>     topfd = os.open(name, os.O_RDONLY | os.O_NONBLOCK, dir_fd=dirfd)
>             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "<repo>/tests/stand_in_log_guard.py", line 134, in os_open
>     check(path, "os.open")
>   File "<repo>/tests/stand_in_log_guard.py", line 119, in check
>     raise RawStandInLogAccess(message)
> stand_in_log_guard.RawStandInLogAccess: raw os.open of the declared stand-in counter calls.jsonl.counts.json at <repo>/.venv/lib/python3.12/site-packages/_pytest/pathlib.py:168: use atomic_test_log.append_counted
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/stale-claims/attempt-3-20261208T110936914745Z-0097346b.md
> ```
