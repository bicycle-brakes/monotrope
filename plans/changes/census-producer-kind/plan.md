---
title: "Plan — census-producer-kind"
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
tags: [plan, research-census]
---

# Plan — census-producer-kind

```text
For you: Research that names a model cannot evade metadata checks by omitting or mislabeling the producer kind.
Done when: The census reports the defects and its regression checks and verification pass.
Appetite: 2 hours for phase 4, including repairs; stop at the limit.
Not now: Changes to the metadata contract, adoption policy, publication reader or existing research.
Pre-mortem: suppose it failed: most likely because a model in a producer list still escapes detection.
Starts unless you say stop.
```

## Steps

1. In `scripts/research_census.py`, extend the existing attribution predicate to recognise presence of `model` in any producer mapping, including malformed values, while retaining the existing kind, publication and provenance triggers and the adoption path.
2. In `tests/test_explore_provenance.py`, add independent file-level regression cases covering single and list producer records, absent and invalid kind and provenance, malformed model values, all expected diagnostics, human-only records, existing valid publications and adoption boundaries. Assert specific findings, not merely a nonempty result.
3. Run the targeted tests and then the full verification below. Do not edit the publication reader, adoption policy or historical research.

Explore record: `claude-code-plan`, model `claude-haiku-5-5` (route `haiku`); the research does not state a Stage-1 fallback or its reason.

The existing `spec.md` and `plan.md` in this change folder define the scope and execution; `findings.md` records review results. No other files are planned.

Targeted check: `python3 -m pytest tests/test_explore_provenance.py`

Full verification command:

```sh
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: not yet written tests/test_explore_provenance.py::test_census_model_field_triggers_validation — a single or list producer with a model and defective kind or provenance escapes validation
- 2: not yet written tests/test_explore_provenance.py::test_census_model_field_reports_all_metadata_defects — an expected kind, provenance, review or date diagnostic is absent
- 3: not yet written tests/test_explore_provenance.py::test_census_human_producer_without_model_stays_exempt — a human-only record causes publication findings
- 4: not yet written tests/test_explore_provenance.py::test_census_model_field_obeys_adoption — pre-adoption stock is reported or changed/post-adoption metadata is exempted
- 5: not yet written tests/test_explore_provenance.py::test_census_existing_attribution_and_publication_contract — an existing valid or defective publication changes its verdict

## Time used

2026-12-12 12:07:49–12:10:07 UTC, 138 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
