---
title: "Decisions — review-mechanism"
category: decisions
status: draft
implementation_status: none
date: 2026-12-01
created: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-har2.1
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: antigravity, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, review-loop]
---

# review-mechanism — Decisions

Class: bounded (bead coding-harness-har2.1).

## Q-1 · Split off review mechanism reporting as a bounded change

asked: 2026-11-30
answer: "Maintainer split part (c) of coding-harness-har2 into bounded bead coding-harness-har2.1 on 2026-11-30 (~23:30 CET, AskUserQuestion): the review-loop prompt (prompts/04b-review-loop.md) and phase-6 prompt (prompts/06-review.md) ask, for every finding, for every place sharing its mechanism; one finding row = one mechanism; Where lists every place; the finding text carries a fixed line 'Mechanism: <short name>' and names the choke point where one fix closes every place, if there is one; a repair of such a row is accepted only when its red-first or guard test covers every place listed in Where; the Mechanism: line lets the orchestrator detect a returning mechanism across rounds."
answered_by: maintainer
status: answered
context: |
  Topic: review findings today report one place per row with free-text descriptions, so repairs fix one case at a time while siblings of the same mechanism survive to later rounds.
  Intention: make reviewers report the whole mechanism class once, with every affected place and choke point, and hold repairs to proving coverage across all listed places.
  Today: prompts/04b-review-loop.md and prompts/06-review.md do not ask for mechanisms or sibling places; scripts/stage2.py parses multi-path Where cells for scope, but has no Mechanism: parser and accepts a single red-first test anchor without checking multi-place coverage.
  Repository change: prompts/04b-review-loop.md, prompts/06-review.md, scripts/stage2.py (ANSWER_FORMAT, mechanism parser, multi-place repair proof check), docs/WORKFLOW.md, and tests in tests/test_stage2.py.
  Architecture change: none (bounded change inside existing review-loop and phase-6 contracts; no ADR edit).

In the context of repeated review rounds finding sibling cases of the same bug mechanism, facing a choice between deferring everything into the architectural feature coding-harness-har2 or delivering mechanism reporting now as a bounded change, we decided to split part (c) into bounded bead coding-harness-har2.1, to achieve whole-mechanism findings and multi-place repair proofs without waiting for an ADR amendment, accepting that the table stays at six cells and phase-2a spec reviews keep their existing format — 2026-11-30

## Orchestrator [DETAIL] notes for draft (2026-12-01, run 2026-12-01-a)

- [DETAIL] **Where `Mechanism:` lives:** Inside the existing Finding cell (single physical line, preserving the six-cell table format, `split_row`, `findings_reader.py`, and `Record identity` hash) as an explicit structured suffix `Mechanism: <short-name>` (and optional `Choke point: <path-or-symbol>` when one exists). No seventh column and no separate beside-the-row line.
- [DETAIL] **Scope across review call kinds:** Applies to phase 4b (`prompts/04b-review-loop.md`, paid and free rounds — free rounds omit `Choke point:` when not visible in the diff) and phase 6 (`prompts/06-review.md`). Phase 2a (`spec-review`, dimension `SPEC`) stays unchanged so `spec_review_answer_format` keeps its exactly-once invariant cleanly.
- [DETAIL] **Multi-place repair proof:** When a taken row's `Where` names multiple repository paths, the repair's `Fixed` line may name either one test anchor or a comma-separated list of `tests/<file>.py::test_<function>` anchors (one per place or parametrised); the runner verifies that red-first / guard proof passes for every named anchor and that the repair's proof covers every distinct file path listed in `Where` (e.g., via per-place anchor or explicit coverage check on the test(s) run).
- [DETAIL] **Returning-mechanism extraction:** `scripts/stage2.py` provides a pure helper to extract and normalize `Mechanism: <short-name>` from finding rows so returning mechanisms across rounds are detectable deterministically without prose guessing.
