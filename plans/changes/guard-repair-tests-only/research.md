---
title: "Research — guard-repair-tests-only"
status: draft
implementation_status: none
date: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-02
supersedes: null
superseded_by: null
bead: coding-harness-b0ti
class: bounded
owner: Data Architect
provenance: human-written
tags: [research]
---

# guard repair tests only — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-b0ti)

> Class: bounded. Follow-up of loop row L1-9 of the guard-test change (bead coding-harness-0ho): the guard route (ADR 0023) proves only the named test's two legs; it never checks that the authorised repair changed test code only, nor that the named test is new or changed in that attempt. Enforcing it is a new runner guarantee in scripts/stage2.py (guard_test_proof, check_repair_answer). Maintainer, 2026-11-03: a follow-up bead, not part of 0ho; see bead coding-harness-mwzv.1 on remedies that add guarantees.
