---
title: "Spec — flaky-budget-test"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-q0l5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, tests, timing]
class: bounded
appetite: 2
adr_files: []
---

# Spec — flaky-budget-test

The admission-budget test checks the shared execution allowance without depending on machine timing (bead coding-harness-q0l5 — flaky budget test). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-12 the reported merge-queue failure recorded an admission wait of approximately 0.00149 seconds against the test's greater-than-0.8-second assertion. The CI log was not read and the cause was not established. The test uses a real sleeping gate, holder, polling and timing margins; the standing runner-clock criterion instead calls for a controlled clock and wait outcomes (`research.md`, 2026-12-12).

## Acceptance criteria

1. When cheap verification gates consume controlled execution time, the budget test detects a reset of the shared execution allowance between gates.
   *Refuted by:* the test passes when each gate receives a fresh allowance after earlier work consumes time.
2. When admission consumes controlled waiting time, the budget test detects charging that wait against the execution allowance.
   *Refuted by:* the test passes when the protected gate's allowance is reduced by the simulated admission wait.
3. When the test exercises the budget, its verdict uses controlled time and wait outcomes rather than real sleeps, a real admission holder, polling or small wall-clock margins.
   *Refuted by:* the test's result depends on a real delay, holder release, polling schedule or elapsed-time tolerance.
4. When the budget test runs, it exercises the verification scheduler's cheap and protected gate path.
   *Refuted by:* it passes without executing a cheap gate, entering admission exactly once, or executing a protected gate.

## Non-goals

Establishing the cause or frequency of the reported CI failure, changing production behavior, and rewriting other timing tests are outside this change. If a deterministic test requires changing production code, stop and return the constraint for a separate decision.

## Protected areas

Production files, including `scripts/stage2.py` and `scripts/verify_run.py`, stay untouched: the recorded interview skip confines the fix to tests while the runner split is open.

## Definition of Done

- `make verify` green; the targeted test and the fault checks in the plan pass.
- Documents changed with the test: this spec and `plan.md`; no ADR.
- Protected areas and non-goals remain untouched, shown by the pull request's file list.
- The pull request closes bead `coding-harness-q0l5` — flaky budget test — and its last commit carries `Closes-Bead: coding-harness-q0l5`.
- Special runs: the targeted test and fault checks in the plan, with their commit in the pull request body.

## Open decisions

[DETAIL] The implementation appetite is two hours, including repairs: this bounds a test-only fix and is reversible.
