---
title: "Plan — terms-date-in-tests"
category: plan
status: draft
implementation_status: none
date: 2026-12-15
created: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-r5nb
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, tests]
---

# Plan — terms-date-in-tests

```text
For you:     Model terms expiring will no longer make unrelated tests fail.
Done when:   The affected tests pass after real terms expire, and a guard catches real terms in a swarm selection.
Appetite:    2 hours of phase 4 including repair; stop at the limit.
Not now:     Renewing terms or changing production admission and expiry rules.
Pre-mortem:  suppose it failed: most likely because another test still uses a real expiry.
Starts unless you say stop.
```

## Files and steps

1. `tests/test_stage2_swarm.py`: give every declared Go model in the temporary swarm world synthetic admissible terms, preserving cost metadata where present; preserve intentional per-test overrides and subscription fixture behavior. Add the ledger's guard: exercise a selected model outside the default seats, assert its fixture terms are synthetic, then plant its original real record and prove the guard rejects it. Keep the three existing selection assertions.
2. Audit all tests reading `model-endpoints.yaml`, including indirect fixture users, for admission dependent on real expiry. If another file needs a fix, stop and update this plan with its exact path before implementation; do not broaden beyond test code. Keep tests that inspect real declarations and deliberately controlled expiry tests meaningful.
3. `plans/changes/terms-date-in-tests/spec.md` and `plans/changes/terms-date-in-tests/plan.md` record the requirements and implementation; `plans/changes/terms-date-in-tests/findings.md` records later reviews.
4. For the future-date run, use a temporary pytest plugin outside the repository to patch only `stage2.terms_today` before each applicable test. Compute the date later than every parseable real `valid_until` and earlier than the synthetic expiry; fail explicitly if no such date exists. Run all tests identified in step 2, including indirect users; exclude only tests explicitly asserting the real clock or pinning their own terms date, and run those unmodified separately. Record the selected files, exclusions and reasons, date, and exit status in the pull request. Confirm the three original swarm tests run in the future-date set. Do not patch production files or other clocks.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_stage2_swarm.py tests/test_stage2_terms_expiry.py tests/test_stage2_zai_terms.py
python3 scripts/jobs.py start -- make verify
```

Run the future-date plugin and its audited test set as described above; record its exact command with the evidence. Inspect the detached verification job's exit using `python3 scripts/jobs.py list` before phase 6.

## Criterion ledger

- 1: tests/test_stage2_swarm.py::test_finders_use_the_repository_seat_selection — selecting a model with expired real terms causes admission to fail.
- 1: tests/test_stage2_swarm.py::test_online_topics_use_the_three_online_seat_selections — selecting an online model with expired real terms causes admission to fail.
- 1: tests/test_stage2_swarm.py::test_selection_is_frozen_for_the_run_and_recorded — a selected substitute inherits expired real terms.
- 2: not yet written tests/test_stage2_swarm.py::test_swarm_selected_terms_are_synthetic — a selected model retains its original real record.
- 3: not a test — the audited future-date run and unmodified expiry-boundary tests in Verification fail on a surviving real-expiry dependency or lost boundary coverage.
- 4: not a test — audit real-declaration checks and run them with both controlled dates; a date-dependent result fails the comparison.

## What stays untouched

Production scripts, `model-endpoints.yaml`, the terms ADR and unrelated test behavior stay unchanged.

## Explore route

On 2026-12-15 exploration used the Stage-1 route `haiku`, model `claude-haiku-5-5`; the reason for the route is not recorded in `research.md`.

## Time used

2026-12-15 03:27:56–03:30:27 UTC, 151 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
