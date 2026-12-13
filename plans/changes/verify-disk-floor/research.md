---
title: "Research — verify-disk-floor"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-87b0
owner: Data Architect
provenance: human-written
tags: [research]
---

# verify disk floor — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-87b0)

> Class: bounded. On 2026-11-01 about 19:40 UTC the disk filled (ENOSPC) while four lane jobs and make verify ran; every command stopped, including Claude Code's own temp files. The verify admission (bead coding-harness-p6mu) enforces a memory floor but no disk floor. Add a free-disk floor to the admission and let a waiting job report it, as it reports the memory floor. Found during the five-lane night 2026-11-01/02.
