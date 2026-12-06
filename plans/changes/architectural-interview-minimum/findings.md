---
title: "Findings — architectural-interview-minimum"
category: findings
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-06
supersedes: null
superseded_by: null
bead: coding-harness-hg6w
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — architectural-interview-minimum

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1411 files, 6718 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6719 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:c9cc77058614282e605f3ff8de5dccf927df7e6f27c7374bc3db2098158c4eca

Spec review commit: 726fd55df4476e0e24c1f1a4ac8df369ead9e2c1

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC6 and AC7 | AC6 and AC7 cannot both hold when the new adoption entry is missing or invalid. Reading A (AC6 wins): the whole run reports "cannot measure" (exit 3) whenever the entry is absent. Then every feature, spike, bounded change and ADR owner in a repository without the entry loses its verdict solely because of the new class rule, which AC7's refutation names. That includes every repository that takes the kit, since `decisions/adoption.yaml` stays home (ADR 0014 point 5). Reading B (AC7 wins): only architectural changes go unmeasured, and the other classes keep their verdicts. Then a run with no architectural subject succeeds with the entry missing, which AC6's refutation names. A run that holds both findings and an unmeasured architectural change needs one exit code, and the spec does not choose it. | Opus | in spec | — |
| S-2 | MINOR | SPEC | base | spec.md, AC1 | AC1's When-clause holds no answer count. As written, the gate "reports fewer than five counted answers" for every architectural change dated after the day without a changed ADR, including one with five answers, which contradicts AC2. Only the Refuted-by line ("Four counted answers pass") shows the intended condition (fewer than five counted answers → a finding). | Opus | in spec | — |
| S-3 | MINOR | SPEC | base | spec.md, AC8 | The prospective-scope half of AC8 has no refuting case. The refutation names only "five owed only with an ADR" and "omits the architectural minimum". A text that states the five but leaves out the scope, or dates it from the gate's day 2026-10-08 rather than the separate entry, passes. The spec also does not say whether the texts must name the new day. Per Open decisions that day is fixed only at the decision pull request's preparation, so the texts and the record could disagree with nothing to show it. | Opus | in spec | — |
| S-4 | MINOR | SPEC | base | spec.md, Open decisions; Protected areas | The spec gives no key for the separate adoption entry. The adoption record maps gate ids of `decisions/gates.yaml` to days (`scripts/adoption.py` docstring; ADR 0014 consequences, "with its own id"), and the spec keeps the registration unchanged, so the key can be no gate id. The implementer has to invent a name that the human-decided record and every kit repository must then match exactly. It is also unstated which rule holds where a repository's architectural day is earlier than its `interview-minimums` day: an architectural change dated between the two is either subject to five, or exempt as stock of the gate. | Opus | in spec | — |
| S-5 | MINOR | SPEC | base | spec.md, AC4; `scripts/check_interview_minimums.py:505-516`, `:535-539` | The spec does not say what the gate reports for `--change <name>` when the architectural day exempts an architectural change dated after the gate's day: "measured, green" or the exemption line. That exemption line today names only the gate's own day, and so does the success line. The runner's spec gate reads this output, and the implementer must choose it. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6722 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6724 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:67319ec823cadf35d3a20a343833edb340b375d9b5eb39ad3409cdcdc0e4dca2

Spec review commit: 4a5bb0fd428de0f17b30177de71a5e19b5166ac3

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-6 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC4, AC11; Open decisions | The spec does not say what happens to a change dated exactly on the gate's day when the architectural day is on or before it. Then the effective day is the gate's day. This is the usual case for a repository that adopts both entries on the same day. Reading A: AC1's "on or after the effective adoption day" applies as written, so an architectural change dated on the gate's day owes five. But the gate (`scripts/check_interview_minimums.py:465`, subject only when the date is later) and ADR 0014 point 5 ("a change begun on or before that day is exempt from the class minimums") treat that change as stock, exempt from every other class minimum. Reading B: only the architectural day counts the day itself. On the gate's day the existing rule still applies (subject only when the date is later), so that change is exempt and AC1 as written is false for it. AC11's refutation ("dated between an earlier architectural day and the gate day") leaves the gate's day itself undecided. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, AC9; `docs/how-it-works.md:248`, `:250-251` | The words "states that an ADR is required" in AC9's refutation can be read two ways. Reading A: only a text that makes the five answers depend on an ADR refutes AC9, which is how AC10's refutation words it. The class table's "it comes with its decision record (ADR)" and "an `architectural` change always has one" stay. Reading B: any statement that an architectural change requires an ADR refutes AC9. Those lines would then have to go. That changes the definition of the class and contradicts `docs/WORKFLOW.md:86`, which requires an ADR draft in the design phase of an architectural change. A documentation test written to Reading B fails on today's class table without anyone editing it. | Opus | in spec | — |
| S-8 | MINOR | SPEC | base | spec.md, AC10 | The spec does not say what the proposed AGENTS.md cell must state. It only says the cell is "exact" and must not make the five answers depend on an ADR. A cell can give architectural ≥ 3, leave out the rule that it applies only from its adoption day onward, or drop the existing feature, ADR-change, spike or bounded entries, and AC10's refutation still passes. AC9 refutes those same omissions in the other texts. "Exact" refers to no text in the spec, so phase 6 has nothing in the spec to compare the pull request body with. | Opus | in spec | — |
| S-9 | MINOR | SPEC | base | spec.md, AC6; `scripts/check_interview_minimums.py:530-539` | AC6 does not say on which runs the "not adopted" report appears. It could appear on every run in a repository without the entry, including each `make verify` and every `--change` for a feature or bounded change. Or it could appear only on runs that measure an architectural change. AC6 also does not say whether the report appears next to the findings list on exit 1 or only on the success line. The implementer has to choose, and the output in a kit repository differs depending on that choice. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6725 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6728 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:c4586ee7c64b84d5fd32c4d6e9c8e19955ea1fd404165d7bdf80c19f802917e0

Spec review commit: b6d148dc4b3162530a98cfa5fae4d7875b56cb8c

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-10 | [AMBIGUITY] | SPEC | base | spec.md, Protected areas; Open decisions; Definition of Done; `provenance.yaml:146-148`; `docs/WORKFLOW.md:477-482` | The spec does not say whether this pull request writes the `interview-minimums-architectural` line into `decisions/adoption.yaml`. Reading A: it does. The orchestrator adds the line with the preparation day. The file is `human-decided`, so the pull request becomes a decision pull request with the `decide(` title, the `decision` label and the block. The maintainer's merge then puts the five in force in this repository. Reading B: the line is a protected area that this pull request leaves alone, and a later decision pull request adds it. After the merge this repository then runs under AC6. Every full `make verify` prints AC13's "not adopted" report, because three archived architectural changes are dated after 2026-10-08: research-swarm 2026-10-14, adr-repair-check 2026-11-08 and detached-job-launcher 2026-11-24. The Definition of Done check "shown by the pull request's file list" gives opposite results under the two readings. Under A, `decisions/adoption.yaml` must be in the file list. Under B, its presence breaks the protected area. Whether a test pins the new day, as `tests/test_this_repository_adoption.py:19-24` does for the other days, also depends on the reading. | Opus | in spec | — |
| S-11 | [AMBIGUITY] | SPEC | base | spec.md, AC7, AC8; decisions.md S-1 | The spec and the S-1 resolution behind it give different results for an entry that is present but invalid. S-1 says an invalid entry makes the run "cannot measure" (exit 3). It then says "Other classes keep their verdict in both cases", after naming the missing and the invalid entry. Reading A, which the spec takes: AC7 makes the whole run exit 3, and AC8 keeps the other classes' verdicts only when the entry is absent or valid. In a repository with a mistyped architectural day, `--change` then answers "cannot measure" for every feature, spike and bounded change. Reading B, from S-1's second sentence: features, spikes, bounded changes and ADR owners are still measured and keep their findings, and only the architectural minimum goes unmeasured. A run that has both findings and an unmeasured architectural change then needs one exit code, and neither text gives it. A test of "invalid entry, one feature with no answers" expects exit 3 under A. Under B it expects exit 1 with the feature's finding. | Opus | in spec | — |
| S-12 | MINOR | SPEC | base | spec.md, AC12, AC4, Open decisions; `scripts/check_interview_minimums.py:475-480`, `:535-539` | AC12 covers only a named architectural change dated before the architectural day. The Open decisions exempt a change dated on that day as well. The spec does not say what `--change` prints for an architectural change dated exactly on the architectural day and after the gate's day. Today's code counts that change as measured and prints "green". The other possible output is AC12's exemption line naming the architectural day. The proposed day is the decision pull request's preparation day, so this is the output for any architectural change begun on the day the rule lands. No criterion goes red for either output. | Opus | in spec | — |

Stage-2 call, 2026-12-06: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6760 commits, 12 rules.

Stage-2 call, 2026-12-06: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1414 files, 6766 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +8 -1
> - `docs/how-it-works.md` +6 -2
> - `plans/changes/architectural-interview-minimum/plan.md` +12 -12
> - `scripts/adoption.py` +30 -3
> - `scripts/check_interview_minimums.py` +72 -8
> - `tests/test_adoption.py` +37 -0
> - `tests/test_check_interview_minimums.py` +201 -3
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_check_interview_minimums.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .....F........                                                           [100%]
> =================================== FAILURES ===================================
> _______________ test_documentation_states_architectural_minimum ________________
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_documentation_states_architectural_minimum() -> None:
>         # Criterion 9: the workflow and the class overview state the five-answer
>         # architectural minimum with its prospective scope on its own adoption
>         # day, and no text makes the five depend on an ADR or swaps the
>         # architectural day for the gate's. The interview prompt's positive
>         # wording is the orchestrator's held-path edit (plan step 4); the prompt
>         # must at no point tie the five to an ADR.
>         workflow = (REPO / "docs" / "WORKFLOW.md").read_text(encoding="utf-8")
> >       assert "architectural` change owes five from its own adoption day" in workflow
> E       assert 'architectural` change owes five from its own adoption day' in '---\ntitle: "Workflow and model routing — phases and stages"\ncategory: governance\nstatus: current\ncreated: 2026-09... files despite good naming, add an LSP MCP\nserver — and only when that is not enough, think about a semantic index.\n'
>
> tests/test_check_interview_minimums.py:1198: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_check_interview_minimums.py::test_documentation_states_architectural_minimum
> 1 failed, 13 passed in 1.46s
> ```

Stage-2 call, 2026-12-06: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1414 files, 6766 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1414 files, 6773 commits, 12 rules.

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1414 files, 6773 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-06

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L1-1 — `prompts/01a-interview.md` — runner-held path
- L1-5 — `prompts/01a-interview.md` — runner-held path
- L1-11 — `prompts/01a-interview.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L1-1, L1-5, L1-11 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/architectural-interview-minimum@bf2ca2b1/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6773 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +12 -9
> - `docs/how-it-works.md` +4 -3
> - `scripts/check_interview_minimums.py` +2 -2
> - `tests/test_check_interview_minimums.py` +43 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/architectural-interview-minimum/plan.md, plans/changes/architectural-interview-minimum/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L1-2: no fixed line
> - L1-4: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/architectural-interview-minimum/attempt-1-20261206T174226319512Z-f320d13a.md
> ```

Stage-2 call, 2026-12-06: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1414 files, 6774 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/architectural-interview-minimum/plan.md, plans/changes/architectural-interview-minimum/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_adoption.py`, `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - Runner targeted checks: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ........................................................................ [  5%]
> ........................................................................ [ 11%]
> ........................................................................ [ 17%]
> ........................................................................ [ 23%]
> ........................................................................ [ 29%]
> ........................................................................ [ 35%]
> ..........................................F............................. [ 41%]
> ........................................................................ [ 46%]
> ........................................................................ [ 52%]
> ........................................................................ [ 58%]
> ........................................................................ [ 64%]
> ........................................................................ [ 70%]
> ........................................................................ [ 76%]
> ........................................................................ [ 82%]
> ........................................................................ [ 87%]
> ........................................................................ [ 93%]
> ........................................................................ [ 99%]
> ....                                                                     [100%]
> =================================== FAILURES ===================================
> ____________________ test_tool_only_writes_explicit_history ____________________
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-5344/popen-gw4/test_tool_only_writes_explicit0')
>
>     def test_tool_only_writes_explicit_history(tmp_path: Path) -> None:
>         """The tool's only repository write is the explicit history append: no tracker, no git mutation, no model shortcut.
>     
>         Fault this pins: a write outside the explicit history path, a tracker
>         or git write, or a model/API client in the measurement path.
>         """
>         root = _write_repo(tmp_path / "repo")
>     
>         def _tree() -> dict[str, bytes]:
>             found: dict[str, bytes] = {}
>             for path in sorted(root.rglob("*")):
>                 if path.is_file():
>                     found[str(path.relative_to(root))] = path.read_bytes()
>             return found
>     
>         before = _tree()
>         head_before = _head_of(root)
>         done = _record(
>             root,
>             tmp_path,
>             _export(root),
>             dict(SENTINELS),
>         )
>         assert done.returncode in (0, 1)
>     
>         after = _tree()
>         changed = {name for name in set(before) | set(after) if before.get(name) != after.get(name)}
> >       assert changed == {HISTORY_REL}, f"unexpected repository writes: {sorted(changed)}"
> E       AssertionError: unexpected repository writes: ['.git/objects/maintenance.lock', 'docs/research/outcome-test-results.jsonl']
> E       assert {'.git/object...esults.jsonl'} == {'docs/resear...esults.jsonl'}
> E         
> E         Extra items in the left set:
> E         '.git/objects/maintenance.lock'
> E         Use -v to get more diff
>
> tests/test_outcome_test.py:745: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_outcome_test.py::test_tool_only_writes_explicit_history - A...
> 1 failed, 1227 passed in 288.72s (0:04:48)
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/architectural-interview-minimum/attempt-2-20261206T174226319512Z-f320d13a.md
> ```

Stage-2 call, 2026-12-06: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1414 files, 6775 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/check_interview_minimums.py` +10 -1
> - `tests/test_check_interview_minimums.py` +52 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/architectural-interview-minimum/plan.md, plans/changes/architectural-interview-minimum/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `tests/test_check_interview_minimums.py`.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L1-2: tests/test_check_interview_minimums.py::test_named_exemption_follows_the_named_change_only: pytest ended 0 on the baseline's code; red first needs exit 1 with an assertion failure or pytest's own failed outcome; the recorded outcome: the named test passed; no selected call failed
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/architectural-interview-minimum/attempt-3-20261206T174226319512Z-f320d13a.md
> ```

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1414 files, 6778 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-06

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L2-3 — `decisions/gates.yaml`, `docs/adr/0014-a-change-claims-its-adr-files.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L2-3 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/architectural-interview-minimum@bf2ca2b1/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6783 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/governance/gate-catalog.md` +1 -1
> - `tests/test_check_interview_minimums.py` +42 -8
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/architectural-interview-minimum/plan.md, plans/changes/architectural-interview-minimum/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_adoption.py`, `tests/test_check_interview_minimums.py`, `tests/test_gate_catalog.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ........................................................................ [ 32%]
> .................F...................................................... [ 64%]
> ........................................................................ [ 96%]
> .......                                                                  [100%]
> =================================== FAILURES ===================================
> _____________________ test_catalog_matches_declared_gates ______________________
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_catalog_matches_declared_gates() -> None:
>         """Criterion 1: the committed inventory holds every declared gate, exactly once, field by field."""
>         alle = gates()
>         rows = _rows(_generated_block(CATALOG.read_text(encoding="utf-8")))
>         assert len(rows) == len(alle), f"{len(rows)} rows for {len(alle)} declared gates"
> >       assert _drift(alle, rows) == []
> E       assert ['interview-m...ts cut-off."'] == []
> E         
> E         Left contains one more item: 'interview-minimums: reason reads "A feature that merged without its maintainer\'s answers is the guess phase 1a exist...stinct answered records per class, sees ADR paths in every diff state, and holds the stock exempt before its cut-off."'
> E         Use -v to get more diff
>
> tests/test_gate_catalog.py:205: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_gate_catalog.py::test_catalog_matches_declared_gates - asse...
> 1 failed, 222 passed in 22.08s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/architectural-interview-minimum/attempt-1-20261206T185206619725Z-d58ca5f6.md
> ```

Stage-2 call, 2026-12-06: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1414 files, 6783 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/governance/gate-catalog.md` +5 -1
> - `tests/test_check_interview_minimums.py` +4 -4
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/architectural-interview-minimum/plan.md, plans/changes/architectural-interview-minimum/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_check_interview_minimums.py`, `tests/test_gate_catalog.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L2-1: tests/test_check_interview_minimums.py::test_documentation_checks_survive_kit_without_class_overview: pytest ended 0 on the baseline's code; red first needs exit 1 with an assertion failure or pytest's own failed outcome; the recorded outcome: the named test passed; no selected call failed
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/architectural-interview-minimum/attempt-2-20261206T185206619725Z-d58ca5f6.md
> ```

Stage-2 call, 2026-12-06: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1414 files, 6783 commits, 12 rules.

Runner restoration, 2026-12-06: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/architectural-interview-minimum/plan.md, plans/changes/architectural-interview-minimum/spec.md — unchanged

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1414 files, 6789 commits, 12 rules.

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1414 files, 6789 commits, 12 rules.
