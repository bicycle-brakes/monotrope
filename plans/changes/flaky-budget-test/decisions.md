---
title: "Decisions — flaky-budget-test"
category: decisions
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-q0l5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — flaky-budget-test

## SKIP · interview

status: skipped
reason: bounded test bug with one measured failure (merge-queue run 48974889392, 2026-12-12) and a standing rule that says what such a test must use: a controlled clock and controlled wait outcomes instead of real sleeps and small real-time margins (`plans/changes/archive/2026-11-16-runner-clock/spec.md`, criterion 4). The maintainer made the timing-dependent tests part of night run 2026-12-11-a ("Wackelige Tests reparieren"). The change stays in `tests/`: `scripts/stage2.py` is not edited while the runner split is open (the run's plan); if the test cannot be made deterministic without a change there, the draft says so and the change waits.
