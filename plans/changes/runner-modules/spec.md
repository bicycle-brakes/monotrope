---
title: "Spec — runner-modules"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-vg9
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, runner]
class: architectural
adr_files: [docs/adr/0025-targeted-check-after-repair.md, docs/adr/0027-runner-module-boundaries.md]
neighbours: [plans/changes/availability-scrub-import/spec.md, plans/changes/minor-rows-do-not-hold/spec.md, plans/changes/review-loop-deep-a/spec.md, plans/changes/runner-preflight-gates/spec.md, plans/changes/slow-test-fixes/spec.md, plans/changes/swarm-test-speed/spec.md]
---

# Spec — runner-modules

The runner is split into replaceable cores without changing its command behavior (bead coding-harness-vg9). Research: `research.md`; decisions: `decisions.md`.

## Problem

- At research baseline `835074edf603` on 2026-12-07, `scripts/stage2.py` combined dispatch, admission, discovery, execution, review state, repair and verification in 16,582 lines (`research.md`, synthesis).
- On 2026-12-07 the runner test file took about 22 minutes of a 35-minute verify; many cases use temporary repositories and subprocesses (`decisions.md#Q-3`).
- Existing modules sometimes receive the runner itself, coupling their interfaces to Python and obstructing replacement (`decisions.md#Q-2`).

## Terms

**Core:** deterministic computation or checking on supplied plain data; a shell obtains external state and performs effects.
**Slice:** one module and its tests, independently reviewed and shipped.

## Acceptance criteria

1. While the runner is split, its command path, flags, output, exit codes and externally read names remain compatible.
   *Refuted by:* The same invocation or external attribute or AST reader behaves differently after a slice.
   *Basis:* `decisions.md#Q-2`.
2. When a slice moves runner logic, its existing admission, leak checks, snapshots, rollback and checkpoints retain their behavior.
   *Refuted by:* A model call bypasses its leak check or a failed attempt changes rollback behavior.
   *Basis:* `decisions.md#Q-2`.
3. While a newly extracted core runs, it exchanges plain data and performs no file, process, git or clock side effects.
   *Refuted by:* A core receives the runner or reads a file, launches a process or reads the clock.
   *Basis:* `decisions.md#Q-2`.
4. While new modules are loaded, none imports or receives the runner and their dependency graph is acyclic.
   *Refuted by:* An import of stage2, a passed runner object or a cycle is found in a new module.
   *Basis:* `decisions.md#Q-2`.
5. When a module is extracted, it has its own test file with direct core tests requiring neither git repositories nor subprocesses.
   *Refuted by:* The module has no dedicated tests or a core test starts a process.
   *Basis:* `decisions.md#Q-3`.
6. When a slice is checked, the same representative runner commands before and after it produce equal exit codes and output.
   *Refuted by:* The differential comparison detects a changed exit code or output.
   *Basis:* `decisions.md#Q-3`.
7. When each slice is evaluated, its pull request records comparable before and after make verify durations with their commits and reports a slowdown as a finding.
   *Refuted by:* Either measurement is absent or a slower run is not reported.
   *Basis:* `decisions.md#Q-3`.
8. When both model-registry slices have merged, implementation may start; before that the first extraction does not start.
   *Refuted by:* A first extraction starts while either registry slice remains unmerged.
   *Basis:* `decisions.md#Q-4`.
9. When candidate side-effect-free cores are profiled in the test run, the most expensive measured core is selected for the first Rust program.
   *Refuted by:* An unmeasured or less expensive candidate is selected.
   *Basis:* `decisions.md#Q-6`.
10. When the Rust program is exercised on this change’s test data, it produces the same results as the Python core through the same JSON data contract.
   *Refuted by:* A shared input yields a different result or refusal.
   *Basis:* `decisions.md#Q-5`.
11. When the runner chooses between the Python and Rust implementations, that choice is declared in one place.
   *Refuted by:* Two independent settings can select the implementation.
   *Basis:* `decisions.md#Q-5`.
12. If the selected core is the leak check, both implementations run and are compared before Rust is allowed to decide a check.
   *Refuted by:* Rust determines admission before the comparison or a mismatch is ignored.
   *Basis:* `decisions.md#Q-6`.
13. When the kit carries the runner, it includes the extracted modules as mechanism and supplies a usable Rust program to the receiving repository.
   *Refuted by:* A receiving repository cannot run the selected implementation from the kit without an undeclared prerequisite.
   *Basis:* `decisions.md#Q-5`.
14. When a module and its tests are extracted, targeted verification covers that slice while the remaining runner and its original test file retain the full-check fallback.
   *Refuted by:* An extracted slice still forces the fallback, or a remaining runner edit skips it.
   *Basis:* `decisions.md#Q-1`.
15. When CI verifies the change, it can build and test the Rust program using its declared toolchain.
   *Refuted by:* A clean CI environment cannot build or test the program.
   *Basis:* `decisions.md#Q-5`.

## Non-goals

- Changing runner behavior, model policy, shared secrets or availability preflight semantics.
- Translating existing German comments or changing the Go model status; those are separate work.
- Converting every core to Rust or mandating a fixed runtime reduction.

## Protected areas

Shared-secrets design and unrelated changes remain outside the slices; existing privacy and admission checks remain binding.

## Definition of Done

- `make verify` green, each slice's differential and timing evidence recorded at its commits.
- ADR 0027 and, in each slice relaxing the fallback, `docs/adr/0025-targeted-check-after-repair.md` move with the relevant code.
- Protected areas and non-goals checked against each pull request's file list.
- The final pull request closes bead `coding-harness-vg9` with its `Closes-Bead` trailer.

## Open decisions

[DETAIL] Use a built binary in the kit, with a documented supported platform and a fail-closed diagnostic if unavailable: this avoids requiring Rust on every receiving repository; the build and distribution path must be tested. The implementation choice remains at Python until parity is established. Number the ADR 0027 at this tree's highest existing number; re-number if another decision merges first.
