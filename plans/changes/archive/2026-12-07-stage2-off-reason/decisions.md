---
title: "Decisions — stage2-off-reason"
category: decisions
status: accepted
implementation_status: done
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-73gi.6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-28", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, runner]
---

# Decisions — stage2-off-reason

Phase-1a record for `stage2-off-reason` (bead `coding-harness-73gi.6`).

## SKIP · interview

status: skipped
reason: "Bounded fix the bead fully specifies, run autonomously under the bounded standing grant (2026-11-25): --stage2-off takes a mandatory reason value (no nargs='?'), the after-the-fact guard in scripts/stage2.py and its test are removed, and the recorded reason stays where it is. No product or architectural choice is open."

## Q-1 · Fourth spec-review round

asked: 2026-11-29
answer: "authorized — the maintainer answered on 2026-11-29 in the Claude Code session (\"ich gebe die vierte runde frei\"): one fourth spec-review round of the final draft, because round 3 left a MAJOR row (S-8) and an [AMBIGUITY] row (S-9) that change the spec."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three.
  Repository change: none.
  Architecture change: none.

In the context of a spec whose third review left rows that change it, facing an unreviewed contract, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-11-29

## Q-2 · Ambiguity S-11 (a reason that equals a known change name)

asked: 2026-11-30
answer: "Reading A, split by source: a job record always consumes the value after `--stage2-off` as the reason, so it names the positional change exactly, whatever the reason. A `ps` line keeps today's token rule (a known change name after the flag is read as the change); plan.md names that as a limit. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-11 of stage2-off-reason.
  Intention: the run report names the right change for every job record.
  Today: criterion 6 freezes the token rule, which reads a reason equal to a change name as the change.
  Repository change: plans/changes/stage2-off-reason/spec.md criterion 6 and plan.md in the final draft; scripts/run_report.py.
  Architecture change: none.

In the context of a mandatory `--stage2-off` reason, facing a reason that is itself a known change name, we decided that job records always consume the flag's value while `ps` lines keep the token rule, to achieve an exact change for every job record, accepting a named limit for `ps` lines whose reason equals a change name — 2026-11-30

## Q-3 · Major S-10 (tests that call a bare `--stage2-off`)

asked: 2026-11-30
answer: "Build A: `main` keeps argparse's raised exit. The two tests that call `--stage2-off` without a value (`test_stage2_off_is_only_for_work_verbs` in tests/test_stage2.py and `test_the_session_switches_belong_to_no_other_verb` in tests/test_stage2_session.py) pass a reason, so they keep testing the verb check of criterion 5; the Definition of Done names both. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-10 of stage2-off-reason.
  Intention: the verb check of criterion 5 stays tested once the value is mandatory.
  Today: two in-process tests call a bare `--stage2-off` and expect a returned 2.
  Repository change: plans/changes/stage2-off-reason/spec.md criteria 1 and 5 and its Definition of Done; tests/test_stage2.py; tests/test_stage2_session.py.
  Architecture change: none.

In the context of making the `--stage2-off` value mandatory, facing two tests that would only see argparse's refusal, we decided that both tests pass a reason and argparse's exit stays as it is, to achieve a live test of the verb check, accepting two changed tests that the Definition of Done names — 2026-11-30
