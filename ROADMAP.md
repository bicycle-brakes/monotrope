# Roadmap

Where Monotrope (`coding-harness`) is going, in which order, and where it stands.
One page, without dates. Tasks stay in the tracker (`tools/bd ready`).

Last checked: `2026-12-22`, `origin/main` at `32c4c56a1`.

## Above everything

> **Machines check, people decide, AI agents have fixed limits, and everything can be
> traced from the source to the signature. Independent of the vendor.**

The guiding idea for software engineering (maintainer, 2026-12-22).

## The product

> **Monotrope lets a coding agent work alone on your repository for hours, and hands
> you only changes whose proof the agent could not write itself.**

It is for one developer who wants long unattended work and few interruptions; first
of all for the maintainer. It never waits for you, it calls nothing done without
proof from outside, and it loses nothing. What it is not, and what sets it apart:
[the product and its small core](docs/architecture/2026-12-22-product-and-small-core.md).

No product for everyone is planned. Demand is tested after the comparison below
([why](docs/research/2026-12-22-market-and-differentiation.md)).

## Where we are

**Before step 1.** The old system works, but it is too large: its runner alone has
19,837 lines, and it asked its maintainer about 780 questions since October. A small
new core is written beside it, on one clear concept that the maintainer and the agent
develop together first. Nothing of it exists yet.

## The order

| | Step | Done when | State |
|---|---|---|---|
| **Now** | 0. The deadlines go | no check in the old system turns red because a day has come | open; 18 rules would block every pull request from 2026-12-31 |
| **Now** | 1. The proof as a program of its own, `monotrope prove` | it is right on ten finished fixes, here and in LakeSwitch | not started; its rules exist in the old runner |
| **Next** | 2. One change from agreement to signature | one real LakeSwitch change arrives with its proof, and its chain from source to signature can be shown | not started |
| **Next** | 3. The unattended run | several changes overnight, zero prompts, a stopped run continues | not started |
| **Next** | 4. The comparison | the same real change with Monotrope, GSD Core and Claude Code alone | not started |
| **Later** | 5. Data engineering in LakeSwitch; test demand, then decide about others | set after step 4 | not started |

After each step you can stop and still have something useful. If step 4 shows no
advantage, only the proof is kept.

## The old system

**Frozen.** It keeps `main` green and gets no new parts. The plans to split its
runner, to move its models into one list and to install its kit in LakeSwitch end
here; the work in them stays in git. What is deleted is decided after step 4.

## The maintainer stays in charge

The old system grew faster than one person could follow (maintainer, 2026-12-22: "ich
möchte nicht wieder die Hoheit über das Projekt verlieren"). So for the new core:

1. **This page is the plan.** Every pull request names the step it serves; one that
   names none is refused. Only the maintainer changes the goal, order or limits.
2. **One piece at a time.** One open pull request for the core, small enough to read
   in one sitting. The next piece starts when this one is accepted.
3. **Every step ends with a stop.** The maintainer runs the result by hand and
   explains each new part in two sentences. What they cannot explain is made simpler
   or removed. This holds for building Monotrope, not for the changes it works on.
4. **The concept decides, not a line count** (maintainer, 2026-12-22). There is no
   hard limit on code. What does not fit the concept is not built as a special case.
5. **Agents work under an account of their own that cannot merge.** Only so does a
   merge show who decided.
6. **Used outside at every step.** A step is done only on a real change in another
   repository.
7. **Nothing new without a real defect,** and a new check names the one it removes.
   A new model puts every part to the test: what does not measurably help goes.

**Keeping it true:** every handover checks "Where we are" and the state column, and
moves the date under the title. At most three steps are **Now**.
