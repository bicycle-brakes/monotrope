---
title: "A new start: the old system is frozen and none of its deadlines applies"
category: architecture
status: proposed
created: 2026-12-23
last_reviewed: 2026-12-23
updated: 2026-12-23
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.6, 2026-12-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [restart, deadlines, old-system, valves]
---

# A new start: the old system is frozen and none of its deadlines applies

**This project is being refactored completely. It is a new start**, built on best practice
and on what the old system taught. The old system is everything that runs from `scripts/`
today.

## What the maintainer said

On 2026-12-23, translated from German:

> Prepare the repo for the rebuild and switch off everything that is somehow urgent, so
> that we have no time pressure. All deadlines no longer apply, because the project is
> being completely refactored. Anchor that accordingly: the project is refactored by the
> best practices, findings and learnings from the old world built so far; it is a new
> start; record this in the repo.

## What follows

1. **No deadline of the old system applies any more.** No gate and no test turns red only
   because a day has come. A rule that is not enforced yet stays listed and says what it
   is waiting for.
2. **The new core follows the working concept**, which is still a proposal in
   [pull request 596](https://github.com/bicycle-brakes/monotrope/pull/596), and takes the
   learnings along. They are collected in the same pull request.

**Proposed, not yet decided by the maintainer:**

- The old system in `scripts/` is frozen: it is repaired only when `main` is red, and gets
  no new features.
- None of the open obligations below is worked off in the old system. When the new core
  reaches a topic, it decides anew whether the rule is still wanted.

## What stays protected

These are protection, not deadlines, and this change does not touch them:

| Protection | What it still does |
|---|---|
| Leak check and secret rules | run before every call to an outside model |
| Model admission | a model whose data terms have expired is **refused when it is called**, until someone has read the terms again. Some recorded terms ended in December already, `deepseek-v4.1-flash` ends on 2026-12-31, the last one on 2027-01-16 (`model-endpoints.yaml`) |
| Availability receipt of a review run | expires after 900 seconds, as before |
| Conditions of the open rules | a rule whose missing test gets written still turns the gate `ramp-valves` red until the rule set is raised |

So the old system will refuse to call one outside model after the other. That is meant.
It stops a call, never a merge.

## What changed in the checks

| Check | Before | Now |
|---|---|---|
| Gate `ramp-valves`, 18 rules | red from 2026-12-31 | red only when a rule's condition holds |
| Eight parked tests in `tests/test_feedback_channel.py` | their list turned red on 2026-12-31 | parked without a day; list and reasons are still held |
| Plan documents not reviewed for 90 days | red in the nightly run | reported, not red |
| Five tests of the research swarm | red from 2027-01-01 (two) and from 2027-01-06 (three more), the days after the recorded data terms of two models end | they test roles with stand-in terms, so no real end date reaches them |

The nightly run is red today for another reason: finished changes that were never moved to
the archive. That is a contradiction between two records, not a deadline, so it stays.

## Obligations whose reminder disappears

Nothing here is done or dropped. Only the day is gone. The left column is the name in
`scripts/ramp_valves.py`; the rule numbers stand in the
[rule set](../governance/regelwerk.md).

| Open item | What it was waiting for |
|---|---|
| `hook-behaviour-tests` (RB-H2) | a test that guards refuse when their input is unreadable or their interpreter is missing |
| `agents-tool-scopes` (RB-A2) | declared shell scopes for agents that run commands, and four denied commands: production deploy, bundle destroy, force push, recursive delete |
| `agent-report-contract` (RB-A4) | a writing agent's result says what a person must check, may say UNKNOWN, and never lands in its own acceptance report |
| `skill-outputs-transfer` (RB-A3) | a second reader recomputes a verdict an agent gave itself |
| `closed-vocabulary` (RB-A5) | fixed answers instead of free text where an agent decides |
| `signature-transcription` (RB-M2) | a signature is copied from the pull request, never typed |
| `adversarial-record` (RB-M3) | an accepted contract names the attempt to refute its sources |
| `human-gates-transfer` (RB-M4) | a reconciliation report has a signer and reasons for its tolerances |
| `boundary-before-close` (RB-M5) | a delivery unit cannot close while one of its gates is open |
| `owner-roles-here` (RB-M8) | an owner is a role, not a person |
| `gate-record-validators` (RB-M1) | a check of the gate-record template |
| `commit-identity` (RB-P6) | real identity and assistant trailers on commits outside the decision paths |
| `provenance-validators` (RB-P1, RB-P2) | a check of document classes, sign-offs and the directory map |
| `procedures-in-skills` (RB-S2) | procedures live in skills, not in instruction files |
| `doc-type` (RB-S3) | every page declares exactly one type |
| `freshness-per-page` (RB-S4) | a deprecated page is only a pointer |
| `fehler-katalog-transfer` (RB-G2) | the level of a gate follows from the error catalogue |
| `kit-transfer` (RB-G5, RB-G6, RB-P3) | the checkers for export schemas and evidence arrive with the kit |
| Eight parked tests of the feedback channel | four wait for the feedback-loop page of the origin repository, one for the entry page `docs/_INDEX.md`, one for own test data, one for a larger set of handovers, one for the project channel to begin |
| Five changes without a change folder, inherited from the origin repository | their day, 2026-11-30, had passed; none of them is running here |

## What this record does not settle

- Dates in prose stay as they are: the two-week meaning of the top priority and the
  five-day rule for pull requests in `AGENTS.md`, and the dates in `ROADMAP.md`. Nothing
  turns red over them. `AGENTS.md` is written by the maintainer, `ROADMAP.md` is being
  rewritten in pull request 596.
- `decisions/gates.yaml` still calls the valves "dated transitions" in one title and one
  reason. That file is the maintainer's; the text to replace them stands in the pull
  request that brought this record.
