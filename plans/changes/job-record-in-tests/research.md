---
title: "Research — job-record-in-tests"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1cza
owner: Data Architect
provenance: human-written
tags: [research]
---

# job record in tests — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-1cza)

> Full make verify of 2026-12-12 about 23:30 UTC in the no-system-python lane (job 500c5c, three runner jobs on the machine): tests/test_stage2.py::test_a_timeout_kills_the_whole_process_group and ::test_a_timeout_does_not_wait_for_an_escaped_descendant failed ('communicate() got multiple values for argument timeout' from the test's fake popen, then 'never wrote its grandchild's complete pid'). Same run: test_a_signal_during_process_creation_leaves_no_child[True-SIGTERM] (known, bead coding-harness-oag7). Alone all pass (6 passed in 5.66 s). The change under test does not touch scripts/stage2.py. The double's communicate(timeout=None) refuses the positional input that subprocess.run passes; why that call reaches the double only sometimes was not established.
