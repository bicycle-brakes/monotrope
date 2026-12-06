---
title: "Research — stale-claims"
status: draft
implementation_status: none
date: 2026-12-06
last_reviewed: 2026-12-06
updated: 2026-12-06
supersedes: null
superseded_by: null
bead: coding-harness-3npe
owner: Data Architect
provenance: human-written
tags: [research]
---

# stale claims — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-3npe)

> Found 2026-12-06 (outdated-bead check, maintainer asked how it happens): 29 beads stood in_progress, idle since 2026-11-13..28, most with a branch 1,100-2,100 commits behind main; 5 had no branch at all. Cause: in_progress is set when a lane starts and never reset when a session ends (login expiry, budget, context), many lanes were started in one burst (15 last touched 2026-11-21/22) while a night runs at most 3, and handovers list only running lanes. Build: (1) a check in the session-start hook and the night heartbeat that lists in_progress beads whose branch has no commit for 7 days (or that have no branch), (2) the rule and a runner or tools step: parking a lane sets the bead back to open with a note naming the branch, (3) the handover lists every in_progress bead, not only the running lanes. Related: coding-harness-bxxt.4 (merged worktree cleanup), coding-harness-5q2p (lane watch).
