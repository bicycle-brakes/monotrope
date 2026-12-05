---
title: "Research — runner-caller-profile"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-m77s
owner: Data Architect
provenance: human-written
tags: [research]
class: bounded
---

# runner caller profile — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-m77s)

> Class: bounded.
>
> Why: on 2026-11-24 every Opus spec-review call for isolated-writing-attempts failed twice with 'claude call failed: exit 1' and fell back to deepseek-v4.1-flash, although Opus answered in the calling session (profile ~/.claude-mp). Measured 2026-11-24 ~19:40 CET with the runner's allow-listed environment: without CLAUDE_CONFIG_DIR claude answers 'You've hit your 5-hour limit · resets 8:10pm (Europe/Berlin)'; with CLAUDE_CONFIG_DIR=~/.claude-mp it answers OK. Cause: scripts/stage2.py ENV_ALLOW (line ~458) does not list CLAUDE_CONFIG_DIR, and run_work_model passes foreign_env({}) for Claude routes, so the call always uses the default profile.
>
> What (maintainer decides): either pass CLAUDE_CONFIG_DIR through for non-GLM Claude routes (the call then uses the caller's account), or keep the default profile deliberately and record that in docs/WORKFLOW.md and the refusal text, so a limit on the default profile is named instead of an opaque exit 1.
