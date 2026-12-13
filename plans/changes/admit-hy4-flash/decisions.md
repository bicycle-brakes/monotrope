---
title: "Decisions — admit-hy4-flash"
class: bounded
status: draft
implementation_status: none
date: 2026-12-11
created: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-3q2e
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-11", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# Decisions — admit-hy4-flash

## Q-1 · hy4-flash replaces the switched-off mimo-v2.6-pro

asked: 2026-12-11
answer: "nutzt hy4 flash für den 3 platz"
answered_by: maintainer
status: answered
context: |
  Topic: which Go model fills the gap left by `mimo-v2.6-pro`, which the maintainer switched off in the Go workspace (every call answers 403 "Model access is disabled", measured by the runner on 2026-12-11 at 10:20 and 10:25 UTC).
  Intention: keep three cheap reachable paid models for the Flash round and the review loop's challenger draws.
  Today (read on origin/main 0ac936269, 2026-12-11): there is no fixed third seat. `flash_swarm` in `model-endpoints.yaml` is never read (tests/test_model_registry_admission.py:663); a prepared run takes the three cheapest reachable admitted models with the purpose `flash`, ordered by `anfragen_5h`. `hy4-flash` has no `modelle_terms` record, so the runner never admits it.
  Repository change: a `modelle_terms` record for `hy4-flash` (purposes as `mimo-v2.6-flash`: research, review_ladder, flash, spec_review_fallback; terms read 2026-12-11, see research.md), family `tencent`, and the id in the review loop's `challenger_pool`, `free_pool`, `free_substitutes` and every lens's `substitutes`. Its `anfragen_5h` of 60700 is the highest of the Go list, so the runner orders it first among the paid models. The maintainer's answer names the place; the list of pools is the orchestrator's reading of "der 3 platz", agreed with the watch session.
  Architecture change: none.
  Precondition: Pi 1.5.0, pinned on origin/main, does not list `hy4-flash` under `opencode-go`; Pi 1.9.0, pinned in the pi-pin lane (coding-harness-r2cn), does. Until that lane is merged, the runner skips the model as absent from the fresh catalog.

In the context of a switched-off Go model that left the Flash round and the review loop one cheap model short, facing a new Go model with 0 days retention, no training and the highest request allowance, we decided to admit `hy4-flash` for research, the review ladder, the Flash round and the spec-review fallback, to keep three cheap reachable models, accepting that it takes effect only once Pi 1.9.0 is pinned. — 2026-12-11

## Q-2 · muse-ember-1.1-free always on a free seat

asked: 2026-12-11
answer: "nutze ember 1.1 immer auf den free seats"
answered_by: maintainer
status: answered
context: |
  Topic: whether the free model `muse-ember-1.1-free` (30 days retention, named to the maintainer twice by the watch session before he answered) should hold a free seat in every run.
  Today (read on origin/main 0ac936269, 2026-12-11):
  - Research swarm: the `free_stage` rule (`id_suffix: "-free"`, the model not in `exclude`) already names it, and every selected free model gets an optional seat on online topics 9 to 11 (scripts/stage2_swarm.py:558-560). Free Go calls skip the terms check (scripts/model_admission.py:431), so its retention is no veto. Today's research preparation selected no free model ("Free selection: none", job 5abca6, 10:38 UTC), because Pi 1.5.0 does not list it under `opencode-go`; Pi 1.9.0 does.
  - Review loop: the free round draws `free_seats: 3` by a seeded shuffle from `free_pool` (scripts/stage2_review_lenses.py:110-112), which holds paid ids only. "Always" there is new runner code, not a declaration line.
  Repository change: none in this pull request. The research seat follows from the merge of the pi-pin lane (coding-harness-r2cn). The fixed review-loop seat is bead coding-harness-gvgw, blocked by the stage2 module refactor (coding-harness-vg9).
  Not read: whether the destination assessment (`stage2_go.assess`) admits the model's Go address in Pi 1.9.0's catalog.

In the context of a maintainer wish to run Muse Ember 1.1 on every free seat, facing a research rule that already selects it and a review loop that draws its free seats at random, we decided to change no declaration now and to carry the review-loop seat as code after the module refactor, to keep the declaration honest about what it can express, accepting that the review loop draws without Muse Ember until that bead lands. — 2026-12-11
