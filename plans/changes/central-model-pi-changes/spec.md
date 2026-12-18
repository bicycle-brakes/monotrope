---
title: "Spec — central-model-pi-changes"
status: draft
implementation_status: none
date: 2026-12-18
last_reviewed: 2026-12-18
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-dra6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, models, pi]
class: feature
appetite: 12  # hours of phase 4 over all slices; slice 1 alone: 3
change: central-model-pi-changes
adr_question: {proposed: "yes", reason: "The pinned Pi package stops being the proof of a Go model's definition, which amends the provider contract of ADR 0019."}  # the maintainer answered no on 2026-12-18
adr_files: []
---

# Spec — `central-model-pi-changes`

After this change a model is admitted, struck or re-seated and the Pi version
is moved by one command and one lean pull request each, without a test edit,
and a Go model can be admitted when the provider serves it even if no Pi
release ships its id (bead coding-harness-dra6). Research: `research.md`.
Decisions: `decisions.md`.

**State, 2026-12-18.** All five questions and the ADR question are answered
(`decisions.md`). The maintainer's word for the whole change: keep it simple,
no extra complexity.

## Problem

All measured or read on `origin/main` `a751dbb79`, 2026-12-18 (`research.md`).

- **A model the provider serves cannot be admitted.** `muse-ember-1.1` is in
  the fresh Go catalog, but the offline test
  `tests/test_pi_contract.py::test_real_opencode_provider_contracts` demands a
  definition inside the pinned Pi package, and neither the pin 1.9.0 nor the
  newest release 1.10.0 ships that id. Pull request 591 had to mark the model
  skipped. The runner itself calls every Go model from the run's fresh
  catalog and never from the package (`research.md` §3).
- **A Pi move is a lane.** The last one took 65 commits, 11 answered
  questions and four spec-review rounds; the version stands as a literal in
  `tests/test_pi_contract.py` and in the name of `tests/test_pi_pin_1_9_0.py`
  besides its source `tools/pi/package.json` (`research.md` §1).
- **A model id is spread.** One paid Go model stands in ten places of
  `model-endpoints.yaml`; 32 test files name a Go id; ten test files read the
  real declaration with the real date, and three went red when a reading
  expired (bead coding-harness-r5nb; `research.md` §2).
- **Every such change runs the full workflow.** The maintainer agreed to a
  short way on 2026-12-15; nothing implements or bounds it yet.
- **The review loop can run a model on an unmeasured wire API.** At run time
  such a definition is admitted with a notice (`stage2_go.assess`); only the
  offline contract held the line (`research.md` §3).

## Terms

- **Definition:** what Pi needs to call a Go model: its id, its wire API and
  the base address. It comes from the run's fresh catalog and is not held in
  the repository.
- **Mapped wire API:** an API the address record (`adresse.apis`) maps; the
  offline contract suite exercises each natively on the real pinned Pi.
- **Fresh row:** a model's definition in the Go catalog the run fetched.
- **Lean pull request:** a pull request a command of this change wrote, inside
  the border decided in Q-3, with no bead, spec, review loop or phase 6.
- **Slice:** one pull request of this change; the order is Q-5.

## Acceptance criteria

### Slice 1 — the Pi package is no longer the source of model definitions (makes Ember admissible)

1. When the Pi contract suite runs, no test requires an admitted model id to
   be present in the installed Pi package.
   *Refuted by:* the suite failing for an admitted, unskipped Go model only
   because the package lacks its id, shown with a declaration copy that
   admits an id no package ships.
   *Basis:* `decisions.md#Q-2`.

2. When the Pi contract suite runs, it checks offline, on the real pinned Pi
   and against a fixture catalog with synthetic ids, that the production
   activation path loads a fresh catalog: an admitted row resolves to its API
   and base, and a row on a foreign host or on an unmapped wire API reaches
   no active configuration.
   *Refuted by:* the fixture's foreign-host or unmapped-API row being
   resolvable by Pi after activation; the admitted row not resolving; the
   test passing without starting the real Pi.
   *Basis:* `decisions.md#Q-2`.

3. When the Pi contract suite runs, for every admitted Go model id of the
   repository's declaration the real pinned Pi resolves a fixture row with
   that id, a mapped wire API and that API's recorded base, offline through
   the production activation path, whether or not the package ships the id;
   the cases are derived from the declaration.
   *Refuted by:* a hand-written case list; a declared id without a case; the
   real Pi resolving another API or base than the row's.
   *Basis:* `decisions.md#Q-2`; the construction is `decisions.md` D-3.

4. When a run assesses a Go model whose fresh catalog row names a wire API
   the address record does not map, the model is skipped for that run with a
   notice naming the id and the API, in the review loop, the availability
   probes, the session and the research swarm alike, and the run goes on with
   the remaining models.
   *Refuted by:* a model request starting on an unmapped wire API on any of
   those paths; a preparation refusing as a whole because of one such model.
   *Basis:* `decisions.md#Q-2` ("nicht unterstütztes Protokoll"),
   `decisions.md` D-8.

5. When a run selects Go models, a model is skipped only for one of four
   reasons, each named in the notice: a foreign host, no admission in the
   declaration, an unmapped wire API, or absence from the fresh catalog. A
   change of any other field of its fresh row (cost, context window, name, a
   different path on the admitted host) skips nothing.
   *Refuted by:* a model skipped for a changed cost, context window, name or
   same-host path; a skip without one of the four reasons; any comparison of
   a whole catalog entry against repository-held data.
   *Basis:* `decisions.md#Q-2`.

6. While this slice is merged, the declaration holds for a Go model its id,
   purposes and data terms and no copy of its catalog entry, and admitting a
   model requires no per-model measurement record beyond the terms reading.
   *Refuted by:* a validator or test demanding a per-model wire API, base,
   catalog copy or probe record for admission.
   *Basis:* `decisions.md#Q-2`.

7. While this slice is merged and `muse-ember-1.1` has its terms record,
   lifting its skip mark leaves the Pi contract suite green.
   *Refuted by:* a contract failing with "no exact shipped catalog
   definition" or its successor for that id.
   *Basis:* `decisions.md#Q-2`. The lift itself belongs to the change
   `ember-lens-seat`.

### Slice 2 — tests derive, and nothing names the version

8. When the Pi pin in `tools/pi/package.json` and its lock are moved to
   another version and nothing else is edited, no test fails because of a
   version literal, a test name or a file name.
   *Refuted by:* a failure whose message compares against a version written in
   a test; a test file or function whose name carries a version.
   *Basis:* `decisions.md#Q-5` ( the order).

9. When the contract suite checks what the installed package ships (bases,
   the paid-as-free collision), it reads the ids from the installed package
   and the expectations from the address record, and holds no id or base as a
   literal.
   *Refuted by:* a pin move that needs an id or base edited in a test although
   the address record is unchanged.
   *Basis:* `decisions.md#Q-5`.

10. When a test needs a model with data terms, it uses a synthetic record or a
   fixed date; no test outside the declaration's own check and the contract of
   criterion 3 reads the real declaration with today's date.
   *Refuted by:* the suite turning red on the day a real `valid_until`
   passes, shown by running it with the terms date set beyond the latest real
   one.
   *Basis:* `decisions.md#Q-5`; bead coding-harness-r5nb.

11. When a model is added to or struck from the declaration and nothing else
    is edited, no test outside the declaration's own check fails for naming or
    missing that id.
    *Refuted by:* a strike or an admission that needs a test edit.
    *Basis:* `decisions.md#Q-5`.

11a. When the review loop's free round and the research swarm's free seats
    select free models, both read the one exclusion list `free_stage.exclude`,
    shown by one planted exclusion that removes the id from both selections.
    *Refuted by:* an id excluded there and still selected by either.
    *Basis:* `decisions.md#Q-5`, `decisions.md` D-7 (the acceptance of bead
    coding-harness-1hq7).

### Slice 3 — two commands

12. When the admit command is given a Go model id, purposes and a dated terms
    reading, it writes every place the declaration needs for that model, runs
    the validators and one tool-free probe, and prints a list of what is still
    missing; with an empty list the tree is ready for a lean pull request.
    *Refuted by:* a model admitted through the command that a validator then
    refuses; a missing item (no terms source, an unmapped wire API in the fresh
    catalog, no probe answer, terms outside the lean border) not named; the command admitting a
    model without a terms reading.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-3`.

13. When the strike command is given a model id and a reason, it marks the
    record skipped with the date and the reason, keeps the dated evidence byte
    for byte, removes the id from every seat list, and prints what is still
    missing.
    *Refuted by:* a changed evidence line; the id left in a seat list; a
    deleted record.
    *Basis:* `decisions.md#Q-1`; pi-pin-1-8-0 Q-9 (answered: a struck
    record stays, marked).

14. When the pin command is given a Pi version, it changes the manifest,
    regenerates the lock with npm, installs, runs the contract suite and
    prints what is still missing: each failing contract, and each admitted id
    the fixture contract of criterion 3 fails for.
    *Refuted by:* a pin moved by the command with a red contract not named;
    the lock edited other than by npm; a contract weakened by the command.
    *Basis:* `decisions.md#Q-3`; ADR 0019.

15. If a command cannot finish (no network, a refused probe, a validator
    refusal), it leaves the tree as it found it and exits non-zero with the
    reason.
    *Refuted by:* a half-written declaration or lock after a failed run.
    *Basis:* `decisions.md#Q-3`.

### Slice 4 — the lean path

16. When a pull request touches only the files the lean border names and
    stays inside it, a gate reports it lean and the merge queue admits it
    without a change folder, a `Closes-Bead` trailer or a phase-6 verdict,
    for the maintainer's merge only.
    *Refuted by:* a lean pull request an agent can enqueue without the
    maintainer; or one refused for a missing spec.
    *Basis:* `decisions.md#Q-3`; maintainer, 2026-12-15.

17. If a pull request presented as lean touches any other path, or admits a
    new endpoint, a new data class, a new wire API, a new purpose or terms
    outside the accepted range, the gate fails and names the item and the full
    way.
    *Refuted by:* any such item passing as lean; one case planted per item.
    *Basis:* `decisions.md#Q-3`.

18. When this slice merges, the rule text for the lean path stands in
    `AGENTS.md` and `docs/WORKFLOW.md` as the maintainer set it, and
    `provenance.yaml` maps `model-endpoints.yaml`.
    *Refuted by:* a gate enforcing a border no rule text states, or rule text
    an agent wrote into a held file without the decision pull request.
    *Basis:* `decisions.md#Q-3`, `decisions.md` D-5.

### Slice 5 — names leave the prompts and the documents

19. When a model is swapped in the declaration, no file under `prompts/` and
    neither `AGENTS.md` nor `docs/WORKFLOW.md` has to change for the swap to
    be true: a current-state sentence there names the role and points to the
    declaration.
    *Refuted by:* a check or a reader that holds one of those texts to a
    model id; a current-state sentence there that names a model without
    pointing to the declaration.
    *Basis:* `decisions.md#Q-4`, `decisions.md#Q-5` (bead
    coding-harness-73gi.3 folds in).

### Slice 6 — seats and pools stand only in the registry

20. When this slice is merged, `model-endpoints.yaml` holds no seat, pool or
    substitute list (`review_loop`, `research_swarm` seats, `spec_review`,
    `flash_swarm`); they stand in `model-registry.yaml`, every reader takes
    them from there, and one Go model stands in exactly one place of
    `model-endpoints.yaml`, its record.
    *Refuted by:* a model id outside its own record and the free rule in
    `model-endpoints.yaml`; a reader still taking a seat list from that file;
    a run whose seating differs from the one before the move for the same
    inputs.
    *Basis:* `decisions.md#Q-1` (the maintainer's addition), `decisions.md`
    D-6.

## Non-goals

- Any edit under `docs/adr/`. The maintainer answered the ADR question with
  no, and Q-4 touches none of the older ADR files. The one sentence Q-4 asks
  for in ADR 0027 is not written by this change (`decisions.md` D-9): it goes
  with the change of bead coding-harness-363r.8, and it comes back here only
  if the maintainer says so.

- The runner taking its routes from `model-registry.yaml`: bead
  coding-harness-psfl, its own lane, verb by verb. Until it lands, a route
  change is still a code constant plus the registry line, and this change
  does not claim otherwise.
- Moving the seat blocks in slices 1 to 5: it is slice 6 and does not grow
  slice 1.
- A verb that measures the live catalog and writes entries by itself
  (`catalog-sync`, the rest of bead coding-harness-zypf), and re-reading the
  privacy table at every preparation (bead coding-harness-3g53).
- One central configuration directory (bead coding-harness-twvx).
- Seating Ember, lifting its skip mark, ADR 0030: change `ember-lens-seat`.
- Any change to what data terms are acceptable. The commands propose; the
  maintainer's merge admits.
- A design document (phase 2b): the slices reuse the existing declaration,
  admission and contract mechanisms (Q-1 keeps the two files).

## Protected areas

- `prompts/`, `templates/`, `AGENTS.md`, `docs/WORKFLOW.md`,
  `model-endpoints.yaml`, `model-registry.yaml`, `provenance.yaml`: held. No runner attempt writes them; each edit is the
  orchestrator's, in a decision pull request the maintainer merges.
- `docs/adr/`: not edited by this change at all.
- The other Pi contracts (tool isolation, credentials, session policy, wire
  exchanges, network guard): not weakened, not re-pinned.
- The dated evidence of struck records in `model-endpoints.yaml`: byte for
  byte.
- The maintainer's `~/.pi/agent`: never read.

## Definition of Done

Per slice:

- `verify` green.
- Moved in the same pull request: slice 1, the docstring
  of `scripts/stage2_go.py` and the comment at `GO_SHIPPED`; slice 3, `tools/pi/README.md` ("Moving the pin"); slice 4,
  the rule text and `provenance.yaml`; the others "none".
- The protected areas untouched outside the named decision pull requests, and
  the non-goals unbuilt, shown by the file list.
- Bead: only the last slice's pull request closes coding-harness-dra6 and
  carries `Closes-Bead: coding-harness-dra6`; each body names the beads it
  closes or folds in (Q-5).
- Special runs: "none". A probe of `muse-ember-1.1` belongs to the change
  `ember-lens-seat`, which lifts the skip mark.

## Open decisions

None open. Answered on 2026-12-18: Q-1 (two files, seats leave
`model-endpoints.yaml` in slice 6), Q-2 (the Pi package is no model source;
skip only for four reasons), Q-3 (the lean border, Pi moves included), Q-4
(no new ADR, no older ADR touched, one sentence in ADR 0027), Q-5 (slices 1
to 5 in order), the ADR question (no).

`[DETAIL]` D-1 to D-10 stand in `decisions.md` with their reasons: the class,
phase 1 by hand, the one real-Pi test, one change with several pull requests,
the treatment of `model-endpoints.yaml` as the maintainer's, slice 6, the
acceptance of bead coding-harness-1hq7, what a supported protocol is, where
the ADR 0027 sentence goes, and that no gate ties the contract test to an ADR.
