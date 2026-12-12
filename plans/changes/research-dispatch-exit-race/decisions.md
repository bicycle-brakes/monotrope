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
