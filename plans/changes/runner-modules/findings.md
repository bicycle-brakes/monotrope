---
title: "Findings — runner-modules"
category: findings
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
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
