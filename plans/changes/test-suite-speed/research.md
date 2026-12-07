---
title: "Research — test-suite-speed"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-dca4
class: bounded
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# test suite speed — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-dca4)

> Class: bounded (test-only speedups; no gate, criterion or test deleted).
>
> Measured 2026-10-28 at dcb9af49: make verify ~11-12 min alone, of which pytest is 571 s (4081 passed, 17 skipped); the other 20 gates together take about 1-2 min. 4098 tests at 6b19cfe0; tests/test_stage2.py alone holds 1230 tests in 18020 lines with 408 sites that build git repositories or start subprocesses. Per-test durations are not measured yet.
>
> Maintainer 2026-10-28: yes, bead and measurement. Step 1: one run with --durations=50 in the next free verify slot (one make verify per machine, bead coding-harness-p6mu); the result goes into this bead's notes. Step 2: propose concrete speedups for the slowest tests (for example a prepared git template copied instead of built per test). Deleting tests is out of scope: the criterion-ledger gate holds ledger tests, and a duplicate-test audit is a separate question after the measurement.
>
> Related: coding-harness-5tyh (cheap checks before make verify).
