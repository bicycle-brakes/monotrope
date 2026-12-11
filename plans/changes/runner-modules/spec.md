---
title: "Spec — runner-modules"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-12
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

**Module:** a file under `scripts/` that this change creates and that the module map lists. The module map is `plans/changes/runner-modules/module-map.yaml`: one entry per module with its layer, its purpose in one sentence, the top-level definitions of `scripts/stage2.py` it takes (at the commit the map names) and whether its tests have moved. The architecture test reads it; a file under `scripts/` that this change's pull requests add and the map does not list fails the test (`decisions.md#Q-35`, `decisions.md#Q-40`).
**Stage 1:** pure moves. One pull request moves the definitions of one module out of `scripts/stage2.py`; no behaviour changes. **Stage 2** starts after the last stage-1 move (`decisions.md#Q-30`) and builds cores.
**Core:** a `*_core.py` module of deterministic computation or checking on JSON-representable values; it receives no callables and returns refusals as values. A sibling shell obtains external state, performs effects and translates refusals into the existing exceptions; it receives no runner object. Effect helpers live in one shared effect module; the exception classes live in the shared exception module `scripts/stage2_errors.py` of the confirmed map. The facade and shells call effect helpers through the effect module at call time; the facade retains forwarding functions for existing readers, and the effect module is the single patch point.
**Core test:** a test file importing only cores; it neither starts processes nor touches git. The test file of a shell, of the effect module or of the exception module may use git and processes.
**Slice:** one module and its tests, independently reviewed and shipped as one pull request.

## Acceptance criteria

Stage 1 moves responsibilities without changing behavior; stage 2 applies the data-core and test separation rules below. Criteria 3, 5–7, 9 and 10 apply to stage 2; criteria 8 and 14–15 to stage 1; criteria 1–2, 4, 11–13 and 16–20 to both (`decisions.md#Q-13`, `decisions.md#Q-30`, `decisions.md#Q-39`).

1. While the runner is split, its command path, flags, output, exit codes and non-test externally read names remain compatible.
   *Refuted by:* The same invocation or external attribute or AST reader behaves differently after a slice, or a patch to the shared effect module fails to reach a facade forwarder or shell at call time. The compatibility test scans every non-test file under `scripts/` at test time for reads of a name through `stage2.`, `runner.` or `self.runner.` and fails on a name the facade does not resolve, whether or not the inventory below lists the reader.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-44` (provisional, open for the maintainer).
2. When a slice moves runner logic, its existing admission, leak checks, snapshots, rollback and checkpoints retain their behavior.
   *Refuted by:* Admission accepts a forbidden model, a call bypasses its leak check, a snapshot changes, a checkpoint differs, or rollback fails to restore the prior state.
   *Basis:* `decisions.md#Q-2`.
3. While a newly extracted core runs, it exchanges JSON-representable values without callables and performs no file, process, network, git or clock side effects and reads no environment variables, randomness or mutable module or process state.
   *Refuted by:* A core accepts a callable or non-JSON value, returns a non-JSON value, raises a runner refusal, or has one of those effects. The architecture test reads every `*_core.py` and rejects: an import of `subprocess`, `socket`, `shutil`, `pathlib`, `urllib`, `http`, `time`, `datetime`, `uuid`, `random`, `secrets`, `functools.lru_cache` or `functools.cache`, of the effect module, of a shell or of the facade; a call of `open`; any use of `os` other than the `os.path` functions `join`, `split`, `basename`, `dirname`, `normpath` and `splitext`, which read no file system state; an assignment to a module-level name after import; a module-level object that is not immutable (`dict`, `list` and `set` values at module level fail; `tuple`, `frozenset`, `str`, numbers and `types.MappingProxyType` pass); and a subscript assignment or mutating method call on a module-level name. Public core parameters and returns are annotated with JSON types and composites built only from them (`list[...]`, `dict[str, ...]`, `X | None`, `TypedDict`); `tuple` and `Any` fail. Corpus values survive a JSON round trip.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-37`, `decisions.md#Q-44` (provisional, open for the maintainer).
4. While a module is loaded, it neither imports `stage2` nor receives the runner, and the import graph of the modules is acyclic; a module imports only modules of a lower layer of the module map.
   *Refuted by:* A module listed in the module map imports `stage2`, takes or is passed a runner object, imports a module of the same or a higher layer, or the graph has a cycle. The test binds from the decision pull request on, stage-1 modules included. The `scripts/stage2_*.py` files that exist at commit `caac1f7e5` (`stage2_availability`, `stage2_free`, `stage2_go`, the ten `stage2_research_*` Python files, `stage2_review_lenses`, `stage2_review_policy`, `stage2_review_start`, `stage2_runs`, `stage2_session`, `stage2_swarm`) are not in the map and are not bound until their own later slice.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-30`, `decisions.md#Q-35`.
5. When a core is extracted, every case that calls or patches one of the slice's moved functions leaves `tests/test_stage2.py` and is rewritten to test that one function in the test file of the function's module; a case that drove a whole verb to check one swapped function is rewritten the same way, and exactly one end-to-end test per verb stays in `tests/test_stage2.py` as a wiring check.
   *Refuted by:* The module has no own test file; a case that calls or patches a moved function remains in `tests/test_stage2.py` other than the one wiring test of its verb; a verb of `VERBS` has no end-to-end test in `tests/test_stage2.py` or has lost its only one; a core test touches git or starts a process; or the pull request does not list each rewritten case with its old and new name.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-38`.
6. When a core is extracted, its JSON input/output corpus contains every distinct call made by the full existing suite to the pure boundary in the runner before moving it, deduplicated, and matches the extracted core.
   *Refuted by:* A recorded input returns a different JSON result, the corpus is missing, a recount at the boundary commit finds a distinct input missing, or the pre-move boundary was not checked by the existing suite. Only tests directly calling or patching a changed signature may be adapted at the boundary commit; the pull request lists them and the rest of the suite runs unmodified.
   *Basis:* `decisions.md#Q-3`.
7. When the slice is evaluated, its pull request records one full `make verify` duration before and after on the same machine with no other verify running, with both commits.
   *Refuted by:* A measurement, commit or comparable run condition is missing. "No other verify running" is shown by the verify lock's record for both runs, named in the pull request, not by a session's statement.
   Up to 5% slowdown is noise; more than 5% is MINOR; more than 15% is MAJOR and holds the slice.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-25`.
8. When stage 1 starts moving code, the maintainer's confirmation of the module boundaries is recorded as its own entry in `decisions.md`, and no open work changes a definition the cut moves.
   *Refuted by:* A move starts before `decisions.md#Q-40` or moves on a map that differs from the confirmed one without naming the difference in its pull request; or, at the cut's base commit, an open pull request or a worktree branch with commits ahead of `origin/main` changes a top-level definition the module map assigns to the module being cut. The cut order is the confirmed one: `stage2_findings`, `stage2_errors`, `stage2_git`, `stage2_recovery`, then by layer.
   *Basis:* `decisions.md#Q-12`, `decisions.md#Q-19`, `decisions.md#Q-33`, `decisions.md#Q-40`, `decisions.md#Q-43`.
9. The change records in `design.md` a profile of cumulative wall time in `tests/test_stage2.py` for the leak check, findings reader and test selection candidates, each with its head-commit functions or line ranges for side-effect-free computation, excluding surrounding I/O, date and most expensive candidate. Use `time.perf_counter` around each pure part, summed over one run of `tests/test_stage2.py` at six workers; do not commit the timers. The findings candidate is the runner’s own row logic. The measurement runs at the head after the last stage-1 move and names that commit. A candidate is the runner's own code wherever it then lies, stage-1 modules included. The first core is the highest-cost candidate among the findings row logic and the test selection; the pure part of `scripts/leakcheck.py` is measured and reported for the Rust follow-up but cannot be chosen.
   *Refuted by:* The measurement section, a candidate, function list, cost, date, commit, specified instrument and run conditions, or highest-cost candidate is missing.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-8`, `decisions.md#Q-30`.
10. While this change is implemented, each core has exactly one implementation.
    *Refuted by:* A second copy of extracted logic remains in `stage2.py` or a module this change creates; existing mirrors in `scripts/findings_reader.py` and `scripts/enqueue_pr.py` remain pinned by their test.
    *Basis:* `decisions.md#Q-8`.
11. When a slice creates modules under `scripts/`, the kit manifest lists each as `mechanismus`.
    *Refuted by:* A created script module is absent from the manifest or has another role.
    *Basis:* `decisions.md#Q-5`, `decisions.md#Q-8`.
12. When a change touches only a module of the module map whose entry marks its tests as moved, and that module's own test file `tests/test_<module stem>.py`, targeted selection stops the module's reverse import chain at `scripts/stage2.py` and does not force the full check; the facade is a hard stop, so its linked tests are not collected and its importers are not walked.
    *Refuted by:* Such a change still forces the full fallback; or the fallback is skipped for a change to `scripts/stage2.py`, to `tests/test_stage2.py`, to the shared effect module, to the shared exception module, to the module map, or to a module whose map entry does not mark its tests as moved. Existing `stage2_free.py` and `stage2_go.py` retain their current selection. The rule ships in its own decision pull request before the first stage-1 cut; that pull request names the rule, not the modules.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-39`, `decisions.md#Q-44` (the "tests as moved" condition is provisional, open for the maintainer).

13. When the split is delivered, two decision pull requests precede the first module move: the architecture decision with the architecture test and the module map, and the relaxed check rule of criterion 12 with its amendment to `docs/adr/0025-targeted-check-after-repair.md` and its `docs/WORKFLOW.md` change. Each opens with a summary of at most ten lines.
    *Refuted by:* A move merges before both, the decision ships without the architecture test or the map, or a decision pull request has no summary of at most ten lines at the top.
    *Basis:* `decisions.md#Q-18`, `decisions.md#Q-39`, `decisions.md#Q-41`.

14. When a stage-1 slice moves code, it moves the definitions the module map assigns to one module into that module under `scripts/`; the existing test files change only by the module name at a patch site, made by the committed rename script, and the slice adds one test file `tests/test_<module stem>.py` that imports the module.
    *Refuted by:* A slice moves a definition the map assigns to another module or to the facade without naming it in the pull request; places the module elsewhere; changes an existing test file in any way the rename script run on the base commit does not reproduce byte for byte; or adds no test file that imports the module. The script inventory counts a module as called when another script imports it; no entry is added to `OHNE_AUFRUFER` or `OHNE_TEST`.
    *Basis:* `decisions.md#Q-9`, `decisions.md#Q-11`, `decisions.md#Q-14`, `decisions.md#Q-28`, `decisions.md#Q-29`, `decisions.md#Q-35`.

15. When a stage-1 slice is proposed as a pure move, three pieces of evidence demonstrate it: the test files are unchanged apart from criterion 14's rename, the full check is green, and a comparison of syntax trees shows every moved module-level definition equal before and after.
    *Refuted by:* A piece of evidence is absent; the comparison — over functions, classes, constants and other module-level statements, with decorators, default values and docstrings, matched by name between `scripts/stage2.py` at the base commit and the module at the head — finds a difference; or `scripts/stage2.py` gains anything for the moved names other than an import of the module and re-exports of those names.
    *Basis:* `decisions.md#Q-11`, `decisions.md#Q-25`, `decisions.md#Q-34`.

16. While stage 1 moves code, every pull request that changes `scripts/stage2.py` or `tests/test_stage2.py` takes the full check; a stage-1 cut always does.
    *Refuted by:* Targeted selection avoids the full check for a change to either file during stage 1, or a cut is enqueued on a targeted run alone.
    *Basis:* `decisions.md#Q-39`.

17. When the module boundaries are presented, the design includes a diagram and table with each proposed runner boundary, responsibility, line count, language assessment and dependency order.
    *Refuted by:* The diagram or any of those fields is missing for a boundary; the map names no commit for its line counts; or a top-level definition of `scripts/stage2.py` at that commit is assigned to no module and not to the facade, or to more than one.
    *Basis:* `decisions.md#Q-10`, `decisions.md#Q-11`, `decisions.md#Q-12`, `decisions.md#Q-35`.

18. When the Rust assessment is presented, it covers all scripts under `scripts/` with evidence, assesses process reliability and the supervisor's overlap, and compares a schema-checked JSON program with a Python extension for each Rust candidate.
    *Refuted by:* A script or required assessment is missing, or a Rust candidate has a comparison of the two seams but no recommendation. "All scripts" are the `*.py` and `*.sh` files under `scripts/`, subdirectories included, at the commit the module map names.
    *Basis:* `decisions.md#Q-10`.

19. When the architecture guard checks the modules of the module map, it reports each module of more than 2,000 lines and lets the pull request through.
    *Refuted by:* A module over 2,000 lines — all physical lines of the file, blank lines and comments included, in stage 1 and stage 2 alike — is not named in the guard's output, or the guard fails the check for size alone. `design.md` states what a blocking limit would require (which modules would have to be split first).
    *Basis:* `decisions.md#Q-11`, `decisions.md#Q-31`.

20. When the exception classes move to `scripts/stage2_errors.py`, each keeps its name and base classes, the four `Refused` classes stay separate, and `scripts/stage2.py` re-exports every one.
    *Refuted by:* A class is renamed, merged or missing on the facade, or a slice changes a text the runner prints that contains a class's module path without listing that text in its pull request.
    *Basis:* `decisions.md#Q-15`, `decisions.md#Q-40`.



External readers at commit `013062059`: `scripts/pr_sync.py` reads `RUNNER_HELD` by AST; `scripts/run_report.py` reads `CARD_LABELS`, `Refused`, `VERBS`, `time_log`; `scripts/research_census.py` reads `producer_for`, `research_opening_notices`, `research_visible_text`; `scripts/research_capture.py` reads `PI_VERSION`, `PI_WRAPPER`; `scripts/stage2_runs.py` reads `CODEX`, `GLM`, `GLM_FLASH`, `LOOP_ID`, `RELEASED_COLUMNS`, `RELEASE_HEADING`, `ROW_COLUMNS`, `SEVERITIES`, `VERDICT_LINE`, `_furniture`, `declaration_problem`, `marks_a_test`, `render_table`, `split_row`. A head search updates this inventory before extraction. Tests are not external readers; patches move with their targets.

At commit `caac1f7e5`, `scripts/stage2_review_lenses.py` reads through the module name: `Refused`, `_decision_row`, `_git_output`, `_resumed_seats`, `final_repair_refusal`, `focused_report`, `record_defect_group`, `record_mechanism_link`, `record_phase`, `resolve_finding_rows`.

At commit `3fb4c1498`, external readers also include modules handed the runner object (including `self.runner`):

- `scripts/stage2_research_run.py`: `CallFailed`, `PI_AGENT_SETTINGS`, `PI_TOOLS`, `PI_WRAPPER`, `READ_REQUEST`, `Refused`, `WORK_READ_TOOLS`, `capture_terms_warnings`, `dispatch_go`, `foreign_env`, `leakcheck`, `preflight`, `publish_research`, `require_pi`, `research_publication`, `reviewer_key`, `scrub`, `stamp_updated`, `today`, `write_atomic`.
- `scripts/stage2_session.py`: `CallFailed`, `PI_WRAPPER`, `READ_REQUEST`, `Refused`, `append`, `checked_prompt`, `declaration_problem`, `dispatch_go`, `findings_header`, `foreign_env`, `preflight`, `require_pi`, `stamp_updated`, `today`.
- `scripts/stage2_availability.py`: `CallFailed`, `OPENCODE`, `PI_AGENT_SETTINGS`, `PI_VERSION`, `PI_WRAPPER`, `Refused`, `SWARM_CLASSES`, `_free_admission`, `activate_overlay`, `append`, `capture_terms_warnings`, `change_diff`, `declaration_problem`, `declared_class`, `discover_free`, `dispatch_go`, `endpoint_entry`, `entry_problem`, `findings_header`, `folder_of`, `foreign_env`, `free_diff`, `free_probe_prompt`, `ladder`, `launch`, `lost_record_refusal`, `ordered_models`, `preflight`, `producer_for`, `read_record`, `read_state`, `record_dir`, `request_value`, `require_pi`, `restarted_fresh`, `retain_terms_warnings`, `reviewer_key`, `rounds_run`, `scrub`, `skipped_models`, `stages_of`, `terms_problem`, `terms_warnings`, `today`, `unread_catalog_ids`.

Before extraction, update the complete reader inventory in `design.md` at the new head; the compatibility test of criterion 1 does not depend on the inventory being complete.

## Non-goals

- Changing runner behavior, model policy, shared secrets or availability preflight semantics.
- Translating existing German comments or changing the Go model status; those are separate work.
- Rust code, its toolchain and delivery path: the follow-up builds delivery before replacing a measured core (`decisions.md#Q-8`).
- A fixed runtime reduction.
- Changing existing `stage2_session`, `stage2_swarm` or `stage2_availability` modules before their own later slices.

## Protected areas

Shared-secrets design and unrelated changes remain outside the slices; existing privacy and admission checks remain binding.

## Definition of Done

- This change delivers, in this order: the decision pull request with the runner-modules ADR, the architecture test and the module map; the decision pull request with the relaxed check rule; and the move of the first module of the confirmed order, `stage2_findings`. Every further module is a child bead of `coding-harness-vg9` with its own change folder and pull request (`decisions.md#Q-32`, `decisions.md#Q-40`).
- `make verify` green on each pull request. A stage-1 slice records the three pieces of evidence of criterion 15 at its commits; corpus differential and timing (criteria 6 and 7) bind stage-2 slices only.
- Protected areas and non-goals checked against each pull request's file list.
- The parent bead `coding-harness-vg9` closes after the last later slice, not with this change.

## Open decisions

[DETAIL] S-17 to S-28 are settled as recorded in `decisions.md`; their choices make the reviewed boundary testable without reopening the interview.

[DETAIL] Break a measurement tie by lexical core name so the result is reproducible.

[DETAIL] The draft uses 0031, the next number after the highest ADR at this branch head; the orchestrator checks availability when opening the decision pull request (decisions.md#Q-23).
