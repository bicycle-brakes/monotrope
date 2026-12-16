---
title: "Research — ember-lens-seat"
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
tags: [research]
class: bounded
---

# ember lens seat — Research

Phase 1 by hand, on the orchestrator's instruction of 2026-12-16. Code and
declaration read on `origin/main` 28bcc4735; job logs and receipts read under
`~/.local/state/coding-harness/` on 2026-12-16 around 18:20 UTC. "Measured"
means run against a scratch copy of the declaration; "read" means opened.

This file was first written for the free id `muse-ember-1.1-free` (commit
b0cce43dd). The provider replaced that id with the paid `muse-ember-1.1` the
same day; the research below is for the paid id, and the free-id findings that
no longer apply are kept short at the end.

## Topic (bead coding-harness-mwzv.10)

> Class: bounded (configuration in model-endpoints.yaml, a human-decided file: decision pull request, the maintainer merges). If the spec finds that ADR 0021 must be edited, the interview minimum for an ADR edit applies.
>
> Why: the Codex subscription ended on 2026-12-15; the maintainer decided the same day that phase 4b runs with Ember and DeepSeek 1214 ("Phase 4b läuft mit Ember und DeepSeek 1214"). Measured on Code Review Bench (Kodus, Balanced, read 2026-12-15): Muse Ember 1.1 recall 42.0 %, precision 56.3 %; DeepSeek V4.1 Flash 1214 recall 37.5 %, precision 66.2 %.
>
> What: muse-ember-1.1-free gets a declared record under opencode-go (purposes, read terms: 30 days retention, no training, read 2026-12-15; family Meta) and becomes the one member of review_loop.challenger_pool, so every lens seats DeepSeek (seat 1) and Ember (seat 2); the lens substitutes stay behind it for the day the free offer ends ("limited time" in the Go console). Also mark qwen3.7-plus skipped (switched off in the Go console, seen 2026-12-15).
>
> Decided by the maintainer on 2026-12-15, verbatim "Ja" to the question "Darf Ember auf einem festen Sitz das Repository lesen?": on a lens seat Ember runs with the read tools in the worktree (the seat call is fixed to free=False, scripts/stage2.py:19119), which departs from ADR 0021 decision 3 (a free call gets no tools).
>
> Read on origin/main 28bcc4735: model_admission.py does not refuse a "-free" id in a declared record; not read: whether a test or gate outside that file does. This is the fast, configuration-only way; coding-harness-gvgw (Ember on a seat of the free round, needs runner code, depends on coding-harness-vg9) stays as it is.

## Result in one paragraph

Ember is now the paid id `muse-ember-1.1`. Of the four obstacles found for
the free id, one remains: the review policy validator refuses lens substitutes
outside a one-member challenger pool (measured again for the paid id). That
needs one small code change in the validator; the rest is declaration lines.
The cost value is the maintainer's console reading (165,000 requests per five
hours). **The data terms of the paid id are not read anywhere in the
repository**: the held Go page reading of 2026-12-10 names only "Muse Ember
1.1 Free". Until a reading of the paid id is recorded, admission refuses it.

## The catalog change of 2026-12-16 (read)

- Job logs (`~/.local/state/coding-harness/jobs/`): every log up to
  `20261216T070803Z-413200` (a `review-loop`) names `muse-ember-1.1-free` in
  the fresh Go overlay; from `20261216T165425Z-0c15d5` (a `spec-review`) on,
  every log names `muse-ember-1.1` and none the `-free` id.
  `20261216T170213Z-30f784` (`prepare-loop routes-without-codex`) prints
  "Skipped: muse-ember-1.1: not admitted; data terms have not been read".
- The newest receipt, `~/.local/state/coding-harness/stage2/night-status@b955c3e2/availability.json`
  (checked 2026-12-16T18:07:09Z): the overlay row is `id muse-ember-1.1`,
  name "Muse Ember 1.1", `api openai-responses`, `baseUrl
  https://opencode.ai/inference/go/openai/v1` (the admitted
  `openai-responses` base of the `adresse` record), cost per million tokens
  input 0.07, output 0.35; skipped as above; the free selection holds only
  `subq-savant-1.4-free`.
- The pinned Pi bundle (`tools/pi/node_modules/@earendil-works/pi-coding-agent/dist/bundle/chunks/chunk-IFCSNATE.js`)
  knows `muse-ember-1.0`, `muse-ember-1.1` and `muse-ember-1.1-free`. Its
  `muse-ember-1.1` row is under provider `meta` (`https://api.meta.ai/v1`),
  not `opencode-go`; its `-free` rows are under `opencode` and `opencode-go`.
  The runner seats only ids of the fresh overlay, so the bundle's rows do not
  decide anything here.

## What exists today

### Seat selection

- `model-endpoints.yaml`, `review_loop`: `seat1_model: deepseek-v4.1-flash`,
  `lens_seats: 2`, a 17-model `challenger_pool`, five lenses whose
  `substitutes` equal the pool in its order, `finding_cap: 5`, `mode: shadow`.
  No Ember id stands anywhere in the file, neither the free nor the paid one,
  so no pool names the vanished id.
- `scripts/stage2_review_lenses.py`, `draw_challenger`: seat 2 is a seeded
  random pick from `challenger_pool ∩ reachable` minus seat 1. A one-member
  pool makes the pick fixed.
- `scripts/stage2.py`, `_seat_lens`: a missing seat is filled with the first
  reachable lens substitute that has a family; a lens still short of a seat
  makes the run wait and refuse.
- `scripts/stage2_review_policy.py`, `_lens_problems`: every lens substitute
  must be a member of `challenger_pool` and keep its order. **Measured with
  the paid id:** `challenger_pool: [muse-ember-1.1]` with the 17 substitutes
  is refused ("glm-5.3-flash is not in the challenger pool", …); with each
  lens's substitutes reduced to `[muse-ember-1.1]` it passes, but then nothing
  stands behind Ember and an unreachable Ember makes every lens wait.
- `validate_policy` checks family and Go declaration for seat 1 and the three
  pools, not for lens substitutes; today the pool rule covers them indirectly.

### Admission, tools and cost

- `scripts/model_admission.py`, `decide`: a paid Go call needs membership in
  the purpose (`review_ladder` for a lens seat, through
  `stage2.model_admission_problem`) and a terms record with an ISO `gelesen`,
  a `quelle`, `aufbewahrung`, `training: "Not used"` and a future
  `valid_until`; `flash` and `review_ladder` stand together. Measured with a
  planted record: admitted.
- `scripts/stage2.py`, `call_seat` and `run_reviewer`: a lens seat runs with
  `free=False`, i.e. `--tools read,grep,find,ls`, like every paid call.
- `scripts/stage2_availability.py`, `prepare`: a paid candidate without
  `anfragen_5h` is skipped as "no admitted cost value". With the
  maintainer's 165,000 the planted record orders first among all
  `review_ladder` models (measured: `muse-ember-1.1`, `hy4-flash`,
  `deepseek-v4.1-flash`, …), so a legacy run (started before the focused
  loop) would put it first in its Flash swarm. A fresh focused run uses the
  receipt only for reachability.

### Tests that see the change

- `tests/test_pi_pin_1_9_0.py`, `test_pi_1_9_0_new_free_models_follow_suffix_policy`
  and `test_shared_free_policy_guard`: they hand the free rule an offline
  catalog with `muse-ember-1.1-free` and `subq-savant-1.4-free` and the real
  declaration's paid ids. A paid record for `muse-ember-1.1` does not veto
  the `-free` id (measured: both still selected). They stay green; they now
  witness the Pi 1.9.0 change's rule, not a live catalog.
- `tests/test_stage2_terms_expiry.py::test_non_deepseek_records_receive_reading_plus_thirty_days`:
  every non-DeepSeek record must expire `gelesen` plus 30 days (or a stated
  end date) — the new record must follow it.
- `tests/test_stage2_review_policy.py`: holds the validator; the relaxed rule
  needs its own cases there. Not read in full.

### Ember's data terms, as the repository holds them

- `plans/changes/archive/2026-12-13-go-terms-renewal/research.md`, "Verbatim
  text of the pages — 2026-12-10T11:36:11Z": the privacy table lists "Muse
  Ember 1.1 Free | 30 days" and the note "Muse Ember 1.1 Free: Free for a
  limited time. No data training: …". **No row or note names the paid Muse
  Ember 1.1.** The console catalog script read the same day reports no `go`
  block for any Ember id.
- The Go page's notes tie the Muse line to Meta only through "Muse Spark 1.3
  Contributor: … permission to use your prompts and completions to train
  future Meta models". Whether the paid Ember trains on requests is therefore
  not read, and the free id's "No data training" cannot be carried over.

### ADR text the change touches

- **ADR 0021** (`docs/adr/0021-review-swarms-until-clean.md`): decision 3
  confines the free class; decision 4 ends "all paid calls retain the
  existing read tools"; decision 5 and the Q-16 amendment admit a paid model
  only with read terms and a cost value. A paid Ember with a read record and
  `anfragen_5h`, called with the read tools, is exactly what those decisions
  describe. **No departure from ADR 0021.**
- **ADR 0030** (`docs/adr/0030-focused-review-with-a-shadow-period.md`),
  decision 2: each lens seats "the fixed `deepseek-v4.1-flash` and one
  challenger drawn at random, with a recorded seed, from the reachable models
  (Q-30)". A one-member pool keeps the mechanism (a seeded pick from the
  reachable pool) but no longer draws at random among models. Decision 7 puts
  seating in the declaration. Whether this is a departure that needs ADR text
  is a question for the maintainer.

## What is unclear

1. **Terms of the paid id** — not read (see above). Blocking: without a
   record the runner refuses it.
2. **The console row.** The maintainer pasted "Muse Ember 1.1 Neu 41.200
   165.000 60 $ 240 $" and stated 165,000 requests per five hours. The
   2026-12-10 reading described the limits table as `Model | Relative request
   allowances | Est. requests / 5 hr | Monthly limit`; which column is which in
   today's row is not read. Recorded as he stated it.
3. **qwen3.7-plus.** The 403 "Model access is disabled" of 2026-12-15/16 is
   the orchestrator's report; no committed line with it was found.

## Which files a change would have to touch

- `model-endpoints.yaml` (human-decided): a `muse-ember-1.1` record with
  purposes, terms and cost; `model_families`; `challenger_pool`; the
  `qwen3.7-plus` skip.
- `scripts/stage2_review_policy.py`: lens substitutes no longer bound to the
  challenger pool; each still a declared Go model with a family.
- `tests/test_stage2_review_policy.py`: cases for the relaxed rule; a test of
  the repository's own declaration.
- `docs/WORKFLOW.md`, "The review loop (phase 4b)": one sentence on a
  one-member pool.
- Only if the maintainer says so: `docs/adr/0030-…` (human-decided).
- Not touched: `tests/test_pi_pin_1_9_0.py`, `scripts/stage2_availability.py`,
  `scripts/stage2_free.py`, `model-registry.yaml`.

## Class

`bounded`: declaration lines plus one validator rule and its tests; it changes
an existing, readable flow (seat 2 from a pool) to carry what the maintainer
decided (`docs/WORKFLOW.md`, "Change classes"). If the maintainer wants ADR
0030 amended in this change, the class stays bounded and the ADR edit raises
the interview minimum to five.

## Superseded findings for the free id (2026-12-16 morning)

For `muse-ember-1.1-free` three more obstacles stood: `prepare-loop` named a
declared `-free` id skipped as a free drop and never probed it; no cost value
existed; declaring it removed it from the free class and the research swarm's
free seats. A paid id is outside the free rule, so none of these applies now.
