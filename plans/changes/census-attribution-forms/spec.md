---
title: "Spec — census-attribution-forms"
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
produced_by: {kind: llm-session, name: codex, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, research-census]
class: bounded
appetite: 2
adr_files: []
---

# Spec — census-attribution-forms

The research census recognises model attribution across the written producer fields and YAML container forms (bead `coding-harness-w5wi`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `648db86a8`, the census uses the loaded `produced_by` value for its trigger: a later duplicate hides an earlier attribution, and YAML ordered maps and sets can load into forms the trigger does not recognise (`research.md`, Runner exploration, 2026-12-14). The existing checks already report duplicate fields and invalid producer metadata, but they do not run if no trigger fires.

## Terms

**Model attribution** is a `model` key of any value or `kind: llm-session` within a written frontmatter `produced_by` field, including its YAML containers. A model mentioned only in another field or in the body is not attribution.

## Acceptance criteria

1. When any written `produced_by` field contains model attribution, the census runs its existing metadata checks even if another duplicate field hides it in the loaded header.
   *Refuted by:* An earlier attributed field followed by a human producer, with no other trigger, escapes the checks.
2. When a `produced_by` field contains model attribution in a YAML ordered map or set, the census runs its existing metadata checks.
   *Refuted by:* An ordered map or set containing a `model` key or `kind: llm-session`, with no other trigger, escapes the checks.
3. When the written producer attribution triggers the checks, the census reports each applicable existing metadata defect.
   *Refuted by:* A duplicate producer field or invalid producer form, provenance, review or date lacks its applicable existing finding.
4. When a file has no publication evidence, written producer attribution or `ai-drafted-reviewed` provenance, the census leaves it outside publication metadata validation.
   *Refuted by:* A human producer or a model mentioned only outside `produced_by` triggers those checks.
5. When an existing publication, producer or provenance trigger applies, the census retains its existing findings and valid publications remain free of findings.
   *Refuted by:* An existing trigger loses a finding or a valid publication gains one.
6. When written producer attribution triggers validation without publication evidence, the census does not require a publication program and date on that account alone.
   *Refuted by:* The census reports `produced_by: missing publication program/date` solely because of attribution.
7. When adoption exemptions are requested, findings from the newly recognised attribution follow the existing adoption rule.
   *Refuted by:* An unchanged pre-adoption file is reported, or a modified, untracked, post-adoption or unreadable-history file is exempted.
8. When a newly attributed file has the opening skeleton notice, the census emits the existing notice finding.
   *Refuted by:* Such a file with no other trigger has no notice finding.

## Non-goals

Changing the metadata contract, publication evidence reader, adoption policy, historical research, model routing, or the wording of the opening-notice finding is outside this fix.

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with code: none beyond this change's artifacts.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-w5wi` and its last commit carries `Closes-Bead: coding-harness-w5wi`.
- Special runs: none.

## Open decisions

[DETAIL] The two-hour phase-4 appetite matches the neighbouring bounded census fix; it is a stop including repairs, not an estimate.

[DETAIL] Existing findings remain the output for invalid tagged forms, because the interview record excludes a new finding kind.
