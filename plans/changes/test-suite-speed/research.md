---
title: "Research — test-suite-speed"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-dca4
class: bounded
neighbours: []
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-07", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# test suite speed — Research

## Topic (bead coding-harness-dca4)

> Class: bounded (test-only speedups; no gate, criterion or test deleted).
>
> Measured 2026-10-28 at dcb9af49: make verify ~11-12 min alone, of which pytest is 571 s (4081 passed, 17 skipped); the other 20 gates together take about 1-2 min. 4098 tests at 6b19cfe0; tests/test_stage2.py alone holds 1230 tests in 18020 lines with 408 sites that build git repositories or start subprocesses. Per-test durations are not measured yet.
>
> Maintainer 2026-10-28: yes, bead and measurement. Step 1: one run with --durations=50 in the next free verify slot (one make verify per machine, bead coding-harness-p6mu); the result goes into this bead's notes. Step 2: propose concrete speedups for the slowest tests (for example a prepared git template copied instead of built per test). Deleting tests is out of scope: the criterion-ledger gate holds ledger tests, and a duplicate-test audit is a separate question after the measurement.
>
> Related: coding-harness-5tyh (cheap checks before make verify).

Stage-2 call, 2026-12-07: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1463 files, 6919 commits, 12 rules.

## Runner exploration — 2026-12-07

# Research: test-suite-speed (phase 1, class `bounded`)

Read-only exploration of worktree `test-suite-speed` at `feat/test-suite-speed` (HEAD `b3723c538`). Nothing was run, timed or changed. The runner writes this into `research.md`. Line numbers are omitted on purpose; file and symbol are the anchors.

## What exists today

**The change folder is a skeleton.** `plans/changes/test-suite-speed/research.md` holds only the frontmatter (`class: bounded`, `bead: coding-harness-dca4`, `neighbours: []`) and the bead's topic text. `plans/INDEX.md` lists the research row as draft, implementation status `none`, dated 2026-12-07. No spec, plan, design or decisions file exists for this change.

**The bead's topic has a fixed scope.** It says test-only speedups; no gate, criterion or test is deleted. Step 1 is one run with `--durations=50` whose result goes into the bead's notes. Step 2 is concrete speedup proposals for the slowest tests. A duplicate-test audit is out of scope and is named as a separate question.

**The suite's only speed lever is the pytest call.** It is `python3 -m pytest tests/ -q -n auto`, declared once in `decisions/gates.yaml` (gate `pytest`). `Makefile` target `test` runs the same command. `scripts/verify_all.sh` takes its commands from that gate list. `.github/workflows/ci.yml` carries it as a generated step, and `tests/test_ci.py` pins the string-to-target mapping. `pyproject.toml` pins `pytest==8.3.4` and `pytest-xdist==3.8.0`, and its `[tool.pytest.ini_options]` sets only `pythonpath = ["."]`. There is no timeout plugin, no markers, no `addopts`, and no `--durations` in configuration. No `conftest.py` exists under `tests/` apart from `tests/conftest.py`, which was not read in this run.

**Measurements exist from three cut-offs, and they disagree.** They are not reconciled here.
- 2026-10-28, commit `dcb9af49` (per the topic): `make verify` about 11–12 min; pytest 571 s; 4081 passed, 17 skipped; the other 20 gates together about 1–2 min. Per-test durations were not measured at that point.
- 2026-10-28, commit `dbef390f` (orchestrator addendum in `plans/changes/swarm-test-speed/research.md`): one run with `PYTEST_ADDOPTS=--durations=50`; pytest 4082 passed, 17 skipped in 520.43 s wall on 8 cores. The 50 slowest calls sum to 695.4 s; 45 of them are in `tests/test_stage2_swarm.py` (615.5 s together). The raw list is not in the repository; the numbers are in the bead's notes, which were not read here.
- 2026-11-05, five serial runs on revision `bc2fe411` (`docs/research/2026-11-04-verify-duration-baseline.md`, file dated 2026-11-05, bead `coding-harness-1um6`): execution median 1,223 s (range 1,215–1,261 s); pytest median 991 s (981–1,031 s), 81 % of the run; kit probe `leerprobe` about 196 s; the other gates under 3 % together. The first run reports 4,710 passed, 17 skipped. Lock wait, reported separately, ran from 2 s to 1,254 s. Worker count was configured at 4; the started count is not in the retained output and is recorded as an open item (follow-up bead `coding-harness-xay1`).

The 2026-11-05 note also lists the 30 slowest calls per run. Eleven of the twelve slowest in its first run are research-swarm tests. Its top entries are `tests/test_stage2_swarm.py::test_topic_five_relations_cover_exact_packet_neighbours` (26.3 s median), `tests/test_pi_contract.py::test_real_reviewer_ignores_discovery_traps` (24.8 s), and `test_online_claims_require_successful_page_receipts` (20.5 s). The note proposes a warning budget of 1,400 s execution and says it makes no speed-up claim.

**Where the time sits (as far as read).** The swarm test file is the largest and most expensive per test. `tests/test_stage2_swarm.py` has 3,051 lines and about 123 test functions before parametrisation. Its `sworld` fixture (class `SwarmWorld`) builds a temporary git repository per test (`git init` plus a first commit), copies the real `prompts/` and `model-endpoints.yaml`, and compiles two stand-in programs. Every behavioural test calls `sworld.run()`, which runs `stage2.main(["explore", ...])` in process. Each full dispatch launches 39 + 3N real subprocesses, each a fresh interpreter running the stand-in script.

A profile in `plans/changes/swarm-test-speed/research.md` (orchestrator, 2026-10-28, commit `bb1585c7`, under cProfile which roughly doubles wall time) names where the cost sits. `yaml.safe_load` of the 578-line declaration runs 376 times, 37.3 s cumulative, through `stage2_availability.read_declaration` (called per slot in `Run.gate` and in `research_terms_problem`). `leakcheck.check` runs 156 times, 20.1 s, with 468 `_git` subprocess calls. The store's sealing costs 0.05 s and is not a cause. That profile puts the cost in production code under `scripts/` that the tests drive, not in the test fixtures.

**Sleeps in the tests (wall time, from source).**
- `tests/test_stage2_swarm.py`, `test_stages_dispatch_concurrently_within_provider_limits`: finder stand-in with `sleep: 5`, about 5 s; the overlap assertion reads recorded span arithmetic.
- The same file: `sleep: 20` in `test_leak_block_cancels_queued_dispatch` (cut short by the dispatcher on a leak BLOCK).
- Timeout failures bounded to about 1.8 s via `monkeypatch.setitem(stage2_research_run.MINUTES, "topics", 0.03)`.
- `tests/test_stage2_research_catalog.py`, `test_catalog_shared_deadline_keeps_asymmetric_failure_rules`: one step waits a real `deadlineMs=10000`. The file's `held_collect` already exists for a controlled deadline; the test uses it once and plain `collect` once.
- `tests/test_pi_contract.py`, `test_real_reviewer_ignores_discovery_traps`: 14 real Pi calls by source count, including six identical baseline calls.
- `tests/test_atomic_test_log.py`, `test_runtime_check_keeps_every_access_until_session_finish`: 24 cases, each starting a nested pytest subprocess (12 with `-n 2`). Not in the 2026-10-28 top-50 list. Whether it is in the top list today is not known.

**Test counts (grep, not measured).** `tests/test_stage2.py` has 1,339 matches of `^def test_|^    def test_` (the topic says 1,230 tests at `6b19cfe0`). The 2026-10-28 profile found no `test_stage2.py` test in its top 50. The swarm research counts 2,142 test functions in 58 files. These are source counts; parametrisation adds more.

**Couplings that limit change.**
- Criterion-ledger gate (`scripts/check_criterion_ledger.py`, gate `criterion-ledger`): `plans/changes/research-swarm/plan.md` pins about 80 named tests in `tests/test_stage2_swarm.py`. A renamed or deleted pinned test turns the gate red. The file `research-swarm/plan.md` was not read in this run.
- Any change to the pytest call touches three files: `decisions/gates.yaml`, the pin in `tests/test_ci.py`, and the generated `.github/workflows/ci.yml`.
- The synthetic run-time seat terms must satisfy the full ADR 0022 admission rule (`plans/changes/swarm-test-speed/research.md` names the neighbour `terms-test-fixtures` as documenting this trap).

## Where it lives

- Suite and fixtures: `tests/test_stage2_swarm.py` (`SwarmWorld`, `sworld`, `STAND_IN`); shared builder `tests/terms_fixtures.py`; fixture reuse in `tests/test_stage2_terms_expiry.py` and `tests/test_stage2_research_deep_review.py`; dispatcher level `tests/test_stage2_research_dispatch.py` (31 tests).
- Other slow tests: `tests/test_pi_contract.py`, `tests/test_stage2_research_catalog.py` (`collect`, `held_collect`), `tests/test_atomic_test_log.py`, `tests/test_bead_render.py`.
- Production cost path (read, not in test scope unless the bead widens): `scripts/stage2_research_run.py` (`Run.gate`, `Run.launch`, `Run.on_terminal`), `scripts/stage2_research_dispatch.py` (`TICK`, `supervise`, `worker`), `scripts/stage2_availability.py` (`read_declaration`, `research_terms_problem`), `scripts/stage2_research_store.py` (`_seal`, `_read_sealed`).
- Suite wiring: `decisions/gates.yaml`, `Makefile`, `scripts/verify_all.sh`, `.github/workflows/ci.yml` (generated), the pin in `tests/test_ci.py`, `pyproject.toml`.
- Ledger: `plans/changes/research-swarm/plan.md`, checked by `scripts/check_criterion_ledger.py`.

## What is unclear

- **The measured baseline for this change.** The bead's Step 1 run (`--durations=50` in one verify slot) is recorded nowhere in the repository. The three figures above differ (571 s at `dcb9af49`; 520 s at `dbef390f`; 991 s median pytest on 2026-11-05 at `bc2fe411`). The differences could come from machine load, lock wait or suite growth; no artefact settles it. The bead's notes would hold the 2026-10-28 list.
- **Whether `tests/test_atomic_test_log.py` is in the slow set today.** It is absent from both the 2026-10-28 top-50 and the 2026-11-05 top-30 lists.
- **Whether the cited tests carry a pin in the criterion ledger.** Not checked; `plans/changes/research-swarm/plan.md` was not read.
- **Whether the per-slot production costs are in scope.** The bead says test-only. The profile points at `scripts/`. A change there is a behaviour change, not a test-only change; the maintainer decides it.
- **Overlap with neighbours.** `plans/changes/swarm-test-speed/` (bead `coding-harness-dca4` as well), `plans/changes/slow-test-fixes/` (bead `coding-harness-bxxt.16`) and `plans/changes/test-ci-shared-tree/` (bead `coding-harness-bxxt.12`) reach the same test files, including the same `sleep: 5` finder test. Which change owns which item is not settled in any artefact read here.
- **Related beads not read.** `coding-harness-5tyh` (named as related by the topic) appears in `plans/INDEX.md` only on archived `fail-fast-attempts` rows; `coding-harness-p6mu` (verify slot) and `coding-harness-xay1` (started-worker count) are named in other artefacts. Their texts are unknown; the tracker needs `tools/bd show`, which the runner runs.
- **Worker count.** The started pytest worker count under `-n auto` is not recorded in any retained output (open item on `xay1`).

## Neighbour candidates (for the `neighbours:` header)

Matched by search; the runner adds what its finders propose.
- `plans/changes/swarm-test-speed/research.md` — same bead `dca4`, same files, strongest match; carries the 2026-10-28 baseline and profile.
- `plans/changes/slow-test-fixes/research.md` — same files and same finder sleep; bead `bxxt.16`.
- `plans/changes/test-ci-shared-tree/research.md` — same test suite, orphan-script test; bead `bxxt.12`.
- `docs/research/2026-11-04-verify-duration-baseline.md` — the 2026-11-05 five-run measurement; research note, not a change.
- `plans/changes/archive/2026-11-06-verify-duration/` — archived change for the verify-duration instrumentation.
- `plans/changes/cheap-checks-admission/research.md` — bead `bxxt.13`; the topic names cheap checks before `make verify` as related.
- `plans/changes/research-swarm/plan.md` — named as the criterion-ledger pin source by the swarm research; not read here.

## Which files a change would have to touch (as far as read)

- Unavoidable for any swarm-file speedup: `tests/test_stage2_swarm.py` (fixture, stand-in, sleeps, number of runs per case).
- Likely: `tests/terms_fixtures.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_stage2_research_deep_review.py` (if the fixture changes).
- Other slow-test candidates named by the 2026-11-05 list: `tests/test_pi_contract.py`, `tests/test_stage2_research_catalog.py`, `tests/test_atomic_test_log.py`, `tests/test_bead_render.py`, `tests/test_stage2.py`.
- Only if the pytest call itself changes (duration reporting, sharding, timeouts): `decisions/gates.yaml`, the pin in `tests/test_ci.py`, and the regenerated `.github/workflows/ci.yml`.
- Only if a pinned test name changes: `plans/changes/research-swarm/plan.md` (criterion ledger).
- Only if per-slot production costs (declaration parse, leak-check scope, `TICK`) are in scope: `scripts/stage2_research_run.py`, `scripts/stage2_research_dispatch.py`, `scripts/stage2_availability.py`, `scripts/stage2_research_store.py`. This would go beyond a test-only bounded change and should be named in the interview.

Nothing was designed, recommended, rated or changed in this phase.

## Measurement — 2026-12-07 (orchestrator, step 1 of the maintainer's decision Q-1)

One full run with `--durations=50` on this branch (cut from `origin/main` 122dfd932), 6 xdist workers, detached job `20261207T153800Z-4c5bc4`: 8,440 passed, 4 failed, 17 skipped in 1,890 s wall time. The 50 slowest calls sum to 1,656 s of worker time; 49 of them are in `tests/test_stage2.py`, one in `tests/test_stage2_fail_fast.py`. The four failures are three process-timing tests (bead coding-harness-oag7's family) and `test_the_plans_registry_staleness_check_runs_green_here`; they are not this change's topic.

```text
102.12s call tests/test_stage2.py::test_guard_proof_requires_clean_green_without_the_switch
77.77s call tests/test_stage2.py::test_guard_repairs_write_statuses_and_marks_only_after_complete_proof
57.22s call tests/test_stage2.py::test_repair_prose_alone_still_needs_fixed_lines
54.22s call tests/test_stage2.py::test_guard_proof_uses_attempt_code_and_planted_switch
45.00s call tests/test_stage2.py::test_guard_form_keeps_other_repair_forms_and_environments_strict
41.94s call tests/test_stage2.py::test_a_failed_repair_puts_every_status_back_as_it_stood
34.74s call tests/test_stage2.py::test_guard_switch_must_appear_in_the_named_test
33.44s call tests/test_stage2_fail_fast.py::test_claimed_unwritten_missing_ledger_proof_is_rejected_later
33.32s call tests/test_stage2.py::test_repair_rejects_unknown_claimed_fixes[{id}:
32.99s call tests/test_stage2.py::test_repair_rejects_unknown_claimed_fixes[-
32.86s call tests/test_stage2.py::test_repair_rejects_unknown_claimed_fixes[-
32.68s call tests/test_stage2.py::test_repair_rejects_unknown_finding_shaped_identifiers[L]
32.39s call tests/test_stage2.py::test_repair_marks_no_proof_when_the_named_test_does_not_pass_fixed_code[fail]
32.25s call tests/test_stage2.py::test_repair_rejects_unknown_claimed_fixes[{id}:
32.22s call tests/test_stage2.py::test_repair_refuses_environment_only_red_first_evidence
32.12s call tests/test_stage2.py::test_nonempty_repair_still_requires_answer_proof
31.86s call tests/test_stage2.py::test_repair_rejects_unknown_claimed_fixes[**{id}:**
31.69s call tests/test_stage2.py::test_repair_marks_no_proof_when_the_named_test_does_not_pass_fixed_code[skip]
31.52s call tests/test_stage2.py::test_repair_marks_no_proof_when_the_named_test_does_not_pass_fixed_code[xfail]
31.51s call tests/test_stage2.py::test_each_taken_row_needs_exactly_one_fixed_line[unknown]
31.37s call tests/test_stage2.py::test_repair_rejects_unknown_claimed_fixes[**{id}:**
31.22s call tests/test_stage2.py::test_repair_rejects_unknown_finding_shaped_identifiers[QA]
30.78s call tests/test_stage2.py::test_repair_rejects_unknown_claimed_fixes[-
30.59s call tests/test_stage2.py::test_repair_rejects_unknown_claimed_fixes[**{id}:**
30.53s call tests/test_stage2.py::test_each_taken_row_needs_exactly_one_fixed_line[missing]
29.88s call tests/test_stage2.py::test_repair_scope_uses_pre_attempt_rows
29.88s call tests/test_stage2.py::test_each_taken_row_needs_exactly_one_fixed_line[doubled]
29.72s call tests/test_stage2.py::test_repair_rejects_unknown_finding_shaped_identifiers[F]
29.34s call tests/test_stage2.py::test_repair_scope_refusal_restores_attempt_and_keeps_diagnostic
28.69s call tests/test_stage2.py::test_repair_retry_restores_aliased_and_directory_inputs_without_following
28.65s call tests/test_stage2.py::test_guard_answer_requires_explicit_row_authorisation[empty-reason]
28.28s call tests/test_stage2.py::test_repair_rejects_unknown_claimed_fixes[{id}:
27.57s call tests/test_stage2.py::test_each_repair_attempt_leaves_an_audit_line_the_count_reads
27.34s call tests/test_stage2.py::test_neutralized_whole_lines_survive_quote_cut
27.32s call tests/test_stage2.py::test_guard_answer_requires_explicit_row_authorisation[single-quoted-reason]
27.17s call tests/test_stage2.py::test_guard_answer_requires_explicit_row_authorisation[only-quoted-reasons]
26.50s call tests/test_stage2.py::test_no_work_attempt_is_rejected[repair-time-body-only]
26.35s call tests/test_stage2.py::test_a_red_first_interpreter_that_cannot_start_pytest_fails_the_attempt
25.83s call tests/test_stage2.py::test_guard_answer_requires_explicit_row_authorisation[quoted-reason]
25.70s call tests/test_stage2.py::test_guard_answer_requires_explicit_row_authorisation[double-quoted-reason]
25.46s call tests/test_stage2.py::test_a_failed_repair_writes_no_fixed_status
25.39s call tests/test_stage2.py::test_repair_never_reads_the_glm_key
25.12s call tests/test_stage2.py::test_guard_answer_requires_explicit_row_authorisation[text-row]
25.09s call tests/test_stage2.py::test_guard_source_reads_the_definition_pytest_collected
24.93s call tests/test_stage2.py::test_no_work_attempt_is_rejected[repair-same-bytes]
24.89s call tests/test_stage2.py::test_repair_routes_glm_5_3_then_its_repair_then_sonnet
24.74s call tests/test_stage2.py::test_no_work_attempt_is_rejected[repair-findings-only]
24.66s call tests/test_stage2.py::test_repair_rejects_unknown_loop_id_without_loop_rows
24.66s call tests/test_stage2.py::test_no_work_attempt_is_rejected[repair-no-edit]
24.52s call tests/test_stage2.py::test_guard_answer_requires_explicit_row_authorisation[without-a-reason]
```

## Second measurement — 2026-12-07 (orchestrator): where the time of `tests/test_stage2.py` goes

| What | Result | Job |
|---|---|---|
| Setup against call, whole file, 6 workers | setup 247 s (3.3 %, median 0.11 s per test), call 7,206 s (96.7 %); 2,674 passed in 1,340 s | `59c9f6` |
| One repair case alone, profiled | 4.3 s; 362 child processes, 262 of them git | `repair.prof` (session scratchpad) |
| 24 repair cases at 1, 3 and 6 workers | 46 s, 17 s, 14 s — about 2 to 3.5 s per case | `62fd13` |
| The same cases inside the whole-file run | 20 to 25 s per case, one after another on one worker; 224 tests above 10 s hold 4,528 s (60 %) | `a5512c` |
| Whole file at 3 workers against 6 | 1,432 s against 1,305 s and 1,340 s | `1d3871` |

Reading: the shared `world` fixture is not the cost (3.3 %), so a prepared git template gains little. The file's throughput barely follows the number of workers; the measured candidate is the starting of child processes. In one repair the git calls come from many places — `worktree_tree` (14 calls, 70 git processes), `changed_paths` (17 calls, 51), the proof references (42), the ignore and inventory readers — and `run_gates` starts 35 further processes. No single test-side change removes them: they are the runner's own snapshots and checks, called many times per attempt.

Not measured: why a child process costs about 12 ms alone and about 90 ms inside the whole-file run (the operating system's process start, security scanning or the stand-in tools), and whether the hosted CI machines behave alike.

Consequence: the drafted slice (the three slowest functions, about 237 s of about 7,400 s of call time) cannot shorten verification noticeably, and the bead's limit "test-only speedups" excludes the measured lever, which lies in the runner. Levers outside this bead's limit: running this file only for changes that touch the runner (bead coding-harness-s3kf), splitting the suite across hosted CI machines (bead coding-harness-7so), and fewer child processes per runner call (no bead yet). The choice is the maintainer's.
