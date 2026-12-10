---
title: "Research — pi-pin-1-8-0"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-r2cn
owner: Data Architect
provenance: human-written
tags: [research]
---

# pi pin 1 8 0 — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-r2cn)

> MEASURED 2026-12-09 14:08 UTC: the catalog at https://pi.dev/api/models/providers/opencode-go depends on the pi-version the caller sends. With the pin 1.5.0 it lists 33 models; with 1.8.0 (latest, published 2026-12-03) 34. Missing under the pin: muse-ember-1.1-free, subq-savant-1.4-free, glm-5.4, minimax-m4, step-5, hy4-flash, beam-contributor, longcat-2.5, gemini-decision-1, gpt-6-luna-decision, jev-1.14. Listed only under the pin: beam-free, hy3, hy4-flash-free, hy4-preview, kimi-k2.7-code, longcat-2.0, longcat-2.5-free, mimo-v2.5, mimo-v2.5-pro, step-5-preview. Versions 1.6.0 and 1.7.0 get 29 models.
>
> WHAT: change the pin in tools/pi/package.json, regenerate the lock file, pass the offline contract suite (tools/pi/README.md, ADR 0019); then read which declared models, exclusions and skip records in model-endpoints.yaml name ids the new catalog no longer has (longcat-2.0, beam-free, hy4-flash-free and others) and say what happens to each.
>
> MAINTAINER 2026-12-09: wants Muse Ember 1.1 Free in the free swarm; the Zen page's line ('Not used for model training. Data is retained for 30 days.', https://opencode.ai/docs/zen, read 2026-12-09) is accepted as the source of its terms although the Go page does not list the model yet. The free stage admits -free ids as a class, so no entry is needed; it must not go onto the exclusion list for 'terms unknown'. subq-savant-1.4-free arrives with the same move: the Go page says no training, requests retained and may be reviewed.
>
> NOT MEASURED: whether Pi 1.8.0 passes the contract suite; whether any model answers.
