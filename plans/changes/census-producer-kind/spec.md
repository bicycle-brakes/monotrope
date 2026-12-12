---
title: "Spec — census-producer-kind"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-4bhp
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, research-census]
class: bounded
appetite: 2
adr_files: []
---

# Spec — census-producer-kind

Explicit model attribution in research metadata triggers the existing publication metadata checks even when the producer kind or provenance is defective (bead `coding-harness-4bhp`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `14f597257`, the research census only recognises producer attribution by `kind: llm-session`; a research header naming a model without that kind and claiming human provenance can escape validation, including missing review and dates (`research.md`, Runner exploration, 2026-12-12).

## Acceptance criteria

1. When any producer record explicitly contains a `model` field, the census checks the research file against the existing publication metadata contract even if the record's kind is missing or invalid and provenance is missing or invalid.
   *Refuted by:* A single producer or a producer in a list has a model field and defective kind or provenance, yet its metadata defects are not reported in the raw census.
2. When that check runs, the census reports each applicable existing metadata defect, including defective producer kind, provenance, review and dates.
   *Refuted by:* A model-attributed file with those defects omits any corresponding diagnostic from the raw census.
3. When a human-written research file has no model attribution or publication evidence, the census leaves it outside publication metadata validation.
   *Refuted by:* Such a file receives publication metadata findings solely because it has a human producer record.
4. When adoption exemptions are requested, model-attributed metadata findings follow the existing adoption rule.
   *Refuted by:* An unchanged file last committed before adoption is reported for metadata defects, or a changed or post-adoption file is exempted.
5. When a file has existing valid model attribution or visible publication evidence, its census results retain the existing contract.
   *Refuted by:* A valid publication gains findings, or a defective one loses an existing diagnostic.

## Non-goals

Changing the metadata contract, publication evidence reader, adoption policy, existing research files, or model routing is outside this fix.

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with code: none beyond this change's artifacts.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-4bhp` and its last commit carries `Closes-Bead: coding-harness-4bhp`.
- Special runs: none.

## Open decisions

[DETAIL] Treat presence of the `model` field as explicit attribution even when its value is malformed: otherwise the invalid value could suppress the existing model-value diagnostic. This reversible interpretation keeps human records without a model field exempt.
