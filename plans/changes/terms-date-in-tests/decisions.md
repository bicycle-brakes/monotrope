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

## Q-1 · Fourth spec-review round

asked: 2026-12-15
answer: 'authorized — "5B"'
answered_by: maintainer
status: answered
context: |
  Topic: the spec review stopped after the Flash round and three Opus rounds, each Opus round with at least one MAJOR row; the answers to O3-1 (MAJOR), O3-2 and O3-3 are not reviewed.
  Intention: review those answers before the change is built.
  Today: at about 13:35 UTC the watch session asked "Vierte Spec-Runde vor dem Bauen?" with A "ohne vierte Runde bauen (empfohlen von der Nacht-Session)" and B "erst eine vierte Runde (empfohlen von der Wach-Session nach eigenem Lesen)"; his answer, the fifth item of his message "5B, erkläre mir 4, 2A mit bead, , 1A", was read at 13:41 UTC and relayed by the watch session; the night session did not hear it itself.
  Repository change: none by this answer.
  Architecture change: none.

In the context of three Opus spec rounds that each found a MAJOR gap, facing answers to the last round that no round has read, we decided to run a fourth spec-review round before implement (maintainer, relayed by the watch session), so that the guard and the measurement run are reviewed before they are built, accepting one more round on a bounded change. It does not grant a fifth round. — 2026-12-15
