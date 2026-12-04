---
title: "Research — night-allow-list"
class: bounded
status: draft
implementation_status: none
date: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-oswk
owner: Data Architect
provenance: human-written
tags: [research]
---

# night allow list — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-oswk)

> Class: bounded. A /night slash command in tools/claude-code/ opens, from a running session, a new terminal running python3 ~/.claude/night.py with a start message (maintainer, 2026-11-16). The same change carries the night allow list into tools/claude-code/night-settings.json, which tonight exists only by hand in ~/.claude/night-settings.json. Measured 2026-11-16T22:55Z in run 2026-11-16-a: its rules Edit(/Users/mikypiky/coding-harness/**) and Write(...) do not match - a single leading slash is relative to the settings file (the overlay in a temp dir), the absolute form is //path - so every repository Edit/Write is denied under dontAsk; compound shell commands with touch/echo/test are denied too. Hints: stage2.py session already opens a Terminal window (house rule 9, one entry point), and the list must not hard-code the maintainer's home path.
