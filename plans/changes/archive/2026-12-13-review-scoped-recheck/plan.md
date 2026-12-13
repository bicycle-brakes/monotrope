---
title: "Plan — review-scoped-recheck"
status: accepted
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-har2
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, review]
---

# Plan — review-scoped-recheck

```text
For you:     Minor-only review repairs receive a focused re-check; serious findings retain a full review.
Done when:   Scope, side-finding and doctrine checks pass with a fresh full verification.
Appetite:    6 hours of phase 4 including repairs; stop at the limit.
Not now:     Changing review round limits, model routing or reviewer confinement.
Pre-mortem:  suppose it failed: most likely because the previous review's scope evidence was read incorrectly.
Starts unless you say stop.
```

Phase 4 waits for a current spec review and the interview and ADR gates; the card does not override them.

## Build sequence

1. In `scripts/stage2.py`, use `scripts/findings_reader.py`'s strict phase-6 heading grammar and one scope function called only by `review`. The first review is whole-change. A re-check narrows only when every preceding row has Severity exactly `MINOR`, and the reviewed commit and repair range are reliable; otherwise review the whole change and record the fallback reason in the call line. A clean preceding block, missing or unreadable evidence, non-ancestor baseline, or merge with conflict resolution all fall back. Inspect first-parent commits after the baseline: exclude clean merges of main and include the change's non-merge commits. If conflict resolution cannot be established reliably, fall back. Do not edit the spec-review `review_round_open` rule.
2. For a narrowed call, pass the range and the list of files changed by those non-merge commits, and only the preceding block's `fixed` or `taken` rows; instruct the read-only reviewer to inspect the tree and each addressed finding's shared mechanism. Do not inject a diff, so the existing 4,000-line diff cut does not apply. Preserve full verification, fresh read-only sessions, guard evidence, verdicts and next-step routes.
3. In `scripts/check_finding_duplicates.py`, extend the existing findings gate to reject phase-6 moved-to-bead rows unless Severity is exactly `MINOR`, and reject more than one distinct collecting bead id across the change's phase-6 blocks. In `tests/test_finding_duplicates.py`, test both faults and valid same-bead rows, including rows in different phase-6 blocks. In `tests/test_stage2.py`, add provider-free tests for scope selection, range, files, findings, fallback, verification, session and consumed-ladder boundaries. In `docs/WORKFLOW.md`, specify the side-finding procedure, accepted-minor conditions, structural-remedy precedence and the by-hand night and spike paths, whose orchestrator records the selected scope in its request and block.
4. After the accepted implementation attempt, the orchestrator edits held `prompts/04b-review-loop.md` and `prompts/06-review.md` for the scope and side-finding contract. The orchestrator amends `docs/adr/0017-codex-repairs-taken-findings.md` and `docs/adr/0021-review-swarms-until-clean.md`, and amends criterion 11 and the corresponding non-goal of `plans/changes/ladder-next-step/spec.md`. Keep round ceilings in their existing decision; update affected consistency tests and run the checks again. These ADR amendments are proposed until the maintainer merges the decision pull request.
5. The runner updates `plans/changes/review-scoped-recheck/findings.md` with review evidence and `plans/changes/review-scoped-recheck/plan.md` with time. No files are deleted. The orchestrator handles any permitted collecting bead under the repository's tracker ownership rules.

Do not change `scripts/findings_reader.py`'s grammar, `prompts/07-commit.md`'s transition, ADR 0025's full verification rule, model routing, reviewer permissions, guard-test obligations, spec-review rounds, next-step schema or customer instance. Do not create a new ADR number: the maintainer selected amendments to existing records.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_stage2.py tests/test_finding_duplicates.py
python3 scripts/jobs.py start -- make verify
```

Wait for the detached full verification and inspect its exit before phase 6.

## Criterion ledger

- 1: tests/test_stage2.py::test_scoped_recheck_first_review_heading — a prefix or quoted heading narrows the first review.
- 2: tests/test_stage2.py::test_scoped_recheck_serious_findings — non-MINOR severity or a rejected MAJOR selects a whole-change review.
- 3: tests/test_stage2.py::test_scoped_recheck_minor_repair_range — a qualifying minor-only review omits the repair or mechanism.
- 4: tests/test_stage2.py::test_scoped_recheck_uncertain_evidence_falls_back — clean or uncertain evidence narrows, refuses, or hides the fallback reason.
- 5: tests/test_stage2.py::test_scoped_recheck_requires_full_verification — a failed full check permits a call.
- 6: tests/test_stage2.py::test_scoped_recheck_fresh_read_only_session — a prior session is reused.
- 7: not a test — phase-6 review checks the orchestrator's judgement and disposition against the workflow and accepted-limit conditions.
- 8: tests/test_finding_duplicates.py::test_moved_findings_require_minor_and_one_bead — a moved MAJOR or two collecting beads pass.
- 9: not a test — phase-6 review checks that serious and ineligible findings remain in the change.
- 10: not a test — phase-6 review checks that the structural-remedy rule remains authoritative in the workflow.
- 11: tests/test_stage2.py::test_scoped_recheck_consumed_ladder — consumed-ladder re-checks ignore severity or change the next verb.
- 12: tests/test_stage2.py::test_scoped_recheck_doctrine_consistency — a listed governing text contradicts the scoped rule or full verification.
- 13: tests/test_stage2.py::test_scoped_recheck_repair_inputs — range, files or addressed rows are missing, or rejected and older rows are included.
- 14: not a test — phase-6 review checks the by-hand instructions and recorded scope against the workflow.

## Open after the implementation attempt (2026-12-08)

[DECISION] The ADR amendments of build step 4 cannot land as the records stand.
The recorded answer to the ADR question is `no`
(`decisions/answers/review-scoped-recheck/adr.yaml`), and the gate
`interview-minimums` was red because the spec header claimed ADR 0017 and
ADR 0021 under `adr_files`. The implementation attempt removed that header line
so the header agrees with the answer. An edit under `docs/adr/` now needs the
claim back, an answer that allows it and five counted interview records
(`decisions.md` holds four). The maintainer decides before step 4 edits an ADR.

Also left for step 4: the two prompts, criterion 11 of ladder-next-step, and
adding each amended text to `SCOPED_DOCTRINE` in `tests/test_stage2.py`. Until
then the test of criterion 12 reads `docs/WORKFLOW.md` only.

## Time used

2026-12-08 18:38:33–18:41:52 UTC, 199 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 19:25:47–19:29:13 UTC, 207 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 20:55:48–21:52:50 UTC, 3421 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-08 23:27:48–2026-12-09 00:35:59 UTC, 4091 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 00:36:44–02:36:57 UTC, 7213 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-09 10:20:03–11:08:36 UTC, 2913 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 11:08:58–12:09:03 UTC, 3604 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-09 13:48:35–15:22:30 UTC, 5635 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-09 16:31:01–16:56:59 UTC, 1558 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-09 19:20:58–19:58:32 UTC, 2254 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_finding_duplicates.py`, `tests/test_findings_per_model.py`, `tests/test_findings_reader_grammar.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `finding-duplicates` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 22:47:06–23:03:45 UTC, 999 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_finding_duplicates.py`, `tests/test_findings_per_model.py`, `tests/test_findings_reader_grammar.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `finding-duplicates` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-10 00:19:03–00:20:16 UTC, 73 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 00:20:54–00:28:06 UTC, 432 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_finding_duplicates.py`, `tests/test_findings_per_model.py`, `tests/test_findings_reader_grammar.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `finding-duplicates` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-10 02:07:58–02:11:29 UTC, 211 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_finding_duplicates.py`, `tests/test_findings_per_model.py`, `tests/test_findings_reader_grammar.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `finding-duplicates` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
