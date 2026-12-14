---
title: "Decisions — census-producer-kind"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-4bhp
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — census-producer-kind

## SKIP · interview

status: skipped
reason: bounded bug with the fix named in the bead — `scripts/research_census.py` returns no finding for a research file whose `provenance` says `human-written` and whose `produced_by` entry lacks `kind`, although the entry names a model; the bead states the rule ("explicit model attribution triggers validation even when kind or provenance is defective"). It is a follow-up of a reproduced phase-6 finding of change explore-provenance, and the maintainer asked on 2026-11-09 for it to be filed as a follow-up bead. No choice is left for an interview.

## Flash spec round — settled by the orchestrator (2026-12-12)

Fifteen rows of the cheap first round (deepseek-v4.1-flash, five passes), all taken; they fall into four groups. Each settlement stays inside the bead's text; the Opus round reviews the result. Nothing here was run.

- **FS-1 · what counts as model attribution (F1-1, F1-2, F2-1, F4-1, F4-3, F5-1, F5-3):** attribution is read from the records of the frontmatter `produced_by` field only, single or in a list. A record attributes a model when it has a key `model` (whatever its value) or its `kind` is `llm-session`; the existing `kind` test stays. A top-level `model` key, a `Stage-2 call` line in the body and a model name inside `version` or `name` do not count. A "human producer record" in this spec is a record with neither the `model` key nor `kind: llm-session`.
- **FS-2 · the existing triggers stay (F1-4, F3-1):** publication evidence and `provenance: ai-drafted-reviewed` keep triggering the checks as today. A file is outside publication metadata validation only when it has none of the three: no publication evidence, no attributing record, no `provenance: ai-drafted-reviewed`. Nothing reported today stops being reported.
- **FS-3 · the opening-notice finding (F1-3, F2-2, F3-2, F4-2, F5-2):** a record with a `model` key is attribution like `kind: llm-session` today, so it reaches the same checks, including "opening skeleton notice over published research". A defective `kind` must not change what the census reports.
- **FS-4 · missing publication (F2-3):** "publication program/date" is demanded only when the body holds publication evidence, as today. A `model` key alone never produces `produced_by: missing publication program/date`.

## Opus round 1 — settled by the orchestrator (2026-12-12)

The three small rows S-1 to S-3 are taken together: the trigger reads the loaded value of `produced_by`, and the regression cases use the one combination that escapes today, as the three detail answers in the spec say.

