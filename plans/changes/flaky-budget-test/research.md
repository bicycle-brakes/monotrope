---
title: "Research — flaky-budget-test"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-q0l5
owner: Data Architect
provenance: human-written
tags: [research]
---

# flaky budget test — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-q0l5)

> Merge-queue run 48974889392 (PR #548, 2026-12-12 13:15 UTC, gates 3.12) failed only in tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free: AssertionError [0.0014889200000425262], 'assert (1 == 1 and 0.0014889200000425262 > 0.8)'. One occurrence; not reproduced, not tried. The PR changes only the model registry and documents, so the failure is taken to be timing, not the change (not proven). The markdownlint errors in the same log belong to an advisory step (continue-on-error).
