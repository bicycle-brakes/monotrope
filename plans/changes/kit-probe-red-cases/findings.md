---
title: "Findings — kit-probe-red-cases"
category: findings
status: draft
implementation_status: none
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-f921
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — kit-probe-red-cases

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1464 files, 6935 commits, 12 rules.

Stage-2 call, 2026-12-07: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1467 files, 6938 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-07

Spec fingerprint: sha256:8b486963d12c337b72ec59c75c49b983cf0ae2089e81562b851bc25b0690dc5e

Spec review commit: ca4a75e57e2661ca5a6f5c786861efcbde73b488

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("is collected"; Refuted-by "either case is absent"); Open decisions; DoD ("records both named cases") | The spec does not say whether a skip is allowed as a third way out, besides portable tests and an exemption. Reading A: "collected" means collected by pytest. Then a `skipif` that fires in the throwaway repository is allowed, following the file-existence precedent `MAKE_SKIP` at `tests/test_workflow_entry.py:176`. The case would leave the red list with no `REIST_NICHT` entry and no cap change. Reading B: "collected" means present in the probe's case map. `_faelle` drops every skipped case (`scripts/kit/probe.py:521-523`), so a skipped case counts as absent and refutes AC1. The Open decisions section names only two routes and does not say whether a skip counts as an exemption, as a portable test, or as neither. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("When the kit probe measures its throwaway repository"); DoD ("a fresh kit probe") | The criterion does not fix how the probe is run, and the two plausible ways can give different results on the same commit. Reading A: the `leerprobe` gate inside `make verify` (`decisions/gates.yaml:110-118`). There the outer runner exports an absolute `PYTHON`, and the tests' inner `bash scripts/verify_all.sh --list` inherits it. Reading B: the bare `python3 scripts/kit/probe.py` that the bead measured with. There `PYTHON` is unset, and `verify_all.sh:55-66` falls back to the first `python3` on PATH that imports PyYAML, because the throwaway repository has no `.venv`. `pruefe` blocks both a red case without a reason (`probe.py:590`) and an exempted case that went green (`probe.py:620`). So an outcome that fits one invocation blocks under the other. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("the probe's existing reason rules and cap remain enforced"); Non-goals ("the probe's policy for other cases") | `research.md` measures `REIST_NICHT` at 52 entries, which equals `DECKEL = 52`. Reading A: the cap check keeps running, and `DECKEL` may be raised from 52 to 54 in plain view with a dated comment, as the comment above `DECKEL` prescribes. Reading B: the "existing cap" means the value 52 stays. Then two entries can only be added by removing two others, which the Non-goals exclude. That closes the exemption route and leaves only portable tests. The spec never says whether raising the cap is in scope. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | base | spec.md, Open decisions; Non-goals ("the runner's behavior", "the reason vocabulary"); Protected areas; AC3 ("reflects the measured cause") | The spec has no branch for a measured cause that neither offered route covers honestly. (a) The cause lies in a mechanism file that travels with the kit, for example `verify_all.sh --list` or `ci_gates.py` failing in a foreign repository. The fix then belongs in the runner or the gate derivation, which the Non-goals and Protected areas exclude. Both a portable rewrite and an exemption would hide a real defect in what the kit hands over, which contradicts the spec's opening sentence. (b) The cause fits none of the three `GRUENDE` terms. `research.md` says the closed set has no term for "the runner cannot be listed in an empty repository", and the comment above `REIST_NICHT` records that a missing term forces a false reason. Yet the vocabulary is frozen. The implementer would have to decide alone whether to widen the scope, pick the nearest reason, or stop. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, Problem; DoD | The spec does not say what to deliver if a fresh probe shows both cases already green. The only measurement (2026-10-27) predates bead coding-harness-4x2c (archive `2026-11-06-verify-absolute-python`). That change made `PYTHON` absolute specifically for "the leerprobe gate's foreign repository" (`verify_all.sh:34-36`). If the red cases no longer reproduce, AC1–AC3 hold without any code change. The spec does not say whether the PR then closes the bead with this change's artifacts only, adds a regression guard, or must pin down the earlier cause. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md, AC3 ("its reason reflects the measured cause"; Refuted-by "an unsupported reason"); DoD ("records both named cases and their outcomes") | The spec never requires the failure message or the cause to be written down anywhere: not in research.md, findings, a commit, or the comment above `REIST_NICHT`/`DECKEL`. The probe itself writes nothing and runs pytest with `--tb=no`. Without a recorded cause, no second reader can build the refuting case "an unsupported reason is accepted", so the first clause of AC3 cannot go red. The DoD's "records" has the same gap: it names no place and no form for the record. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, DoD ("at the measured commit") | The only commit the spec ties to a measurement is `6342532b` (Problem). Reading A: re-run the probe at `6342532b`. That reproduces the original red cases and helps establish the cause, but says nothing about the fix. Reading B: run it at the PR's head commit after the change. That checks the fix, but the commit does not exist yet when the spec is written. The two readings produce different evidence for the same DoD line. | Opus | in spec | — |
| S-8 | MAJOR | SPEC | base | spec.md, AC2 (Refuted-by "a list concealing such a gate passes the relevant coverage"); Non-goals; Protected areas | AC2's refuting input cannot be produced in this repository within scope. A list that hides a gate requires changing `verify_all.sh`/`ci_gates.py` (excluded by the Non-goals) or `decisions/gates.yaml` (a Protected area). The spec does not say how AC2 is to be shown. Options include a fixture tree that the tests build themselves (as the runner tests at `tests/test_ci.py:1315-1319` do), a recorded mutation, or a one-off manual check. It also does not say whether the non-empty guards `assert nicht_lokal` and `assert gar_nicht` must stay. A rewrite that passes over an empty set of non-local gates does not refute AC2 as written. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | base | spec.md, DoD ("`make verify` green"); Non-goals ("Repairing unrelated probe failures") | The DoD and the Non-goals can conflict. `make verify` runs `leerprobe` as a blocking floor gate with `--strict` (`decisions/gates.yaml:110-118`), so any other unexplained red case, orphaned or expired entry, or DRIFT in the probe makes it red. The Non-goals forbid repairing such failures. `research.md` says the probe has not been measured again since the 2026-12-07 cap change. The spec does not say what happens if the fresh probe fails for unrelated reasons: whether the DoD is waived, the scope widens, or the change stops. | Opus | in spec | — |

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1467 files, 6945 commits, 12 rules.

Stage-2 call, 2026-12-07: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1467 files, 6947 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-07

Spec fingerprint: sha256:6aa0912f57f751cfe4ccd7a90e48f21cd2c2a7fffb4e71f0bfa53e376ba80d58

Spec review commit: b5ccebc5a46cd525b7d8d33eb4ca580774c593a7

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-11 | MAJOR | SPEC | base | spec.md, AC1 ("present in the probe's case map"; Refuted-by "absent, skipped"); AC5 ("result") | The strict probe never shows its case map. `main` prints only `v.render()` (`scripts/kit/probe.py:660-662`). That output names red cases without a reason, orphaned or expired entries, and one count. `--messen` prints only the red names (`probe.py:650-657`). `_faelle` drops skipped cases (`probe.py:521-523`), and the throwaway tree with its `junit.xml` is deleted (`probe.py:533-534`). So in either form, a named case that is absent or skipped produces the same output as one that passed: no red line and exit 0. Two of AC1's three refuting states therefore cannot be seen through the invocations the criterion names. The spec does not say how the case map is to be read: calling `fahre()` in process, keeping `junit.xml`, or adding output to the probe (a code change the spec does not list). It also does not say whether AC5's "result" covers each named case's presence and outcome, or only the exit status and verdict. | Opus | in spec | — |
| S-12 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("leaves `PYTHON` unset"); AC3 ("sets `PYTHON`", "preserves that value"; Refuted-by "a changed ... value"); Open decisions | Two caller values fall between AC2 and AC3. (a) An empty `PYTHON=`. `verify_all.sh:38,54-55` and `choose_interpreter` (`scripts/verify_run.py:437`) treat an empty value as unset. Reading A: "unset" means absent from the environment. The probe then passes the empty string on, the child's `verify_all.sh` falls back to PATH's `python3`, and the bare form stays red as it is at the base. Reading B: empty counts as unset. The probe then substitutes `sys.executable`, which AC3 calls a changed value. (b) A relative value such as `PYTHON=.venv/bin/python3`. The child suite runs with `cwd` set to the throwaway repository (`probe.py:510`), where the relative path names nothing. Reading A: "preserves that value" means the same string, and both named cases go red. Reading B: it means the same interpreter, made absolute where the caller stood, as `verify_all.sh:34-41` and `choose_interpreter` already do. Reading B changes the string, which AC3 counts as a refutation. | Opus | in spec | — |
| S-13 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("under Python 3.12 or newer"), AC2 ("the interpreter running the probe"), AC5 ("interpreter"), DoD ("A bare run below Python 3.12"); research.md form C | The probe imports `venv_guard` before PyYAML (`probe.py:38`). When a dependency is missing and the checkout's `.venv/bin/python3` is usable, the guard replaces the process with that interpreter (`scripts/venv_guard.py:114-122`). This works from Python 3.10 on (`sys.orig_argv`, `venv_guard.py:49-54`). So `python3.12 scripts/kit/probe.py` (form C), or a `python3.11` call, can actually run under `.venv/bin/python3`. Reading A: "interpreter" means the one the caller invoked. Form C's record of `python3.12` stands, and a red `python3.11` run counts as "below 3.12" and refutes nothing. Reading B: it means the interpreter that runs after the guard (`sys.executable`). Form C's record then names the wrong interpreter, and a red `python3.11` run that was re-executed into a 3.12-or-newer `.venv` refutes AC1. The readings record different interpreters for the same run and disagree on whether it refutes AC1. | Opus | in spec | — |
| S-14 | [AMBIGUITY] | SPEC | base | spec.md, AC5 ("base and head measurements"); DoD ("Record both forms at the branch base and the pull request head in `research.md`, naming their commits"; "its last commit carries `Closes-Bead`") | The head measurement is recorded in `research.md` inside the same pull request, so the commit that records it becomes the new head. Reading A: "head" is the last code commit, measured before the documentation-only commits that follow it, including the `Closes-Bead` commit. The record then names a commit that is not the pull request's head. Reading B: "head" is the pull request's final head. A file in that commit cannot name the commit itself, so AC5 can only be met by a record kept outside `research.md`. Neither reading says whether repair commits from the later review rounds (phase 6) require a new head measurement. | Opus | in spec | — |
| S-15 | [AMBIGUITY] | SPEC | base | spec.md, DoD ("Capture the original case messages if reproducible; otherwise explicitly record that they were unavailable"); AC5 ("where available"; Refuted-by "an available failure message ... is unrecorded") | "Original" has two readings. Reading A: the base measurement's form C at `122dfd932`. Reading B: the bead's own run of 2026-10-27 at `6342532b`. The Problem lists that run first, and it used a bare `python3` that fails at import today (form B). "Reproducible" and "available" also have two readings. Reading A: what the probe yields as it stands. It runs pytest with `--tb=no` and deletes the throwaway tree (`probe.py:509,533-534`), so the messages are never available, and recording "unavailable" always satisfies AC5. Reading B: reproduced by hand, by building the tree or by running `bash scripts/verify_all.sh --list` with `PYTHON` unset in a copy without `.venv`. The red can be reproduced at the base, so under Reading B the messages are available and must be recorded. Under Reading A, AC5's message clause cannot go red. | Opus | in spec | — |
| S-16 | [AMBIGUITY] | SPEC | base | decisions.md S-8 ("criterion 2 is shown on a fixture tree the tests build themselves"); spec.md AC2, AC4 | S-8 settled a round-1 finding against the earlier numbering. In the current spec, criterion 2 is the hand-down of `PYTHON`, and the fixture runner list is criterion 4. Reading A: S-8 binds the current AC2. The hand-down is then shown by a test that builds a runner tree, following the precedent at `tests/test_ci.py:1315-1319` ("`PYTHON` removed"), and AC4 has no decided way to be shown. Reading B: S-8 binds AC4. AC4 is then shown by a permanent test that builds a fixture tree whose runner conceals a gate that cannot run locally, and makes both named tests fail. Those tests are hard-wired to `RUNNER`, `REPO_ROOT` and `gates()` (`tests/test_ci.py:1306-1309,3359-3361`). AC2 can then be a unit test that doubles `subprocess.run`, as `tests/test_kit_probe.py:23-32` does. The two readings produce different tests. The spec cites only S-10 and does not say which criterion S-8 governs. | Opus | rejected — withdrawn by S-16 in decisions.md | — |

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1467 files, 6953 commits, 12 rules.

Stage-2 call, 2026-12-07: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1467 files, 6955 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-07

Spec fingerprint: sha256:95accb4fc76fc707e57d9fc51140e0fe666ff4fd23011728fe39085622f65cf9

Spec review commit: 9bab005dbe41b84b386784abf5b6fad3aada7439

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-17 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("a relative path resolved to an absolute path"; Refuted-by "or a relative path"); Open decisions ("this matches the runner") | The spec does not say whether a bare name such as `PYTHON=python3` counts as a relative path. Reading A: it does. The probe hands down `<caller cwd>/python3`, which normally names no file. The child's `bash scripts/verify_all.sh --list` then execs a path that does not exist, and both named cases go red under `PYTHON=python3 make verify`. Keeping `python3` unchanged would refute AC3 ("a relative path"). Reading B: it does not count, which is how the runner that the Open decisions cite behaves. `scripts/verify_all.sh:37` says "A bare name (`python3`) stays a PATH lookup", and `choose_interpreter` (`scripts/verify_run.py:433-441`) makes a value absolute only when it contains "/". Under Reading B the bare name is handed down unchanged and the child looks it up on PATH. The two readings lead to different code, and the same AC3 test gives opposite verdicts. | Opus | in spec | — |
| S-18 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("resolved to an absolute path", "the same interpreter"; Refuted-by "a different interpreter") | "Resolved" can be read two ways, and AC1 never measures the reading that breaks things. Reading A: the path is made absolute by joining it to the working directory, as `scripts/verify_all.sh:40` and `scripts/verify_run.py:440` do. `PYTHON=.venv/bin/python3` becomes `<cwd>/.venv/bin/python3`, and the child runs inside the venv. Reading B: symlinks are resolved (`Path.resolve()`, `realpath`), which also counts as "the same interpreter" because it is the same binary. But a venv's `bin/python3` is a symlink to the base interpreter. Started by its real path, that interpreter does not find `pyvenv.cfg` and loses the venv's PyYAML. The child's `ci_gates.py --list` then fails, and both named cases go red. A unit test that doubles `subprocess.run` and reads "same interpreter" as "same file" passes under Reading B. AC1 only measures an absolute `PYTHON` and an unset one, so no criterion refutes Reading B. | Opus | in spec | — |
| S-19 | MAJOR | SPEC | base | spec.md, AC1 (bare form, "if the interpreter after the venv guard ... is Python 3.12 or newer"); AC4; DoD ("Record both forms"; "A run whose post-guard interpreter is below Python 3.12 does not refute criterion 1") | Nothing requires the recorded bare form to run under a qualifying interpreter. On the measuring machine, PATH's `python3` is 3.9.6 (research.md form B). The guard cannot re-exec it, because re-exec needs `sys.orig_argv`, which arrived in Python 3.10 (`scripts/venv_guard.py:49-54`). So the obvious bare command, `python3 scripts/kit/probe.py --strict`, fails at import both before and after the change. A record of that run fills every AC4 field (case absent, exit 1) and meets the DoD, and the DoD's own sentence says it does not refute AC1. The bare clause is the only part of AC1 this change affects, because the gate form was already green at the base (research.md form A). Through the required record, that clause therefore cannot go red. The refuting state would be a bare run at the head under a post-guard interpreter of 3.12 or newer with a named case red, and nothing requires that run to exist. The spec does not say which interpreter the bare form must use, or what happens if no qualifying one is available. | Opus | in spec | — |
| S-20 | MINOR | SPEC | base | spec.md, AC5 ("running `bash scripts/verify_all.sh --list` with `PYTHON` unset in a copy of the kit without `.venv`"; Refuted-by "an unavailable message is recorded without the command tried") | The reproduction does not fix `PATH`. With `PYTHON` unset and no `.venv`, `scripts/verify_all.sh:56-61` uses the first `python3` on `PATH` that can import PyYAML. The failure only reproduces when that `python3` lacks PyYAML, as in form C (3.9.6). If an activated venv or another `python3` with PyYAML comes first on `PATH`, `--list` exits 0. The implementer can then record "unavailable" together with the command they ran and meet AC5, although the messages could be reproduced under form C's `PATH`. So the message clause can be met without reproducing anything. The spec does not say which environment the reproduction must use, or whether its `PATH` must be recorded. | Opus | in spec | — |

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1467 files, 6957 commits, 12 rules.

Stage-2 call, 2026-12-07: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1467 files, 6958 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/kit-probe-red-cases/plan.md` +2 -2
> - `scripts/kit/probe.py` +7 -0
> - `tests/test_kit_probe.py` +62 -2
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_research_currency.py`, `tests/test_this_repository_adoption.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ........................................................................ [ 19%]
> ........................................................................ [ 38%]
> ........................................................................ [ 57%]
> ........................................................................ [ 76%]
> ........................................................................ [ 96%]
> .........F.....                                                          [100%]
> =================================== FAILURES ===================================
> _________ test_only_the_workflow_entry_test_reads_the_kit_probe_switch _________
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_only_the_workflow_entry_test_reads_the_kit_probe_switch() -> None:
>         """Review row L6-2: `HARNESS_KIT_PROBE` exempts one test, not the probe's whole suite.
>     
>         The probe sets the switch for every test process of its throwaway copy; a
>         second reader could vanish from the probe and raise its green quote without
>         anything travelling. Only the probe (which sets it) and this file may name it.
>         """
>         allowed = {Path("scripts/kit/probe.py"), Path("tests/test_workflow_entry.py")}
>         readers = {
>             path.relative_to(REPO_ROOT)
>             for folder in ("scripts", "tests")
>             for path in (REPO_ROOT / folder).rglob("*.py")
>             if "HARNESS_KIT_PROBE" in path.read_text(encoding="utf-8", errors="replace")
>         }
> >       assert readers <= allowed, f"other files read the kit-probe switch: {sorted(readers - allowed)}"
> E       AssertionError: other files read the kit-probe switch: [PosixPath('tests/test_kit_probe.py')]
> E       assert {PosixPath('s...ow_entry.py')} <= {PosixPath('s...ow_entry.py')}
> E         
> E         Extra items in the left set:
> E         PosixPath('tests/test_kit_probe.py')
>
> tests/test_workflow_entry.py:549: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_workflow_entry.py::test_only_the_workflow_entry_test_reads_the_kit_probe_switch
> 1 failed, 374 passed in 43.47s
> ```

Stage-2 call, 2026-12-07: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1467 files, 6958 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/kit-probe-red-cases/plan.md` +2 -2
> - `tests/test_kit_probe.py` +0 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_research_currency.py`, `tests/test_this_repository_adoption.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: gate `leerprobe` (block) exited 2
> BLOCK (1):
>   - 1 red case(s) without a declared reason
>       tests.test_kit::test_the_kit_does_not_describe_the_phases
>       
>       Add them with: python3 scripts/kit/probe.py --messen
>
> INFO  (1):
>   - 1753 of 1806 cases carry into a foreign repository (97 %)
>       mechanismus 129 · bestand 1338 file(s)
>
> BLOCK (1), repeated last:
>   - 1 red case(s) without a declared reason
> ```

Orchestrator note, 2026-12-07: both attempts made the intended change (seven lines in `scripts/kit/probe.py`, tests for criteria 2 and 3). Attempt 1 failed because its test file named the probe's switch, which `tests/test_workflow_entry.py::test_only_the_workflow_entry_test_reads_the_kit_probe_switch` allows only in two files. Attempt 2 failed because the new comment in `scripts/kit/probe.py` names `verify_all.sh`: the word "verify" is the fifth phase name in that kit file, and `tests/test_kit.py::test_the_kit_does_not_describe_the_phases` allows fewer than five (measured: the phase names in the file before and after the change). The next attempt words the comment without a phase name and names the switch nowhere outside the two allowed files.

Stage-2 call, 2026-12-07: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1467 files, 6963 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/kit/probe.py` +7 -0
> - `tests/test_kit_probe.py` +59 -3
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/kit/probe.py:512:30: PTH117 `os.path.isabs()` should be replaced by `Path.is_absolute()`
>     |
> 510 |     # environment stays one. A bare name stays a PATH lookup.
> 511 |     python = umgebung.get("PYTHON") or sys.executable
> 512 |     if "/" in python and not os.path.isabs(python):
>     |                              ^^^^^^^^^^^^^ PTH117
> 513 |         python = os.path.join(os.getcwd(), python)
> 514 |     umgebung["PYTHON"] = python
>     |
>
> scripts/kit/probe.py:513:18: PTH118 `os.path.join()` should be replaced by `Path` with `/` operator
>     |
> 511 |     python = umgebung.get("PYTHON") or sys.executable
> 512 |     if "/" in python and not os.path.isabs(python):
> 513 |         python = os.path.join(os.getcwd(), python)
>     |                  ^^^^^^^^^^^^ PTH118
> 514 |     umgebung["PYTHON"] = python
> 515 |     subprocess.run(
>     |
>
> scripts/kit/probe.py:513:31: PTH109 `os.getcwd()` should be replaced by `Path.cwd()`
>     |
> 511 |     python = umgebung.get("PYTHON") or sys.executable
> 512 |     if "/" in python and not os.path.isabs(python):
> 513 |         python = os.path.join(os.getcwd(), python)
>     |                               ^^^^^^^^^ PTH109
> 514 |     umgebung["PYTHON"] = python
> 515 |     subprocess.run(
>     |
>
> tests/test_kit_probe.py:91:44: PTH117 `os.path.isabs()` should be replaced by `Path.is_absolute()`
>    |
> 89 |     environment = _child_environment(tmp_path, monkeypatch)
> 90 |
> 91 |     relative = "/" in caller_value and not os.path.isabs(caller_value)
>    |                                            ^^^^^^^^^^^^^ PTH117
> 92 |     expected = os.path.join(os.getcwd(), caller_value) if relative else caller_value
> 93 |     assert environment.get("PYTHON") == expected
>    |
>
> tests/test_kit_probe.py:92:16: PTH118 `os.path.join()` should be replaced by `Path` with `/` operator
>    |
> 91 |     relative = "/" in caller_value and not os.path.isabs(caller_value)
> 92 |     expected = os.path.join(os.getcwd(), caller_value) if relative else caller_value
>    |                ^^^^^^^^^^^^ PTH118
> 93 |     assert environment.get("PYTHON") == expected
> 94 |     assert "BEAD_RENDER" not in environment, "the child suite must not see this repository's tracker"
>    |
>
> tests/test_kit_probe.py:92:29: PTH109 `os.getcwd()` should be replaced by `Path.cwd()`
>    |
> 91 |     relative = "/" in caller_value and not os.path.isabs(caller_value)
> 92 |     expected = os.path.join(os.getcwd(), caller_value) if relative else caller_value
>    |                             ^^^^^^^^^ PTH109
> 93 |     assert environment.get("PYTHON") == expected
> 94 |     assert "BEAD_RENDER" not in environment, "the child suite must not see this repository's tracker"
>    |
>
> Found 6 errors.
> ```

Stage-2 call, 2026-12-07: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1467 files, 6963 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/kit/probe.py` +2 -2
> - `tests/test_kit_probe.py` +7 -6
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_research_currency.py`, `tests/test_this_repository_adoption.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: gate `leerprobe` (block) did not run to the end: sh was stopped by the runner's tool limit after 5 minutes
> ```

Stage-2 call, 2026-12-07: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1467 files, 6985 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1467 files, 6923 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1467 files, 6923 commits, 12 rules.
