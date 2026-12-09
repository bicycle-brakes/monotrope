---
title: "Decisions — implement-stop-report"
status: draft
implementation_status: none
date: 2026-12-09
last_reviewed: 2026-12-09
updated: 2026-12-09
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
