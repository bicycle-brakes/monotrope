---
title: "Research — model-catalog-catch-up"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-xzjs
owner: Data Architect
provenance: human-written
tags: [research]
class: bounded
---

# model catalog catch up — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-xzjs)

> Class: bounded. Measured by prepare-loop on 2026-11-12 18:06 UTC: mimo-v2.5 and mimo-v2.5-pro answer 410 ModelDeprecated (successors mimo-v2.6-flash and mimo-v2.6-pro are reachable and already declared); deepseek-v4-pro, glm-5.2, glm-5.3, grok-4.7 and kimi-k3 answer 403 'Model access is disabled' (a setting in the operator's console, the maintainer decides whether to enable or to remove them). Reported by a sub-agent, not verified: the free rule's exclusion list names longcat-2.5-preview-free while the live catalog lists longcat-2.5-free, so the exclusion may not match; and the probe verb's docstring says 'No record is written' while a probe run left findings.md modified. Six terms readings expire on 2026-11-16 (longcat-2.0, glm-5.3-flash, qwen3.8-flash, gpt-6-luna, claude-haiku-5-5, minimax-m3). Wanted: model-endpoints.yaml without the deprecated ids, the exclusion name checked against the catalog, the probe docstring or behaviour corrected, the terms re-read or the models dropped. model-endpoints.yaml is a decision file: the change comes as a decide pull request.
