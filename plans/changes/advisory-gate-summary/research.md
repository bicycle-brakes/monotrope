---
title: "Research — advisory-gate-summary"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-rj7b
owner: Data Architect
provenance: human-written
tags: [research]
---

# advisory gate summary — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-rj7b)

> Class: bounded (proposed 2026-10-31). Gate output inside existing behaviour, no ADR.
>
> Seen 2026-10-31: every full make verify log (e.g. the l7sc measurements, scratch logs meas-4.log and meas-8.log) carries thousands of 'MD013/line-length' and 'MD060' lines from the advisory markdownlint gate before 'VERIFY GREEN'; the runner's failure diagnostics then quote them as the run's last lines ('Standard error of the whole run, last lines'), which buries the gate that actually failed (seen in go-access-point findings.md, 2026-10-31).
>
> Needed: an advisory gate on a green or red run prints a count and the first few lines, the full list goes to a file; the runner's diagnostics quote the blocking gates first. A test runs the gate list with a noisy advisory gate and checks the summary.
