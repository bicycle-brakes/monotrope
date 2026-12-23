# Roadmap

Where Monotrope (`coding-harness`) is going, in which order, and where it stands. One
page, without dates. Tasks stay in the tracker (`tools/bd ready`).

Last checked: `2026-12-23`, `origin/main` at `502c0775d`.

> **Machines check, people decide, AI agents have fixed limits, and everything can be
> traced from the source to the signature. Independent of the vendor.**

## The product

**Monotrope lets a coding agent work alone on your repository for hours. It hands you
only changes the program has checked itself, and it tells you what was not shown.**

It is for one developer, first of all for the maintainer. No product for everyone is
planned; demand is tested after step 5
([why](docs/research/2026-12-22-market-and-differentiation.md)).

**Read next:** [the working concept](docs/architecture/2026-12-23-working-concept.md),
what to build and how tests stay small. Then [from a wish to signed
steps](docs/architecture/2026-12-23-from-wish-to-steps.md): spec, agreement and tracker. To look things up: [the
foundation](docs/architecture/2026-12-22-foundation.md), the exact rules.

## Where we are

**Before step 1.** The foundation is a proposal. Of the new core only a small Rust
library exists (pull request 595, merged), and part of it goes again. The old system works and
is frozen: it keeps `main` green and gets no new parts.

## The order

| | Step | Done when | State |
|---|---|---|---|
| **Done** | 0. The deadlines leave the old system | no check turns red because a day has come | merged on 2026-12-23 (pull request 597). What changed and what stays protected: [the record](docs/architecture/2026-12-23-restart-without-deadlines.md) |
| **Now** | 1. Check: `monotrope check` on its own | it says the right thing about ten finished changes, half of them from LakeSwitch | not started |
| **Next** | 2. One change, started by hand from step to step | one real LakeSwitch change, written by Claude, and one of Monotrope itself, written by a cheap model, are ready to sign | not started |
| **Next** | 3. Sign and trace | it is signed, and its way can be shown from source to signature | not started |
| **Next** | 4. The night | several changes run unattended without a question | not started |
| **Next** | 5. Compare | the same change with Monotrope, GSD Core and Claude Code alone | not started |
| **Later** | Data engineering in LakeSwitch; test demand, then decide about others | set after step 5 | not started |

After each step you can stop and still have something useful. If step 5 shows no
advantage, `monotrope check` is kept and the rest is not.

## The maintainer stays in charge

1. **This page is the plan.** Every pull request names its step. Only the maintainer
   changes the goal, the order or the concept.
2. **One piece at a time:** one open pull request for the core, small enough to read in
   one sitting.
3. **Every step ends with a stop.** The maintainer runs it by hand, explains each new
   part in two sentences, and sees what was added and removed since the last stop. What
   cannot be explained is made simpler or goes.
4. **The concept decides, not a line count.** What does not fit is parked, not built as a
   special case. The concept stands in one file that only the maintainer changes.
5. **Agents work under an account of their own that cannot merge.** No blanket
   permissions.
6. **Used outside at every step:** in step 1 on finished LakeSwitch changes, from step 2
   on for real ones.
7. **Nothing new without a real defect.** When a new model arrives, single parts are
   switched off on trial, and what does not measurably help goes.

**Keeping it true:** every handover checks "Where we are" and the state column, and
moves the date under the title.
