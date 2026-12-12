---
title: "Research — jobs-marker-race"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-iqe7
class: bounded
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# jobs marker race — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-iqe7)

> Class: bounded. On 2026-12-09 the full make verify before the phase-6 review of identity-window-from-anchor-date (job 20261209T221540Z-8c65d9, five lanes with jobs on the machine) failed on this one test: wait_for(marker.exists) returned, then int(marker.read_text()) raised ValueError: invalid literal for int() with base 10: '' (tests/test_jobs.py:779). The test waits for the marker file to exist, not for it to hold the PID, so it races with the grandchild's write. The lane did not touch tests/test_jobs.py or scripts/jobs.py. Wanted: the test waits for a complete PID (or the writer writes atomically), so machine load cannot turn a full verify red. One observation; the frequency is not measured.
