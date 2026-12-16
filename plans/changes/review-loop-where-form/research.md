---
title: "Research — review-loop-where-form"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-76os
owner: Data Architect
provenance: human-written
tags: [research]
---

# review loop where form — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-76os)

> Found in night run 2026-12-10-a (2026-12-11). Priority P1 proposed by the night and the watch session, to be confirmed by the maintainer. scripts/stage2_review_lenses.py admit_rows (criteria 27 and 28 of change review-fewer-rounds, focused lenses, merged with PR #540 on 2026-12-10 22:49Z) refuses every seat row without a parsed file and line ('no file and line (line 0 names an absent item)'); the rows are kept only as text under 'Kept from the loop record' and never reach triage. Measured on 2026-12-11 (grep over findings.md and the loop records): no-work-lost 7 rows dropped (deepseek-v4.1-flash N1-N5, step-5-preview NWL-1/NWL-2; its round 1 showed '0 rows from 2 of 2 members' and phase 6 then found P6-1/P6-2 MAJOR and P6-3 - the same gaps); pi-pin-1-8-0 3 rows (glm-5.3-flash SP-1 MAJOR, SP-2, SP-3); session-launch-length 2 rows (mimo-v2.6-flash R1-1 MAJOR, R1-2); runner-call-time-limits and implement-stop-report 0. The seats wrote Where as prose (paths with sections, test ids, line ranges in words), so the rule works as specified and still loses findings; a lane that reports 0 admitted rows is shown as clean. Goal: a row without a parseable location is repaired (asked again, or its first tracked path taken) or surfaced to the orchestrator for triage, never silently dropped; the loop's round line counts dropped rows. Changes scripts/stage2_review_lenses.py / stage2.py: after the module split (coding-harness-vg9).
