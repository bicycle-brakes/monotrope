---
title: "Design — runner-modules"
category: design
created: 2026-12-08
status: draft
implementation_status: none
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
tags: [design, runner]
---

# Design — runner-modules

## Alternatives

- Pass the runner into modules: easy extraction, but each module depends on Python runner state and cannot be replaced independently.
- Facade and data-only cores: signatures and adapter tests cost more, but cores can be checked in isolation and replaced behind a contract.

Chosen: facade and data-only cores, as decided in `decisions.md#Q-2`; the ADR remains a proposal until merged.

## Interfaces

The command user and existing readers retain `scripts/stage2.py` and its names. The facade and effectful shells translate filesystem, clock, process and git state into plain inputs for cores, and translate results into the existing refusal and exit vocabulary. The document-gate entry check (`entry_preflight`) remains distinct from model admission (`preflight`); neither gains a duplicate path.

## Data model

No persistent runner state is added by the split; shells supply plain inputs to cores and retain ownership of existing records. The kit lists each extracted module with the facade's role. Every moved name has one home module; the facade and the modules read it as `<module>.<name>` at call time, the facade resolves moved names in their home module through a module `__getattr__` and refuses an assignment to them, and tests patch the home module. No shell receives the runner object.

## ADR draft

`docs/adr/0031-runner-module-boundaries.md` is the proposed draft; the orchestrator checks the free number when the decision pull request opens (`decisions.md#Q-23`) and renumbers this draft if needed. On `origin/main` at `caac1f7e5` the highest ADR file is 0030; 0031 is free there.

## Architecture delta

```mermaid
flowchart LR
    user["Person: maintainer"] --> facade["Component: stage2 facade"]
    facade --> shell["Component: effectful shells"]
    shell --> core["Component: data-only Python cores"]
```

**Added**

- Data-only cores with language-neutral data contracts.

**Changed**

- The facade delegates extracted computations while retaining command and external-reader compatibility.
- The kit carries the extracted modules together with the facade.

**Removed**

- Extracted computations and their duplicated tests leave the monolith slice by slice; existing runner-parameter modules remain until their own slice.

## Measurement

Phase 4 records the head commit, date, candidate functions or line ranges and cumulative wall times for side-effect-free computation excluding I/O here before stage 2. Time each pure part with `time.perf_counter`, summed over one `tests/test_stage2.py` run at six workers; do not commit timers. Measure the runner row logic, test selection and leak check. This change builds no Rust core from the result (`decisions.md#Q-8`), so no Rust candidate is chosen here. The first core is the costlier of the findings row logic and the test selection; `scripts/leakcheck.py` is measured and reported for `coding-harness-yv9i.5` and cannot be chosen (criterion 9, S-18). Record the updated external-reader inventory here before extraction.

## Later slices

After this pull request, child beads of `coding-harness-vg9` with their own change folders carry the remaining core extractions, including the findings reader and test selection where not selected first, and eventually the existing runner-parameter modules. The parent bead closes only with the last slice; the thin facade is the target, not this pull request’s end state.

The existing mirrors in `scripts/findings_reader.py` and `scripts/enqueue_pr.py` remain pinned by their test; any consolidation belongs to later slices.

## Module map (confirmed 2026-12-11, decisions.md#Q-40)

Measured at commit `ba4612556` (`scripts/stage2.py`, 19,489 lines; 563 top-level functions, 30 classes, 263 module-level assignments) by static analysis of the syntax tree; no test was run. The maintainer confirmed the map on 2026-12-11 with one change: `stage2_base` is split into `stage2_errors` (exception classes, constants) and `stage2_git` (git calls); the clock stays in `scripts/stage2.py` for now (replaced on 2026-12-12, see below, `decisions.md#Q-45`). The module list and the assignments are owned by `scripts/stage2_module_map.yaml`; the table and the diagram are the static measurement as confirmed on 2026-12-11 and are not kept in step with it, so where they differ from the map or from the later answers below, the map and those answers hold. The measured module graph has no cycle and no module reaches 2,000 lines. The machine-readable form is `scripts/stage2_module_map.yaml`; the architecture test reads it (`decisions.md#Q-35`, `#Q-45`). Line counts are definition lines without the imports a new file needs. "Level" is the dependency order: a module depends only on lower levels.

| Level | Module | Lines | Definitions | Responsibility | Depends on | Language |
|---|---|---|---|---|---|---|
| 0 | `stage2_errors` | not measured | not measured | The refusal and failure exception classes and constants. | nothing | Python |
| 0 | `stage2_git` | not measured | not measured | The git runner (`run_git`, `_git_output`, `_git_bytes`). | not measured | Python |
| 0 | `stage2_clock` | 52 | 6 | The clock readings and the date stamp. | nothing | Python |
| 1 | `stage2_files` | 81 | 14 | The atomic write and append, the path and Pi constants. | clock | Python |
| 0 | `stage2_findings` | 328 | 38 | Parse and render the finding tables and enforce the mechanism-column contract; no file or git access. | nothing | Python; Rust candidate, not assessed |
| 1 | `stage2_diff` | 248 | 18 | Build the bounded review diffs (free and paid) and split them into chunks. | base | Python |
| 1 | `stage2_models` | 331 | 38 | Model and endpoint constants, endpoint terms and warnings, the price ladder and `dispatch_go`. | base | Python |
| 1 | `stage2_recovery` | 283 | 20 | Decide whether a restore is safe; restore work input and lifecycle front-matter fields after a failed attempt. | base | Python |
| 1 | `stage2_secrets` | 273 | 24 | Read credentials, scrub them from text and files, build the filtered environments of a foreign call. | base | Python |
| 2 | `stage2_preconditions` | 392 | 24 | What every call checks before it starts: `Context`, entry and declaration problems, `preflight`, the checked prompt, the call audit line, the declared class. | base, models | Python |
| 2 | `stage2_attempt_state` | 1,153 | 50 | The state of one work attempt in the worktree: tool state, changed paths, inventory, save and restore of the baseline, attempt evidence. | base, recovery, secrets | Python |
| 2 | `stage2_process` | 195 | 15 | Start and contain one child process group: `launch`, the live-group registry, signal deferral, kill. | base, secrets | Python |
| 2 | `stage2_research_publish` | 320 | 15 | Read, check and publish a research record's header. | base, models | Python |
| 2 | `stage2_timelog` | 155 | 8 | Write and correct the time entries of a change's time log. | base, recovery | Python |
| 3 | `stage2_free_stage` | 411 | 16 | The free stage's rule, admission, catalog, overlay store and live discovery of free models. | preconditions, base, models, process, secrets | Python |
| 3 | `stage2_loop_record` | 851 | 64 | Read and write the review-loop record: keys, locks, rows, rounds, run state, stage ladder, row resolution. | preconditions, base, findings, models | Python |
| 3 | `stage2_verify` | 1,726 | 74 | Verification of an attempt: derived files, format step, cheap checks, test selection, gate runs, full verify. | attempt_state, base, process, secrets, timelog | Python; test selection is a Rust candidate, not assessed |
| 4 | `stage2_checkpoint` | 452 | 15 | Commit an attempt as a checkpoint: runner-held paths, stamps, contributors. | attempt_state, base, recovery, verify | Python |
| 4 | `stage2_calls` | 486 | 20 | The model launch paths and their time limits. | preconditions, base, findings, free_stage, models, process, recovery, secrets | Python |
| 4 | `stage2_loop_release` | 859 | 44 | Release, retire, restart and supersede a loop record into `findings.md`. | preconditions, base, findings, loop_record | Python |
| 4 | `stage2_red_first` | 814 | 25 | The red-first proof against a private repository copy of the attempt tree. | attempt_state, base, process, secrets, verify | Python |
| 5 | `stage2_explore` | 94 | 4 | The verbs `explore` and `prepare-explore`. | preconditions, base, calls, models, research_publish, secrets | Python |
| 5 | `stage2_review_focus` | 713 | 27 | The focused-review state of a loop run. | preconditions, base, diff, findings, calls, loop_record, loop_release, models | Python |
| 5 | `stage2_repair_scope` | 381 | 26 | Parse a finding's Where cell, derive the repair scope, list hand steps. | attempt_state, base, checkpoint | Python |
| 5 | `stage2_spec_review` | 1,574 | 76 | The mandatory spec review: blocks, staleness, admission, detail answers, the Flash round, the verb. | preconditions, attempt_state, base, findings, free_stage, calls, loop_record, models, secrets | Python |
| 6 | `stage2_entry_gate` | 488 | 53 | The entry preflight of draft, implement and repair. | preconditions, attempt_state, base, checkpoint, repair_scope, secrets, verify | Python |
| 6 | `stage2_review_phase6` | 844 | 42 | The phase-6 review: language check, scope, budget, the verb `review`, verdict and marks. | preconditions, attempt_state, base, findings, review_focus, calls, loop_record, loop_release, models, secrets, spec_review, verify | Python |
| 6 | `stage2_repair_check` | 393 | 17 | Check a repair answer against the taken findings and mark repaired rows. | preconditions, attempt_state, base, findings, loop_record, red_first, repair_scope, secrets | Python |
| 6 | `stage2_review_loop` | 1,355 | 21 | The verbs `review-loop`, `prepare-loop` and `probe`; `_review_round` (661 lines, one function). | preconditions, base, diff, findings, review_focus, free_stage, calls, loop_record, loop_release, models, process, secrets | Python |
| 7 | `stage2_attempt_loop` | 1,057 | 8 | The attempt loop shared by implement and repair: `run_attempts` (994 lines, one function). | preconditions, attempt_state, base, checkpoint, entry_gate, calls, models, recovery, secrets, timelog, verify | Python |
| 7 | `stage2_triage` | 95 | 3 | The verb `triage`. | preconditions, base, findings, loop_record, loop_release, repair_check, repair_scope | Python |
| 8 | `stage2_draft` | 417 | 12 | The verb `draft`. | lower levels | Python |
| 8 | `stage2_implement` | 143 | 3 | The verb `implement` and its prompt. | lower levels | Python |
| 8 | `stage2_repair` | 399 | 8 | The verb `repair` and its prompt. | lower levels | Python |
| 9 | `stage2` (facade, stays) | 297 | 8 | Entry point: `VERBS`, `main`, `_run`, `session`, the forwarded names. | all | Python |

In the "Depends on" column, "base" means the measured `stage2_base` (312 lines, 40 definitions), which the confirmation splits. Measured on 2026-12-12 from the same static inventory (nothing run): the ten exception classes are 65 lines and read nothing else; the git definitions are 10 definitions and 114 lines (both copies of `_git_bytes` included) and read `Refused`; the clock (`ClockReading`, `clock_now`, `today`, `stamp_updated`, `utc_now`, `monotonic_now`) is 6 definitions and 52 lines; the rest is 14 definitions and 81 lines (`write_atomic`, `append`, which reads `clock_now`, the Pi constants, `REPO_ROOT`, `FINDINGS_STATE_FORM`). The clock is read by 20 other modules of the map, `stage2_recovery` among them. On 2026-12-12 the maintainer accepted a leaf module for the clock and one for the atomic write and append (`decisions.md#Q-45`); the path and Pi constants go with the second (`decisions.md#Q-47`, the night session's reading). Levels are derived from the imports, so the level column and the diagram are a measurement, not a rule: `stage2_git` stands one level above `stage2_errors`, and modules that use the git calls, the clock or the file helpers can shift up. The seven definitions of constraint 5 stay in the facade through stage 1; the line counts of `stage2_explore`, `stage2_review_loop` and the facade above still count them in their former place and were not remeasured.

```mermaid
flowchart BT
    l0["Level 0: errors, git, findings"] --> l1["Level 1: diff, models, recovery, secrets"]
    l1 --> l2["Level 2: preconditions, attempt_state, process, research_publish, timelog"]
    l2 --> l3["Level 3: free_stage, loop_record, verify"]
    l3 --> l4["Level 4: checkpoint, calls, loop_release, red_first"]
    l4 --> l5["Level 5: explore, review_focus, repair_scope, spec_review"]
    l5 --> l6["Level 6: entry_gate, review_phase6, repair_check, review_loop"]
    l6 --> l7["Level 7: attempt_loop, triage"]
    l7 --> l8["Level 8: draft, implement, repair"]
    l8 --> facade["Level 9: stage2 facade"]
```

An arrow reads "is imported by the level above"; a module imports only lower levels.

### First cuts

The order is `stage2_findings`, `stage2_errors`, `stage2_git`, the clock module, the module of the atomic write and append, `stage2_recovery`; after these six, each next cut takes the uncut module that needs the fewest definitions reassigned to close the map for it, the first by name where several need equally few (`decisions.md#Q-40`, `#Q-45`, `#Q-66`). `stage2_findings` reads no other top-level name of the runner once six definitions have changed module on the map (`decisions.md#Q-62`; measured by syntax tree on 2026-12-14 at `9e2badb81`, before that it read five), and has one test patch site on its names (`ROW_COLUMNS`); every later module needs the exception classes; `stage2_recovery` then depends on moved names only.

### The constraint that decides stage 1

630 test patch sites name 149 `stage2` names (measured at `ba4612556`). A moved function resolves its globals in its new module, so a patch on `stage2.X` no longer reaches a moved caller of `X`. Stage 1 therefore renames the module at the patch site mechanically (`decisions.md#Q-28`); under the static criterion 522 of 856 definitions (4,811 of 17,839 definition lines) could move with tests wholly unchanged, the rest needs the rename.

### Constraints a cut must respect

1. `scripts/pr_sync.py` reads `RUNNER_HELD` by syntax tree from the committed runner file. The tuple moves with `_held_prefixes`; before any move, in the first decision pull request, `scripts/pr_sync.py` learns to look for it in the facade and in every module of the map, so no cut changes the helper (`decisions.md#Q-48`, `decisions.md#Q-53`).
2. Tests pin text of `scripts/stage2.py`: `def clock_now(` once at module level, exactly one module-level `run_git`, `run_attempts` as a top-level function with one nested `restore_attempt_input`, the text `RELEASE_HEADING = "..."`, `verify_mode="targeted"` exactly twice, the draft-verification comment wording.
3. The clock guard `tests/runner_clock_guard.py` covers `scripts/stage2.py` only; moved code leaves it.
4. `_git_bytes` is defined twice with different bodies (lines 4654 and 8864 at `ba4612556`); only the second is live. A cut moves the live one and names the dead one in its pull request.
5. Seven definitions pass `sys.modules[__name__]` as the runner module to existing siblings (`prepare_explore`, `explore`, `prepare_loop`, `_fresh_run_state`, `review_loop`, `_review_round`, `session`); after a move the expression would name the sibling.
6. Import-time evaluation (`PI_VERSION = _pi_pin()`, `SPEC_REVIEW_ANSWER_FORMAT`, `GIT = resolve_git()`) stays with its function.

### Size limit

No module of the confirmed map exceeds 2,000 lines (largest: `stage2_verify` 1,726, `stage2_spec_review` 1,574, `stage2_review_loop` 1,355, `stage2_attempt_state` 1,153). A blocking limit would therefore hold no cut today. It would bite only if a module grew, and two single functions set a floor a pure move cannot split: `run_attempts` (994 lines) and `_review_round` (661 lines) (`decisions.md#Q-31`).

### Rust assessment

Still owed (criterion 18, `decisions.md#Q-10`): the inventory of all scripts under `scripts/` with evidence, process reliability, the supervisor's overlap, and for each Rust candidate the comparison of a schema-checked JSON program with a Python extension plus a recommendation. The "Language" column above names candidates only; nothing is assessed yet.

## Delivery

Stage 1 moves one module per pull request: test files unchanged apart from the mechanical rename, listed text pins and listed hand rewrites of patch sites, one small import test per module, the full check, and a syntax-tree comparison of every moved module-level definition. Before the first cut two decision pull requests land: the ADR with the architecture test and the module map, and the relaxed check rule with the ADR 0025 amendment and the `docs/WORKFLOW.md` change (`decisions.md#Q-39`). Stage 2 starts after the last stage-1 move: data cores, tests rewritten per function, one end-to-end test per verb kept as a wiring check (`decisions.md#Q-38`).
