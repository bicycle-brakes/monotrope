---
title: "Research — night-status"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.16
owner: Data Architect
provenance: human-written
tags: [research]
---

# night status — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-a6ns.16)

> Class: bounded.
>
> Why (measured 2026-12-15 on the transcripts of night run 2026-12-13-a, unique tool calls): the night session made 4,320 tool calls, 3,561 of them shell commands, among them 744 grep, 300 date, 211 sleep and 186 tail; the watch session made 2,048, among them 331 gh pr list, 163 git fetch and 157 sleep. The built-in search tool was used 0 times. The night session was compacted 13 times, the watch session 5 times, and both reported wrong counts. scripts/jobs.py knows start, list and stop only.
>
> What: (1) `jobs.py wait` blocks until a named job, or any running job, has ended and prints its exit code and the end of its log; (2) one read-only status command prints, in one call and as schema-validated JSON plus a short text, the running and recently ended jobs, the open pull requests with their check state, the merge queue, the head of origin/main and the lanes (scripts/lanes.py). House rule 11 (code before prose). Related: coding-harness-d4ty, coding-harness-zaqf.
