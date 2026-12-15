---
title: "Research — terms-date-in-tests"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-r5nb
owner: Data Architect
provenance: human-written
tags: [research]
---

# terms date in tests — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-r5nb)

> Measured 2026-12-14 23:02 UTC: three tests in tests/test_stage2_swarm.py took longcat-2.0 from the real model-endpoints.yaml with the real date; its data terms ended that day, so they fail on main from 2026-12-15 on (3 red with stage2.terms_today set to 2026-12-15, 4 green with 2026-12-14). Pull request 586 swaps the example model to glm-5.3-flash (valid until 2027-01-05), which only moves the date. Fix at the root: these tests pin the terms date or use the synthetic records of tests/terms_fixtures.py. Not searched completely: which other tests depend on a real valid_until; next known dates 2026-12-31 (deepseek-v4.1-flash) and 2027-01-05. P2 is the night session's default, not the maintainer's word. Class: bounded.
