---
title: "Decisions — terms-date-in-tests"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-r5nb
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — terms-date-in-tests

## SKIP · interview

status: skipped
reason: A bounded test-only fix; the bead coding-harness-r5nb names the fault (tests that read the real data terms with the real date turn main red when a reading expires, measured on 2026-12-14 at 23:02 UTC) and the fix at the root (pin the terms date or use the synthetic records of tests/terms_fixtures.py). Started in night run 2026-12-13-a under the maintainer's rule of 2026-12-11 (no P1 startable, then P2 bugs in tracker order), agreed with the watch session at about 03:20 UTC on 2026-12-15.

## Decided by the agent

[DETAIL] Only test code changes. `scripts/model_admission.py`, `model-endpoints.yaml` and every production clock stay as they are; the expiry rule of ADR 0022 is not weakened. If the fix turns out to need one of them, the lane stops and asks the maintainer (limit set with the watch session).

[DETAIL] A test that needs a model to be admitted gets that model's terms from `tests/terms_fixtures.py::admissible_terms` or pins the terms date; it never relies on a real `valid_until` in the repository's `model-endpoints.yaml`.

[DETAIL] The proof is measured, not argued: the tests that read `model-endpoints.yaml` pass with the terms date set far after every real `valid_until` in the file, and a guard test fails when a swarm test selects a model whose terms come from the real file.

[DETAIL] A test whose purpose is the real file itself (for example that every declared model has a terms record) keeps reading it; such a test must not depend on today's date.

[DETAIL] Discussed with the watch session, decided without the maintainer (2026-12-15, about 04:30 UTC): a test-only stand-in for `dt` inside the loaded `model_admission` module, used only in the one-off future-date measurement run, is not a change to `scripts/model_admission.py` in the sense of the limit above; three conditions apply, recorded in spec.md as `[DETAIL] O1-1 conditions`. This is the watch session's reading, not the maintainer's word.

[DETAIL] Spec review stopped after the Flash round and three Opus rounds (2026-12-15 04:16 UTC, job fc24c0 refused: a fourth Opus round needs the maintainer's authorization); the answers to the third Opus round (commit 574dc0f70) are not reviewed by a further round.
