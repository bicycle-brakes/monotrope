---
title: "Plan — review-scoped-recheck"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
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

1. In `scripts/stage2.py`, use `scripts/findings_reader.py`'s strict heading grammar to identify the latest phase-6 block. One scope function, called only from `review`, selects first/full or re-check/full versus MINOR-only/repair from that block's severity. Resolve the recorded reviewed commit to the verified current head and supply the repair diff, prior findings and shared-mechanism instruction; refuse missing, invalid or unresolvable severity, commit or range before a reviewer call. Preserve the fresh full verification, read-only fresh session, guard evidence, verdict and existing next-step routes. Do not edit the spec-review `review_round_open` rule.
2. In `tests/test_stage2.py`, add provider-free regressions for valid and invalid headings, mixed severities, missing evidence, repair range, scope instructions, session and full-verification boundaries, including the consumed-ladder route. In `docs/WORKFLOW.md`, describe the side-finding procedure, accepted-minor conditions and structural-remedy precedence as well as the new scope.
3. After the accepted implementation attempt, the orchestrator edits held `prompts/04b-review-loop.md` and `prompts/06-review.md` for the same scope and side-finding contract. The orchestrator amends `docs/adr/0017-codex-repairs-taken-findings.md` and `docs/adr/0021-review-swarms-until-clean.md`, and amends criterion 11 and the corresponding non-goal of `plans/changes/ladder-next-step/spec.md`. Keep the round ceilings in their existing decision; update any affected existing consistency tests in `tests/test_stage2.py` and run the checks again. These ADR amendments are proposed until the maintainer merges the decision pull request.
4. The runner updates `plans/changes/review-scoped-recheck/findings.md` with review evidence and `plans/changes/review-scoped-recheck/plan.md` with time. No files are deleted. The orchestrator handles any permitted collecting bead under the repository's tracker ownership rules.

Do not change `scripts/findings_reader.py`'s grammar, model routing, reviewer permissions, guard-test obligations, spec-review rounds, next-step schema or customer instance. Do not create a new ADR number: the maintainer selected amendments to existing records.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_stage2.py
python3 scripts/jobs.py start -- make verify
```

Wait for the detached full verification and inspect its exit before phase 6.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_scoped_recheck_first_review_heading — a prefix or quoted heading narrows the first review.
- 2: not yet written tests/test_stage2.py::test_scoped_recheck_serious_findings — a MAJOR or BLOCKER selects repair scope.
- 3: not yet written tests/test_stage2.py::test_scoped_recheck_minor_repair_range — a minor-only review omits the repair or mechanism.
- 4: not yet written tests/test_stage2.py::test_scoped_recheck_refuses_missing_evidence — missing severity or baseline calls a reviewer.
- 5: not yet written tests/test_stage2.py::test_scoped_recheck_requires_full_verification — a failed full check permits a call.
- 6: not yet written tests/test_stage2.py::test_scoped_recheck_fresh_read_only_session — a prior session is reused.
- 7: not a test — phase-6 review checks the orchestrator procedure and the resulting finding disposition against the workflow.
- 8: not a test — phase-6 review checks the collecting bead and rejected row against the workflow and accepted-limit conditions.
- 9: not a test — phase-6 review checks that serious and ineligible findings remain in the change.
- 10: not a test — phase-6 review checks that the structural-remedy rule remains authoritative in the workflow.
- 11: not yet written tests/test_stage2.py::test_scoped_recheck_consumed_ladder — consumed-ladder re-checks ignore severity or change the next verb.
- 12: not yet written tests/test_stage2.py::test_scoped_recheck_doctrine_consistency — a governing text contradicts the scoped rule or full verification.

## Time used

2026-12-08 18:38:33–18:41:52 UTC, 199 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
