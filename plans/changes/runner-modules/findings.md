---
title: "Findings — runner-modules"
category: findings
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-vg9
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — runner-modules

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1481 files, 7078 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0027-runner-module-boundaries.md` +50 -0
> - `plans/changes/runner-modules/design.md` +62 -0
> - `plans/changes/runner-modules/plan.md` +79 -0
> - `plans/changes/runner-modules/spec.md` +103 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 45 characters left out …]
> - `plan.md` does not open with the plan card (For you:, Done when:, Appetite:, Not now:, Pre-mortem:)
> ```

Stage-2 call, 2026-12-08: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1486 files, 7079 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1486 files, 7083 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1486 files, 7088 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:73093da2de94dbbed04f478ebdf70921dcb2288a3bfe86b333c342fd1fce1de5

Spec review commit: 444f8d24a64487f3a59da873f5044f96725920b7

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("externally read names", "external attribute ... reader") | Do tests count as external attribute readers? `monkeypatch.setattr(stage2, ...)` appears 393 times in `tests/test_stage2.py` and about 116 times in 16 other test files. Reading A: tests count, so every patched name must still change the behavior of the moved code. The moved code would then have to call back through the facade, which conflicts with AC4, or keep a copy in `stage2.py`, which conflicts with AC10. Reading B: only non-test readers count, and the patching tests are rewritten. Under A the extraction design is forced. Under B hundreds of tests change form inside each slice. | Opus | in spec | — |
| S-2 | MAJOR | SPEC | base | spec.md, AC1 (Refuted by) | The spec names neither the externally read names nor their readers, so the AC1 check has no defined set to run. At the head the readers include `pr_sync.py:204`, which reads `RUNNER_HELD` by AST; `run_report.py:201,327`, which uses `stage2.Refused` and `stage2.VERBS`; and `research_census.py`, `research_capture.py:1003` and `stage2_runs.py:51`, which import `stage2`. `decisions.md#Q-7` (H-76, H-77) gave the spec author the job of reading the code at the head and stating these facts. The implementer would have to discover the set alone, and a reader they miss can never turn AC1 red. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, Terms "Core"; AC3 ("exchanges plain data") | What counts as "plain data"? Reading A: only JSON-representable values; a core returns a refusal as a value and receives no callables. That gives a contract another language can implement. Reading B: any Python value, including dataclasses with methods, injected callables such as a git runner, and raised `Refused`/`AdmissionRefused` (defined at `stage2.py:734,2225`). That lets a core drive effects through callbacks, and its contract only works in Python. The spec also does not say where the exception family lives. A core cannot import it from `stage2` (AC4), and `run_report.py` reads it as `stage2.Refused`. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | base | spec.md, Terms; AC3; AC5 | The spec does not say whether a shell may sit in a new module next to its core. `decisions.md#Q-2` allows "a thin shell around a core". The spec also gives no way to tell core code from shell code (own file, naming rule or list). Without that, AC3 cannot go red, because any function that reads a file or starts a process can be declared a shell. AC5's "a core test starts a process" cannot separate core tests from shell tests. The only check `decisions.md#Q-2` names is the architecture test, and it covers only AC4's rule (imports, passing the runner, cycles). AC3 has no stated check. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC12 | AC12 is red at the head, and the spec does not say which rule changes. `targeted_selection` (`stage2.py:9939`) follows reverse import chains from touched code and runs every reached test file whole. `stage2.py:10025` turns any selection that includes `tests/test_stage2.py` into the full fallback. A new module that `stage2.py` imports is reached from `test_stage2.py`, so an edit to it forces the full check. The implementer has to choose the coverage boundary alone: cut the chain at the facade, drop `test_stage2.py` when the module has its own tests, or run `test_stage2.py` under the targeted check. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md, AC6 | The differential check is not defined. Missing: which commands are "representative" and who fixes the set; the fixture state (most verbs start models or change git state); how run ids, timestamps, durations and absolute paths are normalized; and whether "output" means stdout and stderr only or also written files (findings, loop records, checkpoints). AC6 then cannot fail in a useful way. A set that avoids the moved code, such as `--help`, passes every slice. Literal equality on output that contains timestamps fails every slice. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("comparable", "slowdown") | Reading A: any after-time above the before-time is a slowdown. A slice that leaves speed unchanged would then report a finding about half the time, because a 35-minute `make verify` varies from run to run. Reading B: only a slowdown beyond a noise margin counts, but the spec gives no margin. The spec also leaves open what makes two runs "comparable" (machine, load, admission queue), and what severity the finding gets, so whether it holds the slice is unknown. | Opus | in spec | — |
| S-8 | MAJOR | SPEC | base | spec.md, AC9 | The condition "When candidate side-effect-free cores are profiled" means that if profiling never runs, nothing can refute AC9. Yet `decisions.md#Q-8` makes the recorded measurement a deliverable of this change. Also undefined: the candidate set (`decisions.md#Q-6` names three as examples); which functions make up each candidate before any extraction; the cost metric (self or cumulative time, wall or CPU time); which test run is measured (`make verify` or `test_stage2.py`); and where the result is recorded. Different choices pick a different "most expensive" core for bead `coding-harness-yv9i.5`. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | base | spec.md, AC10 | Reading A: "one implementation" excludes only a second language (Python and Rust). The non-goals already exclude Rust, so AC10 cannot go red in this change. Reading B: any second copy of a core's logic counts, including a copy left in `stage2.py` next to the extracted module, for example to keep monkeypatch targets (S-1) or AST readers working. The Refuted-by line covers only reading A. | Opus | in spec | — |
| S-10 | [AMBIGUITY] | SPEC | base | spec.md, AC11 ("When the kit carries the runner", "as mechanism") | At the head, `scripts/kit/manifest.yaml:413` puts `scripts/` under a catch-all with `rolle: bestand` and has no entry for `scripts/stage2.py`. Reading A: the kit does not carry the runner yet, so this change does nothing and AC11 cannot go red. Reading B: each slice now adds a `rolle: mechanismus` entry for its module, while `stage2.py` stays `bestand`. A kit update would then refresh the modules but leave a receiver's older facade in place. The Refuted-by line checks only that the modules are present, not their role. | Opus | in spec | — |
| S-11 | MAJOR | SPEC | base | spec.md, Acceptance criteria (all); Definition of Done (final pull request) | The spec states no end state. Every criterion is a per-slice conditional ("When a module is extracted", "When a slice is checked"), so a change that ships zero or one slice and closes bead `coding-harness-vg9` passes them all. The spec does not say which modules or slices this change includes, what `stage2.py` must look like at the end (`decisions.md#Q-2`: a thin facade), or which pull request is the "final" one. `decisions.md#Q-7` (H-30) leaves the slice count to `design.md`, but no criterion ties completion to that graph. | Opus | in spec | — |
| S-12 | [AMBIGUITY] | SPEC | base | spec.md, Problem bullet 3; AC4 ("new modules") | Problem bullet 3 names existing modules that receive the runner, and `decisions.md#Q-2` says they keep doing so "until their own slice". Reading A: `stage2_session`, `stage2_swarm` and `stage2_availability` get their own slices in this change, and `stage2_runs.py:51` stops importing `stage2`. Reading B: they stay as they are, and AC4 binds only newly created modules. Reading A also touches availability code that the non-goals protect. The two readings produce different scopes. | Opus | in spec | — |
| S-13 | MAJOR | SPEC | base | spec.md, front matter adr_files; Definition of Done bullet 2; Open decisions | The spec fixes "ADR 0027" (`docs/adr/0027-runner-module-boundaries.md`). `decisions.md#Q-1` assigns 0027 to the model registry and asks for the next free number at merge. AC8 requires the registry to merge first, so the numbers will certainly collide. The spec also does not say which pull request carries the ADR and the architecture test (the first slice, a separate decision pull request, or each slice: "move with the relevant code"). Nor does it say what "before this change can proceed" in Open decisions holds back. | Opus | in spec | — |
| S-14 | [AMBIGUITY] | SPEC | base | spec.md, AC8 | AC8 says both "implementation may start" (only after both registry slices merge) and "the first extraction does not start" before that. Reading A: all phase-4 work waits, including the AC9 measurement and the AC4 architecture test. Reading B: only extraction waits, so measuring and the architecture test may start now. Under B the costs are measured on code that model-registry-routes is about to rewrite across "nearly every call path" (`decisions.md#Q-4`). | Opus | in spec | — |
| S-15 | [AMBIGUITY] | SPEC | base | spec.md, AC5 | Reading A: the module's own test file only adds new direct core tests. The existing `test_stage2.py` cases for the moved logic stay where they are, so verify gets no faster and every edit still reaches `test_stage2.py` (S-5). Reading B: the tests for the moved logic leave `test_stage2.py` and are rewritten as data tests (`decisions.md#Q-3`: "moved out of tests/test_stage2.py"). AC5's Refuted-by line is met under both, but only B serves the speed goal. | Opus | in spec | — |
| S-16 | MINOR | SPEC | base | spec.md, AC2 (Refuted by) | The Refuted-by line names only a bypassed leak check and changed rollback. Admission, snapshots and checkpoints, which the criterion also protects, have no refuting case. The spec also names no check that would detect any of the five (existing tests, the AC6 differential, or something else). | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1486 files, 7097 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0028-runner-data-cores.md` +50 -0
> - `plans/changes/runner-modules/design.md` +9 -1
> - `plans/changes/runner-modules/findings.md` +16 -16
> - `plans/changes/runner-modules/plan.md` +30 -23
> - `plans/changes/runner-modules/spec.md` +33 -20
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-runner-module-boundaries.md`, `docs/adr/0028-runner-data-cores.md`
> ```

Stage-2 call, 2026-12-08: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1487 files, 7099 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1486 files, 7100 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:8bcd2dc0b093242b11a067961c56f826162842ef652d38a0502369e672d42e6e

Spec review commit: 25d3e8e385dfe9f7ec0c8fb21968fe19c89fbb1c

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-17 | MAJOR | SPEC | base | spec.md, AC1; paragraph "External readers at commit 013062059" | The list of external readers names only files that import `stage2` or parse it as an AST. It leaves out modules that read names from the runner object passed to them. `scripts/stage2_research_run.py` says it is given the runner as `runner` (lines 3 and 669) and reads `today`, `write_atomic`, `stamp_updated`, `Refused`, `CallFailed`, `scrub`, `preflight`, `foreign_env`, `PI_WRAPPER`, `PI_TOOLS`, `READ_REQUEST`, `publish_research` and more from it. `scripts/stage2_session.py` and `scripts/stage2_availability.py` also read dozens of names from the runner they receive. The non-goals forbid changing `stage2_session` and `stage2_availability` in this change, so every name they read has to stay on the facade. Searching the head for imports does not find these readers. A slice could therefore move `write_atomic` or `today` without leaving the name on the facade and break the research or session path, while a check built on the list stays green. The spec does not say whether readers that receive the runner as a parameter count as external readers. It also does not say where the "head search" records its updated list. | Opus | in spec | — |
| S-18 | [AMBIGUITY] | SPEC | base | spec.md, AC13 ("one extracted core"); AC9; Open decisions (tie-break) | The spec does not say which core this change extracts. Reading A: the most expensive candidate from the measurement, so that bead `coding-harness-yv9i.5` can replace it; the tie-break in Open decisions points this way. Under A the core cannot be chosen until profiling runs after both registry slices merge (AC8). Reading B: any core that the module graph in `design.md` names, whatever the measurement shows. Under A, a win by the leak check means cutting into `scripts/leakcheck.py`. That file is not runner code. It is listed in `SHARED_INFRASTRUCTURE` (`stage2.py:7317`), falls under the protected privacy checks and is tested in `tests/test_leakcheck.py`. AC5 ("leave `tests/test_stage2.py`") and AC12 ("stops its reverse import chain at `scripts/stage2.py`") would not apply. A new `leakcheck_core.py` would also no longer force the full check when edited. | Opus | in spec | — |
| S-19 | [AMBIGUITY] | SPEC | base | spec.md, AC9 ("cumulative wall time ... each with its head-commit function list") | The spec does not say what each candidate's function list contains. Reading A: the existing code paths whole, including their I/O. For the leak check that means `leakcheck.check` scanning the tree and the history. For test selection it means `targeted_selection` (`stage2.py:9939`) with `changed_paths`, git snapshots and `touch_map`. Reading B: only the side-effect-free computation inside those paths, which matches `decisions.md#Q-6` ("which side-effect-free cores cost the most time"). "Findings reader" also has two possible meanings. One is `scripts/findings_reader.py`, which `stage2.py` does not import, so its share of `tests/test_stage2.py` is incidental. The other is the runner's own row code (`split_row` at `stage2.py:1289`, `render_table` at line 1571). Under A, time spent in subprocesses and git decides the ranking, and that time would not be inside any core. Under B, the implementer has to draw the boundary through functions that are not yet separated. The different choices can name different most expensive candidates for the Rust follow-up. | Opus | in spec | — |
| S-20 | [AMBIGUITY] | SPEC | base | spec.md, AC10 ("A second copy of extracted logic remains") | Copies of the runner's row logic already exist outside `stage2.py`. `scripts/findings_reader.py` copies the writer's row shapes on purpose; its docstring says this is "so a consumer can read without importing the runner" and that "a test pins the mirror", and it has its own `split_row` at line 324. `scripts/enqueue_pr.py:551` has another `split_row`. Reading A: only a copy left in `stage2.py` or in the new modules counts, and these existing copies stay. Reading B: any copy counts. A slice that extracts the row reader would then have to move `findings_reader.py` and `enqueue_pr.py` onto the core and drop their pinning tests, which widens the slice into modules that travel with the kit. The refutation of AC10 fits both readings. | Opus | in spec | — |
| S-21 | [AMBIGUITY] | SPEC | base | spec.md, AC5 ("tests of its moved logic", "a moved-logic case remains") | Reading A: only test cases that target the moved functions directly, by calling or patching them, must leave `tests/test_stage2.py`. Reading B: every case that exercises the moved logic must leave, including end-to-end runner cases that pass through it. Under B, any end-to-end case kept in `tests/test_stage2.py` refutes AC5. That contradicts `decisions.md#Q-3` ("the facade keeps the end-to-end cases it needs") and the command checks under fixtures in AC14. Under A, the end-to-end cases stay and still reach the moved code, so `make verify` gets less of the speed-up. | Opus | in spec | — |
| S-22 | MAJOR | SPEC | base | spec.md, AC14; Definition of Done bullet 1 ("differential ... evidence recorded at its commits") | AC14 brings back the check that compares runner command output before and after a slice. Round 1 (S-6) replaced that check with the data corpus because it was undefined, and AC14 leaves the same gaps. Nothing says who fixes the set of "representative" commands, or how the set is shown to exercise the moved logic. "Controlled fixtures" are not defined. "Normalized output" does not say what is normalized (run ids, dates, absolute paths, durations), and it is unclear whether files the runner writes count as output. Nothing says where the evidence is "recorded at its commits". A command set that misses the moved code, or a normalization that hides the difference, passes every slice. As written, AC14 cannot go red in a way anyone can check. | Opus | in spec | — |
| S-23 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("Any slowdown is a finding; more than 5% slowdown is MINOR") | The spec does not say what a slowdown between 0 and 5 percent is. Reading A: it is a finding, but the spec gives it no severity, and a finding row needs BLOCKER, MAJOR or MINOR. Reading B: it is no finding, because 5 percent is the noise margin settled in round 1 (`decisions.md`, S-7: "only a slowdown beyond a noise margin counts"). Under A, about half of the slices that do not change speed would carry a finding, because a 35-minute `make verify` varies from run to run. Under B, the sentence "Any slowdown is a finding" is false. | Opus | in spec | — |
| S-24 | [AMBIGUITY] | SPEC | base | spec.md, Terms ("Core", "sibling shell"); AC4 ("receives the runner", "a passed runner object") | The spec does not say whether a shell (a new module that is not a core) may receive functions or other objects of the runner, such as a git helper, `today` or `write_atomic`. Reading A: yes. AC4 forbids only importing `stage2` and passing the module itself, so the facade hands its helpers to the shell as arguments. Reading B: no. `decisions.md#Q-2` says a new module takes plain data only and "never the runner module or an object of it". Every helper a shell needs would then move out of `stage2.py` into a new module in the same slice. Under A the shell stays tied to the Python runner. Under B every slice also has to extract the helper layer under it. | Opus | in spec | — |
| S-25 | MAJOR | SPEC | base | spec.md, AC3 (Refuted by); Terms "Core" ("receives no callables and returns refusals as values") | The refutation covers only receiving the runner, reading a file, launching a process and reading the clock. It has no refuting case for the parts that make a core replaceable. A core that takes a callable parameter, returns a value JSON cannot represent (a set, a tuple, a `Path`, a dataclass), or raises `Refused` instead of returning the refusal passes AC3. AC6 checks only the recorded corpus inputs. It cannot catch a callable parameter that defaults to `None`, or a non-JSON input that the shell passes in. Network and git access, both named in the criterion, are also missing from the refutation. | Opus | in spec | — |
| S-26 | [AMBIGUITY] | SPEC | base | spec.md, AC12 ("a touched extracted module has its own test file") | Round 1 (`decisions.md`, S-5) applies the cut to "a touched module that has its own test file". AC12 says "extracted module". Reading A: any module with its own test file. `stage2_free.py` and `stage2_go.py` are imported by `stage2.py` (lines 211–212) and have `tests/test_stage2_free.py` and `tests/test_stage2_go_access.py`. Under A, editing them would stop forcing the full check in this change, which relaxes the fallback more widely than the "slice by slice" in `decisions.md#Q-1`. Reading B: only modules this change extracts. The selector would then need a marker that tells extracted modules from existing ones, such as a list, the `*_core.py` name or the manifest, and the spec names none. Neither reading says whether the sibling shell counts when it has no test file of its own. | Opus | in spec | — |
| S-27 | [AMBIGUITY] | SPEC | base | spec.md, AC11 ("When a slice creates files, the kit manifest lists each as `mechanismus`") | Reading A: only the new modules under `scripts/` get the role `mechanismus` (`decisions.md#Q-5`: "the modules travel with the runner"). Reading B: every created file does, including the ADR, the architecture test, the core test file and the golden corpus. Under B the ADR leaves the `docs/` catch-all with role `bestand` (`scripts/kit/manifest.yaml:410`). The architecture test would also travel into the kit probe copy. There `scripts/stage2.py` stays home, because it falls under the `scripts/` catch-all with role `bestand`. A test that reads the facade's call sites to find a passed runner cannot pass in that copy. | Opus | in spec | — |
| S-28 | MAJOR | SPEC | base | spec.md, AC6 ("captured from existing tests at the base commit") | At the base commit, none of the three candidates has a pure function boundary where a corpus could be captured. `targeted_selection` reads git and `touch_map` snapshots. Even its inner `_linked_tests` (`stage2.py:9906`) takes a `Path` and calls `is_file()`. `leakcheck.check` takes the root and scans the tree and the history. The inputs of these functions are paths, environments and repository state, not the JSON inputs a core would take. The spec does not say how the corpus is captured in that case. There are three options: instrument an internal point the base commit does not expose; refactor in place first, so that the corpus no longer comes from the base commit and is produced by the very change it should check; or write the inputs by hand. Each gives a different corpus, and under the last two AC6 passes by construction. | Opus | in spec | — |

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1486 files, 7114 commits, 12 rules.

Stage-2 call, 2026-12-09: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1486 files, 7116 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-09

Spec fingerprint: sha256:59f039cc86f3c7089c287019572d452085b49a8024b3516f5f389a802b002d2f

Spec review commit: a9cfd6dbfa2021547134f009232fbfc535551eac

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-29 | MAJOR | SPEC | base | spec.md, Terms ("Shared effect helpers ... live in one module"); AC1; AC2; paragraph "Tests are not external readers; patches move with their targets" | The spec does not say how a helper that moves into the shared effect module stays one patch point while it must stay readable on the facade. `stage2_session.py`, `stage2_availability.py` and `stage2_research_run.py`, which this change may not alter, read `today`, `write_atomic`, `stamp_updated`, `launch` and `foreign_env` through the runner object at call time. Tests outside `tests/test_stage2.py` patch exactly those names on `stage2` (`test_stage2_research_deep_review.py:297,953`, `test_stage2_session.py:819`, `test_stage2_availability.py:147`). Checkpoint and end-to-end cases inside it patch `changed_paths` (`test_stage2.py:7685,27226,35322`). If the facade keeps an import-time alias, a patch moved to the new module ("patches move with their targets") no longer reaches what the unchanged modules read through `runner`. If the patch stays on `stage2`, it no longer reaches the shells and the facade code that call the new module. Either way one clock, launch or git seam becomes two. A test that froze the date or stubbed git for a whole run then sees a mix, or silently reaches the real clock, process or git. The protected-behaviour tests named for AC2 lose their stubs without going red. `decisions.md#Q-2` requires that "registries and the clock seam move as one unit", but the spec does not carry this. It also does not say whether the facade aliases or delegates at call time, or which name is the one patch point. | Opus | in spec | — |
| S-30 | [AMBIGUITY] | SPEC | base | spec.md, AC12 ("has its own test file"; "a shell without its own test does not qualify") | Reading A: a module has its own test file only when a test file is named for it, e.g. `tests/test_<stem>.py`. The selector would need a naming rule it does not have today. Reading B: its own test file is any test module the touch map links to it directly. `touch_map.links` makes a `tests` edge to every file a test imports or names (`touch_map.py:597`), and `_linked_tests` (`stage2.py:9921`) counts that edge. Under B, a shell qualifies as soon as the architecture or compatibility test imports or names it to check it. The clause "a shell without its own test does not qualify" then can never go red. Under A, a shell checked only by the architecture test keeps forcing the fallback. | Opus | in spec | — |
| S-31 | [AMBIGUITY] | SPEC | base | spec.md, AC12 ("stops its reverse import chain at `scripts/stage2.py`") | For every importer the walk reaches, `_linked_tests` (`stage2.py:9924-9934`) collects the test files linked to that importer directly. Reading A: `scripts/stage2.py` is a hard stop. Its own linked tests are not collected and its importers are not walked, so an edit to the core runs only the tests linked to the core and its shell. Reading B: `scripts/stage2.py` is still reached, and every test file linked to it is collected except `tests/test_stage2.py`. Under B an edit to the core runs `tests/test_stage2_session.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_fail_fast.py` and every other test that imports `stage2`. The two readings select very different test sets for the same edit, and the refutation "an extracted slice still forces the fallback" is met under both. | Opus | in spec | — |
| S-32 | [AMBIGUITY] | SPEC | base | spec.md, AC12; Terms ("Shared effect helpers ... live in one module") | The spec does not say whether the shared effect module and the shared exception module follow AC12's relaxed route like any created module, or join `SHARED_INFRASTRUCTURE` (`stage2.py:7310`, beside `verify_run.py` and `touch_map.py`). The effect module holds the git calls, the clock and the atomic write under checkpoints and rollback. Reading A: with a test of their own they leave the fallback. An edit to the atomic write or a git helper then runs only that module's tests, although the same code in `scripts/stage2.py` forced the full check. Under A, AC12 also cannot be met for the effect module. The end-to-end cases that stay in `tests/test_stage2.py` patch these helpers (e.g. `changed_paths` at `test_stage2.py:7685`). Once those patches move with their targets, `tests/test_stage2.py` links to the effect module directly, and the chain cut cannot keep the fallback away. Reading B: both modules keep the full fallback, and "a remaining runner edit skips it" must name them. | Opus | in spec | — |
| S-33 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("captured from existing tests after drawing a pure boundary"; "the pre-move boundary was not checked by the existing suite") | Reading A: the boundary commit changes no existing test. The pure function is new, and the old functions keep their signatures and patch points and call it, so the unmodified suite checks the boundary. Some boundaries then need wrappers. For example, `_linked_tests(edges, root)` calls `is_file()` (`stage2.py:9921`), so its pure form needs another signature. Reading B: the boundary commit may adapt existing tests whose direct calls or patches the new boundary breaks. The suite that is green at that commit, and from which the corpus is captured, is then partly rewritten by the commit it is meant to check. Under B, the refutation clause "not checked by the existing suite" can never be told apart from a pass. | Opus | in spec | — |
| S-34 | MINOR | SPEC | base | spec.md, AC6 (corpus) | The spec does not say which calls go into the corpus. It could be every call the full existing suite makes, deduplicated, or only calls from chosen tests. The refutation names only a missing corpus and a mismatch, so a corpus of one recorded call meets AC6. Since S-22 dropped the command differential, the corpus is the only differential check left. | Opus | in spec | — |
| S-35 | MINOR | SPEC | base | spec.md, AC3 (Refuted by); Terms "Core" ("deterministic computation") | The list of forbidden effects is closed: files, processes, network, git, clock. It leaves out environment variables (`os.environ`), randomness and mutable state in the module or the process. A core that reads `os.environ` passes AC3, and passes the architecture test of `decisions.md` S-4, which forbids only `os` process and file calls. Yet such a core is not deterministic over its inputs, as the Terms require, and the runner reads its environment in many places. | Opus | in spec | — |
| S-36 | MINOR | SPEC | base | spec.md, AC9 ("cumulative wall time ... functions or line ranges ... excluding surrounding I/O") | The spec names no measuring instrument and does not say how a line range gets a cumulative time. A function profiler gives no time for a line range. A deterministic profiler such as cProfile inflates code with many calls, such as row parsing, against code with few calls. The instrument chosen can therefore reverse the order of the two candidates inside `scripts/stage2.py`, which picks the first core and the Rust target. The refutation cannot detect a ranking that depends on the instrument. | Opus | in spec | — |

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1486 files, 7142 commits, 12 rules.

Stage-2 call, 2026-12-11: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1602 files, 7638 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/runner-modules/spec.md` +35 -8
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 20 characters left out …]
> - Runner targeted checks: gate `criterion-ledger` (block) exited 1
> plans/changes/runner-modules/plan.md: criterion 14 has no entry in the ledger — hold it by a test, a not-yet-written or a not-a-test entry
> plans/changes/runner-modules/plan.md: criterion 15 has no entry in the ledger — hold it by a test, a not-yet-written or a not-a-test entry
> plans/changes/runner-modules/plan.md: criterion 16 has no entry in the ledger — hold it by a test, a not-yet-written or a not-a-test entry
> plans/changes/runner-modules/plan.md: criterion 17 has no entry in the ledger — hold it by a test, a not-yet-written or a not-a-test entry
> plans/changes/runner-modules/plan.md: criterion 18 has no entry in the ledger — hold it by a test, a not-yet-written or a not-a-test entry
> plans/changes/runner-modules/plan.md: criterion 19 has no entry in the ledger — hold it by a test, a not-yet-written or a not-a-test entry
>
> Standard error, last lines:
> criterion-ledger: 6 findings in 1 plan
> ```

Stage-2 call, 2026-12-11: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1602 files, 7638 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/adr/0031-runner-module-boundaries.md` +50 -0
> - `plans/changes/runner-modules/design.md` +9 -3
> - `plans/changes/runner-modules/plan.md` +31 -26
> - `plans/changes/runner-modules/spec.md` +2 -2
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: not completed; gates none; not the full `make verify`; a fresh full `make verify` is still required before phase 6
> - the attempt left more than one new ADR file: `docs/adr/0027-runner-module-boundaries.md`, `docs/adr/0031-runner-module-boundaries.md`
> ```

Stage-2 call, 2026-12-11: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1601 files, 7647 commits, 12 rules.

Stage-2 call, 2026-12-11: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1602 files, 7674 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-11

Spec fingerprint: sha256:95a7627a25897d1d8a43529b5f59b5d5315576cbd27db2df9a07988fc142aaa6

Spec review commit: f7c0c8119a8204a519e51041cd71d27662e27617

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-37 | MAJOR | SPEC | base | spec.md criteria 14–15, Terms | Stage 1 has no rule for keeping test patches working on moved code. At this head, `tests/test_stage2.py` patches names on `stage2` at 496 sites (`patch.object(stage2, …)`, `setattr(stage2, …)`, `patch("stage2.…")`). A function moved with an unchanged body looks up its helpers in its new module's globals, so a test that patches the facade name no longer reaches it. Stage 1 still requires unchanged test files and unchanged bodies (14, 15) and a green full check (15). The rule that the shared effect module is the one patch point (Terms, criterion 1) covers only stage 2. The implementer must therefore choose a mechanism the spec does not name: move only code that no test patches through, call through `stage2` (changed bodies plus an import cycle), or retarget the patches (changed tests). | Opus | open | — |
| S-38 | MAJOR | SPEC | base | spec.md criteria 11, 14–15 | A new stage-1 module cannot pass both script-inventory checks in `tests/test_ci.py`. `test_every_script_has_a_caller_or_a_declared_reason` needs `scripts/<name>` in `ci.yml` or `verify_all.sh`, or an `OHNE_AUFRUFER` entry; every existing `stage2_*.py` has such an entry. `test_every_script_has_a_test_or_a_declared_reason` needs a test file that imports the module, or an `OHNE_TEST` entry (that list is empty and capped at 3). Q-25 (H-50) forbids new exemptions and asks for each new module to be named by a test file. Criteria 14–15 require unchanged existing test files and a green full check. The spec does not say how a stage-1 module meets the caller check, which a test file does not satisfy. It also does not say whether a stage-1 slice may add a new test file and still count as having "unchanged tests" for the watch session's enqueue rule. As written, every stage-1 slice is either red or adds a forbidden exemption. | Opus | open | — |
| S-39 | [AMBIGUITY] | SPEC | base | spec.md criteria 4, 13, 8 | Criterion 4 binds only stage-2 cores and shells, but criterion 13's architecture test ships before any stage-1 move. Reading A: from the decision pull request on, the test applies Q-2's rule (no import of `stage2`, no runner, an acyclic graph) to every created module. Stage-1 modules must then move in dependency order without reaching back into the facade, and the first module under criterion 8 must also be a leaf. Reading B: a stage-1 module may import `stage2` (a cycle through the facade's re-export) or take the runner as a parameter, and the rule starts with stage-2 cores. The two readings give different module code, a different allowed first module and a different architecture test. | Opus | open | — |
| S-40 | [AMBIGUITY] | SPEC | base | spec.md criteria 12, 16 | It is unclear when stage 2 starts and which modules criterion 12 covers. Criterion 12 lets any touched module this change creates that has a `tests/test_<module stem>.py` stop the import walk at the facade. Criterion 16 keeps the full check while stage 1 moves code. Reading A: stage 2 begins only after the last stage-1 slice, and only cores and shells whose cases moved under criterion 5 qualify. Reading B: stages run per module, so the relaxation is live while other moves continue. It then also covers a stage-1 module that has such a file (for example one added for the inventory check) while its behaviour tests still sit in `tests/test_stage2.py`; an edit to that module then skips those tests. Under B, criterion 16's "runner change" also needs a definition. | Opus | open | — |
| S-41 | MAJOR | SPEC | base | spec.md criterion 15 | The function-body comparison cannot go red for a change outside a function body. Examples: a moved module-level constant (such as a timeout), a class attribute, a decorator, a default argument, module-level statements that move with the code (Q-16, H-9), or lines a slice adds to the facade beyond re-exports. A slice with such a change still shows unchanged tests, a green full check and equal bodies, and the watch session may enqueue it. The spec also leaves open what "same body" means (source text or AST, with or without docstrings) and how a function is matched across files. | Opus | open | — |
| S-42 | MAJOR | SPEC | base | spec.md criteria 17, 14 | Criterion 17 goes red only when the diagram or a field is missing. Nothing requires the table to assign every top-level definition of `scripts/stage2.py`, at a named commit, to exactly one boundary or to the facade, and the line counts name no commit. A map drawn by section headings that puts functions in the wrong module therefore passes; Q-27 records exactly this error at "Triage". Criterion 14's "one responsibility" then has nothing to check against: a slice that moves a function the map leaves unassigned, or assigns elsewhere, cannot be refuted. | Opus | open | — |
| S-43 | MAJOR | SPEC | base | spec.md criterion 1, external-reader inventory | The inventory leaves out `scripts/stage2_review_lenses.py`. That file reads `stage2._git_output`, `resolve_finding_rows`, `_decision_row`, `focused_report`, `record_defect_group`, `record_mechanism_link`, `record_phase6_exception` and `Refused` through the module name, not through a runner object, and the findings row logic it reads is a criterion-9 candidate. The compatibility test is defined as resolving "every attribute read through the runner object". Reading A: the test checks the listed names plus `runner`/`self.runner` reads. Then criterion 1 can never go red for a `stage2.X` reader outside the list, whether this one or one another lane adds while slices merge (Q-4). Reading B: the test scans every non-test script at test time and fails on any unresolved read. The spec does not carry round-1 detail S-2's rule that the test "fails when a reader outside the list appears". | Opus | open | — |
| S-44 | [AMBIGUITY] | SPEC | base | spec.md criterion 9 | Criterion 9 belongs to stage 2, which follows the stage-1 moves. By then the findings row logic and the test selection (`targeted_selection`, now in `scripts/stage2.py`) may sit in stage-1 modules. Reading A: "inside `scripts/stage2.py`" means that file at the measuring head. A candidate already moved in stage 1 is then ineligible, and possibly no candidate is left to become the first core. Reading B: it means the runner's code, stage-1 modules included. The spec also does not say whether the measurement runs before or after the stage-1 slices, which changes the head commit and the function locations it records. | Opus | open | — |
| S-45 | [AMBIGUITY] | SPEC | base | spec.md criterion 9 | It is unclear what the leak-check candidate measures. The runner imports `scripts/leakcheck.py` and runs it in-process (`scripts/stage2.py` line 212), so the leak check's computation lives in that separate file, which the criterion excludes from the choice. Reading A: the profile measures `leakcheck.py`'s pure part and records it, possibly as the "most expensive candidate", while the first core is a different, cheaper one. Reading B: it measures only the runner-side leak-check code in `scripts/stage2.py`, which may hold little or no pure computation. The refutation's "highest-cost candidate" does not say whether it means overall or inside the runner file, so the same design passes under one reading and fails under the other. | Opus | open | — |
| S-46 | MAJOR | SPEC | base | spec.md criteria 5, 12 | Criterion 5 moves only cases that call or patch the core's moved functions, and moves them into a test file that imports only cores. Nothing says where cases go that call or patch functions moved to the sibling shell, the shared effect module or the exception module. Those cases need git or processes, so they cannot become core tests, and it is not said whether they stay in `tests/test_stage2.py`. Criterion 12 lets a shell qualify only with its own test file, but the spec leaves that file's content, its git use and when it is created to the implementer. | Opus | open | — |
| S-47 | [AMBIGUITY] | SPEC | base | spec.md criterion 5 | A case that runs the runner end to end and patches a moved core function matches two rules at once: cases that "call or patch its moved functions leave `tests/test_stage2.py` and become direct data tests", and "End-to-end runner cases remain". Reading A: the case leaves and is rewritten as a data test, losing its end-to-end path. Reading B: the case stays, with its patch retargeted to the core. The readings move different cases and refute criterion 5 in different situations. | Opus | open | — |
| S-48 | MAJOR | SPEC | base | spec.md criteria 4, 10, 11, 12, 13, 19 | Criteria 4, 10, 11, 12 and 19 bind "new modules" or "modules this change creates", and the architecture test ships before any such module exists (criterion 13). Only cores have a naming rule (`*_core.py`). Stage-1 modules, shells, the effect module and the exception module have none. Meanwhile `scripts/` already holds many `stage2_*.py` files that criterion 4 and the non-goals exempt. How the guard recognizes a created module is left to invention: a list kept in the test, a name pattern, the kit manifest or git history. With it goes what the checks cover: a module the guard does not recognize escapes all five criteria. | Opus | open | — |
| S-49 | [AMBIGUITY] | SPEC | base | spec.md criterion 19 | "Reports modules exceeding 2,000 lines" has two readings. Reading A: a failing check that holds a slice whose module exceeds 2,000 lines (Q-11 says "limit 2,000"). Reading B: an informational report that lets the slice merge. The spec also does not say which lines count (whether blank lines and comments are included) or whether the check binds stage 1, stage 2 or both. | Opus | open | — |
| S-50 | MAJOR | SPEC | base | spec.md criterion 3 | The refutation names the architecture test's mechanical checks only for `os.environ`, imports of `random`/`secrets`, and module-level assignments. For file, process, network, git and clock access it describes the forbidden behaviour but not what the test rejects. Round-1 detail S-4 listed `subprocess`, `socket`, `shutil`, `os` calls, `open`, path reads and writes, the git helpers and the facade. But the spec's Open decisions cite only S-17 to S-28, and some round-1 details (S-13, S-14) are superseded, so it is open whether S-4 still binds. Whether `pathlib`, `time`, `datetime.date.today`, `os.getenv`, `uuid` or `urllib` are rejected is left to invention. As specified, a core that calls `datetime.date.today()` or `os.getenv` passes the test. | Opus | open | — |
| S-51 | [AMBIGUITY] | SPEC | base | spec.md criterion 3 | "Public core parameters and returns use only JSON types" has two readings. Reading A: each annotation must be one of the seven bare names, so `list[str]`, `dict[str, int]`, `str \| None` and TypedDicts fail the test. Reading B: generics, unions and TypedDicts built only from those types pass. Also open: `tuple`, which a JSON round trip turns into a list so corpus equality fails, and `typing.Any`, which would let anything through. The readings give different core signatures and a different architecture test. | Opus | open | — |
| S-52 | [AMBIGUITY] | SPEC | base | spec.md criterion 3 | "Depends on mutable module or process state" has two readings. Reading A: any module-level mutable object, such as a dict or list lookup table, counts, so core constants must be immutable. Reading B: only mutation counts, and read-only module dicts are allowed. Separately, the test as specified rejects only "assignments to module-level names after import". `_CACHE[key] = value`, `.append()` or `functools.lru_cache` on a module-level object assign no name, so a core with a mutating cache passes the test even though the refutation forbids it. | Opus | open | — |
| S-53 | MAJOR | SPEC | base | spec.md Definition of Done, Terms "Slice" | The spec does not say what this change's phase 4 delivers. It could be the decision pull request only, the decision pull request plus every stage-1 slice, or also the first stage-2 core. Round-1 detail S-11 (end state: ADR, architecture test, measurement and first core extracted; later slices as child beads with their own change folders) is not carried into the spec. The Definition of Done only says the parent bead closes "after the last later slice, not this first pull request". Which criteria this change's phase 6 checks (criteria 3–7, 9–10 and 12 bind stage 2) and what the plan must cover depend on the answer. | Opus | open | — |
| S-54 | [AMBIGUITY] | SPEC | base | spec.md Definition of Done | "Each slice's differential and timing evidence recorded at its commits" has two readings. Reading A: every slice, stage 1 included, records a corpus differential and `make verify` timings. Reading B: only stage-2 slices, as criteria 6 and 7 and Q-25 (H-48) assign them. Under A, a stage-1 pure move needs a corpus it cannot have, because it draws no pure boundary, so the slice is held. | Opus | open | — |
| S-55 | [AMBIGUITY] | SPEC | base | spec.md criterion 12, Definition of Done | It is unclear whether the relaxation lands before or with the first core slice. Criterion 12 is refuted when "an extracted slice still forces the fallback". The Definition of Done puts the relaxation, the ADR 0025 amendment and the workflow change into "a later decision pull request", while Q-1 puts them into "the same decision pull request as the slice that relaxes them". Reading A: that decision pull request comes before the first core slice and names modules that do not exist yet. Reading B: the first core slice is itself that decision pull request. The readings give different pull-request sequences and different states in which criterion 12 is checked. | Opus | open | — |
| S-56 | [AMBIGUITY] | SPEC | base | spec.md criterion 8 | "Open lanes" is not defined: open GitHub pull requests, active worktrees or branches, or unarchived change folders that edit `scripts/stage2.py`. Nor is "untouched": any line of the file, or only the functions the module takes, and against which base. The readings select different first modules. The spec also does not say where the maintainer's confirmation of the boundaries is recorded; Q-27 grants a review round and leaves the confirmation open. So "a move starts before confirmation" has no record to check against. | Opus | open | — |
| S-57 | MINOR | SPEC | base | spec.md criterion 12, Terms | Criterion 12 names "the shared exception module", but no term or criterion defines it. Open: which classes move (round-1 S-3 says "the exception family", while Q-15 (H-1) keeps the four `Refused` classes separate), in which slice or stage the module is created, and whether a moved class may change its `__module__` and qualified name where output shows them (criterion 1). | Opus | open | — |
| S-58 | MINOR | SPEC | base | spec.md criterion 18 | Q-10 asks the research to weigh both seams for each Rust candidate and recommend one. Criterion 18 requires only a comparison, so an assessment with no recommendation passes. The spec also does not say at which commit "all scripts under `scripts/`" are counted, or whether subdirectories such as `scripts/kit/` and shell scripts count. | Opus | open | — |
| S-59 | MINOR | SPEC | base | spec.md criterion 7 | "With no other verify running" is a refutation condition with no stated evidence. Q-25 (H-58) settles that the verify lock shows it, but the spec does not say so, so a reviewer cannot judge whether "a comparable run condition is missing". | Opus | open | — |

Stage-2 call, 2026-12-12: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1609 files, 7744 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-12

Spec fingerprint: sha256:6643305dc6949dca7c87854f098c625104c33fcfebd0103f472de2fe5a0c82f1

Spec review commit: 031ebdaf3ed7466a630c51a99e6c1d55f01507de

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-60 | MAJOR | SPEC | base | spec.md criteria 14, 15; "patches move with their targets" | The rename script has no rule for which module a patch site must name, and the obvious rule fails at the first cut. `tests/test_stage2.py:30685` patches `stage2.ROW_COLUMNS` and then calls `_write_triage_row` (`scripts/stage2.py:13852`), which stays in the facade and reads `ROW_COLUMNS` from the facade's globals. If the script renames the site to the defining module (`stage2_findings.ROW_COLUMNS`), the patch no longer reaches that function and the test goes red. If it names the module whose function is under test, the site stays on `stage2` now and must change again when the reader moves. Once two modules read one patched name (for example `_git_output`, patched at more than 20 sites), no single rename reaches both, because criterion 15 forces unchanged bodies and so one import-time binding per module. The implementer must invent the target rule and the multi-reader case. | Opus | open | — |
| S-61 | MAJOR | SPEC | base | spec.md criteria 14, 15, 2 | Existing tests read the source text of `scripts/stage2.py`, and the spec does not say what happens to them. `tests/test_stage2.py:1288-1309` requires exactly one command list naming `GIT` in that file, and `tests/test_stage2.py:31759-31761` requires exactly one module-level `run_git` there. The confirmed third cut, `stage2_git`, turns both red. They are not patch sites, so criterion 14 forbids changing them, while criterion 15 demands a green full check. The opposite case is silent: guards that scan only `scripts/stage2.py`, such as the clock guard (`tests/test_stage2.py:17329`) and the git-launch check, stop covering every definition that moves, and no criterion goes red. | Opus | open | — |
| S-62 | MAJOR | SPEC | base | spec.md criteria 4, 15, 8; Terms "Core" (effect helpers); decisions.md#Q-40 | Q-40 leaves the clock in `scripts/stage2.py`, but definitions the map gives to low modules call it: `terms_today` (`scripts/stage2.py:2417`), `call_line` (line 2309) and `append` (line 1670). A moved module may not import `stage2` (criterion 4) and its bodies must stay equal (criterion 15), so those names cannot resolve after the move. `write_atomic`, `append` and the path constants have no home either: the confirmation splits the base module into errors and git only, and the Terms put effect helpers into a module described for stage 2. The spec does not say when the clock and these helpers move, into which module, or whether that needs a new confirmation. Without it, stage 1 stops soon after the four named cuts. | Opus | open | — |
| S-63 | MAJOR | SPEC | base | spec.md criteria 4, 15, 1 | Seven definitions pass `sys.modules[__name__]` as the runner to existing siblings, among them `prepare_explore` and `explore` (`scripts/stage2.py:14094-14120`), `prepare_loop` (line 17090) and `session` (line 19203). The map moves most of them into modules such as `stage2_explore` and `stage2_review_loop`. After an unchanged move the expression names the new module, so `stage2_availability`, `stage2_swarm` and `stage2_session` look up `today`, `preflight` or `launch` on the wrong object. Changing the expression breaks criterion 15, importing or receiving the facade breaks criterion 4, and changing the siblings breaks the non-goals. The spec names no exception and no other route for these moves. | Opus | open | — |
| S-64 | MAJOR | SPEC | base | spec.md criteria 11, 14 | The kit role and the caller rule contradict each other in the kit's probe copy. Criterion 11 makes each new module `mechanismus`, so it is copied. Its importer `scripts/stage2.py` falls under the `scripts/` catch-all `bestand` (`scripts/kit/manifest.yaml:419`) and stays home, as Q-14 confirms. `tests/test_ci.py` travels, and `test_every_script_has_a_caller_or_a_declared_reason` is not in the probe's exemption list (`scripts/kit/probe.py:194`). In the copy no script imports `stage2_findings.py`, so it has no caller and the check goes red. Criterion 14 forbids an `OHNE_AUFRUFER` entry. The implementer must choose between raising the probe's capped exemption list, changing the facade's role or narrowing the caller check, and the spec allows none of them explicitly. | Opus | open | — |
| S-65 | MAJOR | SPEC | base | spec.md criterion 15 | The comparison cannot go red for two kinds of change. First, an edit to a definition that stays in `scripts/stage2.py`: the refutation covers only what the facade gains "for the moved names", so a slice that also changes an unmoved function shows equal moved definitions and renamed-only tests, and is green if no test covers the edit. Second, a definition in the new module that never existed in the base file, for example its own copy of `today`: only moved definitions are compared. Q-41 lets a session enqueue a cut without the maintainer on this evidence, so a behaviour change of either kind reaches the queue as a "pure move". | Opus | open | — |
| S-66 | MAJOR | SPEC | base | spec.md criterion 12; Terms "Module"; criterion 5 | Nothing states when a map entry may mark its tests as moved, or what refutes a wrong mark. If an entry is marked while its behaviour tests still sit in `tests/test_stage2.py`, targeted selection skips them and criterion 12 stays green, which is the loss Q-44(c) wants to prevent. The marking also has no owner: criterion 5 moves cases only "when a core is extracted" and only for that slice's moved functions. A stage-1 module that never yields a core (for example `stage2_timelog` or `stage2_process`), or one whose functions move to a core only in part, has no step after which the mark would be true. | Opus | open | — |
| S-67 | MAJOR | SPEC | base | spec.md Definition of Done; criteria 3, 5-7, 9, 10, 18, 20 | The Definition of Done delivers two decision pull requests and the `stage2_findings` move, but the criteria are not assigned to that scope. Criterion 9 says "the change records in `design.md`" a measurement taken after the last stage-1 move, and that move belongs to a later child bead. Criteria 3, 5-7 and 10 need a core, and criterion 20 needs the second cut; this change has neither. The Rust assessment of criterion 18 is in no listed delivery. The spec does not say whether these criteria are unmet here, pass to the child beads' own specs, or keep this change open. Phase 6 of this change therefore has no defined set to check, and the measurement Q-8 calls a step of this change has no owner. | Opus | open | — |
| S-68 | MAJOR | SPEC | base | spec.md Terms "Module" (`plans/changes/runner-modules/module-map.yaml`); criteria 4, 12 | The map is a live input of the architecture test and of targeted selection, and about 30 later slices must edit it. It lies in this change's folder, though, and this change ends after the first module. `plans/_README.md` moves a completed change to `changes/archive/YYYY-MM-DD-<name>/` as historical evidence that is "never cited". When that happens, the fixed path breaks and both readers lose the map; if the folder stays, the change cannot be closed as the rules require. The spec does not say where the map lives after this change or who may edit it. | Opus | open | — |
| S-69 | [AMBIGUITY] | SPEC | base | spec.md Terms "Module" ("that this change creates", "that this change's pull requests add"); criteria 4, 11, 12, 19 | Reading A: "this change" is the runner-modules change alone. Then only `stage2_findings` is a module, and the modules of the child beads escape criteria 4, 11, 12 and 19. Reading B: it means the whole split, child beads included. The detection rule is open under both, because a test that reads the tree cannot see which pull request added a file. It could fail every `scripts/stage2_*.py` outside the map and the list in criterion 4, which also stops unrelated lanes that add such a file, or every new file under `scripts/`, or it could read git history. Each choice guards a different set of files. | Opus | open | — |
| S-70 | [AMBIGUITY] | SPEC | base | spec.md Terms "Core" ("one shared effect module"); criteria 3, 12; decisions.md#Q-40 | The confirmed map has `stage2_git` but no entry called the effect module. Reading A: `stage2_git` is the effect module, later joined by the clock and the atomic write. Then every edit to it forces the full check, and a core that imports it fails criterion 3. Reading B: the effect module is a separate stage-2 file. Then the git calls move a second time or effect helpers live in two places, `stage2_git` can take the targeted check once its tests are marked as moved, and a core importing `stage2_git` is not covered by criterion 3's reject list. | Opus | open | — |
| S-71 | MAJOR | SPEC | base | spec.md criteria 4, 8; decisions.md#Q-40 | The confirmed map contradicts criterion 4 at the third cut. `stage2_errors` and `stage2_git` both stand on level 0 (`design.md`, module map), but `run_git` and `_git_output` raise `Refused` (`scripts/stage2.py:8539`, `8312`), so `stage2_git` must import `stage2_errors`. Criterion 4 fails any import from the same layer. Moving `stage2_git` up one level puts it beside `stage2_diff` and other level-1 modules that call git, so those levels shift as well. The spec does not say whether such a re-layering stays within the confirmation or needs a new one. | Opus | open | — |
| S-72 | [AMBIGUITY] | SPEC | base | spec.md criterion 5 ("exactly one end-to-end test per verb stays") | Reading A: after the first core slice, `tests/test_stage2.py` holds one end-to-end test per verb in total, so every other whole-verb case leaves or is deleted, including those that guard rollback, checkpoints and admission for criterion 2. Reading B: only cases that call or patch one of the slice's moved functions leave, and all other end-to-end cases stay until their own function moves. The refutation fits B, since it never goes red on a surplus, while the criterion text says A. A removes most of the suite in one slice; B keeps the file large until the last slice. | Opus | open | — |
| S-73 | MINOR | SPEC | base | spec.md criterion 5 ("a verb of `VERBS`") | `session` and `prepare-explore` are verbs of the runner but not entries of `VERBS` (`scripts/stage2.py:19206`, `19392`). Their last whole-verb case can leave `tests/test_stage2.py`, or never have existed there, without refuting the criterion. | Opus | open | — |
| S-74 | [AMBIGUITY] | SPEC | base | spec.md criterion 3 ("a module-level object that is not immutable") | Reading A: the pass list (`tuple`, `frozenset`, `str`, numbers, `MappingProxyType`) is closed, so anything else fails. That rejects compiled patterns such as `_PIPE` (`scripts/stage2.py:750`), on which `split_row` and the findings candidate depend, and even the `TypedDict` classes the same criterion allows in signatures. Reading B: the lists are examples and any immutable object passes; then the test needs a rule for patterns, classes, `None`, and containers such as a tuple or proxy that holds a list. The readings produce different cores and different architecture tests. | Opus | open | — |
| S-75 | MAJOR | SPEC | base | spec.md criterion 3 (reject list) | The reject list is closed, so a core with forbidden effects can pass the test. `tempfile`, `io.open`, `sys`, `fcntl`, `signal`, `glob` and `importlib` are not listed. Neither are the repository's own effectful scripts, such as `leakcheck`, `touch_map` and `verify_lock`, nor the existing `stage2_*` files that criterion 4 exempts. A core that calls `io.open(path)` or a `touch_map` function that reads git has a file or process effect while the test stays green. The test-selection candidate uses `touch_map` today, so this case is likely. Which imports a core may have is left to the implementer. | Opus | open | — |
| S-76 | [AMBIGUITY] | SPEC | base | spec.md criterion 12 ("touches only a module ... and that module's own test file") | Reading A: literal. Any further path forces the full check, including a second moved module or the `plans/` and `docs/` Markdown that work on a change normally edits. The relaxed route would then almost never apply. Reading B: the facade stop applies to each touched module, and other paths follow today's rules (`targeted_selection` skips Markdown under `plans/` and `docs/`, `scripts/stage2.py:11111`). Then a change across several moved modules takes the targeted check. The refutation does not separate the two. | Opus | open | — |
| S-77 | MINOR | SPEC | base | spec.md criterion 1 (compatibility test) | As described, the scan is red at this head: `scripts/lanes.py:386` reads `runner.is_file`, where `runner` is a path and not the facade. A text scan would also hit every mention of `stage2.py`. The rule for telling a runner object from another variable of that name is missing. In the other direction, the scan cannot see the syntax-tree reader the criterion names: if `RUNNER_HELD` moved and was re-exported, the facade would still resolve it while `scripts/pr_sync.py` failed. | Opus | open | — |
| S-78 | MINOR | SPEC | base | spec.md criterion 7 ("the verify lock's record for both runs") | The verify lock publishes ownership only while it is held and removes it on release (`scripts/verify_lock.py`, "Nested work"), so no lock record exists that a pull request could name afterwards. The lock also admits two runs at once by default (`DEFAULT_SLOTS = 2`), so holding it does not show that no other verify ran. The implementer must choose other evidence, such as the duration history or a one-slot setting. | Opus | open | — |
| S-79 | MINOR | SPEC | base | spec.md criterion 15 ("matched by name") | `_git_bytes` is defined twice in `scripts/stage2.py` with different bodies (lines 4654 and 8864), and only the second is live. Matching by name does not say which one the moved definition is compared with. If the dead one stays in the facade below the import, it rebinds the name to the wrong body. If it is deleted, that deletion is a change the comparison does not cover. Module-level statements without a name have no matching rule either. | Opus | open | — |
| S-80 | MINOR | SPEC | base | spec.md criterion 19 ("the guard's output") | The spec does not say whether the architecture guard is the pytest architecture test or a gate of its own, nor where its report appears. Pytest does not show the printed output of a passing test by default, so a module over 2,000 lines could be reported where no reader sees it, and "not named in the guard's output" could not be checked from a pull request. | Opus | open | — |
| S-81 | MINOR | SPEC | base | spec.md criterion 8; criteria 1, 3 ("provisional, open for the maintainer") | Q-44 records the condition that no stage-1 cut starts on criteria 1 or 3 before the maintainer has answered its points (a) and (b). Criterion 8 lists the start conditions and omits this one, so a cut that starts while Q-44 is still open refutes nothing in the spec. | Opus | open | — |
| S-82 | MINOR | SPEC | base | spec.md criterion 20 ("the four `Refused` classes") | The four classes are not named. They can be the four in `scripts/stage2.py` whose names end in `Refused` (`Refused`, `AdmissionRefused`, `RestorationRefused`, `CheckpointStampRefused`). They can also be the separate `Refused` classes of different scripts, which is what the research item behind Q-15 cites (`stage2.py`, `harness.py`, `jobs.py`, `pr_sync.py`), and `scripts/lanes.py:66` holds a fifth. Under the second meaning the criterion checks files this cut never touches. | Opus | open | — |

Stage-2 call, 2026-12-12: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1609 files, 7790 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-12

Spec fingerprint: sha256:b8671ad6126f02878dfe1e04848fab042cac1fb7f47f5da877d1c0811427efb7

Spec review commit: 8d4eea2326023ab8f7fbdd34d851f80703b9befc

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-83 | MAJOR | SPEC | base | spec.md criterion 1 (refutation), Terms "Effect module" ("its single patch point"), criteria 14–15; decisions.md#Q-47 (named gap) | The spec gives no rule for files outside the map that read a moved name through the facade (`runner.X`, `stage2.X`). Existing tests make this block the third to fifth cuts. `tests/test_stage2_review_lenses.py:1353` patches `_git_output`, which `scripts/stage2_review_lenses.py:1036` reads as `stage2._git_output`. `tests/test_stage2_research_deep_review.py:297` patches `today`, which `scripts/stage2_research_run.py:812` reads as `runner.today()`, while `scripts/stage2.py:2030` reads it directly. `tests/test_stage2_session.py:311` patches `PI_WRAPPER`, which `scripts/stage2_session.py:264` reads through the runner. If the rename script points the patch at the home module, a plain re-export on the facade keeps the real value for these readers. If the patch stays on `stage2`, the moved readers miss it. The implementer must invent either a facade that forwards at call time, a patch at two places, or an edit to files the non-goals and Q-15 leave untouched. Criterion 1 goes red only for readers "in the facade or in a module", so it does not cover this case. | Opus | open | — |
| S-84 | MAJOR | SPEC | base | spec.md criterion 1 ("stays defined in the facade through stage 1"), criteria 4, 14, 15, 17 | `RUNNER_HELD` must stay in the facade because `scripts/pr_sync.py:206` reads it from the syntax tree. But `_held_prefixes` reads it (`scripts/stage2.py:11802`), and the functions that call `_held_prefixes` belong to several mapped modules: the checkpoint (lines 11815, 12003), the repair scope (line 13722) and the implement entry scope (line 16260). A moved `_held_prefixes` may not import `stage2` (criterion 4), may not change its body beyond the qualifier (criterion 15), and may not bring a second copy of the tuple. If `_held_prefixes` stays in the facade instead, its callers in those modules cannot reach it. The spec makes an exception only for definitions that pass `sys.modules[__name__]`. It does not say how a module reads a name that must stay in the facade, so the map that criterion 17 checks in this change cannot be cut as drawn. | Opus | open | — |
| S-85 | MAJOR | SPEC | base | spec.md criterion 14 (rename script, "the module name at a patch site"), criterion 15 | Some patch sites take the name from a loop, so one `stage2` token covers names with different home modules. `tests/test_stage2.py:28652-28653` and `28940-28941` loop over `append`, `restore_work_input`, `persist_time_entry`, `stamp_updated` and `save_attempt`. Lines 12030, 30446 and 30942 loop in the same way. Replacing the module name cannot serve such a site, and restructuring the loop is not one of the two allowed changes. No criterion goes red when a site is missed. These stand-ins assert that a function is not called, and a patch left on the facade's re-export succeeds without reaching the moved readers. The test then stays green while its check is dead, and all three pieces of evidence in criterion 15 still pass. The spec requires neither that every patch of a moved name is retargeted nor that unresolved sites are reported. | Opus | open | — |
| S-86 | MAJOR | SPEC | base | spec.md criterion 15 ("as often as in the base file"; "other than the import of the module, the re-exports of the moved names and the `<module>.` qualifier") | As worded, the comparison is red for every cut. A new module needs import lines of its own. `stage2_findings` needs `import re` for `_PIPE` (`scripts/stage2.py:750`) while the facade keeps using `re`, so that statement occurs twice instead of once. `from __future__ import annotations` and a module docstring are also additions that the exception list does not name. The implementer must decide which additions the comparison tolerates. That choice is not harmless, because a session may enqueue a cut on this evidence without the maintainer (Q-41). A tolerated import line can rebind a name the moved code uses, and the comparison would not show it. | Opus | open | — |
| S-87 | MAJOR | SPEC | base | spec.md criteria 13, 14, 15; Definition of Done | Three things the first cut depends on have no delivery. (1) Criterion 14 says the script inventory counts an importing script as a caller. At this head the check in `tests/test_ci.py:3545-3577` accepts only `ci.yml`, `verify_all.sh` or `OHNE_AUFRUFER`. Changing that file inside a slice is refuted by criterion 14 itself, and criterion 13 does not list the change in either decision pull request. (2) The rename script must be "committed" and run on the base commit, but no pull request is named for it. (3) The same holds for the syntax-tree comparison of criterion 15. If either script lies under `scripts/`, nothing calls it, so it needs an `OHNE_AUFRUFER` entry, and the spec does not say whether the ban on new entries covers it. The implementer must invent where these land, in which order and who reviews them. | Opus | open | — |
| S-88 | [AMBIGUITY] | SPEC | base | spec.md criterion 8 ("a point of `decisions.md#Q-44` about criterion 1"), criterion 3; decisions.md#Q-44, #Q-45 | Reading A: only Q-44 point (a), about criterion 1, blocks a cut, as criterion 8 says. The first cut may then start while point (b), what the architecture test rejects in a core, is still open. Reading B: both points block, because Q-44 records that no stage-1 cut starts before (a) and (b) are answered, and Q-45 says both "stay open until he answers them by name". The same cut passes criterion 8 under A and breaks the recorded condition under B. Criterion 3 no longer says that its content is provisional, so a reader of the spec alone cannot see that (b) is open. | Opus | open | — |
| S-89 | [AMBIGUITY] | SPEC | base | spec.md criterion 12 ("every test in `tests/test_stage2.py` that names one of the module's functions") | Reading A: only functions count, and only when the test's own body names one. A change to a moved constant, pattern or class then selects no test by that name, and neither does a function reached through a helper or fixture. Reading B: every definition the map assigns to the module counts, and names inside called helpers and fixtures count too. The first module shows the difference, because it holds constants such as `ROW_COLUMNS`. The test that guards that constant (`tests/test_stage2.py:30671-30692`) names `ROW_COLUMNS` and `_write_triage_row`, and the latter is not in the module. Under A, an edit to `ROW_COLUMNS` skips this test and the criterion stays green. Under B, skipping it refutes the criterion. | Opus | open | — |
| S-90 | [AMBIGUITY] | SPEC | base | spec.md criterion 11 ("the kit manifest lists each", "absent from the manifest") | `scripts/stage2.py` has no manifest entry of its own. It takes its role from the `scripts/` catch-all (`scripts/kit/manifest.yaml:419`). Reading A: each module needs its own entry, and a module covered only by the catch-all is "absent", so each cut adds one. Reading B: the catch-all already lists the module. Under B the criterion cannot go red while the catch-all stands, because every new file under `scripts/` matches it. The readings also differ later: if a kit step gives the facade an entry of its own, the modules stay behind under B, and the spec names no check that compares the two roles. | Opus | open | — |
| S-91 | MINOR | SPEC | base | spec.md criterion 12 ("that pull request names the rule, not the modules"), Terms "Module", "Effect module" | The selection rule must force the full check for an effect module, but nothing tells it which modules those are. A map entry holds only a purpose and a list of definitions. The Terms name the file of `stage2_git` but describe the clock module and the atomic-write module without file names. The rule's pull request may not name modules. The implementer must add a field to the map, write file names into `SHARED_INFRASTRUCTURE` despite that sentence, or infer the property from the code. | Opus | open | — |
| S-92 | MINOR | SPEC | base | spec.md criteria 14, 1 ("a patch to a moved name's home module") | Two patch sites replace an import of the runner, not one of its definitions: `subprocess` (`tests/test_stage2.py:1263`) and `dt` (line 38878). These names do not move and have no single home, so the patch rule does not say where they go. After the `stage2_git` cut, a patch left on `stage2.subprocess` no longer reaches `run_git`, and `test_every_git_call_names_the_resolved_path` goes red. If the patch moves to `stage2_git`, the stand-in stops watching launches in the facade and the other modules, which weakens the test without any criterion going red. | Opus | open | — |
| S-93 | MINOR | SPEC | base | spec.md criterion 8 ("at the cut's base commit, an open pull request or a worktree branch with commits ahead of `origin/main`") | The condition depends on which pull requests and local worktrees existed at one past moment, and the slice does not have to record them. A later reviewer cannot rebuild that state, because branches move and worktrees are removed. A cut made from under running work therefore cannot be shown to break the criterion. Criterion 7 names its evidence for a comparable run condition, and this criterion names none. | Opus | open | — |
| S-94 | MINOR | SPEC | base | spec.md reader inventories at commits `013062059` and `caac1f7e5` | The inventory for `scripts/stage2_review_lenses.py` lists `record_phase`, which the runner does not define. The file reads `record_phase6_exception` (`scripts/stage2_review_lenses.py:1353`, defined at `scripts/stage2.py:6364`). `scripts/check_review_formalities.py` is missing from the inventories, although it imports the runner as `runner` (line 24) and reads `diff_header_path` (line 48) and `card_problem` (line 105). A test or a cut that takes its names from this list looks for a name that does not exist and misses three that do. | Opus | open | — |

Stage-2 call, 2026-12-12: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1609 files, 7806 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-12

Spec fingerprint: sha256:20017c1f2889e3a1015d30608a16b15f77be12bdcec7fc662a855c30ecc0a408

Spec review commit: 41f37da147825287df31a1061e38a7fcd4f03019

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-95 | MAJOR | SPEC | base | spec.md criteria 14, 15, 13 | Criterion 14 allows three kinds of change to existing test files. It does not cover tests that match a read of a name in the runner's source by its bare spelling, which the required `<module>.<name>` form changes (`ast.Name` becomes `ast.Attribute`). Some go red with no allowed fix. `tests/test_stage2.py:31776-31783` needs at least seven bare `run_git` calls, so the third cut breaks it. `tests/test_model_registry_admission.py:789` needs a bare endpoint name such as `CODEX` in each route. `tests/test_stage2_attempts.py:241` needs a bare `checkpoint` call. `tests/test_stage2.py:8585` expects the text `PI_AGENT_SETTINGS`. Others stay green but check nothing. `tests/test_stage2.py:31842` skips every handler that is not a bare `Refused` (dead from the second cut). Lines 31764-31773 and 31786-31803 no longer see `stage2_git.GIT` or qualified git calls. `tests/test_stage2_fail_fast.py:1932-1940` no longer sees a qualified `restore_work_input`. These tests pin a read that stays, not a definition that moves, so the second kind does not fit. Criterion 13 widens guards to more files, not to the new spelling, so no criterion goes red for the dead checks. | Opus | open | — |
| S-96 | MAJOR | SPEC | base | spec.md criteria 1, 14 ("the one place in `scripts/pr_sync.py`") | The cut that moves `RUNNER_HELD` cannot be made as described. `sync` reads the tuple from two commits, the invoking `HEAD` and fetched `origin/main` (`scripts/pr_sync.py:971`), through one path (line 206). With only that path changed, the cut's own branch looks for the new module on `origin/main`, where it does not exist yet, and `sync` fails. After the merge, a worktree that still has the old helper finds no tuple in `origin/main:scripts/stage2.py` and fails too. The spec does not say whether the helper must read both places or whether the outage is accepted. The fixtures of `tests/test_pr_sync.py` (lines 150, 639, 1258) also write the tuple into a stand-in `scripts/stage2.py` and must follow the new path. That is neither a patch site nor a pin on the text of the real file, so criterion 14 refutes the change that criterion 15's green full check needs. | Opus | open | — |
| S-97 | MAJOR | SPEC | base | spec.md criteria 15, 14 | The evidence for a pure move covers only the base and head `scripts/stage2.py`, the new module and the test files. A cut that also edits another production file, for example a module moved by an earlier cut, `scripts/leakcheck.py` or an existing `stage2_*` sibling, shows an equal comparison and allowed test changes. It is green if no test covers the edit. Neither criterion lists the files a cut may touch or is refuted by a further changed file. `decisions.md#Q-41` lets a session enqueue a cut without the maintainer on this evidence plus a phase-6 review. From the second cut on, the already moved modules are runner code that the comparison never reads. | Opus | open | — |
| S-98 | [AMBIGUITY] | SPEC | base | spec.md criterion 15 ("each import statement there also stands in the base file") | Reading A: import statements are taken whole. The clock module must carry `from dataclasses import dataclass, field` as it stands at `scripts/stage2.py:196`, although `ClockReading` uses only `dataclass`. The facade must keep every import whose last user has moved, such as `fcntl`, used only by the record locks at lines 6859-6897. Ruff's `F` rules are on, so both need suppressions the spec does not mention. Reading B: each file imports only what it uses. Then the narrower import does not stand in the base file, and the facade's dropped import is a base statement found nowhere, because the new module's imports are left out of the comparison. The comparison is red from the fourth cut on. Under B the facade can also lose names that others read through it, such as `self.runner.leakcheck` (`scripts/stage2_research_run.py:1261`) and `stage2.tempfile` or `stage2.verify_lock` in tests. | Opus | open | — |
| S-99 | [AMBIGUITY] | SPEC | base | spec.md Terms "Module" (field `effects`), "Effect module"; criterion 12 | Reading A: effect modules are exactly the three named ones (git, clock, atomic write and append). `stage2_process` (`launch`, the live-group registry, kill), `stage2_secrets` and `stage2_attempt_state` then have `effects: false`, and an edit to them takes the targeted check. Reading B: the field means what its definition says, "whether it performs effects for others". Then `stage2_process`, which starts and kills every child process for the other modules, has `effects: true`, and an edit to it forces the full check. The same edit to `launch` passes criterion 12 under one reading and refutes it under the other. | Opus | open | — |
| S-100 | MINOR | SPEC | base | spec.md criterion 15 (forwarding definitions of the facade) | The exception list names the module `__getattr__`, the module class and the list of moved names. A module class takes effect only through a further statement that assigns it to the module object's `__class__`. That statement has no name and occurs in the head file but not in the base file, so the count rule for unnamed statements makes the comparison red at the first cut, `stage2_findings`. The implementer must let the comparison script tolerate more than the criterion allows. | Opus | open | — |
| S-101 | MINOR | SPEC | base | spec.md Terms "Module" ("at the commit the map names"); criteria 12, 14, 17 | Nothing keeps the map's definition lists current. A definition added to `scripts/stage2.py` after the map's commit is assigned to no module, so a cut can move it anywhere without refuting criterion 14. A definition added to or renamed in a module after its cut is not one "the map assigns". Targeted selection then skips the tests in `tests/test_stage2.py` that name it, and criterion 12 stays green. The spec does not say whether the architecture test compares the map with the definitions in the tree, who updates the map outside a cut, or what selection does when the map cannot be read. | Opus | open | — |
| S-102 | MINOR | SPEC | base | spec.md criterion 12 ("through a helper or fixture it uses", "does not force the full check") | For some modules the rule selects almost the whole file. The autouse fixture at `tests/test_stage2.py:96-100` names `_LAUNCH_STOPPED`, which belongs to process launching, so every test counts. The `world` fixture, which most tests take, names `FLASH_SIZE` (line 839) and `check_overlay` (line 896), which belong to the models and free-stage modules. Today a whole-file run goes to the admitted full check because it needs that budget (`scripts/stage2.py:11147-11151`), but the criterion is refuted by that fallback. The spec does not say how such a selection runs: under which time limit, whether outside the machine-wide admission, or whether an autouse fixture counts as used. | Opus | open | — |
| S-103 | MINOR | SPEC | base | spec.md criterion 3 (what the architecture test rejects) | The criterion forbids dependence on mutable module or process state, but the listed checks miss three forms. A mutable default argument (`def f(x, _seen={})` with `_seen[x] = 1`) is changed through a parameter name, not a module-level name. A class passes as immutable, so a mutable class attribute changed as `C.seen[key] = 1` passes. An attribute set on a function (`f.calls = 1`) is neither a subscript assignment nor a method call. A core with a hidden cache in any of these forms passes the test. This bears on point (b) of `decisions.md#Q-44`, which is still open. | Opus | open | — |
| S-104 | MINOR | SPEC | base | spec.md criterion 14; decisions.md#Q-7 (H-24) | `decisions.md#Q-7` says doctrine links that point at a constant in `scripts/stage2.py` are retargeted in the slice that moves the constant. The spec does not carry this. `docs/WORKFLOW.md` and four phase prompts link `CODEX_EFFORTS` to `../scripts/stage2.py`, and `tests/test_stage2.py:25621` requires exactly that link. Following the decision needs a test change outside criterion 14's three kinds, because the test pins the text of a document. Not following it leaves about a dozen links to a file that no longer defines the constant, and no criterion goes red. | Opus | open | — |

Stage-2 call, 2026-12-12: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1609 files, 7853 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-12

Spec fingerprint: sha256:25190eb0ce1317d7f57c9ec4ca38edcbecede986cb841c3e73f450879a9822c2

Spec review commit: 92e517203dc55d59a9422e34cebb5ac3b19a41cd

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-105 | MAJOR | SPEC | base | spec.md criterion 12 ("the facade is a hard stop, so its other linked tests are not collected"; "every test in `tests/test_stage2.py` that names"); decisions.md#Q-44 (Intention) | The rule that stands in for the facade stop only covers `tests/test_stage2.py`. 31 test files import `stage2`, and some of them reach a mapped module's definitions only through the facade. `scripts/stage2_runs.py` reads `split_row`, `_furniture`, `ROW_COLUMNS`, `SEVERITIES` and `render_table` as `stage2.<name>` (lines 66-67, 126, 150, 163-164, 332). `tests/test_stage2_runs.py:50,80,365` calls `stage2.render_table` and `stage2.split_row` directly. `tests/test_enqueue_pr.py:434` calls `stage2.fill_marks` in the mirror test that criterion 10 keeps. When the module that holds these names changes, the walk stops at `scripts/stage2.py`. It never reaches `stage2_runs.py` or these test files, and the naming rule does not look outside `tests/test_stage2.py`. So a targeted check stays green while those tests are red. Q-44 records the intention "no behaviour test is skipped by the relaxed rule". No refutation of criterion 12 names a test outside `tests/test_stage2.py`, so the criterion cannot go red for this loss. The red tests only show up in phase 6's full check. | Opus | taken — decisions.md Q-55 | — |
| S-106 | MAJOR | SPEC | base | spec.md criteria 13, 14 ("reproduced byte for byte by the rename script"), 15 ("a comparison of syntax trees"); decisions.md#Q-41 | Criteria 14 and 15 take the output of two scripts as their evidence, and criterion 13 is refuted only when a script is missing. Nothing requires the comparison script to report each difference criterion 15 lists: a changed body, decorator, default value or docstring; a missing, added or shadowed definition; the count of unnamed statements; an import that binds a moved name. Nothing requires the rename script to change only the module name at patch sites. The first allowed kind of test change is simply whatever that script produces. Criterion 13 demands proof on a planted fault for the source-reading tests, but not for these two scripts. Take a comparison script that never reports a changed default value and a cut that changes one: criterion 15 is not refuted. Take a rename script that also rewrites plain `stage2.X` calls or assertions: criterion 14 is not refuted either. Q-41 lets the session enqueue a cut without the maintainer on exactly this evidence. | Opus | taken — decisions.md Q-55 | — |
| S-107 | [AMBIGUITY] | SPEC | base | spec.md criterion 12 ("fits the targeted check's time budget", "as a whole-file run does today") | The targeted pytest limit is `TARGETED_PYTEST_SECONDS = VERIFY_SECONDS`, 45 minutes, the same as the full check (`scripts/stage2.py:8487-8490`). The whole of `tests/test_stage2.py` took about 22 minutes (`decisions.md#Q-3`). Today's whole-file fallback (`scripts/stage2.py:11147-11151`) exists because of the machine-wide admission, not because of that limit. Reading A: the budget is that time limit. Then practically every selection fits, including the near-whole-file selection that the `_LAUNCH_STOPPED` autouse fixture causes (`tests/test_stage2.py:96-100`). Criterion 12 then requires running it as a targeted check outside the admission, and the parenthetical about today's whole-file run is false. Reading B: the budget is a resource or size threshold that sends large selections to the admitted full check. No threshold is named, and the spec does not say how "fits" is known before the run. Under A, the same change refutes the criterion when it takes the full check; under B, it refutes it when it does not. | Opus | taken — decisions.md Q-55 | — |
| S-108 | [AMBIGUITY] | SPEC | base | spec.md criterion 4 ("every other change to the map does"), criterion 8 ("without naming the difference in its pull request"), Terms "Module" ("a change that adds, renames or removes a definition edits the map"); decisions.md#Q-40, #Q-41 | Reading A: every map edit other than a derived change of level needs a new confirmation from the maintainer. That includes assigning a definition that the relaxed-rule decision pull request adds to `scripts/stage2.py`. It includes listing the facade's forwarding definitions in the first cut. It also includes a function a cut moves to another module, which Q-40 lets the cut simply name. Each such pull request waits for him, and a session cannot enqueue such a cut under Q-41's four conditions. Reading B: only boundary changes need confirmation (a module added, removed or merged). Naming a reassigned or new definition in the pull request is enough, as criterion 8 and Q-40 say. The spec also does not say what form a confirmation takes, or whether an unconfirmed map change refutes criterion 4. | Opus | taken — decisions.md Q-55 | — |
| S-109 | [AMBIGUITY] | SPEC | base | spec.md criterion 12 ("every test in `tests/test_stage2.py` that names one of the definitions") | Some tests name definitions only inside string literals. `tests/test_stage2.py:15913-15914` loops over `("repair_targets", "target_origin_refusal", "origin_refusal")` with `getattr(stage2, name)`. Line 12005 does the same for `read_record`, `run_codex`, `append` and `release`. Lines 31720 and 31742 name `_git_output` and `_git_bytes` only in a parametrize list. Reading A: "names" means an identifier or attribute in the syntax tree. Then a change to the module that holds `origin_refusal` does not select `test_repair_admission_uses_one_snapshot`, and the criterion stays green. Reading B: a string equal to a definition name also counts. That selects these tests, but also every test whose assert message or prose mentions the name. The loop sites that criterion 14 lets the author rewrite by hand keep their string names, so the two readings select different sets from the first cut on. | Opus | taken — decisions.md Q-55 | — |
| S-110 | MINOR | SPEC | base | spec.md criteria 1, 13, 14, 15; Definition of Done; decisions.md#Q-51 | Criterion 1 requires a test that scans every non-test script, refuses an assignment to a moved name, and sees a patch on a home module through `runner.<name>`. Q-51 accepts "one more test in the first cut". Neither criterion 13 nor the Definition of Done lists this test among the deliveries of either decision pull request. Criterion 15 lets a pure move add only `tests/test_<module stem>.py`, and criterion 14 refutes any other change to an existing test file. So the implementer has to choose a home for the test. It could go into the findings module's own test file. It could go into a file of the first decision pull request, where it checks no moved name yet. Or it could go into an existing file, and then the first cut is not a pure move and waits for the maintainer. | Opus | taken — decisions.md Q-55 | — |

Stage-2 call, 2026-12-12: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1609 files, 7889 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-12

Spec fingerprint: sha256:bc45476774b96a3f157f063495b4b73c6012bae4850c9c2abafeecbdae69b8af

Spec review commit: 6c669225f4b93e4c2a189c6041a95fad38122dca

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-111 | [AMBIGUITY] | SPEC | base | spec.md criterion 12 ("stops each module's reverse import chain at `scripts/stage2.py`, runs the module's own test file and every test … that names one of the definitions the map assigns to the module"); design.md table lines 94, 98, 109 | The walk still passes through mapped modules that import the touched module. For example, `stage2_loop_record`, `stage2_loop_release` and `stage2_triage` all depend on `stage2_findings`. The spec does not say whose definitions the name selection uses. Reading A: only the touched module's. A change to `stage2_findings` then skips every test in `tests/test_stage2.py` that names only `stage2_loop_record` definitions, although those tests run the changed findings code. During stage 1 these are the only behaviour tests of that module, because its own test file only imports it. Reading B: the definitions of every mapped module on the reverse chain count. The same change then selects those tests as well, and for a low-level module this is likely more than half of the file, so the change takes the full check. The refutation names only "a definition of a touched module", so a check built on reading B is refuted as "a larger selection under a targeted check". | Opus | taken — detail answer in spec.md | — |
| S-112 | [AMBIGUITY] | SPEC | base | spec.md criterion 12 ("unless the selection holds more than half of the tests of `tests/test_stage2.py`"; refutation "at most half") | The spec does not define the unit of "tests". `tests/test_stage2.py` has about 1,500 test functions and 466 `@pytest.mark.parametrize` decorators, so the number of collected pytest items is much larger than the number of functions. Reading A: count test functions. Reading B: count collected items with their parameters expanded. Suppose a selection of heavily parametrized functions is just under half of the functions but over half of the items. It must take the targeted check under A and the full check under B. Each reading refutes the criterion for a check built on the other. | Opus | taken — detail answer in spec.md | — |
| S-113 | [AMBIGUITY] | SPEC | base | spec.md criterion 12 ("names one of the definitions …, itself or through a helper or fixture it uses"); tests/test_stage2.py:428-471, 834-835, 1178-1185 | The spec does not say how deep "through a helper or fixture" goes, or whether methods of an object a fixture returns count. Most tests take the `world` fixture, which returns a `World`. Its methods name runner definitions: `route_calls` reads `stage2.STAGE2_ENTRY_PREFLIGHT` (line 459) and `run` calls `stage2.main` (line 471). The helper `_attempt_writing` names no runner definition in its own body, but it calls `world.script` and `world.run`. Reading A: one level, meaning the test body plus the bodies of the helpers and fixture functions it calls directly. Reading B: the transitive closure, including nested helpers, fixtures that request fixtures, and methods of the returned `World`. When the module that holds `STAGE2_ENTRY_PREFLIGHT` changes, B selects every test that reaches `route_calls`, and is likely to pass the half limit and take the full check. A selects only tests that name the constant themselves. | Opus | taken — detail answer in spec.md | — |
| S-114 | [AMBIGUITY] | SPEC | base | spec.md Terms "Effect module" ("which it has when it performs effects for others"), criterion 12 ("the fallback is skipped for a change to … an effect module"); design.md lines 86, 92, 94-96 | Reading A: "for others" means a module that provides effect primitives the other modules build on, such as git, the clock, the atomic write and process launch. Then `stage2_recovery` (restores the work tree), `stage2_timelog` (writes time entries), `stage2_loop_record` (writes records and takes locks), `stage2_verify` (runs gates and the full verify) and `stage2_checkpoint` (commits) get `effects: false`, and an edit to them takes the targeted check. Reading B: any module that performs a file, process or git effect when another module calls it. Then all five get `effects: true` and force the full check, and most of the lower layers lose the relaxed route. The flag is set by hand in the map, and the spec offers no test for "performs effects for others". So if the flag is set by the narrower reading, criterion 12's refutation cannot go red. | Opus | taken — detail answer in spec.md | — |
| S-115 | [AMBIGUITY] | SPEC | base | spec.md Definition of Done ("Phase 6 of this change checks criteria 1, 2, 4, 8, 11 to 17 and 19"), criteria 12, 13; decisions.md#Q-41 | The change ships as three pull requests. Q-41 lets the session enqueue each decision pull request after the maintainer's "ok" and green CI, with no phase-6 step. It ties phase 6 only to the cut. Reading A: one phase 6, on the `stage2_findings` cut. If the decision pull requests have merged by then, the cut's diff holds only the move. The selection rule, the architecture test, the rename and comparison scripts with their planted-fault proofs, the `pr_sync.py` change and the compatibility test are then on `main` without any review against criteria 12 and 13. Reading B: phase 6 runs on each pull request before it is enqueued, or over the whole change since its base. That adds a step Q-41 does not list for the decision pull requests. The spec does not say which pull request's phase 6 checks criteria 12 and 13, or which diff it reads. | Opus | taken — detail answer in spec.md | — |

Stage-2 call, 2026-12-12: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1609 files, 7896 commits, 12 rules.

Stage-2 call, 2026-12-13: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1609 files, 7900 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_runner_modules_contract.py::test_facade_compatibility` (not yet written)
> `tests/test_runner_modules_contract.py::test_facade_forwards_moved_names` (not yet written)
> `tests/test_runner_modules_contract.py::test_kit_role_matches_facade` (not yet written)
> `tests/test_runner_modules_contract.py::test_module_graph_is_acyclic` (not yet written)
> `tests/test_runner_modules_contract.py::test_module_size_is_reported` (not yet written)
> `tests/test_runner_modules_contract.py::test_stage1_runner_changes_require_full_check` (not yet written)
> `tests/test_runner_modules_contract.py::test_targeted_selection_of_a_moved_module` (not yet written)
> ```

Stage-2 call, 2026-12-13: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1609 files, 7900 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_runner_modules_contract.py::test_facade_compatibility` (not yet written)
> `tests/test_runner_modules_contract.py::test_facade_forwards_moved_names` (not yet written)
> `tests/test_runner_modules_contract.py::test_kit_role_matches_facade` (not yet written)
> `tests/test_runner_modules_contract.py::test_module_graph_is_acyclic` (not yet written)
> `tests/test_runner_modules_contract.py::test_module_size_is_reported` (not yet written)
> `tests/test_runner_modules_contract.py::test_stage1_runner_changes_require_full_check` (not yet written)
> `tests/test_runner_modules_contract.py::test_targeted_selection_of_a_moved_module` (not yet written)
> ```

Stage-2 call, 2026-12-13: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1609 files, 7906 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1614 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1614 files, 7918 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1614 files, 7918 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1614 files, 7919 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1614 files, 7919 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1614 files, 7919 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1614 files, 7919 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1614 files, 7919 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1614 files, 7920 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1614 files, 7920 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1614 files, 7920 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1614 files, 7920 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1614 files, 7921 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1614 files, 7921 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1614 files, 7922 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1614 files, 7925 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1614 files, 7922 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1614 files, 7923 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1614 files, 7923 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1614 files, 7923 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1614 files, 7925 commits, 12 rules.

Loop attempt: 2026-12-13 — no round was written; the review-loop calls above consumed no stage; audit calls: 9

Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-12-10: struck by the maintainer on 2026-12-10 (plans/changes/go-terms-renewal Q-1): retention grew to 55 days; earlier skipped since 2026-10-30, wire API not measured (bead coding-harness-twdu)); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).

Notice: the data terms of longcat-2.0 expire on 2026-12-14 (1 day left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (1 day left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (1 day left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (1 day left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (1 day left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (1 day left).

Notice: the data terms of beam-free expire on 2026-12-14 (1 day left).

The diff is read in 28 parts of at most 4000 lines each; a seat counts only when every part answered.

glm-5.3-flash failed on part 2 of 28 of the diff: malformed finding output: expected six-cell findings or exactly 'No finding.'; the seat did not read it all

deepseek-v4.1-flash failed on part 6 of 28 of the diff: malformed finding output: expected six-cell findings or exactly 'No finding.'; the seat did not read it all

deepseek-v4.1-flash was asked again with the format reminder: the first answer was malformed

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

From deepseek-v4.1-flash:

deepseek-v4.1-flash's first answer, which was not in the required format:

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1699 files, 8047 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1699 files, 8047 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1699 files, 8048 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1699 files, 8048 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1699 files, 8048 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1699 files, 8048 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1699 files, 8048 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1699 files, 8048 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1699 files, 8048 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1699 files, 8048 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1699 files, 8048 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1699 files, 8050 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1699 files, 8051 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1699 files, 8051 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1699 files, 8059 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1699 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1704 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8069 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1704 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1704 files, 8072 commits, 12 rules.

Loop attempt: 2026-12-14 — no round was written; the review-loop calls above consumed no stage; audit calls: 7

Notice: the data terms of longcat-2.0 expire on 2026-12-14 (1 day left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (1 day left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (1 day left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (1 day left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (1 day left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (1 day left).

Notice: the data terms of beam-free expire on 2026-12-14 (1 day left).

The diff is read in 2 parts of at most 4000 lines each; a seat counts only when every part answered.

deepseek-v4.1-flash failed on part 1 of 2 of the diff: malformed finding output: expected six-cell findings or exactly 'No finding.'; the seat did not read it all

deepseek-v4.1-flash was asked again with the format reminder: the first answer was malformed

deepseek-v4.1-flash failed on part 2 of 2 of the diff: malformed finding output: expected six-cell findings or exactly 'No finding.'; the seat did not read it all

glm-5.3-flash failed on part 2 of 2 of the diff: tools/pi/pi was stopped by the round time limit of 45 minutes (274 seconds were left for this call); the seat did not read it all

substitute glm-5.3-flash for deepseek-v4.1-flash failed: tools/pi/pi was stopped by the round time limit of 45 minutes (274 seconds were left for this call)

deepseek-v4.1-flash failed: malformed finding output: expected six-cell findings or exactly 'No finding.'; the round time limit expired; no substitute starts

deepseek-v4.1-flash failed: malformed finding output: expected six-cell findings or exactly 'No finding.'; no eligible substitute answered

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gemini-decision-1: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gpt-6-luna-decision: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/jev-1.14: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

The answers of mimo-v2.6-pro are saved with the run; the next call resumes this round on the same input without calling them again.

From deepseek-v4.1-flash:

deepseek-v4.1-flash's first answer, which was not in the required format:

The answer was not only six-cell rows; what is not one is kept below as it came.

> | ID | Severity | Dimension | Origin | Where | Finding |
> |---|---|---|---|---|---|
> | RM-T1 | MAJOR | SPEC | base | `scripts/split_compare.py` (`compare`, `_parts`, `_Unqualify`); the pure-move fixture in `tests/test_runner_modules_contract.py` | The tool that is meant to prove a cut is a pure move compares AST shapes and strips a `<module>.` prefix from a read, but it never requires that prefix to be present. A facade body that read `helper()` before the cut and still reads `helper()` after it compares equal, so a cut that moves `helper` out but leaves its facade call sites unqualified passes even though the facade then raises `NameError`; the map check does not refuse it because the bare name is a reference, not a definition. For the same reason a moved body that uses `os`, `dt` or `re` passes when the new module imports none of them: the import check only rejects an import the base file lacks and never an unbound free name. The fixture qualifies every read and imports every name, so neither fault is planted and the comparison cannot go red on the exact breakage the move risks. Mechanism: binding-not-checked; Choke point: make the comparison demand that a read of a name whose home is another module is qualified and that every free name in a moved body is bound by an import carried into the module |
> | RM-T2 | MINOR | SPEC | base | `tests/test_ci.py` (`test_every_script_has_a_caller_or_a_declared_reason`, `test_an_import_by_a_script_counts_as_a_caller`, `_run_orphan_control`) and `tests/test_model_registry_admission.py` (`runner_calls`, `parity_problems`) | The new planted-fault tests exercise the private helpers (`_imported_by_a_script`, `runner_calls`) but no test drives the production call sites on the planted tree: the orphan control calls `_heimatlose_namen` directly and so bypasses the new `imported` subtraction, and the registry parity test still runs on the current bare-name runner. No script in the tree depends on that subtraction today (the imported-only scripts already stand in `OHNE_AUFRUFER`), so dropping the subtraction from `test_every_script_has_a_caller_or_a_declared_reason`, or dropping `runner_sources.name_of` from `parity_problems`, leaves the whole change green. A fault in the integration is therefore invisible. Mechanism: planted-below-callsite; Choke point: call the gate and the parity function on the tree that carries the planted exemption or qualified name |

From deepseek-v4.1-flash:

deepseek-v4.1-flash's second answer, which was not in the required format:

The answer was not only six-cell rows; what is not one is kept below as it came.

> | ID | Severity | Dimension | Origin | Where | Finding |
> |---|---|---|---|---|---|
> | R2-1 | MINOR | SPEC | runner-modules | tests/test_runner_modules_contract.py::test_the_clock_guard_covers_every_module_of_the_map | The check never opens a mapped module. Its repository half only compares the module names from the YAML with `runner_clock_guard.GUARDED_FILES`, which is built from that same YAML through the guard's own regex, so it passes for every listed path although none of those files exists. The asserted fault in the docstring - a module of the map reads the clock outside the runtime guard - cannot turn it red, and the planted half exercises the pure `guarded_files` function on a tree the installed guard never sees, not the live guard. A guard-set that silently stopped tracking the map, or a module that exists but is not guarded, has no evidence here. Mechanism: guard-set-echo; Choke point: tests/test_runner_modules_contract.py::test_the_clock_guard_covers_every_module_of_the_map |
> | R2-2 | MINOR | SPEC | runner-modules | tests/test_runner_modules_contract.py::map_problems and ::module_graph, exercised by test_module_map_matches_tree and test_module_graph_is_acyclic | Three checker branches are dead in every run, so nothing proves they bite: the map check that a moved definition no longer stands in the facade needs a module file that exists while one of its listed definitions still stands in the facade; the purpose/`effects` validation never sees a missing or mistyped entry; and the "reads `sys.modules`" branch of the import-graph check never sees a module that touches it. No module of the map exists yet, and neither planted tree plants any of the three, so deleting all three lines leaves both tests green and a cut could leave the old definition standing in the facade without a red test. Mechanism: unplanted-checker-branch; Choke point: the planted trees in tests/test_runner_modules_contract.py::test_module_map_matches_tree and ::test_module_graph_is_acyclic |
> | R2-3 | MINOR | SPEC | runner-modules | tests/test_runner_modules_contract.py::core_problems, exercised by test_core_modules_follow_the_core_rules | The one allowance the `cores` parameter exists for - a core importing another core - is never exercised: every call passes `cores=set()` (the repository has no core module and every planted source is checked against an empty set), so the `CORE_STDLIB \| cores` union, and the same union in the import branch, could drop the parameter or reject a sibling-core import and the test would stay green. The "lets it import only other cores and these modules" half of the core rule has no evidence. Mechanism: unexercised-cores-allowance |
> | R2-4 | MINOR | SPEC | runner-modules | tests/test_runner_modules_contract.py::test_rename_script_rewrites_patch_sites_and_nothing_else against scripts/split_rename.py::_sites | The plant covers only `setattr` (positional and dotted-string form) and one attribute assignment, although the script also claims `delattr`, `patch.object` and a deletion of `stage2.<name>`. Those three spellings are never planted, so a regression that stopped matching a deletion or `patch.object` would keep the test green while a slice's test file keeps a patch site on the facade and the readers of the moved name are wrong. Mechanism: unplanted-patch-spellings |
> | R2-5 | MINOR | SPEC | runner-modules | tests/test_runner_modules_contract.py::test_compare_script_accepts_a_pure_move against scripts/split_compare.py::_parts and ::_installs_facade | The pure-move fixture's facade carries only `__getattr__`, so the comparison's tolerance for the rest of the forwarding set - the class that refuses an assignment, the statement that installs it on the module object, and the list of moved names - is never exercised. A tolerance that no longer recognises those statements (or a renaming of them) would still pass the planted cases and only surface as a false difference at the first real cut, which is exactly the moment the comparison is meant to be trusted. Mechanism: untested-forwarding-tolerance |

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8087 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1704 files, 8088 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8090 commits, 12 rules.

Loop attempt: 2026-12-14 — no round was written; the review-loop calls above consumed no stage; audit calls: 5

Notice: the data terms of longcat-2.0 expire on 2026-12-14 (0 days left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (0 days left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (0 days left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (0 days left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (0 days left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (0 days left).

Notice: the data terms of beam-free expire on 2026-12-14 (0 days left).

The diff is read in 2 parts of at most 4000 lines each; a seat counts only when every part answered.

mimo-v2.6-flash failed on part 1 of 2 of the diff: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (2700 seconds were left for this call); the seat did not read it all

qwen3.8-flash failed on part 2 of 2 of the diff: the round time limit expired; no further reviewer starts; the seat did not read it all

minimax-m3.1-flash failed on part 2 of 2 of the diff: the round time limit expired; no further reviewer starts; the seat did not read it all

mimo-v2.6-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (2700 seconds were left for this call); the round time limit expired; no substitute starts

mimo-v2.6-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (2700 seconds were left for this call); no eligible substitute answered

qwen3.8-flash failed: the round time limit expired; no further reviewer starts; the round time limit expired; no substitute starts

qwen3.8-flash failed: the round time limit expired; no further reviewer starts; no eligible substitute answered

minimax-m3.1-flash failed: the round time limit expired; no further reviewer starts; the round time limit expired; no substitute starts

minimax-m3.1-flash failed: the round time limit expired; no further reviewer starts; no eligible substitute answered

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gemini-decision-1: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gpt-6-luna-decision: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/jev-1.14: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1704 files, 8092 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8094 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1704 files, 8094 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8094 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8094 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1704 files, 8094 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8094 commits, 12 rules.

Loop attempt: 2026-12-14 — no round was written; the review-loop calls above consumed no stage; audit calls: 6

Notice: the data terms of longcat-2.0 expire on 2026-12-14 (0 days left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (0 days left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (0 days left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (0 days left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (0 days left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (0 days left).

Notice: the data terms of beam-free expire on 2026-12-14 (0 days left).

The diff is read in 2 parts of at most 4000 lines each; a seat counts only when every part answered.

mimo-v2.6-flash failed on part 2 of 2 of the diff: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (573 seconds were left for this call); the seat did not read it all

minimax-m3.1-flash failed on part 2 of 2 of the diff: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (573 seconds were left for this call); the seat did not read it all

mimo-v2.6-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (573 seconds were left for this call); the round time limit expired; no substitute starts

mimo-v2.6-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (573 seconds were left for this call); no eligible substitute answered

minimax-m3.1-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (573 seconds were left for this call); the round time limit expired; no substitute starts

minimax-m3.1-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (573 seconds were left for this call); no eligible substitute answered

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gemini-decision-1: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gpt-6-luna-decision: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/jev-1.14: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

The answers of qwen3.8-flash are saved with the run; the next call resumes this round on the same input without calling them again.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1704 files, 8104 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1704 files, 8105 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1704 files, 8105 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1704 files, 8105 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8105 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1704 files, 8105 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1704 files, 8105 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1704 files, 8105 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8105 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1704 files, 8106 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1704 files, 8106 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8106 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8106 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1704 files, 8106 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1704 files, 8106 commits, 12 rules.

Loop attempt: 2026-12-14 — no round was written; the review-loop calls above consumed no stage; audit calls: 4

Resumed: qwen3.8-flash answered in an earlier attempt of this round on the same input; they are not called again.

Notice: the data terms of longcat-2.0 expire on 2026-12-14 (0 days left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (0 days left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (0 days left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (0 days left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (0 days left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (0 days left).

Notice: the data terms of beam-free expire on 2026-12-14 (0 days left).

The diff is read in 2 parts of at most 4000 lines each; a seat counts only when every part answered.

mimo-v2.6-flash failed on part 2 of 2 of the diff: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (361 seconds were left for this call); the seat did not read it all

minimax-m3.1-flash failed on part 2 of 2 of the diff: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (361 seconds were left for this call); the seat did not read it all

mimo-v2.6-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (361 seconds were left for this call); the round time limit expired; no substitute starts

mimo-v2.6-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (361 seconds were left for this call); no eligible substitute answered

minimax-m3.1-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (361 seconds were left for this call); the round time limit expired; no substitute starts

minimax-m3.1-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/runner-modules/tools/pi/pi was stopped by the round time limit of 45 minutes (361 seconds were left for this call); no eligible substitute answered

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gemini-decision-1: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gpt-6-luna-decision: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/jev-1.14: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

The answers of qwen3.8-flash are saved with the run; the next call resumes this round on the same input without calling them again.
