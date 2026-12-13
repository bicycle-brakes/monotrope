---
title: "Plan — architectural-interview-minimum"
category: plan
status: accepted
implementation_status: done
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-hg6w
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, interview]
---

# Plan — architectural-interview-minimum

```text
For you:     New architectural changes need five answers, even without a new architecture decision record.
Done when:   The gate and its tests enforce five prospectively, and the workflow explains the rule.
Appetite:    3 hours for phase 4, including repairs; then stop.
Not now:     Changing other interview duties or editing AGENTS.md on your behalf.
Pre-mortem:  suppose it failed: most likely because the new cutoff also charged existing changes.
Starts unless you say stop.
```

## Implementation

1. In `scripts/check_interview_minimums.py`, set the architectural minimum to five and use a separately read architectural cutoff only for that class; preserve the existing class cutoff, ADR-owner precedence and five-total rule, and retain the old architectural rule and report non-adoption only when the entry is missing and a run measures an architectural change dated after the gate day, on success and alongside findings, and exit 3 if it is present but invalid; use the later adoption day, exempting that day itself, and name the architectural day in the named-change exemption. Update the module's rule description.
2. In `scripts/adoption.py`, extend the single strict reader to distinguish an absent entry from a present invalid entry, retaining unquoted-date validation and existing callers' behavior.
3. In `tests/test_check_interview_minimums.py`, extend the fixture adoption record and add the ledger tests below, including active and archived changes, `--change`, 0/4/5 answers, an ADR owner, date boundaries including the adoption day itself, invalid dates with a finding in another class, and unaffected classes.
4. In `docs/WORKFLOW.md` and `docs/how-it-works.md`, state the five-answer duty and the separate prospective date; in `prompts/01a-interview.md`, the **orchestrator**, after the accepted implement attempt, makes the matching held-path edit.
5. The **orchestrator**, after the accepted implement attempt, adds `interview-minimums-architectural: <preparation day>` under `adopted` in the human-decided `decisions/adoption.yaml`, using the decision pull request preparation date. Update any affected adoption fixtures in `tests/test_check_interview_minimums.py`; a missing entry in another repository leaves the new rule unadopted and preserves its existing verdicts.
6. The **orchestrator** includes this exact proposed replacement for the 1a gate cell in the pull request, for the maintainer to apply: `the class minimums met — feature ≥ 3 · architectural ≥ 5 from its adoption day · ADR change ≥ 5 (feature with ADR: 5 total) · spike 3 topics or reasoned skip · bounded 1 or reasoned skip — gate interview-minimums`. Do not edit `AGENTS.md`.

Do not change `decisions/gates.yaml`, the existing `interview-minimums` adoption date, ADR files, counting rules or other classes' duties. The new human-decided adoption entry makes this a decision pull request; use its decision template and leave the merge to the maintainer.

Explore fallback: Stage 1 via `claude-code-plan`, Haiku 5.5, because Z.ai returned `unrecognized_model` for GLM 5.3 Flash on 2026-12-05; leak check was clean (`research.md`).

## Criterion ledger

- 1: tests/test_check_interview_minimums.py::test_architectural_without_adr_requires_five — four answers pass after the effective day.
- 2: tests/test_check_interview_minimums.py::test_architectural_five_answers_pass — five answers fail.
- 3: tests/test_check_interview_minimums.py::test_architectural_adr_requires_five_total — five answers fail or fewer pass.
- 4: tests/test_check_interview_minimums.py::test_architectural_cutoff_exempts_stock — a spec dated on or before the effective day is charged.
- 5: tests/test_check_interview_minimums.py::test_architectural_unreadable_date_is_measured — a malformed date is exempted.
- 6: tests/test_check_interview_minimums.py::test_missing_architectural_adoption_preserves_old_rule — an absent entry changes the verdict.
- 7: tests/test_check_interview_minimums.py::test_invalid_architectural_adoption_cannot_measure — an invalid entry yields a measured verdict.
- 8: tests/test_check_interview_minimums.py::test_architectural_cutoff_preserves_other_duties — another class or an ADR owner changes verdict with a missing or valid entry.
- 9: tests/test_check_interview_minimums.py::test_documentation_states_architectural_minimum — a required text omits the rule or prospective scope.
- 10: not a test — phase-6 review compares the pull request body with the exact proposed cell above.
- 11: tests/test_check_interview_minimums.py::test_architectural_uses_later_adoption_day — a spec between the two days is charged.
- 12: tests/test_check_interview_minimums.py::test_named_architectural_exemption_names_its_day — the output reports measurement or names only the gate day.
- 13: tests/test_check_interview_minimums.py::test_missing_architectural_adoption_report_scope — the report is missing on success or findings, or appears without an eligible architectural change.
- 14: not a test — phase-6 review compares the adoption entry with the decision pull request preparation day; a missing entry or different date fails.

## Verification

```sh
python3 -m pytest -q tests/test_check_interview_minimums.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached job with `python3 scripts/jobs.py list` and record its exit; phase 6 reads the pull request body against criterion 10.

## Runner route — 2026-12-06

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-06

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-05 10:12:10–10:14:37 UTC, 147 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 10:20:53–10:22:51 UTC, 118 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 10:27:55–10:29:32 UTC, 97 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-06 15:56:55–15:58:38 UTC, 102 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-06 16:15:41–16:26:33 UTC, 652 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-06 16:26:53–16:39:02 UTC, 729 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_archive_closed_changes.py`, `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_explore_provenance.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_this_repository_adoption.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-06 17:43:14–17:51:01 UTC, 467 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-06 17:51:22–17:57:21 UTC, 358 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-06 17:57:47–18:30:11 UTC, 1944 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-06 18:52:26–18:53:53 UTC, 86 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-06 18:54:14–18:58:17 UTC, 244 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-06 18:58:38–19:28:07 UTC, 1769 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/kit/manifest.yaml` is an input kind the targeted selector does not cover · measured by the runner
