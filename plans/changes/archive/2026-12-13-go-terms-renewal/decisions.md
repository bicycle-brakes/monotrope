---
title: "Decisions — go-terms-renewal"
class: bounded
status: accepted
implementation_status: done
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-zl2l
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-10", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# Decisions — go-terms-renewal

## Q-1 · gemini-4-argon is struck instead of renewed

asked: 2026-12-10
answer: "streiche argon, wir brauchen das nicht"
answered_by: maintainer
status: answered
context: |
  Topic: what the renewal does with `gemini-4-argon`, one of the 13 Go entries in `model-endpoints.yaml` whose terms record runs out on 2026-12-14.
  Intention: renew under ADR 0022 only the entries the harness uses (bead coding-harness-zl2l), so no record is carried forward on terms that have changed.
  Today (read on this branch at 4d5ad0824, 2026-12-10): `gemini-4-argon` stands in `modelle` of `opencode-go` (line 207) and has a terms record marked skipped since 2026-10-30, because its Google wire API is not measured (bead coding-harness-twdu). The record says retention "0 days"; the Go privacy table read on 2026-12-10 says "55 days" for abuse monitoring under Google's Gemini API terms (`research.md`, lines 87 and 152). Offered: A, correct the retention to 55 days and keep it declared (the orchestrator's recommendation); B, strike it.
  Repository change: `gemini-4-argon` leaves `modelle` of `opencode-go`; its dated `modelle_terms` record stays as evidence and is not renewed. That the record stays follows the house practice of pi-pin-1-8-0 Q-1; the maintainer's answer names only the strike, so this part is the orchestrator's reading.
  Architecture change: none. One declared model fewer; no route used it, since it was skipped.

In the context of renewing the Go data terms before 2026-12-14, facing a model whose retention grew from 0 to 55 days and that no route uses, we decided to strike `gemini-4-argon` from the model list and keep its dated record as evidence, to renew only what the harness needs, accepting that a later use of Gemini 4 Argon over Go needs a new admission. — 2026-12-10
