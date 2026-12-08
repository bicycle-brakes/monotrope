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

**Core:** a `*_core.py` file of deterministic computation or checking on JSON-representable values; it receives no callables and returns refusals as values. A sibling shell obtains external state, performs effects and translates refusals into the existing exceptions.
**Core test:** a test file importing only cores; it neither starts processes nor touches git.
**Slice:** one module and its tests, independently reviewed and shipped.

## Acceptance criteria

1. While the runner is split, its command path, flags, output, exit codes and non-test externally read names remain compatible.
   *Refuted by:* The same invocation or external attribute or AST reader behaves differently after a slice.
   *Basis:* `decisions.md#Q-2`.
2. When a slice moves runner logic, its existing admission, leak checks, snapshots, rollback and checkpoints retain their behavior.
   *Refuted by:* Admission accepts a forbidden model, a call bypasses its leak check, a snapshot changes, a checkpoint differs, or rollback fails to restore the prior state.
   *Basis:* `decisions.md#Q-2`.
3. While a newly extracted core runs, it exchanges JSON-representable values without callables and performs no file, process, network, git or clock side effects.
   *Refuted by:* A core receives the runner or reads a file, launches a process or reads the clock.
   *Basis:* `decisions.md#Q-2`.
4. While new modules are loaded, none imports or receives the runner and their dependency graph is acyclic.
   *Refuted by:* An import of stage2, a passed runner object or a cycle is found in a new module.
   *Basis:* `decisions.md#Q-2`.
5. When a core is extracted, tests of its moved logic leave `tests/test_stage2.py` and become direct data tests in its own test file without git or subprocesses.
   *Refuted by:* The module has no dedicated tests, a moved-logic case remains in `tests/test_stage2.py`, or a core test touches git or starts a process.
   *Basis:* `decisions.md#Q-3`.
6. When a core is extracted, its JSON input/output corpus captured from existing tests at the base commit matches the extracted core.
   *Refuted by:* A recorded input returns a different JSON result or a corpus is missing.
   *Basis:* `decisions.md#Q-3`.
7. When the slice is evaluated, its pull request records one full `make verify` duration before and after on the same machine with no other verify running, with both commits.
   *Refuted by:* A measurement, commit or comparable run condition is missing.
   Any slowdown is a finding; more than 5% slowdown is MINOR; more than 15% is MAJOR and holds the slice.
   *Basis:* `decisions.md#Q-3`.
8. While either model-registry-admission or model-registry-routes is unmerged, no phase-4 work starts, including profiling and the architecture test.
   *Refuted by:* Profiling, the architecture test or any other phase-4 work starts while either registry slice remains unmerged.
   *Basis:* `decisions.md#Q-4`.
9. The change records in `design.md` a profile of cumulative wall time in `tests/test_stage2.py` for the leak check, findings reader and test selection candidates, each with its head-commit function list, date and most expensive candidate.
   *Refuted by:* The measurement section, a candidate, function list, cost, date, commit or highest-cost candidate is missing.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-8`.
10. While this change is implemented, each core has exactly one implementation.
    *Refuted by:* A second copy of extracted logic remains, including in `stage2.py`.
    *Basis:* `decisions.md#Q-8`.
11. When a slice creates files, the kit manifest lists each as `mechanismus`.
    *Refuted by:* A created file is absent from the manifest or has another role.
    *Basis:* `decisions.md#Q-5`, `decisions.md#Q-8`.
12. When a touched extracted module has its own test file, targeted selection stops its reverse import chain at `scripts/stage2.py`, while the remaining runner and its original test file retain the full-check fallback.
    *Refuted by:* An extracted slice still forces the fallback, or a remaining runner edit skips it.
    *Basis:* `decisions.md#Q-1`.

13. The change delivers the runner-modules ADR, the architecture test, the measurement and one extracted core with its moved tests in one pull request.
    *Refuted by:* Any deliverable is absent from that pull request.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-3`, `decisions.md#Q-6`, `decisions.md#Q-8`.

14. When a slice moves logic, representative runner commands exercising that logic retain their exit codes and output under controlled fixtures.
    *Refuted by:* An exercised command changes its exit code or normalized output.
    *Basis:* `decisions.md#Q-3`.

External readers at commit `013062059`: `scripts/pr_sync.py` reads `RUNNER_HELD` by AST; `scripts/run_report.py` reads `CARD_LABELS`, `Refused`, `VERBS`, `time_log`; `scripts/research_census.py` reads `producer_for`, `research_opening_notices`, `research_visible_text`; `scripts/research_capture.py` reads `PI_VERSION`, `PI_WRAPPER`; `scripts/stage2_runs.py` reads `CODEX`, `GLM`, `GLM_FLASH`, `LOOP_ID`, `RELEASED_COLUMNS`, `RELEASE_HEADING`, `ROW_COLUMNS`, `SEVERITIES`, `VERDICT_LINE`, `_furniture`, `declaration_problem`, `marks_a_test`, `render_table`, `split_row`. A head search updates this inventory before extraction. Tests are not external readers; patches move with their targets.

## Non-goals

- Changing runner behavior, model policy, shared secrets or availability preflight semantics.
- Translating existing German comments or changing the Go model status; those are separate work.
- Rust code, its toolchain and delivery path: the follow-up builds delivery before replacing a measured core (`decisions.md#Q-8`).
- A fixed runtime reduction.
- Changing existing `stage2_session`, `stage2_swarm` or `stage2_availability` modules in this slice.

## Protected areas

Shared-secrets design and unrelated changes remain outside the slices; existing privacy and admission checks remain binding.

## Definition of Done

- `make verify` green, each slice's differential and timing evidence recorded at its commits.
- The runner-modules ADR and `docs/adr/0025-targeted-check-after-repair.md` move with the first slice that relaxes the fallback; renumber the draft after the registry merges before the decision pull request.
- Protected areas and non-goals checked against each pull request's file list.
- The parent bead `coding-harness-vg9` closes after the last later slice, not this first pull request.

## Open decisions

[DETAIL] Break a measurement tie by lexical core name so the result is reproducible.

[DETAIL] The existing draft uses 0027 at this branch head; the orchestrator checks the next free number and renumbers it after the registry merges before the decision pull request.
