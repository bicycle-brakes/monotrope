---
title: "Decisions — implement-stop-report"
status: accepted
implementation_status: done
date: 2026-12-09
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-b46l
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-09", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# implement-stop-report — Decisions

Class: bounded (one counted interview record or a reasoned skip owed; one
answered below).

## Q-1 · What the run does after an implement attempt ends with a stop report

context: |
  Topic: what the runner does when a model ends an implement attempt on
  purpose, without a change, and writes a stop report — what it expected,
  what it found and what it proposes (bead coding-harness-b46l).
  Intention: the exploration is done and the draft needs this answer; the
  bead was parked for it on 2026-12-09.
  Today: the runner throws the report away, records only "no work done" and
  tries the next model of the route. Measured four times: twice on the first
  model-registry slice (bead coding-harness-wq1m, 2026-12-07 and 2026-12-08),
  where Sonnet and then Codex both stopped correctly because the
  maintainer-held model-registry.yaml lacked entries the plan promised, and
  twice on the second slice (bead coding-harness-psfl, 2026-12-09), where
  three older tests were red. The top-priority lane stood for most of a day
  twice, and the orchestrator needed a throwaway worktree to read one report.
  Repository change: in both options the report is saved in the same place
  as a repair attempt's answer, its first lines are quoted in findings.md,
  and a stop report is told apart from a failed call. Option A — the run
  ends at once as "stopped", with its own exit code, and no second model is
  tried; downside: when a model stops without a good reason, the run has to
  be started again by hand. Option B — the attempt still counts as failed
  and the next route runs as today; downside: with a real obstacle every
  model of the route meets the same obstacle, which costs time and budget.
  Architecture change: with A the implement verb gets a third outcome,
  "stopped", beside success and failure; with B none.
  Question: A or B? Recommended: A.
asked: 2026-12-09, bead note of 14:32 UTC and the directing conversation
answer: A
answered_by: maintainer
status: answered

In the context of implement attempts that end with a complete stop report
and no change, facing the choice between ending the run as "stopped" and
letting the next model of the route try as today, we decided that the run
ends at once as "stopped", with its own exit code, the report saved beside
the repair answers and its first lines quoted in findings.md, and that no
second model is tried, to achieve that a real obstacle reaches the maintainer
after one attempt and with its reason, accepting that a run a model stopped
without a good reason has to be started again by hand. — 2026-12-09

## Q-2 · Where a stop report's label counts and where a field ends (finding S-1)

context: |
  Topic: when an implement answer counts as a complete stop report (spec
  review round 1, finding S-1, an [AMBIGUITY] row).
  Reading A — a label counts only at the start of a line, spelled as
  prompts/04-implement.md prints it (`expected:`); each field runs to the
  next label and `proposal:` runs to the end of the answer; downside: an
  answer written `**Expected:** …` is not a report and goes to the retry,
  and a closing `Resume:` line is quoted as proposal content.
  Reading B — a label counts wherever it appears, in any case or Markdown
  form, and a field ends at a blank line; downside: prose such as "the test
  expected: 3, found: 2" can pass as a report and end the run as stopped.
  Counter-argument to A: models often write labels bold or as list items,
  so real stop reports are lost and the retry runs against a plan that no
  longer holds.
  Question: A or B? Recommended: A.
asked: 2026-12-09, the directing conversation
answer: A
answered_by: maintainer
status: answered

In the context of telling a stop report from other implement answers,
facing the choice between a strict line-start reading of the four labels
and a loose reading in any spelling, we decided that a label counts only at
the start of a line, spelled as the prompt prints it, that each field runs
to the next label and `proposal:` to the end of the answer, to achieve that
no prose is mistaken for a report and ends a run, accepting that a report
with labels in another form costs one retry. — 2026-12-09

## Q-3 · Which implement attempts keep their answer as evidence (finding S-2)

context: |
  Topic: for which implement attempts the model's answer is saved (spec
  review round 1, finding S-2, an [AMBIGUITY] row).
  Reading A — only an attempt the runner judged, after verification, to
  have no work saves its answer; downside: a failed call's partial output,
  an attempt with work and a refusal keep nothing, and AC 9's refutation
  "accepts work" can never happen.
  Reading B — every attempt saves its answer before any check, as repair
  does; a failed call's partial output is kept and the success path prints
  the location; downside: an evidence failure on an attempt with work fails
  the run where reading A would have committed it.
  Counter-argument to B: it is larger than the bug the bead names, and a
  full disk or a write error can then fail an otherwise good attempt.
  Question: A or B? Recommended: B.
asked: 2026-12-09, the directing conversation
answer: B
answered_by: maintainer
status: answered

In the context of keeping evidence of implement attempts, facing the choice
between saving the answer only for attempts judged to have no work and
saving it for every attempt, we decided that every implement attempt saves
its answer before any check, as repair does, to achieve that a failed
call's output is kept and one rule holds for both verbs, accepting that an
evidence failure on an attempt with work fails the run. — 2026-12-09

## Q-4 · How much of a stop report findings.md quotes (finding S-3)

context: |
  Topic: how much of a stop report is quoted in findings.md (spec review
  round 1, finding S-3, an [AMBIGUITY] row). The whole report is saved as
  evidence in both readings.
  Reading A — every line of every field is quoted uncut; downside: a long
  `proposal:` lands in findings.md whole, and the existing 500-character
  line cut of the quote path may not apply, so a quote path of its own is
  needed.
  Reading B — only the first lines are quoted, through the existing quote
  path, and a long line is cut there; this matches the answer to Q-1 ("its
  first lines are quoted in findings.md").
  Counter-argument to B: the deciding sentence of a report often stands
  late in `proposal:`, so the maintainer opens the evidence file after all.
  Question: A or B? Recommended: B.
asked: 2026-12-09, the directing conversation
answer: B
answered_by: maintainer
status: answered

In the context of quoting a stop report in findings.md, facing the choice
between quoting all four fields whole and quoting only the first lines, we
decided that only the first lines are quoted through the existing quote
path, with its line cut, to achieve that findings.md stays short and no
second quote path exists, accepting that the full report is read from the
saved evidence. — 2026-12-09

## Q-5 · A stop report on an attempt whose work could not be measured (finding S-4)

context: |
  Topic: how the run ends when an attempt's work could not be measured,
  which the runner and docs/WORKFLOW.md record as `no work done`, and the
  answer is a complete stop report (spec review round 1, finding S-4, an
  [AMBIGUITY] row). Saving the answer is settled for every attempt by Q-3.
  Reading A — "leaves no model work" means that verdict; the unmeasured
  attempt with a complete stop report ends the run as stopped.
  Reading B — the phrase means a measured absence of work only; the same
  attempt goes to the retry or the closing failure.
  Counter-argument to A: when the work cannot be measured, half-done work
  may lie in the worktree, and the run still ends as "stopped".
  Question: A or B? Recommended: A.
asked: 2026-12-09, the directing conversation
answer: A
answered_by: maintainer
status: answered

In the context of an implement attempt whose work could not be measured
and whose answer is a complete stop report, facing the choice between
treating it like a measured absence of work and sending it to the retry,
we decided that it ends the run as "stopped", to achieve that a second
model does not run into the obstacle the first one named, accepting that
the worktree's state is not proven clean in that case. — 2026-12-09

## Q-6 · Where a stopped attempt reads as stopped (finding S-5)

context: |
  Topic: where the outcome "stopped" must be readable (spec review round 1,
  finding S-5, an [AMBIGUITY] row).
  Reading A — only on the caller's side: the exit code and the
  standard-error line; the attempt's findings block keeps the header
  "Attempt n (route) failed its post-run checks." and the `no work done`
  line beside the quoted report.
  Reading B — the findings record calls the attempt stopped as well; the
  block's header changes for this case and the `no work done` line goes or
  is replaced.
  Counter-argument to B: it changes the format of the attempt blocks, and
  everything that reads those blocks by text pattern must learn the new
  case.
  Question: A or B? Recommended: B.
asked: 2026-12-09, the directing conversation
answer: B
answered_by: maintainer
status: answered

In the context of recording a stopped implement attempt, facing the choice
between showing "stopped" only in the exit code and the standard-error line
and showing it in findings.md as well, we decided that the attempt's
findings block calls the attempt stopped too, to achieve that the record
does not say "failed" beside a stop report, accepting that readers of the
attempt blocks must learn the new case. — 2026-12-09

## Q-7 · Which state a stopped later attempt restores (finding S-13)

context: |
  Topic: what "the baseline" means when the second route stops (spec review
  round 2, finding S-13, MAJOR).
  Intention: a stopped run leaves a tree the next `implement` can start
  from, and no earlier attempt's work is lost.
  Today: before a retry only the snapshotted inputs are put back, so a
  rejected attempt 1 leaves its code edits in the tree for attempt 2; the
  failed-call path saves an attempt under `refs/stage2/attempts/` with
  `save_attempt` before it restores the baseline.
  Example: Sonnet edits `scripts/x.py` and fails verification, then Codex
  returns a complete stop report and leaves no work.
  Reading A — the run's baseline commit: every path except findings.md goes
  back to HEAD.
  Reading B — the stopped attempt's own pre-call state: `scripts/x.py`
  stays, and the next `implement` is refused until someone clears it by
  hand.
  Put to the maintainer as A+: reading A, and before the tree goes back the
  earlier attempts' edits are saved under `refs/stage2/attempts/`; the
  stopped message on standard error and the attempt's findings block name
  that ref and the command that brings the files back.
  Counter-argument to A+: attempt 1's work leaves the worktree although it
  may have been nearly right; whoever misses the ref takes it for lost.
  Not taken: the next run starting from the saved work by itself (it failed
  verification; a bead of its own), and a WIP commit on the branch (red code
  in the history the review reads).
  Repository change: the spec states the baseline, the saved ref and the
  two places that name it; a criterion checks that new files are in the ref.
  Architecture change: none.
  Question: A+ or B? Recommended: A+.
asked: 2026-12-09, the directing conversation
answer: A
answered_by: maintainer
status: answered

In the context of a run whose second route stops after the first left
edits, facing the choice between restoring the run's baseline commit and
keeping the stopped attempt's pre-call tree, we decided that the runner
saves the earlier attempts' edits under `refs/stage2/attempts/`, restores
the run's baseline commit, and names the ref and the restoring command in
the stopped message and in the findings block, to achieve that the next
`implement` starts without hand work and nothing is lost, accepting that
the earlier work must be fetched from the ref. — 2026-12-09

## Q-8 · The stopped attempt's own unmeasured edits (finding S-15)

context: |
  Topic: what happens to the edits of the stopped attempt itself when its
  work could not be measured (spec review round 3, finding S-15, MAJOR).
  Intention: Q-5 lets an unmeasured attempt with a stop report end as
  stopped; Q-7 decided that nothing is lost.
  Today: the spec saves only earlier attempts' edits, and its detail "An
  unmeasured tree is not presumed clean" does not say whether the stopped
  attempt's own tree is saved.
  Reading A — the stopped attempt's tree is saved under
  `refs/stage2/attempts/` before the restore whenever its work was not
  measured, and the stopped message and the findings block name that ref.
  Reading B — the detail only means the restore still runs; the stopped
  attempt's own edits go with the restore and no copy is kept.
  Counter-argument to A: the rules for the restore grow finer with every
  review round, and a fourth round may find more.
  Repository change: the spec states reading A as a criterion with its
  refuting input (a raising work measurement beside a complete stop report).
  Architecture change: none.
  Question: A or B? Recommended: A, as it follows from Q-7.
asked: 2026-12-09, the directing conversation
answer: A
answered_by: maintainer
status: answered

In the context of a stopped attempt whose own work could not be measured,
facing the choice between saving its tree before the restore and letting
its edits go, we decided that the runner saves that tree under
`refs/stage2/attempts/` and names the ref as it does for earlier attempts,
to achieve that Q-7's "nothing is lost" holds for the unmeasured case too,
accepting one more saved ref per such stop. — 2026-12-09

## Q-9 · Fourth spec-review round

context: |
  Topic: whether the draft that carries Q-8 gets a fourth spec review.
  Intention: a current Opus review of the spec phase 4 builds; finding S-15
  is MAJOR, so it cannot be settled by a detail line, and the redraft makes
  the round-3 review stale.
  Today: three spec-review rounds have run; the runner admits a fourth only
  by this recorded maintainer answer.
  Options put: (A, recommended) authorize the fourth round. (B) no further
  round; the lane stays parked.
  Repository change: none.
  Architecture change: none.
  Question: A or B? Recommended: A.
asked: 2026-12-09, the directing conversation
answer: authorized — one fourth round after the redraft that carries Q-8
answered_by: maintainer
status: answered

In the context of a spec redrafted after its third review, facing a stale
review that blocks implement, we decided on one fourth spec-review round,
to achieve a current review of the spec phase 4 builds, accepting one more
review run. — 2026-12-09

## Q-10 · Fourth phase-6 re-check

context: |
  Topic: whether the change gets a fourth phase-6 re-check after its third came back with two MAJOR rows.
  Intention: the two rows are exactly the loss of work this change exists to prevent, so they are repaired, not deferred.
  Today: the third phase-6 re-check (job 985770, Codex, whole change at 514c6114b, full make verify green before it) found F6-1 MAJOR (a failed answer save plus a failed recovery snapshot still restores the baseline, so the attempt's edits can be deleted without a recovery ref) and F6-2 MAJOR (restore_baseline ignores a failed removal of a new ignored file and reports success). The night rule allows no fourth phase-6 re-check without the maintainer.
  Options put: (a, recommended) repair F6-1 and F6-2 and grant a fourth re-check; (b) merge as is and file the two rows as a follow-up bead; (c) re-slice.
  Repository change: a repair of F6-1 and F6-2 and one more phase-6 review.
  Architecture change: none.
  Question: a, b or c? Recommended: a.
asked: 2026-12-10, night run 2026-12-10-a, through the watch session
answer: "authorized — a fourth phase-6 re-check for implement-stop-report after the repair of F6-1 and F6-2; if round four also finds something serious, the change is re-sliced instead of a fifth (maintainer chose 'Reparieren, vierte Nachprüfung (Empfohlen)', relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered

In the context of a third phase-6 re-check with two MAJOR rows about lost work, facing the rule that a fourth re-check needs the maintainer, we decided to repair both rows and run one fourth re-check, re-slicing instead of a fifth, to achieve a change that keeps its own promise, accepting one more repair and review. — 2026-12-10
