---
title: "Decisions — research-dispatch-exit-race"
category: decisions
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-9yjt
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — research-dispatch-exit-race

## SKIP · interview

status: skipped
reason: bounded test bug with a fixed scope in the bead — `tests/test_stage2_research_dispatch.py::test_security_exit_overrides_incomplete_exit` failed once on 2026-11-25 inside a full `make verify` under machine load and passed three direct reruns; the bead asks for the timing assumption to be fixed at its root. The maintainer made the timing-dependent tests rank 10 of night run 2026-12-11-a on 2026-12-11 ("Wackelige Tests reparieren"); no choice is left for an interview. If the exploration finds the cause in production code and not in the test, the lane parks and the question goes to the maintainer.

## Scope after the exploration — settled by the orchestrator (2026-12-12)

The exploration (job 20261212T005749Z-e2c37a, read only, nothing run) names the likely cause in the test: the gate of slot `bad` waits 0.2 seconds of wall-clock time and then stops the stage; when the child of slot `fails` has not exited by then, the dispatcher records it as `cancelled` and the test's assertion `outcome == "failed"` fails.

- **This change is the test only.** The gate of `bad` waits for the slot `fails` to reach its terminal state instead of for a fixed time. `scripts/stage2_research_dispatch.py` is not touched.
- **The failure rate under load is not measured in this change.** The bead asks for it; one observation from 2026-11-25 is all there is, and three test jobs under load beside a night run would disturb the other lanes. The pull request says so.
- **Not decided, for the maintainer:** the dispatcher records a child that exited by itself shortly before a stop as `cancelled`. Whether such a child should keep its own outcome is a question about production behaviour; it goes into the handover and the bead, not into this change.
