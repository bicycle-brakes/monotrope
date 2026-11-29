---
title: "Findings — ledger-adoption-date"
category: findings
status: draft
implementation_status: none
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-11-28
updated: 2026-11-29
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
