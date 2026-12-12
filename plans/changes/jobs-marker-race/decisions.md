---
title: "Decisions — jobs-marker-race"
category: decisions
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-iqe7
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — jobs-marker-race

## SKIP · interview

status: skipped
reason: bounded test bug with a fixed scope in the bead — `tests/test_jobs.py::test_stop_reparented_session_descendant` waits for the PID marker file to exist and then reads it before the grandchild has written the PID; the bead names what is wanted (the test waits for a complete PID, or the writer writes atomically). The maintainer made the timing-dependent tests rank 10 of night run 2026-12-11-a on 2026-12-11 ("Wackelige Tests reparieren"); no choice is left for an interview.
