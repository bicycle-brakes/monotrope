---
title: "Research — go-terms-renewal"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-zl2l
owner: Data Architect
provenance: human-written
tags: [research]
---

# go terms renewal — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-zl2l)

> Class: bounded. Maintainer, 2026-12-10 (N2 of the block on the night report, relayed by the watch session and confirmed in the night session's window at 10:38 UTC). TIME-CRITICAL: before 2026-12-14. WHAT: read the OpenCode Go privacy page afresh and renew, under ADR 0022, by 30 days every entry with valid_until 2026-12-14 in model-endpoints.yaml (or in model-registry.yaml once coding-harness-psfl is merged). Take qwen3.7-plus out of the active review ladder for now (see coding-harness-8kht: it hits the 45-minute round limit again and again). Checked by the watch session on origin/main e86b714f2: 13 entries, all read 2026-11-14, 9 without a reason. Seen by the night session: the runner prints the expiry notice for twelve Go models on every loop call; after the date it no longer admits them. TO SETTLE FIRST: (a) which page is the source — the block names https://opencode.ai/v2/docs/console/go/, the file gives https://opencode.ai/docs/go; not checked by anyone. (b) On origin/main there is no purpose named review_ladder; qwen3.7-plus stands in the endpoint's model list. The purpose arrives with the unmerged registry changes (coding-harness-wq1m, coding-harness-psfl), so the change must say what it does in both states. (c) Four of the entries (beam-free, mimo-v2.5, mimo-v2.5-pro, step-5-preview) leave the model list with change pi-pin-1-8-0, decision Q-1 (coding-harness-r2cn); their dated records stay as evidence and need no renewal. Each renewed record names the page, the date read and the sentence it rests on; a term that cannot be read is reported, not carried over.
