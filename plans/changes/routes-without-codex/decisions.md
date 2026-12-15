---
title: "Decisions — routes-without-codex"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-363r.7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — routes-without-codex

## Q-1 · The change runs as a smaller class

asked: 2026-12-15
answer: "mache eine kleinere klasse daraus"
answered_by: maintainer
status: answered
context: |
  Topic: the class of the change that takes Codex out of the runner's routes.
  Intention: the class decides phase 1. As a `feature` the change explores through the research swarm (ADR 0020): 45 model calls with two free models, at most 120, before any line of the runner changes.
  Today (read on origin/main 28bcc4735, 2026-12-15): the bead (coding-harness-363r.7) named the class "feature with an ADR amendment", because ADR 0007, ADR 0016 and ADR 0017 state that Codex drafts, repairs and reviews phase 6. The places in `scripts/stage2.py` that start Codex were already found by hand: the route lists of `draft`, `repair` and `implement`, and `review` with its verdict, loop-marks and language-retry calls.
  Repository change: the change is `bounded`. Phase 1 runs through the single Haiku 5.5 explorer, and the interview owes one counted record instead of five.
  Architecture change: none by this answer. The change edits no file under `docs/adr/`; the wording of ADR 0007, ADR 0016 and ADR 0017 is amended by a decision pull request of its own (bead coding-harness-363r.8), because an ADR edit owes five interview records whatever the class (`scripts/check_interview_minimums.py`).

In the context of an ended Codex subscription that leaves `draft` and `review` without a route that can run, facing a research swarm whose answer was largely known, we decided to run the change as `bounded` and to move the ADR wording into a decision pull request of its own, to achieve a working runner quickly, accepting that the three ADRs name Codex until that pull request merges.

## Q-2 · Where each step goes

asked: 2026-12-15
answer: "Jetzt: Sonnet setzt um. Phase 4b läuft mit Ember und DeepSeek 1214, Phase 6 mit Opus."
answered_by: maintainer
status: answered
context: |
  Topic: which model takes each step that Codex held.
  Intention: without Codex and without the Z.ai subscription (ended 2026-12-08), `draft` has no route that can run and `review` has none at all.
  Today (read on origin/main 28bcc4735, 2026-12-15): `draft` tries Codex, Codex, GLM; `repair` tries Codex, Codex, Sonnet 5.5; `implement` starts with Sonnet 5.5 and falls back to Codex; `review` starts only Codex. `model-registry.yaml` already declares Sonnet 5.5 as the last draft route.
  Repository change: Sonnet 5.5 implements, drafts and repairs; Opus 5.5 reviews phase 6. The maintainer accepted the proposal in which Sonnet 5.5 also drafts and repairs ("okay, lass das sofort in dieser session umsetzen", 2026-12-15, on the proposal table of this session).
  Architecture change: the phase routing of ADR 0007, ADR 0016 and ADR 0017 no longer matches the runner until bead coding-harness-363r.8 amends them.
  Out of scope: the Ember seat of the review loop (bead coding-harness-gvgw) and the spike on a writing Pi route for deepseek-v4.1-flash, which a later switch needs ("Umschalten erst, wenn das Claude-Kontingent in einem Nachtlauf wirklich ausgeht", maintainer, 2026-12-15).

In the context of two ended subscriptions, facing a runner whose routes are written in code, we decided that Sonnet 5.5 drafts and repairs and Opus 5.5 reviews phase 6, to achieve a workflow that runs on the Claude subscription and OpenCode Go alone, accepting that implementer, drafter and phase-6 reviewer now come from one vendor while the review loop (phase 4b) on OpenCode Go stays the foreign view.
