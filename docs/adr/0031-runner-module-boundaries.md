---
title: "ADR 0031 — The runner is split into modules on a confirmed map"
category: adr
status: proposed
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-12
owner: Data Architect
provenance: human-decided
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, runner]
---

# ADR 0031 — The runner is split into modules on a confirmed map

* Status: proposed until the pull request merges. Amends no decision and supersedes no accepted ADR.
* Review: the maintainer chose the direction on 2026-12-08 and confirmed the module map on 2026-12-11; Decider: maintainer; first draft by Codex, redrafted by the night session of run 2026-12-11-a. Acceptance is the merge.
* Date: 2026-12-08, redrafted 2026-12-12; takes effect on merge.
* **Draft state on 2026-12-12:** six points of this text wait for the maintainer's answers to spec-review round 5 (`plans/changes/runner-modules/decisions.md#Q-45`). Each is marked "Open" below with the recommendation it would follow.

## Context

At research baseline `835074edf603` on 2026-12-07 the runner combined dispatch, admission, execution and review in one module; at commit `ba4612556` on 2026-12-11 `scripts/stage2.py` has 19,489 lines, 563 top-level functions and 30 classes. Its test file dominates verification time, every lane that changes the runner collides in this one file, and modules that receive the runner as an object cannot be replaced on their own (`plans/changes/runner-modules/research.md`, `decisions.md#Q-2`, `#Q-3`). Tests patch 149 names of the module at 630 places, so a function cannot move without a rule for those patches.

## Decision Drivers

* Preserve the command surface and every safety behaviour (admission, leak check, snapshots, checkpoints, rollback) while the file is cut.
* Let each cut be proven a pure move by a machine, so the split does not wait for a reviewer at every step.
* Reduce verification cost without weakening coverage or keeping two implementations of anything.

## Considered Options

* Pass the runner into modules: easy extraction, but every module stays coupled to the runner's state.
* A facade over modules that never import it, cut in two stages: more rules for the move, but each module can be tested and later replaced on its own.

## Decision

Chosen option: a facade over modules that never import it.

1. **The map.** The runner is split on the module map the maintainer confirmed on 2026-12-11 (`decisions.md#Q-40`): 31 modules plus the facade, with the base module split into `stage2_errors` and `stage2_git`. The map is a machine-readable file that assigns every top-level definition of `scripts/stage2.py` to one module or to the facade; the architecture test reads it. A change to the map other than a reassignment named in a cut's pull request needs a new confirmation.
   *Open (S-68):* where the file lives; recommended `scripts/stage2_module_map.yaml`, because the change folder is archived when this change closes.
2. **The direction of imports.** No module of the map imports `scripts/stage2.py` or receives the runner as an object, and the import graph is acyclic (`decisions.md#Q-30`). `scripts/stage2.py` stays the one entry point and re-exports every moved name, so commands, flags, output, exit codes and the names other scripts read stay as they are.
   *Open (S-71):* whether levels are declared or derived; recommended derived from the imports, so that `stage2_git`, which raises `Refused`, stands one level above `stage2_errors` without a new confirmation.
3. **Stage 1: pure moves.** One pull request moves the definitions of one module. Existing test files change only mechanically, by a committed script (`decisions.md#Q-28`); a syntax-tree comparison shows every moved definition equal before and after (`decisions.md#Q-34`); the full check is green. The order is `stage2_findings`, `stage2_errors`, `stage2_git`, `stage2_recovery`, then by level.
   *Open (S-60):* which module a renamed patch names when several modules read one name; recommended import-module style — every read of a moved name is written `<module>.<name>`, the patch names that one place, and the comparison treats the added qualifier as equal.
   *Open (S-65):* what the comparison covers; recommended both files whole, so that an edit to a definition that stays, or a new definition in the module, also fails.
   *Open (S-62):* the clock and the file helpers; the confirmation leaves the clock in the facade, but 20 modules read it and may not import the facade. Recommended: a leaf module for the clock as the fourth cut. Without an answer, stage 1 covers the first three cuts only.
   *Open (S-63):* the seven definitions that pass the runner module itself to existing siblings; recommended: they stay in the facade through stage 1.
4. **Stage 2: data cores.** After the last stage-1 move, computation is drawn into cores that exchange JSON-representable values, take no callables and have no effects; effects stay in shells (`decisions.md#Q-2`, `#Q-37`). Tests that drove a whole verb to check one function are rewritten to test that function; one end-to-end test per verb stays as a wiring check (`decisions.md#Q-38`). Each core has one implementation; a Rust replacement follows only after its delivery path exists (`decisions.md#Q-8`).
5. **Who enqueues.** A stage-1 cut is enqueued without the maintainer when the test files changed only mechanically, the comparison shows no difference, phase 6 reports no finding and CI is green; otherwise it waits for him (`decisions.md#Q-41`).
6. **Existing siblings.** The `scripts/stage2_*.py` files that existed before the split keep their runner parameter until their own later slice.

The relaxed local check for a change to an already-moved module is a separate decision (amendment to ADR 0025), in its own pull request before the first cut (`decisions.md#Q-39`).

## Consequences

* About thirty pull requests follow, one per module, each a child bead of `coding-harness-vg9`.
* Until stage 1 has merged, no other lane changes `scripts/stage2.py` (`decisions.md#Q-43`).
* Test files receive a generated diff at each cut; the script that makes it is part of the repository.
* The size of a module is reported from 2,000 lines on and blocks nothing (`decisions.md#Q-31`); two functions (`run_attempts`, `_review_round`) cannot be split by a pure move.

## Validation

* The architecture test fails on an import of the facade from a module, on a cycle, and on a file under `scripts/` that the split adds and the map does not list.
* Each cut carries the three pieces of evidence of point 3; phase 6 checks them.
* The compatibility test resolves every name another script reads from the runner on the facade.
