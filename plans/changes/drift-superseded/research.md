---
title: "Research — drift-superseded"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-0vzd
owner: Data Architect
provenance: human-written
tags: [research]
---

# drift superseded — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-0vzd)

> scripts/plans_registry.py asks every artefact of a closed bead for implementation_status done and an archive place; a change that was re-sliced and replaced can truthfully say only status superseded, so 12 drift lines stay (model-registry-core and one-model-registry, bead coding-harness-h3mp, PR #563). Maintainer 2026-12-12 23:54 UTC, relayed by the watch session: yes, count superseded as settled, only when the folder names its successor (superseded_by) and that successor exists; without the pointer the line stays. Test both cases. A small change of its own, not inside PR #563; rank after the runner split and the running lanes. Note: only spec.md of the two folders carries superseded_by today; whether the other artefacts need it or follow their folder's spec is for the change to settle.
