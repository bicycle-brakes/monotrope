---
title: "Research — research-blocking-items"
status: draft
implementation_status: none
date: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-6swr
class: feature
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# research blocking items — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-6swr)

> Maintainer 2026-12-11 (relayed by the watch session, verbatim): 'ja, mach das', quoting this proposal of the watch session: 'Jede Recherche dieser Nacht hat 70 bis 100 offene Punkte erzeugt: 72 beim Umbau, 104 beim Standard, 79 beim Merge-Befehl. Jeder davon sperrt den Entwurf, bis du ihn einzeln oder gesammelt beantwortet hast. Viele sind Doppelungen oder Randfragen. Diese Regel hält dich heute am längsten auf. Vorschlag, nicht umgesetzt: Nur die Punkte sperren, die die Recherche selbst als echte Entscheidung einstuft. Der Rest läuft mit einer Empfehlung weiter und steht zur Durchsicht in der Übergabe.' Difficulty: today's labels do not discriminate (session-roles: 97 of 104 items carry 'decision', counted by the watch session; lane-sync run 820f57c7: 71 decision and 7 disagreement of 79, counted by the night session 2026-12-11). The judge needs a new rating (blocking / with recommendation) and must merge duplicates; every non-blocking item carries its recommendation in the report, and the handover lists them for review. Affected, read 2026-12-11 on origin/main 79d769e4b: scripts/research_handoff.py (derive_inventory builds the hand-off list; kinds decision/disagreement/neighbour), scripts/stage2_research_run.py:3034 (the judge's run calls it), scripts/check_research_handoff.py (the gate; line 16: 'no agent waiver and no prose reading counts'); scripts/stage2.py only names the gate's paths (:15890). Not read: whether the stage2 module refactor (coding-harness-vg9) moves stage2_research_run.py. A rule change at a gate: decision pull request, the maintainer enqueues.
