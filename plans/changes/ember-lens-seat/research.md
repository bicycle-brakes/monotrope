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
class: feature
neighbours: []
---

# ember lens seat — Research

Phase 1 by hand, on the orchestrator's instruction of 2026-12-16 (the runner's
Haiku explore of a bounded change produced nothing the night before). No
research swarm ran, although the class this research arrives at (`feature`,
see "Class" below) routes phase 1 through the swarm (ADR 0020); that departure
is an open point for the maintainer, not settled here. Everything below was
read on `origin/main` 28bcc4735 on 2026-12-16 unless a line says otherwise.
"Measured" means run in a scratch copy of the declaration; "read" means the
code or file was opened.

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

The configuration-only way does not work as the bead describes it. Four
places refuse or silently drop Ember on a fixed lens seat: the review policy
validator refuses lens substitutes outside a one-member challenger pool
(measured); `prepare-loop` names a declared `-free` id skipped as a free drop
and never probes it (read); `prepare-loop` also skips a paid candidate without
`anfragen_5h`, and no cost value for Ember is recorded anywhere in the
repository (read); and two tests of the Pi 1.9.0 change expect the free rule to
admit Ember (read). Declaring Ember also takes it out of the free class
everywhere, so it leaves the research swarm's free online seats (measured),
which the maintainer asked to keep on 2026-12-11. Seat 2 call itself already
gets the read tools (read).

## What exists today

### Seat selection of a fresh focused run

- **The declaration.** `model-endpoints.yaml`, section `review_loop`:
  `lens_seats: 2`, `seat1_model: deepseek-v4.1-flash`, a `challenger_pool` of
  17 paid Go ids (`glm-5.3-flash` … `hy4-flash`), five lenses each with a
  `substitutes` list equal to the pool in the same order, `model_families`
  (no entry for `muse-ember-1.1-free`), `finding_cap: 5`, `mode: shadow`.
  `qwen3.7-plus` stands in `challenger_pool`, `free_pool`, `free_substitutes`
  and every lens's `substitutes`.
- **The validator** (`scripts/stage2_review_policy.py`, `validate_policy` and
  `_lens_problems`): every referenced model (seat 1 and the three pools, not
  the lens substitutes) needs a family and must be a key of the Go entry's
  `modelle_terms`; every lens substitute must be a member of
  `challenger_pool` and keep the pool's order; `lens_seats - 1` may not exceed
  the pool's size; `free_substitutes` must be in cost order by `anfragen_5h`.
- **The draw** (`scripts/stage2_review_lenses.py`, `draw_challenger` and
  `focused_roster`): seat 2 is one seeded random pick from
  `challenger_pool ∩ reachable` minus seat 1; the lens's substitute ladder is
  its `substitutes` minus the pick. A one-member pool makes the pick fixed.
- **Filling and waiting** (`scripts/stage2.py`, `_seat_lens`): a missing seat
  is filled with the first eligible lens substitute (reachable, not seated,
  with a family); an unreachable seat 1 falls to a substitute; a lens that
  still lacks a seat makes the run persist a waiting state and refuse
  (`_focused_snapshot`), stopping five hours later.
- **Reachable** (`scripts/stage2.py`, `_reachable_models`): the policy's
  models that `model_admission_problem` admits, i.e. members of the
  `review_ladder` purpose (`model_admission.members`) whose terms pass
  `paid_problem`; intersected with the `reachable` list of the
  `prepare-loop` receipt when the endpoint declares `availability_preflight`
  (`_fresh_run_state`, `stage2_availability.consume`). `opencode-go` declares
  it, so a fresh run always uses the receipt.

### The lens-seat call and its tools

- `scripts/stage2.py`, `call_seat` inside the round runner: a focused seat is
  called with `measured_swarm(..., free=False)`, and its admission is the
  strict declaration (`_free_admission(legacy_free=False)` returns None, so
  `checked_prompt` uses `declaration_problem` with purpose `review_ladder`).
- `scripts/stage2.py`, `run_reviewer`: `free=False` passes
  `--tools read,grep,find,ls` (`PI_TOOLS`); only `free=True` passes
  `--no-tools`. Nothing in the call path looks at the `-free` suffix. Ember on
  a lens seat therefore reads the worktree with the read tools once it is
  admitted — the departure from ADR 0021 decision 3 the maintainer accepted
  on 2026-12-15.

### Admission of a declared `-free` id

- `scripts/model_admission.py`, `decide`: membership `paid` needs the id among
  the purpose's members; terms need `gelesen` (ISO date), `quelle`,
  `aufbewahrung`, `training: "Not used"`, a future `valid_until`. Nothing
  refuses a `-free` id there (measured: `decide(..., purpose="review_ladder")`
  returns None for a planted Ember record).
- `_record_purpose_problem`: `flash` and `review_ladder` must stand together,
  so a lens-seat model is also a Flash and paid-ladder member of a legacy run
  (a run started before the focused loop).
- `decide(..., membership="free")` refuses every declared id: "the model … is
  a paid model; the free class does not admit it" (measured).
- **Precedent:** `beam-free` is a declared `-free` id with all four purposes,
  marked `uebersprungen` since 2026-12-10.

### The free class drops a declared id everywhere (bead coding-harness-wb40)

- `scripts/stage2_free.py`, `select` and `model_veto`: an id that is a key of
  `modelle_terms` is vetoed as paid and lands in `dropped`, whatever its
  suffix. Measured with a planted Ember record: the free rule selects only
  `subq-savant-1.4-free`; Ember is dropped with the paid reason.
- Callers: the review loop's discovery (`scripts/stage2.py`, `free_selection`,
  `discover_free`) and the research swarm's preparation
  (`scripts/stage2_availability.py`, `prepare_explore`, `paid=declared_ids`).
  So a declared Ember also leaves the research swarm's free online seats
  (topics 9 to 11).
- The research swarm cannot seat it as paid either: its probe set skips every
  `-free` id (`stage2_availability.py`, the `_Selection` constructor, `if
  model.endswith("-free"): continue`), its seat list leaves them out
  (`stage2_swarm.py`, `seat_models`), and a pinned seat with a `-free` model
  is refused (`stage2_swarm.py`, `seat_problems`: "a -free model never fills a
  seat").

### prepare-loop (`scripts/stage2_availability.py`, `prepare`)

- `skipped.update(free.get("dropped") or {})` copies every free drop into the
  report's skips, the paid veto included; the probe loop then passes over any
  candidate in `skipped`. A declared Ember is therefore named "a paid model;
  the free class does not admit it" and is never probed, never reachable and
  never seated. `tests/test_pi_contract.py` (`run_offline_contract`) pins this
  for a collision id that carries only the `research` purpose
  (`iceman-contributor-free`): "review probed a paid id as a free candidate".
- A paid candidate with no `anfragen_5h` is skipped as "no admitted cost
  value" before probing. ADR 0021, Q-16 amendment (2026-10-17): "Unknown terms
  or costs confer no admission" in the preparation. Decision 4 of the same ADR
  says that in the ladder's order "a model without the value goes last and is
  named".

### Ember's data terms, as the repository holds them

- `plans/changes/archive/2026-12-13-go-terms-renewal/research.md`, section
  "Verbatim text of the pages — 2026-12-10T11:36:11Z": the privacy table of
  `https://opencode.ai/v2/docs/console/go/` (final address
  `https://opencode.ai/docs/console/go/`, sha256
  `76f277e0ef06e81d45993be87c50961e499452122c0e9f70a6e922e4ef03c3b5`) has the
  row "Muse Ember 1.1 Free | 30 days" and the note "Muse Ember 1.1 Free: Free
  for a limited time. No data training: your prompts and completions are not
  used to train models. Data is retained for 30 days." Loaded by the watch
  session with curl. No end date is stated, so ADR 0022 gives reading plus
  30 days: 2027-01-09.
- `plans/changes/archive/2026-12-13-pi-pin-1-8-0/research.md` and its
  `decisions.md`: on 2026-12-09 the maintainer accepted the Zen page's line
  ("Not used for model training. Data is retained for 30 days.",
  `https://opencode.ai/docs/zen`) as the source of Ember's terms, for the free
  class.
- Not found in the repository: a reading dated 2026-12-15 (the bead's date),
  and any "Est. requests / 5 hr" value for Ember. The 2026-12-10 list of
  request values names none of the free models, and the console catalog
  script's `go` block was reported for other ids, not for Ember.
- Family: the bead says Meta. The Go page's note on Muse Spark 1.3
  Contributor names "future Meta models"; no page in the repository names
  Ember's maker.

### Earlier maintainer decisions that touch Ember

- 2026-12-09 (pi-pin-1-8-0): Ember belongs in the free swarm; the Pi pin moved
  to 1.9.0 for it (Q-7).
- 2026-12-11 (`plans/changes/admit-hy4-flash/decisions.md` Q-2): "nutze ember
  1.1 immer auf den free seats". Recorded effect: the research swarm already
  seats it through `free_stage`; the review loop's free round needs runner code
  (bead coding-harness-gvgw).
- 2026-12-15 (bead coding-harness-mwzv.10 and its comment): "Ja" to Ember
  reading the repository on a fixed seat; "Maßstab: gelesene Bedingungen";
  "Erst messen".

### Tests and gates that see the new seat

| Where | What it holds today | With Ember declared |
|---|---|---|
| `scripts/stage2_review_policy.py --check` (gate run before any call) | substitutes ⊂ challenger pool | refuses `challenger_pool: [muse-ember-1.1-free]` with the 17 substitutes (measured) |
| `tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_new_free_models_follow_suffix_policy` | free rule admits exactly Ember and SubQ Savant against the real declaration | red: Ember is vetoed as paid (measured on the selection; the test not run) |
| `tests/test_pi_pin_1_9_0.py::test_shared_free_policy_guard` (3 cases) | same expectation | red, same reason (not run) |
| `tests/test_pi_contract.py::run_offline_contract` | a paid `-free` collision with only `research` is skipped, not probed | unchanged if the repair keeps a `research`-only collision skipped |
| `tests/test_stage2_terms_expiry.py::test_non_deepseek_records_receive_reading_plus_thirty_days` | every non-DeepSeek record expires reading plus 30 days | holds with `gelesen 2026-12-10`, `valid_until 2027-01-09` |
| `tests/test_stage2_research_availability.py` (`nocost-model` case) | prepare-explore skips a paid model without cost | untouched: Ember gets no `research` purpose |

Not read: `tests/test_stage2.py` and `tests/test_stage2_review_policy.py` in
full (only searched for the strings above); the census and
findings-per-model readers for any suffix rule (searched, none found in
`scripts/`).

## What is unclear

1. **Cost value.** Without `anfragen_5h` Ember is skipped by `prepare-loop`;
   with an invented one the record would claim a reading nobody made. Whether
   the Go console lists an allowance for a free model is not read.
2. **The research swarm's free seat.** Declaring Ember removes it from the
   free class, against the maintainer's wish of 2026-12-11; the 2026-12-15
   decision does not say whether that loss is accepted.
3. **Reading date.** The bead says the terms were read on 2026-12-15; the
   repository holds the 2026-12-10 reading only.
4. **qwen3.7-plus.** The 403 "Model access is disabled" of 2026-12-15/16 is
   the orchestrator's report; no committed findings line or receipt with it
   was found (searched `findings.md` files on the 15 most recently committed
   origin branches).
5. **ADR 0030 decision 2** says the challenger is "drawn at random … from the
   reachable models". A one-member pool keeps the mechanism (a seeded pick
   from the reachable pool) but fixes the model; whether that needs an ADR
   0030 note is not decided here.

## Which files a change would have to touch

- `model-endpoints.yaml` (human-decided; decision pull request): an Ember
  record in `opencode-go.modelle_terms`; `review_loop.model_families`;
  `review_loop.challenger_pool`; `qwen3.7-plus`'s record gets `uebersprungen`
  and `grund`.
- `scripts/stage2_review_policy.py`: lens substitutes no longer bound to the
  challenger pool (each still declared on Go and with a family).
- `scripts/stage2_availability.py` (`prepare`): a free drop with the paid
  veto does not skip a declared `review_ladder` candidate; it is probed as a
  paid model.
- `tests/test_pi_pin_1_9_0.py`: the expectation for Ember changes from "free
  member" to "vetoed as paid".
- Tests for the two code changes (`tests/test_stage2_review_policy.py`,
  `tests/test_stage2_free.py` or `tests/test_pi_contract.py`).
- Not touched: `docs/adr/0021-*.md` (the edit is a later change, maintainer
  2026-12-15), `model-registry.yaml` (holds no lens seat), `AGENTS.md`.

## Class

`feature`, not `bounded`: the change alters what the system must do — a
`-free` id runs with read tools on a fixed seat, `prepare-loop` probes a
declared `-free` id, and the policy validator checks lens substitutes
differently — and it needs code, not only the declaration
(`docs/WORKFLOW.md`, "Change classes": bounded "changes an existing, readable
flow without deciding anything new"). It edits no ADR, so it is not
`architectural` and owes no ADR-edit interview minimum.
