---
title: "Spec — census-producer-kind"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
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

A model key in a frontmatter producer record triggers the existing publication metadata checks even when the producer kind or provenance is defective (bead `coding-harness-4bhp`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `14f597257`, the research census only recognises producer attribution by `kind: llm-session`; a research header naming a model without that kind and claiming human provenance can escape validation, including missing review and dates (`research.md`, Runner exploration, 2026-12-12).

## Terms

**Model attribution** means a mapping in the frontmatter `produced_by` field, whether a single mapping or an item in a list, that has a `model` key of any value or has `kind: llm-session`. A human producer record has neither. A top-level `model`, a body audit line, or a model name in `name` or `version` is not model attribution.

## Acceptance criteria

1. When a frontmatter `produced_by` mapping contains a `model` key, the census runs the existing metadata checks even if its kind or the file's provenance is missing or invalid.
   *Refuted by:* A single mapping or list item with a malformed model value and defective kind or provenance escapes the raw checks.
2. When those checks run, the census reports each applicable existing metadata defect, including producer kind, provenance, review and dates.
   *Refuted by:* An applicable defect has no corresponding raw finding.
3. When a file has no publication evidence, no model attribution and no `ai-drafted-reviewed` provenance, the census leaves it outside publication metadata validation.
   *Refuted by:* Such a file with a human producer record, a top-level model key, a model name in `name` or `version`, or a model in a body audit line receives a publication metadata finding solely on that account.
4. When a file has publication evidence, model attribution via `kind: llm-session`, or `ai-drafted-reviewed` provenance, the census retains the existing checks and findings.
   *Refuted by:* An existing trigger alone no longer reports a defect it reported before this change, or a valid publication gains a finding.
5. When a `model` key triggers the checks and the opening skeleton notice remains, the raw census reports the existing opening-notice finding.
   *Refuted by:* A model-attributed file with defective kind, no publication evidence and the opening notice lacks that finding.
6. When a `model` key triggers the checks without publication evidence, the census does not report missing publication program/date on that account alone.
   *Refuted by:* An otherwise valid model-attributed file without publication evidence receives that finding.
7. When adoption exemptions are requested, findings triggered by a `model` key follow the existing adoption rule, including the opening-notice finding.
   *Refuted by:* An unchanged file last committed before adoption is reported for such findings, or a modified, untracked, post-adoption or unreadable-history file is exempted.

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

[DETAIL] The criteria use the record boundaries and trigger semantics settled in `decisions.md` (Flash spec round); naming them explicitly makes the regression cases reproducible without changing that settlement.

[DETAIL] S-1: model attribution is read from the loaded value of `produced_by`, as the existing kind test reads it; where the field is written twice the later one counts, and reading every written copy is outside this change.

[DETAIL] S-2: the regression cases for criteria 1 and 5 use the one combination that escapes today: a `model` key, no `kind: llm-session`, provenance other than `ai-drafted-reviewed` and no publication evidence.

[DETAIL] S-3: the regression case for criterion 6 uses that same combination and asserts that `produced_by: missing publication program/date` is absent.
