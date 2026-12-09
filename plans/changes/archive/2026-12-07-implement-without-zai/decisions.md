---
title: "Decisions — implement-without-zai"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-04
created: 2026-12-04
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-364q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-04", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, runner]
---

# Decisions — implement-without-zai

Phase-1a record for `implement-without-zai` (bead `coding-harness-364q`).

## Q-1 · Which routes implement takes after Z.ai

asked: 2026-12-04
answer: "Build it tonight; implement runs on Sonnet first, then Codex — maintainer answered on 2026-12-04 (AskUserQuestion), changing the recommended order Codex, then Sonnet."
answered_by: maintainer
status: answered
context: |
  Topic: the routes of the runner's implement step.
  Intention: implement keeps working after 2026-12-08.
  Today: implement() checks the Z.ai route first and refuses once its terms have expired; Sonnet runs only after two failed Flash attempts or with --stage2-off.
  Repository change: scripts/stage2.py, its tests and the route tables in docs/WORKFLOW.md.
  Architecture change: none.

In the context of the Z.ai terms that expire on 2026-12-08, facing a choice between Codex first and Sonnet first, we decided on Sonnet first, then Codex, to keep implement running, accepting more use of the Claude quota — 2026-12-04

## Orchestrator details

- **[DETAIL]** The question also proposed that small-change exploration moves to Haiku and the last
  draft fallback to Opus. The answer changed only the order for implement, so both are kept as
  proposed.

## Orchestrator `[DETAIL]` resolutions for round-1 spec review (S-1..S-7, 2026-12-04)

- **[DETAIL] S-1:** reading B. A failed model call stops as today; only a failed post-run
  check moves on to Codex. Whether a refused or failing route goes on to the next one is an
  open question of bead `coding-harness-wq1m` and is not answered here.
- **[DETAIL] S-2:** the reviewers stay as they are. Codex reviews a change Codex implemented in a
  fresh session, as ADR 0017 accepts for repairs. The pull request body names this, so the
  maintainer sees it. The draft fallback is out of scope (S-6), so the first half falls away.
- **[DETAIL] S-3:** criterion 8 covers the files in the Definition of Done plus `README.md`. The
  remark in `model-endpoints.yaml` stays, because that file is protected; it is named in the bead
  notes of `coding-harness-wq1m`.
- **[DETAIL] S-4:** reading A. No key is read, so the key scan goes away as in `repair`. Criterion 7
  names the checks that remain: the leak check, the secret rules and the targeted tests.
- **[DETAIL] S-5:** a Codex implement attempt follows `repair`'s rule: it may run tests in its
  sandbox and never commits.
- **[DETAIL] S-6:** criterion 6 is removed. ADR 0016 rejected an Opus draft fallback, and the
  maintainer's answer named only implement. After 2026-12-08 the draft stops after two failed
  Codex attempts; the change to the last fallback belongs to `coding-harness-wq1m`.
- **[DETAIL] S-7:** the normal routes are labelled `sonnet`, `codex` and `haiku`. The label `stage-1`
  stays for `--stage2-off`, which alone writes the "Stage-1 route" block.

## Orchestrator `[DETAIL]` resolutions for round-2 spec review (S-8..S-14, 2026-12-04)

- **[DETAIL] S-8:** reading B. `prompts/02-spec.md` and `prompts/02b-design.md` stay untouched and leave
  the Definition of Done.
- **[DETAIL] S-9:** no ADR file changes here. The maintainer's answer Q-1 departs from ADR 0007
  decision 5 and ADR 0017 decision 6; their text follows with the registry ADR of bead
  `coding-harness-wq1m`. The pull request body names both clauses, and the maintainer merges it.
- **[DETAIL] S-10:** the living spec `plans/specs/implementation-verification/spec.md` moves with the code:
  its criterion 4 names Sonnet, then one Codex attempt.
- **[DETAIL] S-11:** a criterion is added: after two failed post-run checks implement ends with exit 1
  and no checkpoint commit; there is no third attempt.
- **[DETAIL] S-12:** the targeted check stays as it is today, including the full `make verify` when the
  coverage is unsafe. The refuting case names work accepted with neither.
- **[DETAIL] S-13:** the label rule holds for implement and explore only; `repair` keeps its record.
- **[DETAIL] S-14:** after a failed Sonnet call in the normal route the runner advises to start
  implement again; it no longer advises `--stage2-off`, which would start the same model.

## Q-2 · Ambiguity S-15

asked: 2026-12-04
answer: "Reading A — maintainer answered on 2026-12-04 (chat): explore --stage2-off keeps its one audit line."
answered_by: maintainer
status: answered
context: |
  Topic: what explore --stage2-off records.
  Intention: unblock implement before 2026-12-08; round 3 was the last allowed spec review.
  Today: explore writes one audit line with route and reason in research.md.
  Repository change: none for explore.
  Architecture change: none.

In the context of explore started with --stage2-off, facing a choice between its audit line and an extra route block, we decided on the audit line, to avoid writing a file that does not exist in phase 1, accepting two forms of record — 2026-12-04

## Q-3 · Ambiguity S-16

asked: 2026-12-04
answer: "Reading A — maintainer answered on 2026-12-04 (chat): the runner always names the next step after a failed model call."
answered_by: maintainer
status: answered
context: |
  Topic: what the runner says when the Sonnet call fails.
  Intention: unblock implement before 2026-12-08; round 3 was the last allowed spec review.
  Today: advice is printed only when files were restored.
  Repository change: scripts/stage2.py and its tests.
  Architecture change: none.

In the context of a failed model call, facing a choice between advice every time and only after a restore, we decided on every time, to avoid a run that ends without a next step, accepting a slightly larger change — 2026-12-04

## Orchestrator `[DETAIL]` resolutions for round-3 spec review (S-17..S-19, 2026-12-04)

- **[DETAIL] S-17:** the Non-goals and the pull request name all four departures.
- **[DETAIL] S-18:** criterion 13 covers the failed Codex call as well.
- **[DETAIL] S-19:** criterion 1 of the living spec moves with the code too.

## Correction of a detail (2026-12-05)

- **[DETAIL] S-4, replaces the round-1 answer:** reading B. A stored Z.ai key is still read, only to keep
  it out of files, records and prompts; its absence blocks nothing. The scan protects a credential that
  stays on the machine as long as the draft fallback uses Z.ai.
