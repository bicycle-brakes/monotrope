# Roadmap

Where Monotrope (`coding-harness`) is going, in which order, and where it
stands. One page. Tasks and their status stay in the tracker (`tools/bd ready`).

Last checked: `2026-12-22`, `origin/main` at `32c4c56a1`.

## Where we are

**At steps 1 and 2 of 7.** The workflow is in daily use, but only in this
repository. No other repository runs it from an installed kit yet.

## The goal

An agreed change becomes a pull request that a person can check, and an
interruption costs nothing: any later session picks the work up from files.

It is first the maintainer's own tool. The way there:

1. **Proof:** one real change in LakeSwitch (`lakeswitch-ai`), once with Monotrope
   and once with the free tool GSD Core. It shows whether the effort pays off.
2. **Transfer:** what holds up carries over into data engineering in LakeSwitch.
3. **Others:** demand is tested before anything is built for them. No product for
   everyone is planned (maintainer, 2026-12-22; it was the second goal since
   2026-12-07). The reasons are in the
   [market note](docs/research/2026-12-22-market-and-differentiation.md).

## The order

| | Step | Done when | State |
|---|---|---|---|
| **Now** | 1. `main` stays green over the year end | no check turns red because a date passed | open, **due 2026-12-31** |
| **Now** | 2. Findings become typed data, and the runner loses its first module | the runner reads findings through the new types, not from Markdown rows | first piece in PR #595 |
| **Next** | 3. The runner takes its models from one list | every runner command reads model, limits and fallbacks from `model-registry.yaml` | list exists, commands not switched |
| **Next** | 4. The kit installs into LakeSwitch | one command installs a pinned version and overwrites nothing LakeSwitch owns | spec and plan drafted, parked |
| **Next** | 5. The red-first proof as a small tool of its own | it runs without the runner, the runner uses it too, and LakeSwitch uses it first | built inside the runner |
| **Next** | 6. The proof: the same real change with Monotrope and with GSD Core | both results are open, with time, cost, defects found and a log of what did not carry | not started, no date |
| **Later** | 7. Data engineering; test demand, then decide about others | set after the proof, from its result | not started |

Why this order: step 3 is easier on a runner that is already being split, the
kit is to carry the runner (today it does not) and so needs step 3, and the proof
needs the kit (maintainer, 2026-12-07 and 2026-12-13). Rust starts before the
proof (maintainer, 2026-12-21); the price is that the proof comes later. Step 5
waits for neither step 3 nor step 4.

**No new rule or gate** is added unless a real defect calls for it (maintainer,
2026-12-22). A red-first proof shows that a test really failed on the old code.

**A new model puts every part to the test** (maintainer, 2026-12-22). When a
stronger model arrives, single parts are switched off on trial, finished changes
are replayed, and only what measurably helps stays. First comparison: the research
swarm against one strong model on the same question.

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

- **Evaluation after the proof.** The comparison in step 6 is its first piece.
  How a replayed change is scored is open.
- **What happens if GSD Core wins.** Then large parts of Monotrope are up for
  replacement.
- **The language of the first runner module.** The tracker describes it in
  Python; the decision of 2026-12-21 points to Rust.
- **The date of the proof.** 2026-12-21 was dropped; a new one follows the first
  runner module.

## Not now

Work that stays in the tracker and is not on this path: isolating model runs at
the level of the operating system, `SECURITY.md` and `CONTRIBUTING.md`, one
shared set of helper code, a dashboard, an installer for
other people.

## Where to look

| Step | Tracker items |
|---|---|
| 1 | tests that read real expiry dates (`coding-harness-r5nb`); the 18 rules have no item yet |
| 2 | Rust delivery path and first core (`coding-harness-yv9i.5`), first runner module (`coding-harness-vg9.3`), typed locations in findings (`coding-harness-k7tv`) |
| 3 | model registry, second slice (`coding-harness-psfl`) |
| 4 | install the kit into an existing repository (`coding-harness-2uk`) |
| 5 | no item yet |
| 6 | the LakeSwitch proof (`coding-harness-04fj.1`); its text does not name the comparison yet |
| 7 | transfer to data engineering (`coding-harness-04fj.2`); waiting: release builder (`coding-harness-dj9`), kit update (`coding-harness-66q`), public readiness (`coding-harness-lir`) |

**Keeping it true:** every handover checks "Where we are" and the state column,
and moves the date under the title. At most three steps are **Now**.
