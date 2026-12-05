---
title: "Research — flash-spec-round"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-1ajx
owner: Data Architect
provenance: human-written
tags: [research]
class: architectural
neighbours: []
---

# flash spec round — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-1ajx)

> Class: architectural (it changes who reviews phase 2a first; ADR 0007 as amended by ADR 0011 and ADR 0016 names Opus 5.5 as the 2a reviewer) — confirm at explore.
>
> Maintainer request 2026-11-18: before the first Opus 5.5 spec review (phase 2a), every spec gets one mandatory review round on OpenCode Go through Pi with three Flash models (the review loop's Flash swarm, ADR 0021: the three cheapest reachable admitted models, availability reported through prepare-loop first). The orchestrator triages that round's rows (real decisions to the maintainer, details decided with reasons, rule of 2026-11-18), the draft verb repairs the spec, and only then does the first Opus round run.
>
> Why: the Opus rounds of 2026-11-17/18 raised 5-10 rows per round on every lane (L1, L5, L8, L9, e82i), many of them shallow; cheap Flash models can catch those first, so the paid Opus rounds see a cleaner spec and the three-round limit is reached less often.
>
> Scope to explore: one entry point (scripts/stage2.py spec-review, house rule 9) with the Flash round as a declared stage of it, not a second verb beside it; reuse of the review-loop swarm selection and leak check; the record in findings.md (dimension SPEC); interplay with bead coding-harness-ttic (mandatory spec review, fingerprint of the reviewed spec, DeepSeek fallback via Pi, central config) — this bead builds on it; doctrine in docs/WORKFLOW.md, prompts/02a-spec-review.md, AGENTS.md.
>
> Open questions for the interview (recommendations by the orchestrator): (1) does the Flash round count toward the three-round limit? Recommended: no, it is a pre-round; the limit counts Opus rounds. (2) what if fewer than three Flash models are reachable? Recommended: run with those reachable, at least one, otherwise skip the round with a recorded reason, never block. (3) is the Flash round also run under --stage2-off? Recommended: yes, it is Pi, not Claude.
