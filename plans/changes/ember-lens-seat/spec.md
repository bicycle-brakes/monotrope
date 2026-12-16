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
class: feature
appetite: 3
change: ember-lens-seat
adr_question: {proposed: "no", reason: "the departures from ADR 0021 this change makes are recorded in decisions.md and written into ADR 0021 by the separate small change the maintainer named on 2026-12-15, so this change edits no ADR"}
adr_files: []
neighbours: []
---

# Spec — `ember-lens-seat`

After this change every lens of the review loop's focused round seats
DeepSeek V4.1 Flash on seat 1 and the free model `muse-ember-1.1-free`
("Ember") on seat 2, with the read tools, and the lens substitutes take seat 2
whenever Ember is not reachable (bead coding-harness-mwzv.10). Research:
`research.md`. Decisions: `decisions.md` (Q-1 to Q-3 answered on 2026-12-15;
Q-4 and Q-5 open).

## Problem

Read on `origin/main` 28bcc4735, 2026-12-16 (`research.md`):

1. Seat 2 is a random draw from 17 paid models
   (`stage2_review_lenses.draw_challenger`); Ember is in no pool and has no
   declared record, so no fresh run can seat it.
2. The bead's configuration-only route is refused: a one-member
   `challenger_pool` with the 17 lens substitutes fails
   `stage2_review_policy.py --check` ("… is not in the challenger pool",
   measured in a scratch copy).
3. `prepare-loop` would never probe a declared Ember: the free discovery
   drops it as a paid id and `stage2_availability.prepare` copies every free
   drop into its skips (read).
4. `prepare-loop` also skips a paid candidate without `anfragen_5h` before
   probing; no request value for Ember is recorded anywhere (read).
5. `qwen3.7-plus` stands unmarked in every pool although it answers 403
   "Model access is disabled" (orchestrator's report of 2026-12-15/16; no
   committed line found).

## Terms

- **Ember:** the OpenCode Go model id `muse-ember-1.1-free`.
- **Lens seat 2:** the second seat of each lens in the focused round, filled
  from `review_loop.challenger_pool`.
- **Free class:** the ids the `free_stage` rule selects; they run with no
  tools on the implementation diff (ADR 0021, decision 3).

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
   *Refuted by:* any lens of the snapshot holding another model on seat 2.
5. If the one challenger is not reachable, each lens seats `seat1_model` and
   the first reachable, family-eligible model of that lens's substitutes, in
   list order, and the run does not wait.
   *Refuted by:* a lens that waits, or that seats a later substitute while an
   earlier one is reachable.
6. When `prepare-loop` runs and a declared `review_ladder` model's id ends in
   the free suffix, it probes that model as a paid candidate (the tool-free
   probe with the paid probe text) and lists it reachable when the probe
   answers.
   *Refuted by:* the model named in the receipt's skips with the reason "a
   paid model; the free class does not admit it", or no probe call for it.
7. If a declared id that ends in the free suffix carries no `review_ladder`
   purpose, `prepare-loop` names it skipped with the paid reason and does not
   probe it.
   *Refuted by:* a probe call for that id in `prepare-loop`.
8. When `prepare-loop` meets a declared, admitted `review_ladder` model without
   `anfragen_5h`, it probes the model, and a reachable one stands after every
   model with a cost value in the receipt's paid ladder. *(Holds only if the
   maintainer accepts Q-5 option A; with option B this criterion is dropped
   and Ember's record carries the value.)*
   *Refuted by:* the receipt naming the model skipped as "no admitted cost
   value", or the model ranked before a model that has a value.
9. While Ember has a declared record, neither the review loop's free discovery
   nor the research swarm's free selection selects it, and both still select
   `subq-savant-1.4-free` from a catalog that holds both ids. *(Holds only if
   the maintainer accepts Q-4 option A.)*
   *Refuted by:* Ember among the selected free members, or SubQ Savant missing.
10. When a lens seat call runs for an id that ends in the free suffix, Pi is
    started with `--tools read,grep,find,ls` and without `--no-tools`.
    *Refuted by:* the recorded Pi argument list of that call holding
    `--no-tools` or lacking the read tools.
11. When the repository's own declaration is validated after the decision
    edit, `stage2_review_policy.py --check` accepts it with
    `challenger_pool: [muse-ember-1.1-free]`.
    *Refuted by:* a refusal of the repository's declaration.
12. When admission is asked for Ember with purpose `review_ladder` on a day up
    to its `valid_until`, the repository's declaration admits it.
    *Refuted by:* `model_admission.decide` returning a reason for Ember.
13. When admission is asked for `qwen3.7-plus` after the decision edit, the
    repository's declaration refuses it with its dated skip reason.
    *Refuted by:* `qwen3.7-plus` admitted, or refused without the skip date.

## Non-goals

- **The ADR 0021 edit** (tools follow read terms; and, with Q-5 option A, the
  preparation's cost rule): a small change of its own, maintainer 2026-12-15.
- **Ember on a seat of the free round** (bead coding-harness-gvgw). Once Ember
  is declared, that is a `free_pool` line; not in this change.
- **Ember on research seats.** The research swarm never seats a `-free` id as
  a paid seat; bringing it back is a later change (see Q-4).
- **Tuning Ember's finding cap or noise** before five changes have run (Q-3).
- **A new seat-2 key** (`seat2_model`) or moving `review_loop` into
  `model-registry.yaml` (bead coding-harness-twvx).
- **No design phase 2b:** the change is two local code rules and declaration
  lines; it adds no component and no interface.

## Toward one-line model changes

The maintainer's measure (2026-12-16): changing a model should be one line in
the registry, no code. After this change:

- **Seat 2 is one line:** `review_loop.challenger_pool: [<id>]`.
- **Seat 1 is three lines:** `seat1_model`, `seat1_since` and
  `seat1_citation`, because the validator asks for a dated precision source.
- **A model the repository has never used** still needs data lines first: its
  `modelle_terms` record (a dated terms reading) and a `model_families` line.
  That is data the maintainer decides, not code.
- **A `-free` id on a lens seat needs no code** after criteria 1 and 6
  (and 8, with Q-5 option A).
- **Left for later:** the lens seats live in `model-endpoints.yaml`, not in
  `model-registry.yaml` (bead coding-harness-twvx); a `-free` id cannot take a
  research seat or a fixed free-round seat without code (beads
  coding-harness-gvgw and a follow-up to Q-4).

## Protected areas

- `docs/adr/` — the ADR 0021 edit is a separate change (maintainer,
  2026-12-15).
- `scripts/stage2_free.py` and the research swarm's selection — the paid/free
  separation stays as it is (bead coding-harness-wb40), unless Q-4 is answered
  with option B.
- The `free_stage` rule and its exclusion list.

## Definition of Done

- `verify` green.
- Moved in the same pull request: `model-endpoints.yaml` (the held lines
  below, written by the orchestrator, decision pull request);
  `tests/test_pi_pin_1_9_0.py` (Ember now vetoed as paid);
  `docs/WORKFLOW.md`, section "The review loop (phase 4b)" (one sentence: a
  one-member challenger pool fixes seat 2).
- The protected areas untouched and the non-goals unbuilt, shown by the pull
  request's file list.
- Bead: the pull request closes `coding-harness-mwzv.10`, and its last commit
  carries the trailer `Closes-Bead: coding-harness-mwzv.10`
  (`prompts/07-commit.md`).
- Special runs: one `prepare-loop` after the merge that lists Ember reachable —
  or "none" if the maintainer runs it himself.

## Held lines for the decision pull request

`model-endpoints.yaml` is human-decided. The orchestrator writes these lines
after the accepted implement attempt; the maintainer's merge decides them.

1. `endpunkte[opencode-go].modelle_terms`, a new record after `hy4-flash`:

   ```yaml
      # Ember holds lens seat 2 with the read tools (maintainer 2026-12-15,
      # plans/changes/ember-lens-seat Q-1, Q-2). A declared id is never a free
      # member (bead coding-harness-wb40), so it leaves the free rule's selection.
      muse-ember-1.1-free:
        purposes: [review_ladder, flash]
        gelesen: "2026-12-10"
        valid_until: "2027-01-09"
        quelle: "privacy section of the Go docs page, https://opencode.ai/v2/docs/console/go/ (final address https://opencode.ai/docs/console/go/), row 'Muse Ember 1.1 Free | 30 days' and note 'Muse Ember 1.1 Free: Free for a limited time. No data training: your prompts and completions are not used to train models. Data is retained for 30 days.', no end date stated, so gelesen plus 30 days (ADR 0022); read by the watch session with curl 2026-12-10T11:36:11Z, sha256 76f277e0ef06e81d45993be87c50961e499452122c0e9f70a6e922e4ef03c3b5 (plans/changes/archive/2026-12-13-go-terms-renewal/research.md)"
        aufbewahrung: "30 days"
        training: "Not used"
   ```

   With Q-5 option B, three more lines follow `training`: `anfragen_5h`,
   `anfragen_gelesen` and `anfragen_quelle`, from the reading.

2. `endpunkte[opencode-go].modelle_terms.qwen3.7-plus`, two lines after its
   `purposes` line:

   ```yaml
        uebersprungen: "2026-12-15"
        grund: "switched off in the Go console (seen by the maintainer 2026-12-15); prepare-loop got 403 \"Model access is disabled\" on 2026-12-15 and 2026-12-16; marked on the maintainer's word (plans/changes/ember-lens-seat, bead coding-harness-mwzv.10)"
   ```

3. `review_loop.model_families`, one line at the end of the map:

   ```yaml
    muse-ember-1.1-free: meta
   ```

4. `review_loop.challenger_pool`, the line replaced:

   ```yaml
  challenger_pool: [muse-ember-1.1-free]
   ```

The five lens `substitutes` lists, `free_pool` and `free_substitutes` stay as
they are; `qwen3.7-plus` stays in them, never selected while marked.

## Open decisions

- **[DECISION] Q-4 — Ember leaves the free class** (`decisions.md#Q-4`, asked
  first: its answer decides whether Q-5 matters in this form). Recommendation:
  option A, accept that Ember leaves the research swarm's free seats. If you
  say "yes": criterion 9 stands and no free-selection code changes. What is
  lost with B: Ember keeps its research free seat in this change. Downside you
  accept: A — research topics 9 to 11 lose one optional free seat; B — more
  runner code here and the first exception to the paid/free separation.
- **[DECISION] Q-5 — Ember and the cost check** (`decisions.md#Q-5`).
  Recommendation: option A, probe a model without a cost value and rank it
  last. If you say "yes": criterion 8 stands and Ember's record carries no
  `anfragen_5h`. What is lost with B: no departure from ADR 0021's preparation
  rule. Downside you accept: A — one more ADR 0021 sentence departed from until
  the later edit; B — the change waits for a reading that may not exist.
- **[DETAIL] Fixed seat through a one-member pool.** The draw already reads
  `challenger_pool`; one member fixes it and keeps the swap at one line.
- **[DETAIL] Purposes `review_ladder` and `flash` only.** The admission rule
  needs both together; `research` would be inert.
- **[DETAIL] Terms reading of 2026-12-10.** The only reading the repository
  holds; a sourced reading of 2026-12-15 may replace it in the decision PR.
- **[DETAIL] Family `meta`.** As the bead records it; the Go page ties the
  Muse line to Meta only through the Muse Spark note.
