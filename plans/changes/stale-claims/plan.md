---
title: "Plan — stale-claims"
status: draft
implementation_status: none
date: 2026-12-06
last_reviewed: 2026-12-06
updated: 2026-12-06
supersedes: null
superseded_by: null
bead: coding-harness-3npe
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-06"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, beads, night-run]
---

# Plan — stale-claims

```text
For you:     Stale claimed work and parked lanes become visible when sessions start, at night and in handovers.
Done when:   Stale, parking, lane-limit and handover regressions pass and make verify is green.
Appetite:    Three hours of phase 4 including repairs; stop at the limit.
Not now:     Automatic cleanup, a new scheduler or changes to tracker ownership.
Pre-mortem:  suppose it failed: most likely because incomplete branch data was mistaken for a clean result.
Starts unless you say stop.
```

## Build sequence and files

This bounded change has no design or ADR. The tracker ownership rule remains in force: the authorised writer parks work and pushes tracker writes; a refused write stops the operation. The exception records the maintainer's quoted order; software cannot authenticate who gave it.

1. Create `scripts/stale_claims.py`: read live tracker data and the recorded branch, fetch origin quietly, calculate elapsed age from commits not on `origin/main` (or claim time), report missing branches and failed reads, and expose one shared check and authorised parking operation. Resolve local and origin copies of the recorded branch without treating an unrelated branch as a match; report absent or unreadable data rather than guessing.
2. Change `scripts/new_change.py`: use one configurable N, create worktree `.claude/worktrees/<name>`, branch `feat/<name>` from `origin/main`, change folder and tracker claim; record `branch: <name>`, recover from partial failure, and report when tracker tools are absent. Add `--resume <bead>` to reuse a parked branch and remove its label. Count all in-progress and labelled parked beads, refuse either cap and name parked lanes; `--over-limit "<reason>"` applies only to this invocation, parks the oldest eligible lane, records the reason on both beads, and stops on a running job or refused write. Keep parked beads out of automatic ready selection, while allowing explicit resumption.
3. Create `tests/test_stale_claims.py` and `tests/test_new_change_claims.py` with isolated tracker and Git fixtures, including boundaries, main-only commits, stale cached refs, missing data, refused writes, resumption and both caps. Change `tests/test_hook_behaviour.py` to cover the session-start and handover interfaces.
4. After the accepted implementation attempt, the orchestrator changes `tools/claude-code/hooks/beads-start.sh` to run the check and surface failures; `tools/claude-code/hooks/handover.sh` and `tools/claude-code/skills/handover/SKILL.md` to show all claims, branch, age and exceptions; and `docs/WORKFLOW.md` to specify the shared wake check and count, parking, ready selection, resumption and sole lane-start entry point. The orchestrator changes `tools/claude-code/README.md` to describe the updated display and reinstalls with `tools/claude-code/install.sh` where applicable. These integration paths are assigned to the orchestrator, never the implementation attempt.

No existing file is deleted. Do not edit actual tracker records as fixtures, delete branches or worktrees, create a scheduler, alter tracker ownership or park a lane merely for age. Preserve existing work on a failed operation; expose any cleanup failure rather than claiming success.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_stale_claims.py tests/test_new_change_claims.py tests/test_hook_behaviour.py
python3 scripts/jobs.py start -- make verify
```

The detached full run must finish green before phase 6.

## Criterion ledger

- 1: not yet written tests/test_stale_claims.py::test_start_reports_stale_and_branchless_claims — missing branch or exact 168-hour boundary is omitted.
- 2: not yet written tests/test_stale_claims.py::test_wake_uses_same_stale_check — wake names or count differ.
- 3: not yet written tests/test_stale_claims.py::test_failed_fetch_reports_cached_refs — cache is used without disclosure.
- 4: not yet written tests/test_stale_claims.py::test_incomplete_reads_are_visible — a failed read looks clean.
- 5: not yet written tests/test_stale_claims.py::test_parking_opens_bead_and_records_branch — status, label or note is missing.
- 6: not yet written tests/test_new_change_claims.py::test_resume_reuses_branch_and_clears_parked — resumption starts a different branch or retains the label.
- 7: not yet written tests/test_hook_behaviour.py::test_handover_lists_all_in_progress_beads — a claim or its branch, age or stale marker is omitted.
- 8: not a test — phase-6 review checks the documented start and resume entry point.
- 9: not yet written tests/test_new_change_claims.py::test_lane_creation_couples_claim_branch_and_folder — a partial failure is reported as success or strands a claim.
- 10: not yet written tests/test_new_change_claims.py::test_missing_tracker_is_reported — a skipped tracker write is silent.
- 11: not yet written tests/test_new_change_claims.py::test_both_limits_count_all_claims — either cap is exceeded by an ordinary start or resume.
- 12: not yet written tests/test_new_change_claims.py::test_limit_refuses_and_names_parked_lanes — a parked lane is omitted.
- 13: not yet written tests/test_new_change_claims.py::test_exception_is_single_use_and_records_reason — a blank or inherited reason succeeds or a note is missing.
- 14: not yet written tests/test_new_change_claims.py::test_exception_parks_oldest_and_handover_shows_it — a younger lane is parked or handover omits it.
- 15: not yet written tests/test_new_change_claims.py::test_exception_stops_on_running_job_or_refused_write — a claim is made after parking cannot proceed.

## Explore route

Stage-1 route: explore · model claude-haiku-5-5 · reason: not recorded in `research.md`.

## Time used

2026-12-06 22:34:06–22:36:46 UTC, 160 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-06 22:44:47–22:47:27 UTC, 161 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
