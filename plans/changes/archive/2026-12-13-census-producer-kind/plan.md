---
title: "Plan — census-producer-kind"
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
tags: [plan, research-census]
---

# Plan — census-producer-kind

```text
For you: Research whose producer record has a `model` key cannot evade metadata checks by omitting or mislabeling the producer kind.
Done when: The census reports the defects and its regression checks and verification pass.
Appetite: 2 hours for phase 4, including repairs; stop at the limit.
Not now: Changes to the metadata contract, adoption policy, publication reader or existing research.
Pre-mortem: suppose it failed: most likely because a model in a producer list still escapes detection.
Starts unless you say stop.
```

## Steps

1. In `scripts/research_census.py`, extend the existing attribution predicate to recognise the presence of `model` in any frontmatter `produced_by` mapping, including malformed values, alongside `kind: llm-session`. Retain publication and provenance triggers, both guarded checks, and adoption handling.
2. In `tests/test_explore_provenance.py`, add file-level regressions for single and list records, defective kind and provenance, invalid model values and diagnostics, the three existing triggers, non-trigger sources, the opening notice, publication evidence and adoption boundaries. Assert specific findings.
3. Run `python3 -m pytest tests/test_explore_provenance.py`, then the full verification below. Do not edit the publication reader, adoption policy or historical research.

The Explore record names route `haiku`, endpoint `claude-code-plan`, and model `claude-haiku-5-5`; it does not state a Stage-1 fallback or its reason.

The change's `spec.md`, `plan.md` and `findings.md` record the scope, execution and review settlements; no design is due for a bounded change. No other files are planned.

```sh
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: tests/test_explore_provenance.py::test_census_model_field_triggers_validation — a single or list mapping with a model key and defective kind or provenance escapes validation
- 2: tests/test_explore_provenance.py::test_census_model_field_reports_all_metadata_defects — an applicable kind, provenance, review, model or date finding is absent
- 3: tests/test_explore_provenance.py::test_census_nonattributing_sources_stay_exempt — a human producer, top-level model, name, version or body audit line triggers validation alone
- 4: tests/test_explore_provenance.py::test_census_existing_triggers_retained — publication evidence, llm-session kind or ai-drafted-reviewed provenance alone loses an existing finding
- 5: tests/test_explore_provenance.py::test_census_model_field_checks_opening_notice — a newly attributed file with a skeleton notice loses its notice finding
- 6: tests/test_explore_provenance.py::test_census_model_field_without_publication — a model key alone causes a missing publication program/date finding
- 7: tests/test_explore_provenance.py::test_census_model_field_obeys_adoption — stock findings are reported or modified, untracked, post-adoption or unreadable-history files are exempted

## Time used

2026-12-12 12:07:49–12:10:07 UTC, 138 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 12:30:55–12:33:42 UTC, 167 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 13:06:26–13:10:40 UTC, 254 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_research_deep_review.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
