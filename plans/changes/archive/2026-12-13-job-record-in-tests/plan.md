---
title: "Plan — job-record-in-tests"
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1cza
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, tests]
---

# Plan — job-record-in-tests

```text
For you:     Tests no longer add their subprocesses to the job running the suite.
Done when:   The isolation regression and the three affected cases pass, and the full detached verification passes.
Appetite:    1 hour for phase 4, including repairs; then stop.
Not now:     Other causes of the signal-creation case and changes to production code.
Pre-mortem:  suppose it failed: most likely because the regression never exercises an inherited job record.
Starts unless you say stop.
```

## Implementation

- `tests/conftest.py`: add an autouse fixture using `monkeypatch.delenv` to remove `HARNESS_JOB_RECORD` for each test, allowing tests to set it explicitly and restoring the environment afterward.
- `tests/test_job_record_isolation.py`: add a regression that launches a child pytest with the real `tests/conftest.py` loaded and an inherited sentinel record path, independently of the outer environment. In child tests assert the inherited variable is absent and an explicitly set value reaches invoked code; also assert the parent's value is restored after each test. Prove the inherited-value assertion fails when the new fixture is removed before restoring it and rerunning. Use temporary paths and leave the parent's environment unchanged.
- `tests/test_stage2.py`: leave the existing timeout tests and doubles unchanged. Run the affected cases in a detached job and inspect its record to establish that their process groups were not registered; account for the job's own recorded process group separately.
- Do not touch production launch or containment code, job semantics, or the separately parked signal failure.

Explore used the Stage-1 route `haiku` (`claude-haiku-5-5`); the research record does not state why this route was used.

## Criterion ledger

- 1: tests/test_job_record_isolation.py::test_inherited_job_record_is_isolated — the child test sees the inherited sentinel.
- 2: tests/test_job_record_isolation.py::test_explicit_job_record_is_available — invoked code cannot read the value set by its test.
- 3: tests/test_job_record_isolation.py::test_inherited_job_record_is_isolated — removing the fixture must make the child assertion fail even in a direct parent run.
- 4: not a test — run the three affected existing cases in a detached job, inspect its exit and record, and reject a failure or a test process group in the outer record.

## Verification

```sh
python3 -m pytest -q tests/test_job_record_isolation.py
```

```sh
python3 scripts/jobs.py start -- python3 -m pytest -q tests/test_stage2.py -k 'test_a_timeout_kills_the_whole_process_group or test_a_timeout_does_not_wait_for_an_escaped_descendant or test_a_signal_during_process_creation_leaves_no_child'
```

```sh
python3 scripts/jobs.py start -- make verify
```

Inspect both jobs' exits and outputs; inspect the focused job's record as specified above before phase 6.

## Runner route — 2026-12-13

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-13 02:08:43–02:12:28 UTC, 226 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-13 02:39:48–03:09:25 UTC, 1776 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `tests/conftest.py` is shared test configuration · measured by the runner
2026-12-13 06:36:04–07:14:45 UTC, 2321 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-13 07:15:17–07:15:37 UTC, 20 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-13 07:16:09–07:46:45 UTC, 1836 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `tests/conftest.py` is shared test configuration · measured by the runner
