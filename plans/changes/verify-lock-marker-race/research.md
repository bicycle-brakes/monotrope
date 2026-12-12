---
title: "Research — verify-lock-marker-race"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-tw6g
owner: Data Architect
provenance: human-written
tags: [research]
---

# verify lock marker race — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-tw6g)

> Class: bounded (proposed 2026-10-31). A test fix, no ADR.
>
> Seen 2026-10-31: tests/test_verify_lock.py::test_exit_interrupt_and_dead_waiter_release_admission failed inside the full make verify of a stage-1 repair attempt of architecture-reconcile (bead coding-harness-190) while five lanes loaded the machine, and voided an otherwise accepted text-only attempt. Not reproduced alone (not tried).
>
> Needed: run it 20 times under load, find the timing it depends on, and make it wait on a condition instead of a fixed time; record the rate before and after.
