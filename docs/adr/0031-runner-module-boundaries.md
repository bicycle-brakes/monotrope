---
title: "ADR 0031 — The runner is split into modules on a confirmed map"
category: adr
status: proposed
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-14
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
* State of 2026-12-13: the maintainer's answers up to spec-review round 8 are worked in (`plans/changes/runner-modules/decisions.md#Q-45`, `#Q-55`); no point of this text is open. The architecture test and the module map this decision names are not yet in the pull request.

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

1. **The map.** The runner is split on the module map the maintainer confirmed on 2026-12-11 (`decisions.md#Q-40`), with the base module split into `stage2_errors` and `stage2_git`, extended on 2026-12-12 by a leaf module for the clock and one for the atomic write and append (`decisions.md#Q-45`). The map is `scripts/stage2_module_map.yaml`: it assigns every top-level definition of `scripts/stage2.py` to one module or to the facade, the architecture test reads it, and every cut edits it in its own pull request. A change of the boundaries, a module added, removed or merged, needs a new confirmation; any other change of the map is named in the pull request that makes it (`decisions.md#Q-55`).
2. **The direction of imports.** No module of the map imports `scripts/stage2.py` or receives the runner as an object, and the import graph is acyclic (`decisions.md#Q-30`). Levels are derived from the imports, not declared. `scripts/stage2.py` stays the one entry point. It holds no copy of a moved name: a module-level `__getattr__` resolves it in its home module at each access, and its module class raises on an assignment to it (`decisions.md#Q-48`), so commands, flags, output, exit codes and the names other scripts read stay as they are and a patch left on the facade fails.
3. **Stage 1: pure moves.** One pull request moves the definitions of one module. Every read of a moved name in the facade and in the modules is written `<module>.<name>`, so each name has one place a test patches. Existing test files change only in four ways: the module name at a patch site, by a committed script (`decisions.md#Q-28`); a test that pins text of the runner file follows the definition to its module; a patch site the script cannot derive is rewritten by hand and listed (`decisions.md#Q-48`); and two fixed ruff commands remove unused imports, sort the imports and format, on the files the script rewrote (`decisions.md#Q-63`, `#Q-65`). Before each cut the map is closed for its module: no definition of it reads a name that stays behind (`decisions.md#Q-62`). The rename script, the comparison and a caller check that counts an imported script land with the first decision pull request; so do the changes that let the existing tests which read the runner's source accept a qualified name in any module of the map. The one definition a script reads from the runner's syntax tree, `RUNNER_HELD`, moves with its reader: before any move, `scripts/pr_sync.py` learns to look for it in the facade and in every module of the map (`decisions.md#Q-53`). A pure move changes only the facade, the new module, the map, the kit manifest, the test files in the ways named above, the new test file and the change's documents; a slice that changes any other file waits for the maintainer. A syntax-tree comparison over both files whole shows every definition unchanged and none added (`decisions.md#Q-34`, `#Q-45`); the full check is green. The definitions that pass the running module as the runner to existing siblings stay in the facade through stage 1. The order is `stage2_findings`, `stage2_errors`, `stage2_git`, the clock module, the module of the atomic write and append, `stage2_recovery`; after these six, each next cut takes the uncut module that needs the fewest definitions reassigned to close the map for it, the first by name where several need equally few (`decisions.md#Q-66`).
4. **Stage 2: data cores.** After the last stage-1 move, computation is drawn into cores that exchange JSON-representable values, take no callables and have no effects; effects stay in shells (`decisions.md#Q-2`, `#Q-37`). Tests that drove a whole verb to check one function are rewritten to test that function; one end-to-end test per verb stays as a wiring check (`decisions.md#Q-38`). Each core has one implementation; a Rust replacement follows only after its delivery path exists (`decisions.md#Q-8`).
5. **Who enqueues.** A stage-1 cut is enqueued without the maintainer when the test files changed only mechanically, the comparison shows no difference, no file outside the set of point 3 changed, phase 6 reports no finding and CI is green; otherwise it waits for him (`decisions.md#Q-41`, `decisions.md#Q-53`).
6. **Existing siblings.** The `scripts/stage2_*.py` files that existed before the split keep their runner parameter until their own later slice.

The relaxed local check for a change to an already-moved module is a separate decision (amendment to ADR 0025), in its own pull request before the first cut (`decisions.md#Q-39`).

## Consequences

* About thirty-four pull requests follow, one per module, each a child bead of `coding-harness-vg9`.
* Until stage 1 has merged, no other lane changes `scripts/stage2.py` (`decisions.md#Q-43`).
* Test files receive a generated diff at each cut; the script that makes it is part of the repository.
* The size of a module is reported from 2,000 lines on and blocks nothing (`decisions.md#Q-31`); two functions (`run_attempts`, `_review_round`) cannot be split by a pure move.

## Validation

* The architecture test fails on an import of the facade from a module, on a cycle, and on a file under `scripts/` that the split adds and the map does not list, and on a definition the map and the tree place differently.
* Each cut carries the three pieces of evidence of point 3; phase 6 checks them.
* The guards that scan only `scripts/stage2.py` cover every module of the map.
* The compatibility test resolves every name another script reads from the runner on the facade, fails when the facade accepts an assignment to a moved name, and proves that a patch on a home module is visible through the facade.
