---
title: "Decisions — research-synthesis"
class: bounded
status: draft
implementation_status: none
date: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-0yui
owner: Data Architect
provenance: ai-drafted-reviewed
review: {status: pending, approved_by: null, approved_at: null}
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-04"}
tags: [decisions]
---

# research synthesis — Decisions

## SKIP · interview

status: skipped
reason: "Bounded change whose content the maintainer set in the bead (2026-11-25, coding-harness-0yui): the rendered synthesis, the sidecar evidence files and the one shared reader; run under the standing grant for bounded changes of 2026-11-25."

## Details decided by the orchestrator

- **[DETAIL] Evidence files carry the registry header.** Every
  `research-evidence/<run>.md` gets the required front matter with class
  `ai-drafted-reviewed`. `provenance.yaml` and `scripts/plans_registry.py`
  therefore need no exception, and no file reserved for the maintainer changes.
- **[DETAIL] The Markdown gate stays as it is.** It reports and does not block;
  `decisions/gates.yaml` is the maintainer's and is not edited here. The
  decision pull request is not needed for this change.
- **[DETAIL] Review diffs leave the evidence out.** The diff a paid review round
  reads skips `research-evidence/`; the leak check reads it.
- **[DETAIL] Old records stay where they are.** Archived changes keep their
  records inside `research.md`; nothing is migrated, and the shared reader
  accepts both forms.
- **[DETAIL] Resume freezes the sidecar too.** A resumed run binds the bytes of
  its evidence file the same way it binds `research.md` today.
- **[DETAIL] The census reads the sidecar through the shared reader.** A run
  counts for the day and program its evidence file names.
