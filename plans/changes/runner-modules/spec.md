---
title: "Spec — runner-modules"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-vg9
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, runner]
class: architectural
adr_files: [docs/adr/0025-targeted-check-after-repair.md, docs/adr/0031-runner-module-boundaries.md]
neighbours: [plans/changes/availability-scrub-import/spec.md, plans/changes/minor-rows-do-not-hold/spec.md, plans/changes/review-loop-deep-a/spec.md, plans/changes/runner-preflight-gates/spec.md, plans/changes/slow-test-fixes/spec.md, plans/changes/swarm-test-speed/spec.md, plans/changes/archive/2026-12-07-availability-scrub-import/spec.md, plans/changes/archive/2026-12-07-runner-preflight-gates/spec.md, plans/changes/archive/2026-12-07-slow-test-fixes/spec.md, plans/changes/stage2-session/spec.md, plans/changes/model-registry-admission/spec.md]
---

# Spec — runner-modules

The runner is split into replaceable cores without changing its command behavior (bead coding-harness-vg9). Research: `research.md`; decisions: `decisions.md`.

## Problem

- At research baseline `835074edf603` on 2026-12-07, `scripts/stage2.py` combined dispatch, admission, discovery, execution, review state, repair and verification in 16,582 lines (`research.md`, synthesis).
- On 2026-12-07 the runner test file took about 22 minutes of a 35-minute verify; many cases use temporary repositories and subprocesses (`decisions.md#Q-3`).
- Existing modules sometimes receive the runner itself, coupling their interfaces to Python and obstructing replacement (`decisions.md#Q-2`).

## Terms

**Core:** a `*_core.py` file of deterministic computation or checking on JSON-representable values; it receives no callables and returns refusals as values. A sibling shell obtains external state, performs effects and translates refusals into the existing exceptions; it receives no runner object. Only effect helpers needed by the first core’s shell move to one shared module. The facade and shells call them through that module at call time; the facade retains forwarding functions for existing readers, and the shared module is the single patch point.
**Core test:** a test file importing only cores; it neither starts processes nor touches git.
**Slice:** one module and its tests, independently reviewed and shipped.

## Acceptance criteria

Stage 1 moves responsibilities without changing behavior; stage 2 applies the data-core and test separation rules below. Criteria 3–7, 9–10 and 12 apply to stage 2; criteria 1–2 and 11 apply to both stages (`decisions.md#Q-13`, `decisions.md#Q-24`, `decisions.md#Q-25`).

1. While the runner is split, its command path, flags, output, exit codes and non-test externally read names remain compatible.
   *Refuted by:* The same invocation or external attribute or AST reader behaves differently after a slice, or a patch to the shared effect module fails to reach a facade forwarder or shell at call time.
   *Basis:* `decisions.md#Q-2`.
2. When a slice moves runner logic, its existing admission, leak checks, snapshots, rollback and checkpoints retain their behavior.
   *Refuted by:* Admission accepts a forbidden model, a call bypasses its leak check, a snapshot changes, a checkpoint differs, or rollback fails to restore the prior state.
   *Basis:* `decisions.md#Q-2`.
3. While a newly extracted core runs, it exchanges JSON-representable values without callables and performs no file, process, network, git or clock side effects and reads no environment variables, randomness or mutable module or process state.
   *Refuted by:* A core accepts a callable or non-JSON value, returns a non-JSON value, raises a runner refusal, accesses files, processes, network, git or the clock, reads environment variables or randomness, or depends on mutable module or process state. The architecture test rejects `os.environ`, imports of `random` or `secrets`, and assignments to module-level names after import. Public core parameters and returns use only JSON types (`dict`, `list`, `str`, `int`, `float`, `bool`, `None`); corpus values survive a JSON round trip.
   *Basis:* `decisions.md#Q-2`.
4. While stage-2 cores and shells are loaded, none imports or receives the runner and their dependency graph is acyclic.
   *Refuted by:* An import of stage2, a passed runner object or a cycle is found in a new module.
   *Basis:* `decisions.md#Q-2`.
5. When a core is extracted, cases that directly call or patch its moved functions leave `tests/test_stage2.py` and become direct data tests in its own test file without git or subprocesses.
   *Refuted by:* The module has no dedicated tests, a direct case remains in `tests/test_stage2.py`, or a core test touches git or starts a process. End-to-end runner cases remain.
   *Basis:* `decisions.md#Q-3`.
6. When a core is extracted, its JSON input/output corpus contains every distinct call made by the full existing suite to the pure boundary in the runner before moving it, deduplicated, and matches the extracted core.
   *Refuted by:* A recorded input returns a different JSON result, the corpus is missing, a recount at the boundary commit finds a distinct input missing, or the pre-move boundary was not checked by the existing suite. Only tests directly calling or patching a changed signature may be adapted at the boundary commit; the pull request lists them and the rest of the suite runs unmodified.
   *Basis:* `decisions.md#Q-3`.
7. When the slice is evaluated, its pull request records one full `make verify` duration before and after on the same machine with no other verify running, with both commits.
   *Refuted by:* A measurement, commit or comparable run condition is missing.
   Up to 5% slowdown is noise; more than 5% is MINOR; more than 15% is MAJOR and holds the slice.
   *Basis:* `decisions.md#Q-3`.
8. When stage 1 starts moving code, the maintainer has confirmed the module boundaries and the first module is untouched by open lanes.
   *Refuted by:* A move starts before confirmation or the first module overlaps an open lane.
   *Basis:* `decisions.md#Q-12`, `decisions.md#Q-19`.
9. The change records in `design.md` a profile of cumulative wall time in `tests/test_stage2.py` for the leak check, findings reader and test selection candidates, each with its head-commit functions or line ranges for side-effect-free computation, excluding surrounding I/O, date and most expensive candidate. Use `time.perf_counter` around each pure part, summed over one run of `tests/test_stage2.py` at six workers; do not commit the timers. The findings candidate is the runner’s own row logic. The first core is the highest-cost candidate inside `scripts/stage2.py`; the separate leak checker remains a candidate for the Rust follow-up only.
   *Refuted by:* The measurement section, a candidate, function list, cost, date, commit, specified instrument and run conditions, or highest-cost candidate is missing.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-8`.
10. While this change is implemented, each core has exactly one implementation.
    *Refuted by:* A second copy of extracted logic remains in `stage2.py` or a module this change creates; existing mirrors in `scripts/findings_reader.py` and `scripts/enqueue_pr.py` remain pinned by their test.
    *Basis:* `decisions.md#Q-8`.
11. When a slice creates modules under `scripts/`, the kit manifest lists each as `mechanismus`.
    *Refuted by:* A created script module is absent from the manifest or has another role.
    *Basis:* `decisions.md#Q-5`, `decisions.md#Q-8`.
12. When a touched module created by this change has its own test file, targeted selection stops its reverse import chain at `scripts/stage2.py`, while the remaining runner and its original test file retain the full-check fallback. Its own test file is `tests/test_<module stem>.py`; the facade is a hard stop, so its linked tests are not collected and its importers are not walked. The shared effect and exception modules join `SHARED_INFRASTRUCTURE` and retain the full fallback.
    *Refuted by:* An extracted slice still forces the fallback, or an edit to the remaining runner, its original test file, the shared effect module or the shared exception module skips it. Existing `stage2_free.py` and `stage2_go.py` retain their current selection; a shell without its own test does not qualify.
    *Basis:* `decisions.md#Q-1`.

13. When the split is delivered, the architecture decision and architecture test precede the module moves in their own decision pull request.
    *Refuted by:* The decision and architecture test do not ship together before a move.
    *Basis:* `decisions.md#Q-18`.

14. When a stage-1 slice moves code, it moves one responsibility into a module under `scripts/` without changing the existing test files.
    *Refuted by:* A slice moves multiple responsibilities, places the module elsewhere, or changes an existing test file.
    *Basis:* `decisions.md#Q-9`, `decisions.md#Q-11`, `decisions.md#Q-14`.

15. When a stage-1 slice is proposed as a pure move, unchanged tests, a green full check and a function-body comparison demonstrate the move.
    *Refuted by:* Any of the three pieces of evidence is absent or the comparison finds a changed function body.
    *Basis:* `decisions.md#Q-11`, `decisions.md#Q-25`.

16. While stage 1 moves code, the full check remains the fallback for runner changes.
    *Refuted by:* Targeted selection avoids the full fallback for a runner change during stage 1.
    *Basis:* `decisions.md#Q-24`.

17. When the module boundaries are presented, the design includes a diagram and table with each proposed runner boundary, responsibility, line count, language assessment and dependency order.
    *Refuted by:* The diagram or any of those fields is missing for a boundary.
    *Basis:* `decisions.md#Q-10`, `decisions.md#Q-11`, `decisions.md#Q-12`.

18. When the Rust assessment is presented, it covers all scripts under `scripts/` with evidence, assesses process reliability and the supervisor's overlap, and compares a schema-checked JSON program with a Python extension for each Rust candidate.
    *Refuted by:* A script or required assessment is missing.
    *Basis:* `decisions.md#Q-10`.

19. When the architecture guard checks new modules, it reports modules exceeding 2,000 lines.
    *Refuted by:* A new module over 2,000 lines is not reported.
    *Basis:* `decisions.md#Q-11`.



External readers at commit `013062059`: `scripts/pr_sync.py` reads `RUNNER_HELD` by AST; `scripts/run_report.py` reads `CARD_LABELS`, `Refused`, `VERBS`, `time_log`; `scripts/research_census.py` reads `producer_for`, `research_opening_notices`, `research_visible_text`; `scripts/research_capture.py` reads `PI_VERSION`, `PI_WRAPPER`; `scripts/stage2_runs.py` reads `CODEX`, `GLM`, `GLM_FLASH`, `LOOP_ID`, `RELEASED_COLUMNS`, `RELEASE_HEADING`, `ROW_COLUMNS`, `SEVERITIES`, `VERDICT_LINE`, `_furniture`, `declaration_problem`, `marks_a_test`, `render_table`, `split_row`. A head search updates this inventory before extraction. Tests are not external readers; patches move with their targets.

At commit `3fb4c1498`, external readers also include modules handed the runner object (including `self.runner`):

- `scripts/stage2_research_run.py`: `CallFailed`, `PI_AGENT_SETTINGS`, `PI_TOOLS`, `PI_WRAPPER`, `READ_REQUEST`, `Refused`, `WORK_READ_TOOLS`, `capture_terms_warnings`, `dispatch_go`, `foreign_env`, `leakcheck`, `preflight`, `publish_research`, `require_pi`, `research_publication`, `reviewer_key`, `scrub`, `stamp_updated`, `today`, `write_atomic`.
- `scripts/stage2_session.py`: `CallFailed`, `PI_WRAPPER`, `READ_REQUEST`, `Refused`, `append`, `checked_prompt`, `declaration_problem`, `dispatch_go`, `findings_header`, `foreign_env`, `preflight`, `require_pi`, `stamp_updated`, `today`.
- `scripts/stage2_availability.py`: `CallFailed`, `OPENCODE`, `PI_AGENT_SETTINGS`, `PI_VERSION`, `PI_WRAPPER`, `Refused`, `SWARM_CLASSES`, `_free_admission`, `activate_overlay`, `append`, `capture_terms_warnings`, `change_diff`, `declaration_problem`, `declared_class`, `discover_free`, `dispatch_go`, `endpoint_entry`, `entry_problem`, `findings_header`, `folder_of`, `foreign_env`, `free_diff`, `free_probe_prompt`, `ladder`, `launch`, `lost_record_refusal`, `ordered_models`, `preflight`, `producer_for`, `read_record`, `read_state`, `record_dir`, `request_value`, `require_pi`, `restarted_fresh`, `retain_terms_warnings`, `reviewer_key`, `rounds_run`, `scrub`, `skipped_models`, `stages_of`, `terms_problem`, `terms_warnings`, `today`, `unread_catalog_ids`.

Before extraction, update the complete reader inventory in `design.md` at the new head; the compatibility test resolves every attribute read through the runner object on the facade.

## Non-goals

- Changing runner behavior, model policy, shared secrets or availability preflight semantics.
- Translating existing German comments or changing the Go model status; those are separate work.
- Rust code, its toolchain and delivery path: the follow-up builds delivery before replacing a measured core (`decisions.md#Q-8`).
- A fixed runtime reduction.
- Changing existing `stage2_session`, `stage2_swarm` or `stage2_availability` modules before their own later slices.

## Protected areas

Shared-secrets design and unrelated changes remain outside the slices; existing privacy and admission checks remain binding.

## Definition of Done

- `make verify` green, each slice's differential and timing evidence recorded at its commits.
- The runner-modules ADR and architecture test precede stage-1 slices; the amendment to `docs/adr/0025-targeted-check-after-repair.md` and the workflow change accompany the stage-2 fallback relaxation in a later decision pull request.
- Protected areas and non-goals checked against each pull request's file list.
- The parent bead `coding-harness-vg9` closes after the last later slice, not this first pull request.

## Open decisions

[DETAIL] S-17 to S-28 are settled as recorded in `decisions.md`; their choices make the reviewed boundary testable without reopening the interview.

[DETAIL] Break a measurement tie by lexical core name so the result is reproducible.

[DETAIL] The draft uses 0031, the next number after the highest ADR at this branch head; the orchestrator checks availability when opening the decision pull request (decisions.md#Q-23).
