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
adr_question: {proposed: "yes", reason: "The proof of a Go model's definition moves from the pinned Pi package to the declaration, which amends ADR 0019."}
adr_files: [docs/adr/0019-repository-pinned-pi-and-contract-tests.md]
---

# Spec — `central-model-pi-changes`

After this change a model is admitted, struck or re-seated and the Pi version
is moved by one command and one lean pull request each, without a test edit,
and a Go model can be admitted when the provider serves it even if no Pi
release ships its id (bead coding-harness-dra6). Research: `research.md`.
Decisions: `decisions.md`.

**Draft state, 2026-12-18.** Q-1, Q-3 and Q-5 are answered (`decisions.md`).
Q-2 is open (the maintainer asked back), Q-4 and the ADR question are not
asked yet. A criterion that rests on an open question says so; it is written
for the recommended answer and changes or falls with another one. The spec is
not ready for its review.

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
  the base address. The base comes from the address record (`adresse`) of the
  API; a record states the API.
- **Measured wire API:** an API the address record maps and the offline
  contract suite exercises natively on the real pinned Pi.
- **Fresh row:** a model's definition in the Go catalog the run fetched.
- **Lean pull request:** a pull request a command of this change wrote, inside
  the border decided in Q-3, with no bead, spec, review loop or phase 6.
- **Slice:** one pull request of this change; the order is Q-5.

## Acceptance criteria

### Slice 1 — a checked definition in the repository (makes Ember admissible)

1. When the declaration is validated, every Go model record that is not marked
   skipped states exactly one wire API, and that API is a measured one.
   *Refuted by:* an unskipped record without an API, with two, or with an API
   the address record does not map, passing the validator.
   *Basis:* `decisions.md#Q-2` (open), `decisions.md#Q-1` (the field lives on the record in
   `model-endpoints.yaml`).

2. When the Pi contract suite runs, for every admitted paid Go model of the
   repository's declaration the real pinned Pi resolves the declared
   definition offline, through the production activation path, to the declared
   API and the address record's base, whether or not the installed package
   ships that id.
   *Refuted by:* the suite failing for a declared id only because the package
   lacks it; or passing when the real Pi resolves another API, another base or
   no model; or the case list being written by hand instead of derived from
   the declaration.
   *Basis:* `decisions.md#Q-2` (open); the test choice is `decisions.md` D-3.

3. If the installed package ships a declared id under `opencode-go` with
   another wire API or another base than the record states, the contract
   suite fails and names the id and both values.
   *Refuted by:* such a disagreement passing.
   *Basis:* `decisions.md#Q-2` (open).

4. When a run assesses a Go model whose fresh row names another wire API than
   its record, or an unmeasured one, the model is skipped for that run with a
   notice naming the id and both APIs, in the review loop, the research swarm,
   the probes and the session alike.
   *Refuted by:* a model call starting on an API its record does not state; or
   the whole preparation refusing because of one such model.
   *Basis:* `decisions.md#Q-2` (open).

5. When a Go model record is first given its API, it carries a dated
   measurement: the day, the fresh row's API and base, and the job id of a
   runner probe the model answered.
   *Refuted by:* an unskipped record whose API has no dated measurement, or a
   measurement citing a call outside the runner.
   *Basis:* `decisions.md#Q-2` (open).

6. While this slice is merged and `muse-ember-1.1` has its record, API and
   measurement, lifting its skip mark leaves the Pi contract suite green.
   *Refuted by:* `test_real_opencode_provider_contracts` or its successor
   failing with "no exact shipped catalog definition" for that id.
   *Basis:* `decisions.md#Q-2` (open). The lift itself belongs to the change
   `ember-lens-seat`.

### Slice 2 — tests derive, and nothing names the version

7. When the Pi pin in `tools/pi/package.json` and its lock are moved to
   another version and nothing else is edited, no test fails because of a
   version literal, a test name or a file name.
   *Refuted by:* a failure whose message compares against a version written in
   a test; a test file or function whose name carries a version.
   *Basis:* `decisions.md#Q-5` ( the order).

8. When the contract suite checks what the installed package ships (bases,
   the paid-as-free collision), it reads the ids from the installed package
   and the expectations from the address record, and holds no id or base as a
   literal.
   *Refuted by:* a pin move that needs an id or base edited in a test although
   the address record is unchanged.
   *Basis:* `decisions.md#Q-5`.

9. When a test needs a model with data terms, it uses a synthetic record or a
   fixed date; no test outside the declaration's own check and the contract of
   criterion 2 reads the real declaration with today's date.
   *Refuted by:* the suite turning red on the day a real `valid_until`
   passes, shown by running it with the terms date set beyond the latest real
   one.
   *Basis:* `decisions.md#Q-5`; bead coding-harness-r5nb.

10. When a model is added to or struck from the declaration and nothing else
    is edited, no test outside the declaration's own check fails for naming or
    missing that id.
    *Refuted by:* a strike or an admission that needs a test edit.
    *Basis:* `decisions.md#Q-5`.

### Slice 3 — two commands

11. When the admit command is given a Go model id, purposes and a dated terms
    reading, it writes every place the declaration needs for that model, runs
    the validators and one tool-free probe, and prints a list of what is still
    missing; with an empty list the tree is ready for a lean pull request.
    *Refuted by:* a model admitted through the command that a validator then
    refuses; a missing item (no terms source, an unmeasured API, no probe
    answer, terms outside the lean border) not named; the command admitting a
    model without a terms reading.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-3`.

12. When the strike command is given a model id and a reason, it marks the
    record skipped with the date and the reason, keeps the dated evidence byte
    for byte, removes the id from every seat list, and prints what is still
    missing.
    *Refuted by:* a changed evidence line; the id left in a seat list; a
    deleted record.
    *Basis:* `decisions.md#Q-1`; pi-pin-1-8-0 Q-9 (answered: a struck
    record stays, marked).

13. When the pin command is given a Pi version, it changes the manifest,
    regenerates the lock with npm, installs, runs the contract suite and
    prints what is still missing: each failing contract, and each declared id
    whose shipped definition disagrees with its record.
    *Refuted by:* a pin moved by the command with a red contract not named;
    the lock edited other than by npm; a contract weakened by the command.
    *Basis:* `decisions.md#Q-3`; ADR 0019.

14. If a command cannot finish (no network, a refused probe, a validator
    refusal), it leaves the tree as it found it and exits non-zero with the
    reason.
    *Refuted by:* a half-written declaration or lock after a failed run.
    *Basis:* `decisions.md#Q-3`.

### Slice 4 — the lean path

15. When a pull request touches only the files the lean border names and
    stays inside it, a gate reports it lean and the merge queue admits it
    without a change folder, a `Closes-Bead` trailer or a phase-6 verdict,
    for the maintainer's merge only.
    *Refuted by:* a lean pull request an agent can enqueue without the
    maintainer; or one refused for a missing spec.
    *Basis:* `decisions.md#Q-3`; maintainer, 2026-12-15.

16. If a pull request presented as lean touches any other path, or admits a
    new endpoint, a new data class, a new wire API, a new purpose or terms
    outside the accepted range, the gate fails and names the item and the full
    way.
    *Refuted by:* any such item passing as lean; one case planted per item.
    *Basis:* `decisions.md#Q-3`.

17. When this slice merges, the rule text for the lean path stands in
    `AGENTS.md` and `docs/WORKFLOW.md` as the maintainer set it, and
    `provenance.yaml` maps `model-endpoints.yaml`.
    *Refuted by:* a gate enforcing a border no rule text states, or rule text
    an agent wrote into a held file without the decision pull request.
    *Basis:* `decisions.md#Q-3`, `decisions.md` D-5.

### Slice 5 — names leave the records and the texts

18. When a model is swapped in the declaration, no file under `docs/adr/`,
    `prompts/`, `AGENTS.md` or `docs/WORKFLOW.md` has to change for the swap
    to be true.
    *Refuted by:* a check or a reader that holds one of those texts to a
    model id; a current-state sentence there that names a model without
    pointing to the declaration.
    *Basis:* `decisions.md#Q-4` (open).

### Slice 6 — seats and pools stand only in the registry

19. When this slice is merged, `model-endpoints.yaml` holds no seat, pool or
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
  `model-endpoints.yaml`, `model-registry.yaml`, `provenance.yaml`,
  `docs/adr/`: held. No runner attempt writes them; each edit is the
  orchestrator's, in a decision pull request the maintainer merges.
- The other Pi contracts (tool isolation, credentials, session policy, wire
  exchanges, network guard): not weakened, not re-pinned.
- The dated evidence of struck records in `model-endpoints.yaml`: byte for
  byte.
- The maintainer's `~/.pi/agent`: never read.

## Definition of Done

Per slice:

- `verify` green.
- Moved in the same pull request: slice 1, the amendment of
  `docs/adr/0019-repository-pinned-pi-and-contract-tests.md` and the comment
  at `GO_SHIPPED`; slice 3, `tools/pi/README.md` ("Moving the pin"); slice 4,
  the rule text and `provenance.yaml`; the others "none".
- The protected areas untouched outside the named decision pull requests, and
  the non-goals unbuilt, shown by the file list.
- Bead: only the last slice's pull request closes coding-harness-dra6 and
  carries `Closes-Bead: coding-harness-dra6`; each body names the beads it
  closes or folds in (Q-5).
- Special runs: slice 1, one runner probe of `muse-ember-1.1` with its job
  id in the pull request body; the others "none".

## Open decisions

Not ready: two `[DECISION]` records are open in `decisions.md`, in the full
form with context, options, recommendation and downside. Answered on
2026-12-18: Q-1 (two files, seats leave `model-endpoints.yaml` in slice 6),
Q-3 (the lean border, Pi moves included), Q-5 (slices 1 to 5 in order).

- `[DECISION]` Q-2 · A definition held in the repository may stand in for the
  one Pi ships. Asked; the maintainer asked back, not answered.
- `[DECISION]` Q-4 · Model names in accepted ADRs.
- The ADR question (proposed "yes" in the header) is the maintainer's.

`[DETAIL]` D-1 to D-7 stand in `decisions.md` with their reasons: the class,
phase 1 by hand, the one real-Pi test, one change with several pull requests,
and the treatment of `model-endpoints.yaml` as the maintainer's.
