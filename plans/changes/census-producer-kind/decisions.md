---
title: "Decisions — census-producer-kind"
category: decisions
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-4bhp
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — census-producer-kind

## SKIP · interview

status: skipped
reason: bounded bug with the fix named in the bead — `scripts/research_census.py` returns no finding for a research file whose `provenance` says `human-written` and whose `produced_by` entry lacks `kind`, although the entry names a model; the bead states the rule ("explicit model attribution triggers validation even when kind or provenance is defective"). It is a follow-up of a reproduced phase-6 finding of change explore-provenance, and the maintainer asked on 2026-11-09 for it to be filed as a follow-up bead. No choice is left for an interview.
