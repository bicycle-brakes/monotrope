# Roadmap

Where Monotrope (`coding-harness`) is going, in which order, and where it
stands. One page. Tasks and their status stay in the tracker (`tools/bd ready`).

Last checked: `2026-12-22`, `origin/main` at `32c4c56a1`.

## Where we are

**At steps 1 and 2 of 6.** The workflow is in daily use, but only in this
repository. No other repository runs it from an installed kit yet.

## The goal

An agreed change becomes a pull request that a person can check, and an
interruption costs nothing: any later session picks the work up from files.

It is reached in three stages (maintainer, 2026-12-07):

1. **Proof:** one real change in LakeSwitch (`lakeswitch-ai`) runs through the
   installed kit, without anyone copying files by hand.
2. **Product:** other people can install and use it.
3. **Transfer:** what was learned here carries over into data engineering in
   LakeSwitch.

## The order

| | Step | Done when | State |
|---|---|---|---|
| **Now** | 1. `main` stays green over the year end | no check turns red because a date passed | open, **due 2026-12-31** |
| **Now** | 2. Findings become typed data, and the runner loses its first module | the runner reads findings through the new types, not from Markdown rows | first piece in PR #595 |
| **Next** | 3. The runner takes its models from one list | every runner command reads model, limits and fallbacks from `model-registry.yaml` | list exists, commands not switched |
| **Next** | 4. The kit installs into LakeSwitch | one command installs a pinned version and overwrites nothing LakeSwitch owns | spec and plan drafted, parked |
| **Next** | 5. The proof: one real change there | its pull request is open, with a log of everything that did not carry | not started, no date |
| **Later** | 6. Product, then data engineering | set after the proof, from its log | not started |

Why this order: step 3 is easier on a runner that is already being split, the
kit is to carry the runner (today it does not) and so needs step 3, and the proof
needs the kit (maintainer, 2026-12-07 and 2026-12-13). Rust starts before the proof (maintainer, 2026-12-21);
the price is that the proof comes later.

**What step 1 means.** 18 rules were given until 2026-12-31 to get their check
(`python3 scripts/ramp_valves.py` lists them). On that day the blocking gate
`ramp-valves` turns red for every pull request. Each needs its check, a new date
or its removal. Separately, the data terms of the models still
admitted run out one after another from 2026-12-31 to 2027-01-16, and some tests
read those real dates.

## The target architecture

Seven blocks. Each has one job and can be changed without rebuilding the others.

```mermaid
flowchart TD
    W["1 Workflow: seven phases, a file each"] --> R["2 Runner: starts models, checks answers"]
    M["3 Model registry: which model does what"] --> R
    R --> D["4 Typed data: findings and state"]
    D --> E["5 Evaluation: does it get better?"]
    S["6 Sessions: parallel work, handover"] --> W
    W --> K["7 Kit: installs all of it elsewhere"]
    R --> K
```

| Block | Today | Target |
|---|---|---|
| 1. Workflow | in daily use, with four change classes | unchanged |
| 2. Runner | works; `scripts/stage2.py` alone has 19,837 lines | small modules with one job each |
| 3. Model registry | the list exists; the commands do not read it yet | the only place a model is chosen |
| 4. Typed data | findings are Markdown rows that code reads back | data checked on writing; Markdown only for people |
| 5. Evaluation | a run report exists; no fixed test tasks for models | a model or prompt change is measured before it is adopted |
| 6. Sessions | worktrees, handovers and night runs in use | unchanged |
| 7. Kit | files are classified and test-installed; no install command, and the runner is not in it | install and update by one command |

## Not decided yet

- **Evaluation has no step.** It matters, so that old mistakes do not return,
  but it is not in the order above.
- **The language of the first runner module.** The tracker describes it in
  Python; the decision of 2026-12-21 points to Rust.
- **The date of the proof.** 2026-12-21 was dropped; a new one follows the first
  runner module.

## Not now

Work that stays in the tracker and is not on this path: isolating model runs at
the level of the operating system, `SECURITY.md` and `CONTRIBUTING.md`, one
shared set of helper code, a dashboard.

## Where to look

| Step | Tracker items |
|---|---|
| 1 | tests that read real expiry dates (`coding-harness-r5nb`); the 18 rules have no item yet |
| 2 | Rust delivery path and first core (`coding-harness-yv9i.5`), first runner module (`coding-harness-vg9.3`), typed locations in findings (`coding-harness-k7tv`) |
| 3 | model registry, second slice (`coding-harness-psfl`) |
| 4 | install the kit into an existing repository (`coding-harness-2uk`) |
| 5 | the LakeSwitch proof (`coding-harness-04fj.1`) |
| 6 | release builder (`coding-harness-dj9`), kit update (`coding-harness-66q`), public readiness (`coding-harness-lir`), transfer to data engineering (`coding-harness-04fj.2`) |

**Keeping it true:** every handover checks "Where we are" and the state column,
and moves the date under the title. At most three steps are **Now**.
