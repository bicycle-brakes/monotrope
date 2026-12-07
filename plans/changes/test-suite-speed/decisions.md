---
title: "Decisions — test-suite-speed"
category: decisions
status: draft
implementation_status: none
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-dca4
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — test-suite-speed

## Q-1 · Measure first, then speed up the slowest tests without deleting any

asked: 2026-10-28
answer: "Yes — maintainer answered on 2026-10-28 (recorded in bead coding-harness-dca4): step 1 is one run with --durations=50 in the next free verify slot, its result into the bead's notes; step 2 proposes concrete speedups for the slowest tests (for example a prepared git template copied instead of built per test). Deleting tests is out of scope: the criterion-ledger gate holds ledger tests, and a duplicate-test audit is a separate question after the measurement. Pulled forward on 2026-12-07 (chat: 'wir müssen diese Themen nach vorne ziehen')."
answered_by: maintainer
status: answered
context: |
  Topic: the run time of the test suite, which is almost all of `make verify` and of the CI.
  Intention: on 2026-12-07 `make verify` took 2,274 s, 2,243 s of it pytest (8,481 tests); the CI test step of a docs-only pull request (#516) took 38.4 min of 45 min.
  Today: no per-test durations are measured; `tests/test_stage2.py` holds 38,540 lines, many tests build git repositories or start processes.
  Repository change: test fixtures and helpers under `tests/`; no gate, criterion or test is deleted.
  Architecture change: none.

In the context of a test suite that makes every verification and CI run take more than half an hour, facing speedups that cannot be chosen without data, we decided to measure the 50 slowest tests first and then speed them up in the tests themselves without deleting any, to shorten verification and CI, accepting that a duplicate-test audit waits for a separate decision — 2026-10-28
