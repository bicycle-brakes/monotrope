---
title: "Spec — census-attribution-forms"
status: draft
implementation_status: done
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

**Model attribution** is a `model` key of any value, or `kind: llm-session`, of a **producer record**: the mapping in a frontmatter `produced_by` field, or each item of its list. A record counts in every form YAML lets it be written, whatever its tag: a mapping, a set (its members are keys), or an ordered map or pair list (its pairs together are the record). Nothing nested deeper inside a record counts, and a model named in another field or in the body is not attribution. **Written** attribution is attribution in any `produced_by` field as it stands in the frontmatter text, a field a later duplicate hides included; it counts in addition to what the loaded header already triggers.

## Acceptance criteria

1. When a file has written attribution, the census runs its existing metadata checks even if a duplicate field hides it in the loaded header.
   *Refuted by:* An earlier attributed field followed by a human producer, with no other trigger, escapes the checks.
2. When the attributed record is written as a set, an ordered map or a pair list, alone or as a list item, the census runs its existing metadata checks.
   *Refuted by:* Such a record with a `model` key or `kind: llm-session`, with no other trigger, escapes the checks.
3. When written attribution triggers the checks, they run unchanged on the loaded header: a hidden duplicate is reported as the duplicate field, and a tagged form draws the findings its loaded value draws today.
   *Refuted by:* A check reads a hidden copy or rebuilds a record from a tagged form, or a finding the loaded value draws is missing.
4. When a file has no publication evidence, no written attribution and no `ai-drafted-reviewed` provenance, the census leaves it outside publication metadata validation.
   *Refuted by:* A human producer, a `model` key nested deeper than the record, or a model mentioned only outside `produced_by` triggers those checks.
5. When an existing publication, producer or provenance trigger applies, the census retains its existing findings and valid publications remain free of findings.
   *Refuted by:* An existing trigger loses a finding or a valid publication gains one.
6. When adoption exemptions are requested, findings from the newly recognised attribution follow the existing adoption rule.
   *Refuted by:* An unchanged pre-adoption file is reported, or a modified, untracked, post-adoption or unreadable-history file is exempted.
7. When a newly attributed file has the opening skeleton notice, the census emits the existing notice finding.
   *Refuted by:* Such a file with no other trigger has no notice finding.

## Non-goals

Changing the metadata contract, the publication program and date check, the publication evidence reader, adoption policy, historical research, model routing, or the wording of the opening-notice finding is outside this fix.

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

[DETAIL] S-1: every key as written counts, one that a later key of the same record hides included.

[DETAIL] S-2: the existing checks stay as they are, the duplicate-key walk over every written field included; criterion 3 forbids a new check that reads a hidden copy or rebuilds a record, not what the existing walk already reports.

[DETAIL] S-3: a merge key is a way to write a record, so the keys it merges into a record count, one level as YAML merges them.

[DETAIL] S-4: a value written in a set counts as written, so a set written with `kind: llm-session` is attributed.

[DETAIL] S-5: a sequence is one record only by its tag, `!!omap` or `!!pairs`; a plain list inside the field's list is nested deeper and does not count.

[DETAIL] S-6: merges are followed as far as YAML resolves them, a merge inside a merged mapping included; the words "one level" in the S-3 answer refer to the record the keys end up in, not to the number of merge steps.

[DETAIL] S-7: a merged key that the record's own key overrides is not part of the record, because YAML does not merge it; the S-1 answer is about a key written twice in the same mapping.

[DETAIL] Existing findings remain the output for invalid tagged forms, because the interview record excludes a new finding kind.
