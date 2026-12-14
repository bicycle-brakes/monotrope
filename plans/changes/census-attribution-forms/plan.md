---
title: "Plan — census-attribution-forms"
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
tags: [plan, research-census]
---

# Plan — census-attribution-forms

```text
For you: Research with model attribution in any written producer field or YAML container receives the existing metadata checks.
Done when: Regression tests cover the written forms, existing behaviour and adoption, and verification passes.
Appetite: 2 hours for phase 4, including repairs; stop at the limit.
Not now: Changes to the metadata contract, adoption policy, publication reader, historical research or notice wording.
Pre-mortem: suppose it failed: most likely because a written attribution is still hidden by YAML loading.
Starts unless you say stop.
```

## Steps

1. In `scripts/research_census.py`, inspect every written top-level `produced_by` value, one merged into the header included, for a `model` key or `kind: llm-session` of a producer record (the mapping, or each list item), whatever tag holds it, ordered maps, pair lists and sets included, and no deeper; retain the existing loaded-header validation, findings, other triggers, unreadable-file handling and adoption policy. Handle aliases and recursive structures without hanging, and do not treat unrelated scalar text as a key.
2. In `tests/test_explore_provenance.py`, add file-level regressions with no other trigger for earlier and later duplicate fields, ordered maps and sets, both attribution forms and invalid metadata; cover non-attribution, existing triggers, publication evidence, notice and adoption. Assert specific findings and termination on recursive YAML.
3. Run `python3 -m pytest tests/test_explore_provenance.py`, then full verification below. Do not edit the publication reader, adoption policy, historical research or notice wording.

The Explore record names route `haiku`, endpoint `claude-code-plan`, and model `claude-haiku-5-5`; it does not state a Stage-1 fallback or its reason. The change's `spec.md`, `plan.md` and `findings.md` record scope, execution and review; no design is due for a bounded change. No other files are planned.

```sh
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: tests/test_explore_provenance.py::test_census_written_duplicate_producer_attribution — an attributed duplicate hidden by a later producer escapes validation
- 2: tests/test_explore_provenance.py::test_census_tagged_producer_attribution — an attributed ordered map or set escapes validation
- 3: tests/test_explore_provenance.py::test_census_written_attribution_reports_metadata_defects — an applicable existing finding is missing
- 4: tests/test_explore_provenance.py::test_census_written_nonattribution_stays_exempt — unrelated model text or a human producer triggers validation
- 5: tests/test_explore_provenance.py::test_census_existing_triggers_retained — an existing trigger loses a finding or a valid publication gains one
- 6: tests/test_explore_provenance.py::test_census_written_attribution_obeys_adoption — adoption exempts or reports the wrong files
- 7: tests/test_explore_provenance.py::test_census_written_attribution_checks_opening_notice — a newly attributed file loses its notice finding

## Time used

2026-12-14 08:58:45–09:01:07 UTC, 143 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-14 09:27:52–09:32:14 UTC, 262 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_research_deep_review.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
