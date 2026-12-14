---
title: "Spec — runner-modules"
status: draft
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-14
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

**Module:** a `scripts/stage2_*.py` file that the split creates, this change and its child beads alike, and that the module map lists. The module map is `scripts/stage2_module_map.yaml`: one entry per module with its purpose in one sentence, a field `effects` that says whether it performs effects for others, and the top-level definitions of `scripts/stage2.py` it takes (at the commit the map names); every cut edits it in its own pull request. Levels are not declared: the architecture test derives them from the imports. The test reads the tree, not the history: a `scripts/stage2_*.py` file that is neither in the map nor in the list of criterion 4 fails it (`decisions.md#Q-45`, `decisions.md#Q-47`). It also compares the map with the definitions in the tree: a module that exists holds exactly the top-level definitions the map lists for it, each definition listed for a module not yet cut stands in `scripts/stage2.py`, and every top-level definition of `scripts/stage2.py` is listed for exactly one module or the facade; a change that adds, renames or removes a definition edits the map.
**Stage 1:** pure moves. One pull request moves the definitions of one module out of `scripts/stage2.py`; no behaviour changes. **Stage 2** starts after the last stage-1 move (`decisions.md#Q-30`) and builds cores.
**Core:** a `*_core.py` module of deterministic computation or checking on JSON-representable values; it receives no callables and returns refusals as values. A sibling shell obtains external state, performs effects and translates refusals into the existing exceptions; it receives no runner object.
**Effect module:** a module whose map entry has `effects: true`, which it has when it performs effects for others: `scripts/stage2_git.py`, the leaf module of the clock, the leaf module of the atomic write and append, and every other module of the map that does so, such as one that starts or kills processes. The exception classes live in `scripts/stage2_errors.py`. Every moved name has exactly one home; the facade and the modules read it as `<module>.<name>` at call time, so that home is its single patch point (`decisions.md#Q-45`). The facade holds no copy of a moved name: a module-level `__getattr__` resolves it in its home module at each access, and the facade's module class raises on an assignment to it, so a reader outside the map sees the home module's current value and a patch left on the facade is red (`decisions.md#Q-48`).
**Core test:** a test file importing only cores; it neither starts processes nor touches git. The test file of a shell, of an effect module or of the exception module may use git and processes.
**Slice:** one module and its tests, independently reviewed and shipped as one pull request.

## Acceptance criteria

Stage 1 moves responsibilities without changing behavior; stage 2 applies the data-core and test separation rules below. Criteria 3, 5–7, 9 and 10 apply to stage 2; criteria 8 and 14–15 to stage 1; criteria 1–2, 4, 11–13 and 16–20 to both (`decisions.md#Q-13`, `decisions.md#Q-30`, `decisions.md#Q-39`).

This change's own phase 6 checks criteria 1, 2, 4, 8, 11 to 17 and 19. Criteria 3, 5 to 7, 9, 10 and 20 pass to the child beads that build the first core and cut `stage2_errors`; criterion 18 passes to a child bead of its own, because no cut waits for it (`decisions.md#Q-45`).

1. While the runner is split, its command path, flags, output, exit codes and non-test externally read names remain compatible.
   *Refuted by:* The same invocation or external attribute or AST reader behaves differently after a slice, or a patch to a moved name's home module fails to reach a reader in the facade or in a module at call time. The compatibility test scans every non-test file under `scripts/` at test time for reads of a name through `stage2.`, `runner.` or `self.runner.` and fails on a name the facade does not resolve, whether or not the inventory below lists the reader; a read that is not a facade read is exempt only by an entry in the test that names file, name and reason. It also fails when the facade accepts an assignment to a moved name, or when a patch on a moved name's home module is not visible through `runner.<name>`. A name that a script reads from the facade's syntax tree stays defined in the facade through stage 1, except `RUNNER_HELD`: the tuple moves with `_held_prefixes`, and the cut changes nothing in `scripts/pr_sync.py`, because the first decision pull request of criterion 13 has taught it to look for the tuple in the facade and in every module of the map. A worktree whose helper is older than that pull request merges `origin/main` once.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-45`, `decisions.md#Q-47`, `decisions.md#Q-48`, `decisions.md#Q-50`, `decisions.md#Q-51`, `decisions.md#Q-53`.
2. When a slice moves runner logic, its existing admission, leak checks, snapshots, rollback and checkpoints retain their behavior.
   *Refuted by:* Admission accepts a forbidden model, a call bypasses its leak check, a snapshot changes, a checkpoint differs, or rollback fails to restore the prior state.
   *Basis:* `decisions.md#Q-2`.
3. While a newly extracted core runs, it exchanges JSON-representable values without callables and performs no file, process, network, git or clock side effects and reads no environment variables, randomness or mutable module or process state.
   *Refuted by:* A core accepts a callable or non-JSON value, returns a non-JSON value, raises a runner refusal, or has one of those effects. The architecture test reads every `*_core.py` and lets it import only other cores and these standard-library modules: `__future__`, `bisect`, `collections`, `copy`, `dataclasses`, `difflib`, `enum`, `fnmatch`, `functools` (without `lru_cache` and `cache`), `hashlib`, `heapq`, `itertools`, `json`, `math`, `operator`, `os` (only the `os.path` functions `join`, `split`, `basename`, `dirname`, `normpath` and `splitext`), `re`, `shlex`, `string`, `textwrap`, `types`, `typing`, `unicodedata`; every other import fails. It also rejects a call of `open`, `print`, `input`, `eval`, `exec` or `__import__`; an assignment to a module-level name after import; a module-level object that is not immutable (functions, classes, `tuple`, `frozenset`, `str`, `bytes`, numbers, `None`, compiled patterns and `types.MappingProxyType` pass; `dict`, `list` and `set` values fail, also inside a `tuple` or a proxy); and a subscript assignment or mutating method call on a module-level name. Public core parameters and returns are annotated with JSON types and composites built only from them (`list[...]`, `dict[str, ...]`, `X | None`, `TypedDict`); `tuple` and `Any` fail. Corpus values survive a JSON round trip.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-37`, `decisions.md#Q-45`, `decisions.md#Q-47`, `decisions.md#Q-52`.
4. While a module is loaded, it neither imports `stage2` nor receives the runner, and the import graph of the modules is acyclic.
   *Refuted by:* A module listed in the module map imports `stage2`, takes or is passed a runner object, or the import graph has a cycle. The test derives each module's level from the imports and reports it. Only a change of the boundaries, a module added, removed or merged, needs a new confirmation of the maintainer; a new, renamed or reassigned definition is named in the pull request that makes it, and a change of levels follows from the imports (`decisions.md#Q-55`). The test binds from the decision pull request on, stage-1 modules included. The `scripts/stage2_*.py` files that exist at commit `caac1f7e5` (`stage2_availability`, `stage2_free`, `stage2_go`, the ten `stage2_research_*` Python files, `stage2_review_lenses`, `stage2_review_policy`, `stage2_review_start`, `stage2_runs`, `stage2_session`, `stage2_swarm`) are not in the map and are not bound until their own later slice.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-30`, `decisions.md#Q-35`, `decisions.md#Q-45`.
5. When a core is extracted, every case that calls or patches one of the slice's moved functions leaves `tests/test_stage2.py` and is rewritten to test that one function in the test file of the function's module; a case that drove a whole verb to check one swapped function is rewritten the same way. Of those cases, exactly one end-to-end test per affected verb stays as a wiring check; cases that neither call nor patch a moved function stay until their own function moves.
   *Refuted by:* The module has no own test file; a case that calls or patches a moved function remains in `tests/test_stage2.py` other than the one wiring test of its verb; a verb the runner accepts (`session` and `prepare-explore` included) had an end-to-end test before the slice and has none after it; a core test touches git or starts a process; or the pull request does not list each rewritten case with its old and new name.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-38`, `decisions.md#Q-47`.
6. When a core is extracted, its JSON input/output corpus contains every distinct call made by the full existing suite to the pure boundary in the runner before moving it, deduplicated, and matches the extracted core.
   *Refuted by:* A recorded input returns a different JSON result, the corpus is missing, a recount at the boundary commit finds a distinct input missing, or the pre-move boundary was not checked by the existing suite. Only tests directly calling or patching a changed signature may be adapted at the boundary commit; the pull request lists them and the rest of the suite runs unmodified.
   *Basis:* `decisions.md#Q-3`.
7. When the slice is evaluated, its pull request records one full `make verify` duration before and after on the same machine with no other verify running, with both commits.
   *Refuted by:* A measurement, commit or comparable run condition is missing. "No other verify running" is shown in the pull request by the duration-history entries of both runs with their start and end times, each run made with one verify slot and no other entry overlapping it, not by a session's statement.
   Up to 5% slowdown is noise; more than 5% is MINOR; more than 15% is MAJOR and holds the slice.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-25`.
8. When stage 1 starts moving code, the maintainer's confirmation of the module boundaries is recorded as its own entry in `decisions.md`, and no open work changes a definition the cut moves.
   *Refuted by:* A move starts before `decisions.md#Q-40` or moves on a map that differs from the confirmed one without naming the difference in its pull request; a cut starts while a point of `decisions.md#Q-44` is open; the cut's pull request does not record its base commit and, as read at that time, every open pull request and every worktree branch with commits ahead of `origin/main`; or, at the cut's base commit, an open pull request or a worktree branch with commits ahead of `origin/main` changes a top-level definition the module map assigns to the module being cut. The cut order is: `stage2_findings`, `stage2_errors`, `stage2_git`, the clock module, the module of the atomic write and append, `stage2_recovery`, then by derived level.
   *Basis:* `decisions.md#Q-12`, `decisions.md#Q-19`, `decisions.md#Q-33`, `decisions.md#Q-40`, `decisions.md#Q-43`, `decisions.md#Q-45`.
9. The change records in `design.md` a profile of cumulative wall time in `tests/test_stage2.py` for the leak check, findings reader and test selection candidates, each with its head-commit functions or line ranges for side-effect-free computation, excluding surrounding I/O, date and most expensive candidate. Use `time.perf_counter` around each pure part, summed over one run of `tests/test_stage2.py` at six workers; do not commit the timers. The findings candidate is the runner’s own row logic. The measurement runs at the head after the last stage-1 move and names that commit. A candidate is the runner's own code wherever it then lies, stage-1 modules included. The first core is the highest-cost candidate among the findings row logic and the test selection; the pure part of `scripts/leakcheck.py` is measured and reported for the Rust follow-up but cannot be chosen.
   *Refuted by:* The measurement section, a candidate, function list, cost, date, commit, specified instrument and run conditions, or highest-cost candidate is missing.
   *Basis:* `decisions.md#Q-6`, `decisions.md#Q-8`, `decisions.md#Q-30`.
10. While this change is implemented, each core has exactly one implementation.
    *Refuted by:* A second copy of extracted logic remains in `stage2.py` or a module this change creates; existing mirrors in `scripts/findings_reader.py` and `scripts/enqueue_pr.py` remain pinned by their test.
    *Basis:* `decisions.md#Q-8`.
11. When a slice creates modules under `scripts/`, the kit manifest lists each in an entry of its own with the same role as `scripts/stage2.py`, so that a module and its importer travel or stay together.
    *Refuted by:* A created script module has no entry of its own (the `scripts/` catch-all does not count) or has another role than the facade.
    *Basis:* `decisions.md#Q-5`, `decisions.md#Q-8`, `decisions.md#Q-45`.
12. When a change touches modules of the module map and their own test files `tests/test_<module stem>.py`, targeted selection stops each module's reverse import chain at `scripts/stage2.py`, runs the module's own test file and every test, in any test file that imports `stage2`, that names one of the definitions the map assigns to the module, itself or through a helper or fixture it uses, and does not force the full check, unless the selection holds more than half of the tests of `tests/test_stage2.py`, which takes the full check. A string that equals a definition name counts as naming it; a mention inside a longer text does not. The facade is a hard stop, so its other linked tests are not collected and its importers are not walked. Other paths of the change follow today's selection rules.
    *Refuted by:* Such a change forces the full fallback although its selection holds at most half of the tests of `tests/test_stage2.py`, or runs a larger selection under a targeted check; a test in a test file that imports `stage2` and names a definition of a touched module, itself or through a helper or fixture, is not selected; or the fallback is skipped for a change to `scripts/stage2.py`, to `tests/test_stage2.py`, to an effect module, to `scripts/stage2_errors.py` or to the module map. Existing `stage2_free.py` and `stage2_go.py` retain their current selection. The rule ships in its own decision pull request before the first stage-1 cut; that pull request names the rule, not the modules.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-39`, `decisions.md#Q-45`, `decisions.md#Q-47`.

13. When the split is delivered, two decision pull requests precede the first module move: the architecture decision with the architecture test and the module map, and the relaxed check rule of criterion 12 with its amendment to `docs/adr/0025-targeted-check-after-repair.md` and its `docs/WORKFLOW.md` change. The first also widens to every module of the map the existing guards that scan only `scripts/stage2.py`, such as the clock guard and the git-launch check, and delivers the rename script and the comparison script of criteria 14 and 15, each with an `OHNE_AUFRUFER` entry that gives its reason, and a caller check that counts a script another script imports. Before any move it also makes every existing test that reads the runner's source accept a name spelled `name` or `<module>.name` and read every module of the map, each such change shown to fail on a planted fault, and teaches `scripts/pr_sync.py` to look for `RUNNER_HELD` in `scripts/stage2.py` and in every module of the map at each commit it reads. It proves the rename script and the comparison script on planted faults, for the comparison one per kind of difference criterion 15 names, for the rename script a place it must leave alone, and it delivers the compatibility test of criterion 1. Each opens with a summary of at most ten lines.
    *Refuted by:* A move merges before both, the decision ships without the architecture test or the map, a guard that scanned `scripts/stage2.py` does not cover a module of the map, the rename script, the comparison script or the extended caller check is missing from the first, a test that reads the runner's source still matches only a bare name or only `scripts/stage2.py` or has no planted-fault proof, `scripts/pr_sync.py` does not find the tuple in a module of the map, a kind of difference of criterion 15 is not reported by the comparison script on its planted fault, the rename script changes the planted place it must leave alone, the compatibility test of criterion 1 is missing from the first, or a decision pull request has no summary of at most ten lines at the top.
    *Basis:* `decisions.md#Q-18`, `decisions.md#Q-39`, `decisions.md#Q-41`, `decisions.md#Q-45`, `decisions.md#Q-48`, `decisions.md#Q-53`, `decisions.md#Q-55`.

14. When a stage-1 slice moves code, it moves the definitions the module map assigns to one module into that module under `scripts/`, and every read of a moved name in the facade and in the modules is written `<module>.<name>`. The existing test files change only in three ways: the module name at a patch site, made by the committed rename script; a test that pins a definition in the text of `scripts/stage2.py`, or a document's link to it, follows the definition to its module; and a patch site the script cannot derive is rewritten by hand, a loop over several names to name each home module, a patch that replaces an import of the runner to name the module that makes the call under test. The pull request lists every change of the second and third kind. A link in a document or prompt that points at a moved constant in `scripts/stage2.py` is retargeted in the slice that moves the constant (`decisions.md#Q-7`). The rename script gives a rewritten file the plain `import <module>` at module level; an import inside a function or under another name (`import <module> as <alias>`) does not count as present. A patch site of a moved name that it cannot rewrite it reports with file and line and leaves unchanged, for example `patch("stage2.<name>", …)` or a site that reaches the runner under another name. The slice adds one test file `tests/test_<module stem>.py` that imports the module. The definitions that pass `sys.modules[__name__]` as the runner stay in the facade through stage 1; the map assigns them to the facade.
    *Refuted by:* A slice moves a definition the map assigns to another module or to the facade without naming it in the pull request; places the module elsewhere; moves a definition that passes `sys.modules[__name__]` as the runner; changes an existing test file in any way that is neither reproduced byte for byte by the rename script run on the base commit nor a listed text pin or listed hand rewrite; adds no test file that imports the module; or the rename script leaves a rewritten file without the plain module-level import, or passes over a patch site of a moved name without rewriting or reporting it. The script inventory counts a module as called when another script imports it; no entry for a module is added to `OHNE_AUFRUFER` or `OHNE_TEST`.
    *Basis:* `decisions.md#Q-9`, `decisions.md#Q-11`, `decisions.md#Q-14`, `decisions.md#Q-28`, `decisions.md#Q-29`, `decisions.md#Q-35`, `decisions.md#Q-45`, `decisions.md#Q-48`, `decisions.md#Q-53`, `decisions.md#Q-60`.

15. When a stage-1 slice is proposed as a pure move, three pieces of evidence demonstrate it: the test files are unchanged apart from criterion 14's three changes, the full check is green, and a comparison of syntax trees over both files whole shows that every top-level definition of the base `scripts/stage2.py` is found unchanged either in the head file or in the new module, and that neither holds a definition the base did not have. A pure move changes only `scripts/stage2.py`, the new module, the module map, the kit manifest, existing test files in criterion 14's three ways, the slice's new test file and the change's documents with the generated plans index; a slice that changes any other file, a retargeted document link included, is not a pure move and waits for the maintainer. Import statements are carried whole: the new module takes a statement as it stands even where it uses only one of its names, and the facade keeps every import statement of the base file; a lint suppression for a name left unused is part of the move. The comparison leaves out the new module's docstring and import statements and checks them on their own: each import statement there also stands in the base file or imports a module of the map, and binds no name the moved code defines.
    *Refuted by:* A piece of evidence is absent; the comparison — over functions, classes, constants and other module-level statements, with decorators, default values and docstrings — finds a difference, a missing or an added definition other than the import of the module, the forwarding definitions of the facade (the module `__getattr__`, the module class that refuses an assignment, the one statement that installs that class on the module object and the list of moved names they read) and the `<module>.` qualifier at a read of a moved name; or an import statement of the new module is neither in the base file nor an import of a module of the map, or binds a name the moved code defines; an import statement of the base file is missing from the facade; or the slice is proposed as a pure move although it changes a file outside the named set. A named definition is compared with the last definition of that name in the base file; an earlier one that it shadows may be removed and is named in the pull request. A statement without a name occurs in the head file and the module together as often as in the base file. In each of the two files the definitions and the statements without a name stand in the same order as in the base file; the import statements and the facade's forwarding definitions are left out of the order. A read counts as the `<module>.` qualifier only where neither the module name nor the moved name is bound locally, by a parameter or a local variable, in a nested function too. The two scripts must report what would otherwise pass silently: a fault that the full check turns red for certain, such as an import error or a `NameError` in a moved module or a rewritten test, is not theirs to report and is no finding against a pull request of this change.
    *Basis:* `decisions.md#Q-11`, `decisions.md#Q-25`, `decisions.md#Q-34`, `decisions.md#Q-45`, `decisions.md#Q-47`, `decisions.md#Q-48`, `decisions.md#Q-53`, `decisions.md#Q-60`.

16. While stage 1 moves code, every pull request that changes `scripts/stage2.py` or `tests/test_stage2.py` takes the full check; a stage-1 cut always does.
    *Refuted by:* Targeted selection avoids the full check for a change to either file during stage 1, or a cut is enqueued on a targeted run alone.
    *Basis:* `decisions.md#Q-39`.

17. When the module boundaries are presented, the design includes a diagram and table with each proposed runner boundary, responsibility, line count, language assessment and dependency order.
    *Refuted by:* The diagram or any of those fields is missing for a boundary; the map names no commit for its line counts; or a top-level definition of `scripts/stage2.py` at that commit is assigned to no module and not to the facade, or to more than one.
    *Basis:* `decisions.md#Q-10`, `decisions.md#Q-11`, `decisions.md#Q-12`, `decisions.md#Q-35`.

18. When the Rust assessment is presented, it covers all scripts under `scripts/` with evidence, assesses process reliability and the supervisor's overlap, and compares a schema-checked JSON program with a Python extension for each Rust candidate.
    *Refuted by:* A script or required assessment is missing, or a Rust candidate has a comparison of the two seams but no recommendation. "All scripts" are the `*.py` and `*.sh` files under `scripts/`, subdirectories included, at the commit the module map names.
    *Basis:* `decisions.md#Q-10`.

19. When the architecture test checks the modules of the module map, it reports each module of more than 2,000 lines as a pytest warning, which a passing run prints in its warnings summary, and lets the pull request through.
    *Refuted by:* A module over 2,000 lines — all physical lines of the file, blank lines and comments included, in stage 1 and stage 2 alike — is not named in that warning, or the test fails for size alone. `design.md` states what a blocking limit would require (which modules would have to be split first).
    *Basis:* `decisions.md#Q-11`, `decisions.md#Q-31`, `decisions.md#Q-47`.

20. When the exception classes move to `scripts/stage2_errors.py`, each keeps its name and base classes, the four classes of `scripts/stage2.py` whose names end in `Refused` (`Refused`, `AdmissionRefused`, `RestorationRefused`, `CheckpointStampRefused`) stay separate, and `scripts/stage2.py` resolves every one.
    *Refuted by:* A class is renamed, merged or missing on the facade, or a slice changes a text the runner prints that contains a class's module path without listing that text in its pull request.
    *Basis:* `decisions.md#Q-15`, `decisions.md#Q-40`.



External readers at commit `013062059`: `scripts/pr_sync.py` reads `RUNNER_HELD` by AST; `scripts/run_report.py` reads `CARD_LABELS`, `Refused`, `VERBS`, `time_log`; `scripts/research_census.py` reads `producer_for`, `research_opening_notices`, `research_visible_text`; `scripts/research_capture.py` reads `PI_VERSION`, `PI_WRAPPER`; `scripts/stage2_runs.py` reads `CODEX`, `GLM`, `GLM_FLASH`, `LOOP_ID`, `RELEASED_COLUMNS`, `RELEASE_HEADING`, `ROW_COLUMNS`, `SEVERITIES`, `VERDICT_LINE`, `_furniture`, `declaration_problem`, `marks_a_test`, `render_table`, `split_row`. A head search updates this inventory before extraction. Tests are not external readers; patches move with their targets.

At commit `caac1f7e5`, `scripts/stage2_review_lenses.py` reads through the module name: `Refused`, `_decision_row`, `_git_output`, `_resumed_seats`, `final_repair_refusal`, `focused_report`, `record_defect_group`, `record_mechanism_link`, `record_phase6_exception`, `resolve_finding_rows`.

At commit `f2b703b5b`, `scripts/check_review_formalities.py` imports the runner as `runner` and reads `card_problem` and `diff_header_path`.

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

- This change delivers, in this order: the decision pull request with the runner-modules ADR, the architecture test, the module map, the widened guards, the rename script, the comparison script, their planted-fault proofs, the compatibility test and the extended caller check; the decision pull request with the relaxed check rule; and the move of the first module of the confirmed order, `stage2_findings`. Every further module is a child bead of `coding-harness-vg9` with its own change folder and pull request, and so is the Rust assessment (`decisions.md#Q-32`, `decisions.md#Q-40`, `decisions.md#Q-45`).
- Phase 6 of this change checks criteria 1, 2, 4, 8, 11 to 17 and 19; the others pass to the child beads named under "Acceptance criteria".
- `make verify` green on each pull request. A stage-1 slice records the three pieces of evidence of criterion 15 at its commits; corpus differential and timing (criteria 6 and 7) bind stage-2 slices only.
- Protected areas and non-goals checked against each pull request's file list.
- The parent bead `coding-harness-vg9` closes after the last later slice, not with this change.

## Open decisions

[DETAIL] S-17 to S-28 are settled as recorded in `decisions.md`; their choices make the reviewed boundary testable without reopening the interview.

[DETAIL] Break a measurement tie by lexical core name so the result is reproducible.

[DETAIL] The draft uses 0031, the next number after the highest ADR at this branch head; the orchestrator checks availability when opening the decision pull request (decisions.md#Q-23).

[DETAIL] S-111: the name selection uses the definitions of every module of the map on the reverse chain up to the facade, not only those of the touched module.

[DETAIL] S-112: the half is counted in test functions of `tests/test_stage2.py`, not in parametrised items.

[DETAIL] S-113: a helper or fixture counts transitively, nested helpers, requested fixtures and the methods of the object a fixture returns included.

[DETAIL] S-114: a module that itself performs a file, process or git effect has `effects: true`; phase 6 of the first decision pull request reads each flag against the module's code.

[DETAIL] S-115: phase 6 runs on each pull request of this change before it is enqueued, against the criteria that pull request delivers.
