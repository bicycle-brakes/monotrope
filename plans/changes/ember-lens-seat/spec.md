---
title: "Spec — ember-lens-seat"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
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
`decisions.md` (Q-1 to Q-7 answered; Q-8 open). The ADR claim in the header
follows the recommendation of Q-8 and is dropped with option B.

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
- Moved in the same pull request: `model-endpoints.yaml` (the held lines
  below, written by the orchestrator); `docs/WORKFLOW.md`, section "The review
  loop (phase 4b)" (one sentence: a one-member challenger pool fixes seat 2);
  with Q-8 option A, the ADR 0030 amendment below (written by the
  orchestrator).
- The protected areas untouched and the non-goals unbuilt, shown by the pull
  request's file list.
- Bead: the pull request closes `coding-harness-mwzv.10`, and its last commit
  carries the trailer `Closes-Bead: coding-harness-mwzv.10`
  (`prompts/07-commit.md`).
- Special runs: one `prepare-loop` after the decision edit that lists
  `muse-ember-1.1` reachable, its job id in the pull request body.

## Held lines for the decision pull request

`model-endpoints.yaml` and `docs/adr/` are human-decided. The orchestrator
writes these lines after the accepted implement attempt; the maintainer's
merge decides them. Values in `<…>` come from the maintainer's terms reading
and are not filled in by an agent.

1. `endpunkte[opencode-go].modelle_terms`, a new record after `hy4-flash`:

   ```yaml
      # Ember holds lens seat 2 (maintainer 2026-12-16, plans/changes/ember-lens-seat Q-6).
      muse-ember-1.1:
        purposes: [review_ladder, flash]
        gelesen: "<YYYY-MM-DD of the terms reading>"
        valid_until: "<gelesen plus 30 days, or the end date the source states>"
        quelle: "<URL, and the row and note quoted verbatim, who read it and how>"
        aufbewahrung: "<retention as the source states it>"
        training: "Not used"
        anfragen_5h: 165000
        anfragen_gelesen: "2026-12-16"
        anfragen_quelle: "Go console, https://opencode.ai/console/go, row 'Muse Ember 1.1 Neu 41.200 165.000 60 $ 240 $' read and pasted by the maintainer 2026-12-16, who states 165,000 requests per 5 hours (plans/changes/ember-lens-seat Q-5); the row's other values are not explained"
   ```

   `training: "Not used"` stands only if the source says the requests are not
   used for training; otherwise the record is not admitted and the change
   stops.

2. `endpunkte[opencode-go].modelle_terms.qwen3.7-plus`, two lines after its
   `purposes` line:

   ```yaml
        uebersprungen: "2026-12-15"
        grund: "switched off in the Go console (seen by the maintainer 2026-12-15); prepare-loop got 403 \"Model access is disabled\" on 2026-12-15 and 2026-12-16; marked on the maintainer's word (plans/changes/ember-lens-seat, bead coding-harness-mwzv.10)"
   ```

3. `review_loop.model_families`, one line at the end of the map:

   ```yaml
    muse-ember-1.1: meta
   ```

4. `review_loop.challenger_pool`, the line replaced:

   ```yaml
  challenger_pool: [muse-ember-1.1]
   ```

5. With Q-8 option A, `docs/adr/0030-focused-review-with-a-shadow-period.md`
   gains a dated section after "Validation":

   ```markdown
   ## Amendment of 2026-12-16 — a fixed challenger

   The maintainer decided on 2026-12-16 that `muse-ember-1.1` holds seat 2 of
   every lens (plans/changes/ember-lens-seat Q-6). Decision 2 reads from then
   on: each lens seats the fixed `seat1_model` and one challenger drawn with a
   recorded seed from the reachable members of the declared challenger pool;
   a pool of one model fixes the challenger, and the lens substitutes take its
   place when it is not reachable. Decision 7 is unchanged: the declaration
   owns the seating. The shadow calibration then compares the fixed seat 1
   with one fixed challenger.
   ```

The five lens `substitutes` lists, `free_pool` and `free_substitutes` stay as
they are; `qwen3.7-plus` stays in them, never selected while marked.

## Open decisions

- **Blocking step for the maintainer — the terms reading of
  `muse-ember-1.1`.** No held source names the paid id: the Go page reading of
  2026-12-10 lists only "Muse Ember 1.1 Free" (research.md). He, or the watch
  session at his word, reads the "Privacy" section of
  `https://opencode.ai/docs/console/go/` for a row naming the paid Muse Ember
  1.1 and its note (retention; whether requests are used for training), or the
  console's model catalog for `muse-ember-1.1` (`training`, `zdr`). The record
  wants `gelesen`, `valid_until`, `quelle` (URL plus the quoted row and
  note), `aufbewahrung` and `training` (only "Not used" admits it).
- **[DECISION] Q-8 — ADR text for the fixed seat** (`decisions.md#Q-8`).
  Recommendation: option A, amend ADR 0030 decision 2 in this change. If you
  say "yes": held line 5 is written and the header claims the ADR file. What
  is lost with B: a decision pull request without ADR text. Downside you
  accept: A — a larger decision pull request; B — ADR 0030 keeps saying
  "drawn at random" while seat 2 is fixed.
- **[DETAIL] Fixed seat through a one-member pool.** The draw already reads
  `challenger_pool`; one member fixes it and keeps the swap at one line.
- **[DETAIL] Purposes `review_ladder` and `flash` only.** The admission rule
  needs both together; Ember's request value would put it first on research
  seats if `research` were added, which nobody asked for.
- **[DETAIL] Family `meta`.** As the bead records it; the Pi bundle lists
  `muse-ember-1.1` under provider `meta` as well.
