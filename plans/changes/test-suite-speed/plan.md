---
title: "Plan — test-suite-speed"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-dca4
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, tests, speed]
---

# Plan — test-suite-speed

```text
For you:     The three slowest measured repair tests do less repeated work while keeping their checks.
Done when:   Their matched timing improves, their scenarios remain covered, and make verify is green.
Appetite:    4 hours of phase 4, repairs included; a stop, not an estimate.
Not now:     Production changes, gate changes, other test files and a duplicate-test audit.
Pre-mortem:  suppose it failed: most likely because reused setup leaks state between tests.
Starts unless you say stop.
```

Bounded change: no design or ADR. Explore used the Stage-1 route `claude-haiku-5-5` via `claude-code-plan`; the reason for the fallback is not recorded in `research.md`.

## Files and steps

1. In `tests/test_stage2.py`, profile the three functions named below and remove repeated test setup or work identified by that profile. A reusable prepared repository must be copied into an independent temporary directory, including independent Git metadata; retain all three functions, their scenarios and assertions, the real repair and proof paths, and distinct retry and state-transition checks. Do not remove retries or replace exercised proofs with stand-ins merely to meet the timing target. Add `test_reused_worlds_are_isolated` to mutate one prepared world and verify a separately created world retains its initial files, Git state and stand-in logs. If profiling does not reveal a safe improvement, stop and report rather than weaken coverage.
2. In `plans/changes/test-suite-speed/plan.md`, record phase-4 time and the matched measurements. The runner records findings and verification; no held path requires editing. No other file is created, changed or deleted.

## Criterion ledger

- 1: tests/test_stage2.py::test_guard_proof_requires_clean_green_without_the_switch — a dirty or skipped clean proof receives a mark, or inherits the switch.
- 1: tests/test_stage2.py::test_guard_repairs_write_statuses_and_marks_only_after_complete_proof — failed proof writes a mark or successful proof loses a status.
- 1: tests/test_stage2.py::test_repair_prose_alone_still_needs_fixed_lines — prose or multiple fixed lines are accepted.
- 2: not yet written tests/test_stage2.py::test_reused_worlds_are_isolated — one world's files, Git state or call log leak into another.
- 3: not a test — compare the recorded before and after medians and matched conditions; absent evidence or a non-improving sum fails.
- 4: not a test — review the diff and collected test node IDs against the base; any removed test, parameter case, gate or criterion fails.

## Verification and boundaries

Before editing and after editing, run the following command three times serially on the same machine, pinned environment and comparable load; record the revision, machine name and architecture, exact command, one-minute load immediately before each run, and each function's call duration. Compare the sum of the three per-function medians; repeat both sets if their load ranges differ by more than 1.0. All runs must pass. Preserve the collected node IDs and compare them before and after.

```bash
PYTEST_ADDOPTS= .venv/bin/python -m pytest -p no:xdist --durations=0 -vv tests/test_stage2.py::test_guard_proof_requires_clean_green_without_the_switch tests/test_stage2.py::test_guard_repairs_write_statuses_and_marks_only_after_complete_proof tests/test_stage2.py::test_repair_prose_alone_still_needs_fixed_lines
```

Run the isolated-world test and the full affected file, then the full gate through the detached job entry point:

```bash
.venv/bin/python -m pytest -q tests/test_stage2.py
python3 scripts/jobs.py start -- make verify
```

Record the job result and head revision. Do not change production code, gates, CI, dependencies or other test files. Stop at the appetite and report any unmet criterion.

## Time used

2026-12-07 16:38:54–16:41:04 UTC, 130 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
