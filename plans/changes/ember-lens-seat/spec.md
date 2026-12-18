---
title: "Spec — ember-lens-seat"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-18
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-mwzv.10
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-16", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, review-loop, models]
class: bounded
appetite: 2
adr_files: [docs/adr/0030-focused-review-with-a-shadow-period.md]
---

# Spec — `ember-lens-seat`

After this change every lens of the review loop's focused round seats
DeepSeek V4.1 Flash on seat 1 and the paid OpenCode Go model `muse-ember-1.1`
("Ember") on seat 2, and the lens substitutes take seat 2 whenever Ember is not
reachable (bead coding-harness-mwzv.10). Research: `research.md`. Decisions:
`decisions.md` (Q-1 to Q-8 answered).

## Problem

Read on `origin/main` 28bcc4735 and in the job logs of 2026-12-16
(`research.md`):

1. Seat 2 is a random draw from 17 paid models
   (`stage2_review_lenses.draw_challenger`); Ember is in no pool and has no
   record, so `prepare-loop` skips it: "not admitted; data terms have not been
   read" (job `20261216T170213Z-30f784`).
2. A one-member `challenger_pool` with the lens substitutes behind it is
   refused by `stage2_review_policy.py --check` ("… is not in the challenger
   pool", measured in a scratch copy for `muse-ember-1.1`).
3. `qwen3.7-plus` stands unmarked in every pool although it answers 403
   "Model access is disabled" (orchestrator's report of 2026-12-15/16).

## Terms

- **Ember:** the OpenCode Go model id `muse-ember-1.1` (paid; it replaced
  `muse-ember-1.1-free` in the Go catalog on 2026-12-16).
- **Lens seat 2:** the second seat of each lens in the focused round, filled
  from `review_loop.challenger_pool`.

## Acceptance criteria

1. When the `review_loop` declaration names one model in `challenger_pool` and
   each lens keeps substitutes that are not in that pool, the policy validator
   accepts the declaration.
   *Refuted by:* `stage2_review_policy.py --check` refusing with "is not in the
   challenger pool" or "must keep the challenger pool's recorded order".
2. If a lens substitute is not a key of the `opencode-go` entry's
   `modelle_terms`, the policy validator refuses the declaration and names
   that lens and model.
   *Refuted by:* a planted undeclared substitute that the validator accepts.
3. If a lens substitute has no entry in `model_families`, the policy validator
   refuses the declaration and names that model.
   *Refuted by:* a planted substitute without a family that the validator
   accepts.
4. When a fresh focused run seats its lenses and the one challenger is
   reachable, every lens seats `seat1_model` and that challenger.
   *Refuted by:* any lens of the run's snapshot holding another model on
   seat 2.
5. If the one challenger is not reachable, each lens seats `seat1_model` and
   the first reachable model with a family from that lens's substitutes, in
   list order, and the run does not wait.
   *Refuted by:* a lens that waits, or that seats a later substitute while an
   earlier one is reachable.
6. When the repository's own declaration is validated after the decision
   edit, `stage2_review_policy.py --check` accepts it with
   `challenger_pool: [muse-ember-1.1]`.
   *Refuted by:* a refusal of the repository's declaration.
7. When admission is asked for `muse-ember-1.1` with purpose `review_ladder`
   on a day up to its `valid_until`, the repository's declaration admits it.
   *Refuted by:* `model_admission.decide` returning a reason for it.
8. When admission is asked for `qwen3.7-plus` after the decision edit, the
   repository's declaration refuses it with its dated skip reason.
   *Refuted by:* `qwen3.7-plus` admitted, or refused without the skip date.

## Non-goals

- **Ember on research seats or as spec-review fallback.** Not asked for; its
  record carries neither purpose.
- **Ember in the free round** (`free_pool`, bead coding-harness-gvgw): a
  one-line change once the record exists, not this one.
- **Tuning Ember's finding cap** before five changes have run (Q-3).
- **The ADR 0021 edit** for the tool rule of free models (Q-2): with the paid
  id this change departs from no ADR 0021 decision.
- **A new seat-2 key** or moving `review_loop` into `model-registry.yaml`
  (bead coding-harness-twvx).

## Toward one-line model changes

The maintainer's measure (2026-12-16): changing a model should be one line in
the registry, no code. After this change:

- **Seat 2 is one line:** `review_loop.challenger_pool: [<id>]`.
- **Seat 1 is three lines:** `seat1_model`, `seat1_since` and
  `seat1_citation` (the validator asks for a dated precision source).
- **A model the repository has never used** first needs data, not code: its
  `modelle_terms` record (a dated terms reading and a cost value) and a
  `model_families` line.
- **Left for later:** the seats live in `model-endpoints.yaml`, not in
  `model-registry.yaml` (bead coding-harness-twvx).

## Protected areas

- `scripts/stage2_free.py`, `scripts/stage2_availability.py` and the free
  rule: nothing in them concerns a paid id.
- `docs/adr/0021-review-swarms-until-clean.md`: no departure to record.

## Definition of Done

- `verify` green.
- Moved in the same pull request: `model-endpoints.yaml` (the
  `challenger_pool` line, written by the orchestrator); `docs/WORKFLOW.md`,
  section "The review loop (phase 4b)" (one sentence: a one-member challenger
  pool fixes seat 2). The record and the ADR 0030 amendment merge first, in
  their own decision pull request.
- The protected areas untouched and the non-goals unbuilt, shown by the pull
  request's file list.
- Bead: the pull request closes `coding-harness-mwzv.10`, and its last commit
  carries the trailer `Closes-Bead: coding-harness-mwzv.10`
  (`prompts/07-commit.md`).
- Special runs: one `prepare-loop` after the decision edit that lists
  `muse-ember-1.1` reachable, its job id in the pull request body.

## Held lines

`model-endpoints.yaml` and `docs/adr/` are human-decided. They move in two
decision pull requests:

- **The decision pull request (2026-12-18), before any code:** the
  `muse-ember-1.1` record with its terms and cost value, its
  `model_families` line `muse-ember-1.1: meta`, the `qwen3.7-plus` skip, and
  the fixed-challenger amendment of ADR 0030 — as committed on this branch.
  The record is marked `uebersprungen` (2026-12-18): the pinned Pi 1.9.0
  ships `muse-ember-1.1` only under the provider `meta`, and
  `tests/test_pi_contract.py::test_real_opencode_provider_contracts` requires a
  shipped `opencode-go` definition for every admitted rung (CI run
  50183320190). After the merge Ember is neither admitted nor seated.
- **The seating, with the implementation:** the line
  `challenger_pool: [muse-ember-1.1]`, the validator rule of criteria 1
  to 3, the lifted skip mark, and a Pi contract that admits a rung the pinned
  Pi does not ship under `opencode-go` (or a Pi pin that ships it) — an open
  point for the spec review. They ride together: the line alone would make the policy validator
  refuse every fresh review-loop run.

The five lens `substitutes` lists, `free_pool` and `free_substitutes` stay as
they are; `qwen3.7-plus` stays in them, never selected while marked.

## Open decisions

- **[DETAIL] Fixed seat through a one-member pool.** The draw already reads
  `challenger_pool`; one member fixes it and keeps the swap at one line.
- **[DETAIL] Purposes `review_ladder` and `flash` only.** The admission rule
  needs both together; Ember's request value would put it first on research
  seats if `research` were added, which nobody asked for.
- **[DETAIL] Family `meta`.** As the bead records it; the Pi bundle lists
  `muse-ember-1.1` under provider `meta`, and the Go page ties its
  availability to Meta's Geographic Use Policy.
