---
title: "Research — kit-probe-red-cases"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-f921
class: bounded
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# kit probe red cases — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-f921)

> Class: bounded.
>
> Measured 2026-10-27 on origin/main (6342532b) with python3 scripts/kit/probe.py: BLOCK, 2 red cases without a declared reason - tests.test_ci::test_runner_reports_what_it_cannot_run and tests.test_ci::test_the_runner_still_admits_what_it_cannot_do_at_all; 1200 of 1244 cases carry into a foreign repository. Either the two tests are made independent of this repository's inventory, or they get a reason in probe.REIST_NICHT. Found while adding the kit templates of coding-harness-2pj7.
