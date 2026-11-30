---
title: "Findings — ledger-adoption-date"
category: findings
status: draft
implementation_status: none
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-11-28
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-64fa
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — ledger-adoption-date

Stage-2 call, 2026-11-28: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1325 files, 6215 commits, 12 rules.

Stage-2 call, 2026-11-28: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6217 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-28

Spec fingerprint: sha256:2d47815fd2c734ddbc9c48035c5c7188b9a27fce80b8dd482f6cfa88a94a3c35

Spec review commit: f6ec03e28d8d19ffeea1bf3fee230a9334179bff

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | `spec.md`, criterion 8 | Criterion 8 says the workflow "identifies the repository's recorded adoption date". This has two readings. Reading A: the "Criterion tests" row (`docs/WORKFLOW.md:538`) gives this repository's value as a literal: "archived plans dated before 2026-10-29 without one are exempt". The interview-minimums paragraph does the same with "here **2026-10-08**" (`docs/WORKFLOW.md:107`), and the row test then checks that "2026-10-29" is in the row. Reading B: the row names no date but says where it comes from: the `criterion-ledger` entry of `decisions/adoption.yaml`, read per repository through `scripts/adoption.py`. The reason would be that `docs/WORKFLOW.md` and `tests/test_check_criterion_ledger.py` travel as mechanism (`scripts/kit/manifest.yaml:62`, `:234`) while the record stays as stock (`:383`). The row test then checks for the record's path. Under A, every instance's workflow states a date that is not its own. Under B, the workflow never states this repository's governing day. | Opus | in spec — reading A, criterion 8 names source and current value (bounded standing grant) | — |
| S-2 | MINOR | SPEC | base | `spec.md`, criterion 8 | The refutation catches only two cases: the old date still shown as the governing boundary, or a missing decision requirement. Take a row that drops the date and names no source, such as "archived plans dated before the cut-off without one are exempt; moving it is a decision pull request". It triggers neither clause, but it does not identify the recorded adoption date. So the positive half of the criterion cannot go red as written. | Opus | in spec — criterion 8 refutation covers a row without source or value | — |
| S-3 | MINOR | SPEC | base | `spec.md`, criterion 6 | The gate already has its own exit-3 cases: a root that is not a directory, a root without `plans/changes/`, and a `plans/changes/` that cannot be listed (`scripts/check_criterion_ledger.py:313-324`). The spec does not say whether the record check runs before or after them. An empty or missing root has no record either. So it could report "has no plans/changes/ directory" or the `decisions/adoption.yaml` remedy, and the refutation clause "the diagnostic or exit differs" would fail one of them. The spec also does not say what happens to ledger findings when the record cannot be read: are they still listed next to the not-measured line, or does that line stand alone? The builder has to decide both. | Opus | in spec — criterion 6: root checks first, record check after | — |
| S-4 | MINOR | SPEC | base | `spec.md`, Definition of Done | The Definition of Done asks the pull request to disclose only the widening from 2026-10-11 to 2026-10-29. It says nothing about the second behaviour change that criterion 6 brings. Before, a repository whose `decisions/adoption.yaml` has no `criterion-ledger` entry was measured against the constant. Now that repository gets exit 3 from a blocking gate, so `make verify` turns red. `research.md` names this effect ("An instance without the record is red, not green"), and the gate travels as mechanism to instances such as LakeSwitch. The builder is left to decide whether the pull request and the workflow row tell such a repository to add the entry. | Opus | in spec — Definition of Done states the exit-3 change | — |

Stage-2 call, 2026-11-28: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6219 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-28

Spec fingerprint: sha256:fb6399c95fabe1e56abdd0ff6046e5aa72328f715d301eeae1372b4b212848f9

Spec review commit: bd9bc4b2da2145b58399fd884c25ba00893f3677

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-5 | MINOR | SPEC | base | `spec.md`, criterion 6 | Round 1 (S-3) asked two questions, and the criterion 6 repair answered only the first, which check runs first. It still does not say whether ledger findings are listed when the adoption record cannot be read and the tree also has live plans or archived ledgers with findings. Reading A: the record is checked right after the root checks and before any plan is measured. The gate prints only `criterion-ledger: not measured — <record remedy>`, as `check_interview_minimums.py:388-390` and `check_question_context.py:345-347` do. Reading B: plans that do not need the day (live plans, archived plans with a ledger) are measured anyway. Their findings are printed next to the not-measured line, and the run exits 3. The refutation "the diagnostic or exit differs" holds against a test that checks for the not-measured line, the remedy and exit 3 under both readings. So the criterion does not choose, and the builder will. | Opus | in spec — reading A in criterion 6 (record before any plan; no findings listed when unreadable) (bounded standing grant) | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> The review found one gap. In criterion 6, round 1's S-3 asked two questions and the repair answered only the first, which check runs first. The second, what happens to ledger findings when the adoption record can't be read, is still open.

Stage-2 call, 2026-11-28: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1328 files, 6221 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-28

Spec fingerprint: sha256:2e907f809f21f9e212f9e7c49279341b7f2894a0eb60bf7c2a66daa864f3ee23

Spec review commit: 57a18ceb564e573e775a114379f0a87fc7d848d5

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-6 | [AMBIGUITY] MINOR | SPEC | base | `spec.md`, criteria 2 and 3 | Criteria 2 and 3 give opposite verdicts on the same plan. Criterion 2 exempts an archived ledgerless plan holding "exactly one valid, unquoted header date before the recorded adoption date"; criterion 3 refuses the exemption when "its header date is … quoted, commented". A line `date: 2026-10-20 # old` is a YAML date and unquoted (the gate's reader accepts exactly that form in `decisions/adoption.yaml`), so criterion 2 is satisfied while criterion 3 names it commented; likewise `date: 2026-10-20` beside `date: "2026-10-21"` is exempt under criterion 2's "exactly one valid, unquoted header date" and refused under criterion 3's "quoted". The existing gate and `tests/test_check_criterion_ledger.py` (the exemption cases) treat the first as a finding and the second as exempt, so one of the two criteria has to give, and the spec never says which. Read criterion 2 as a YAML-value statement and a plan dated 2026-10-20 with a trailing comment must be exempted — a verdict the current test forbids. | deepseek-v4.1-flash | in spec — criteria 2 and 3 state the exact line rule (quoted line not a date line; comment refuses) (bounded standing grant) | — |
| S-7 | MINOR | SPEC | base | `spec.md`, acceptance criteria 7–8 | No criterion covers the gate's own prose, so whether it moves is left to the implementer. Criterion 7 forbids the run summary naming the old date and criterion 8 forbids the workflow row naming it, but `scripts/check_criterion_ledger.py` keeps a module docstring sentence "from 2026-10-11 on, after it is archived too" and an `exempt_by_date` docstring "before the cut-off exempts" that state the constant as the rule; `research.md` lists both as needing an update, the spec does not. The script travels as mechanism, so an instance would read this repository's 2026-10-11 out of its own copy while its gate uses its own record. A phase-6 reviewer can neither require nor reject a stale sentence, and no acceptance criterion turns red on it. | deepseek-v4.1-flash | in spec — criterion 9 covers both gate docstrings (fourth round, maintainer 2026-11-29) | — |

Stage-2 call, 2026-11-29: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6223 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-29

Spec fingerprint: sha256:3c863f93a35c21b946907d476dd9d1f74e38862e146554d6e40d1db820bfcb75

Spec review commit: be63430917c5c6283ce84b51f1156a8fd4ac5227

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-8 | MINOR | SPEC | base | `spec.md`, criterion 9 | Criterion 9 makes two demands. The positive half: both docstrings name the recorded adoption date from `decisions/adoption.yaml` as the boundary. The negative half: they name no fixed date. The refutation only tests the negative half ("either docstring names 2026-10-11 or another fixed date"), so the positive half can never fail. Take the `exempt_by_date` docstring exactly as it stands today (`scripts/check_criterion_ledger.py:259-261`): "with a real calendar date before the cut-off exempts (decisions.md Q-2)". It names no fixed date, so it passes the refutation without any edit. Yet it does not name `decisions/adoption.yaml`, and it still cites the old 2026-10-11 decision (Q-2 of `criterion-test-ledger`) as the source. This is the sentence S-7 raised. The same holds for the module docstring: delete "from 2026-10-11 on," at line 12, keep "before the cut-off" at line 34, and it passes too, though it never names the record. No input exists that fails this criterion for a docstring that names no source, so phase 6 can neither require nor reject that wording. Round 2 found the same gap in criterion 8 (S-2). | Opus | in spec — criterion 9 refutation requires the named source in both docstrings (final draft after round 4) | — |

Stage-2 call, 2026-11-29: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1328 files, 6230 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +1 -1
> - `plans/changes/ledger-adoption-date/plan.md` +4 -3
> - `scripts/check_criterion_ledger.py` +42 -24
> - `tests/test_archive_closed_changes.py` +7 -0
> - `tests/test_check_criterion_ledger.py` +140 -14
> - `tests/test_stage2.py` +5 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ......F...                                                               [100%]
> =================================== FAILURES ===================================
> ________________ test_recorded_adoption_date_controls_exemption ________________
> [gw4] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/ledger-adoption-date/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4247/popen-gw4/test_recorded_adoption_date_co0')
>
>     def test_recorded_adoption_date_controls_exemption(tmp_path: Path) -> None:
>         """The recorded day is the one boundary: changing the record moves it, and
>         the recorded day itself stays subject. Fault: a hard-coded boundary leaves
>         the record without effect, or exempts a plan dated on the recorded day."""
>         # a different configured day exempts the day before it, not the day itself
>         root = _tree(tmp_path / "moved")
>         _put(root, RECORD, _adoption("2026-10-20"))
>         _put(root, "plans/changes/archive/before/plan.md", "---\ntitle: plan\ndate: 2026-10-19\n---\n\n# Plan\n")
>         done = _run(root)
>         assert done.returncode == 0, done.stdout
>         assert "1 archived plan dated before 2026-10-20 exempt" in done.stdout, done.stdout
>         root = _tree(tmp_path / "same-day")
>         _put(root, RECORD, _adoption("2026-10-20"))
>         _put(root, "plans/changes/archive/on-the-day/plan.md", "---\ntitle: plan\ndate: 2026-10-20\n---\n\n# Plan\n")
>         done = _run(root)
>         assert done.returncode == 1, done.stdout
>         assert 'has no "## Criterion ledger" section' in done.stdout, done.stdout
>         # this repository's recorded 2026-10-29 widens the exemption to 2026-10-28
>         root = _tree(tmp_path / "widened")
>         _put(root, RECORD, _adoption("2026-10-29"))
>         _put(root, "plans/changes/archive/widened/plan.md", "---\ntitle: plan\ndate: 2026-10-28\n---\n\n# Plan\n")
>         _put(root, "plans/changes/archive/still-held/plan.md", "---\ntitle: plan\ndate: 2026-10-29\n---\n\n# Plan\n")
>         done = _run(root)
>         assert done.returncode == 1, done.stdout
> >       assert "1 archived plan dated before 2026-10-29 exempt" in done.stdout, done.stdout
> E       AssertionError: plans/changes/archive/still-held/plan.md: plans/changes/archive/still-held/plan.md has no "## Criterion ledger" section — add it, with one entry per criterion and proof
> E         
> E       assert '1 archived plan dated before 2026-10-29 exempt' in 'plans/changes/archive/still-held/plan.md: plans/changes/archive/still-held/plan.md has no "## Criterion ledger" section — add it, with one entry per criterion and proof\n'
> E        +  where 'plans/changes/archive/still-held/plan.md: plans/changes/archive/still-held/plan.md has no "## Criterion ledger" section — add it, with one entry per criterion and proof\n' = CompletedProcess(args=['/Users/mikypiky/coding-harness/.claude/worktrees/ledger-adoption-date/.venv/bin/python3', '/Us...ledger" section — add it, with one entry per criterion and proof\n', stderr='criterion-ledger: 1 findings in 1 plan\n').stdout
>
> tests/test_check_criterion_ledger.py:201: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_check_criterion_ledger.py::test_recorded_adoption_date_controls_exemption
> 1 failed, 9 passed in 0.58s
>
> Standard error, last lines:
> Exception ignored in atexit callback: <function cleanup_numbered_dir at 0x1063a1580>
> Traceback (most recent call last):
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/ledger-adoption-date/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 372, in cleanup_numbered_dir
>     try_cleanup(path, consider_lock_dead_if_created_before)
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/ledger-adoption-date/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 341, in try_cleanup
>     maybe_delete_a_numbered_dir(path)
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/ledger-adoption-date/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 293, in maybe_delete_a_numbered_dir
>     rm_rf(garbage)
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/ledger-adoption-date/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 168, in rm_rf
>     shutil.rmtree(str(path), onexc=onerror)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 759, in rmtree
>     _rmtree_safe_fd(stack, onexc)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 674, in _rmtree_safe_fd
>     topfd = os.open(name, os.O_RDONLY | os.O_NONBLOCK, dir_fd=dirfd)
>             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/ledger-adoption-date/tests/stand_in_log_guard.py", line 134, in os_open
>     check(path, "os.open")
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/ledger-adoption-date/tests/stand_in_log_guard.py", line 119, in check
>     raise RawStandInLogAccess(message)
> stand_in_log_guard.RawStandInLogAccess: raw os.open of the declared stand-in counter calls.jsonl.counts.json at /Users/mikypiky/coding-harness/.claude/worktrees/ledger-adoption-date/.venv/lib/python3.12/site-packages/_pytest/pathlib.py:168: use atomic_test_log.append_counted
> ```

Stage-2 call, 2026-11-29: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1328 files, 6237 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/ledger-adoption-date/plan.md` +4 -3
> - `scripts/check_criterion_ledger.py` +5 -0
> - `tests/test_check_criterion_ledger.py` +2 -1
>
> Diagnostics:
> ````text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [question-context] $ python3 scripts/check_question_context.py
>   - plans/changes/ledger-adoption-date/decisions.md: Q-1 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
> question-context NOT MEASURED: 1 unreadable evidence — exit 3, nothing measured.
> ── [question-context] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 70360 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:85:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 180]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 442]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:71:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:136:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:136:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:136:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:137:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:138:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:139:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ````

Stage-2 call, 2026-11-29: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1328 files, 6238 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/ledger-adoption-date/plan.md` +4 -3
> - `scripts/check_criterion_ledger.py` +0 -5
> - `tests/test_check_criterion_ledger.py` +1 -3
>
> Diagnostics:
> ````text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [question-context] $ python3 scripts/check_question_context.py
>   - plans/changes/ledger-adoption-date/decisions.md: Q-1 — the record states no decision statement beginning `In the context of`; the recording day cannot be read
> question-context NOT MEASURED: 1 unreadable evidence — exit 3, nothing measured.
> ── [question-context] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 70407 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:85:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 180]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 442]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:71:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:136:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:136:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:136:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:137:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:138:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:139:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ````

Stage-2 call, 2026-11-29: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1328 files, 6241 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +1 -1
> - `plans/changes/ledger-adoption-date/plan.md` +3 -3
> - `scripts/check_criterion_ledger.py` +40 -22
> - `tests/test_archive_closed_changes.py` +6 -0
> - `tests/test_check_criterion_ledger.py` +117 -12
> - `tests/test_stage2.py` +5 -0
>
> Diagnostics:
> ````text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [criterion-ledger] $ python3 scripts/check_criterion_ledger.py
> plans/changes/ledger-adoption-date/plan.md: criterion 9 has no entry in the ledger — hold it by a test, a not-yet-written or a not-a-test entry
> ── [criterion-ledger] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 70450 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:85:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 180]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 442]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:71:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:136:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:136:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:136:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:137:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:138:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:139:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ````

Stage-2 call, 2026-11-29: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1328 files, 6243 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1328 files, 6252 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1328 files, 6252 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1328 files, 6252 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1328 files, 6252 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1328 files, 6252 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1328 files, 6252 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1328 files, 6253 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1328 files, 6253 commits, 12 rules.
