---
title: "Decisions — census-attribution-forms"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-w5wi
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — census-attribution-forms

## SKIP · interview

status: skipped
reason: A bounded bug fix in one function group of `scripts/research_census.py` whose gap the bead states: a research file whose `produced_by` names a model can stay without any finding when the field is written twice or carries a YAML `omap` or `set` form (bead coding-harness-w5wi). On 2026-12-14 the maintainer let the night session fill the free lane places with P1 and P2 bugs that leave `scripts/stage2.py` unchanged (answer 'A', relayed by the watch session, 08:53 UTC).

## Decided by the agent

[DETAIL] Model attribution is decided from the header as written: every `produced_by` field of the frontmatter counts, and a `model` key or `kind: llm-session` counts whatever YAML tag holds the producer record (record level only; a plain list nested inside the field's list is not a record). Reason: the loaded value hides an earlier copy and turns tagged forms into pairs or a set. This lifts the limit that the neighbouring change census-producer-kind set for itself in its open decision S-1 ("reading every written copy is outside this change"); the marks of attribution (`model`, `kind: llm-session`) are those of that change, and this change widens where they are read: every written copy, tagged containers, set members and merged keys (spec.md, Terms and Open decisions).

[DETAIL] A file that the written form shows to be model-attributed gets the census's existing checks and findings. No new finding kind is added.

[DETAIL] The two MINOR rows the bead also names (the wording "published research" on a file without publication evidence) stay out: they change a message, not which file is checked.
