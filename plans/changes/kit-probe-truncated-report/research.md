---
title: "Research — kit-probe-truncated-report"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-lny3
owner: Data Architect
provenance: human-written
tags: [research]
---

# kit probe truncated report — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-lny3)

> scripts/kit/probe.py::_faelle checks that junit.xml exists, then calls ET.parse on it. If the pytest run is killed while writing, the ParseError leaves the probe as a traceback; pytest's return code and stderr are discarded too. The gate still fails, so nothing passes wrongly, but the CI log reads like a bug in the probe. Existed before change queue-test-red-in-probe; raised there in loop round 2 (2026-12-14) by deepseek-v4.1-flash (H2-1) and qwen3.8-flash (R2-2), rows not admitted by the runner because they name no line. Read in the code, not reproduced. Priority is the night session's default.
