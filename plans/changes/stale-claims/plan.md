---
title: "Plan — stale-claims"
status: draft
implementation_status: none
date: 2026-12-06
last_reviewed: 2026-12-07
updated: 2026-12-08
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

1. Create `harness-limits.yaml` with `lanes: 3`; change `scripts/kit/manifest.yaml` to carry it as a repository-configurable skeleton and `tests/test_kit.py` to check the kit includes it. `scripts/new_change.py` and `scripts/stale_claims.py` read the same value; fail visibly on missing or invalid configuration.
2. Create `scripts/stale_claims.py`: use live tracker records when available, otherwise the export with a lag notice; fetch origin quietly and disclose cached refs on failure. Resolve only the recorded origin branch, report a missing branch separately without counting it stale or parking it, and use the latest committer timestamp on commits outside `origin/main`, otherwise the newest claim-note UTC time or disclosed legacy `updated_at`, retaining older claim lines. Report unreadable inputs rather than an empty success. Expose the same results to start, wake and handover.
3. Change `scripts/new_change.py`: create `.claude/worktrees/<name>` and `feat/<name>` from `origin/main`, create the change folder, commit it and the regenerated index, push the branch, then claim through `tools/bd` with one note containing branch and UTC claim time. Implement `--park <bead>` (open, label `parked`, branch note, release assignment), `--resume <bead>` (reuse branch, retry partial claims, remove label), and `--over-limit "<reason>"`. Count all in-progress plus open `parked` records, enforce N and 2N, list both groups separately, and keep parked work out of automatic ready selection. Use running jobs in the matching worktree to determine eligibility; the first writer parks the oldest eligible lane only when N blocks, records the quoted order on both affected beads and stops on refused writes. Parking notes start `parked: <UTC> branch: <name> reason: <text>` and exception notes start `over-limit: <UTC> reason: <text>`. Refuse an unnecessary exception, an exception blocked by the N cap when no lane is eligible, and parking or exceptions by a non-first writer; an exception for the 2N cap alone parks none. Without `bd`, use the export for counts and resume, disclose lag, and skip writes visibly. Preserve a worktree, branch and folder after a failed push or claim and let resume retry the push and claim. For a branchless bead, park with `no branch recorded`; resume uses `--branch` or the branch of a change folder naming the bead and otherwise refuses. Identify non-first sessions from the session-start marker, claim as the session actor, and exclude beads held by another actor and branches missing on origin from parking eligibility. Remove the parked label in the claim write on resume. Preserve `--dry-run` without mutations and surface any push or tracker failure.
4. Create `tests/test_stale_claims.py` and `tests/test_new_change_claims.py` with isolated tracker, job and Git fixtures; update `tests/test_beads_start.py` and `tests/test_handover_entry.py` for hook and handover integration. Cover exact age boundary, missing origin refs, legacy timestamps, cache and export failures, each cap and exception case, writer ownership, claim retry and parking/resumption.
5. After the accepted implementation attempt, the orchestrator changes `tools/claude-code/hooks/beads-start.sh` to run the check; `tools/claude-code/hooks/handover.sh` and `tools/claude-code/skills/handover/SKILL.md` to show all claims, branch, age, fallback, open parked beads and exceptions from the preceding seven days, and to park stopped idle lanes; a non-first session leaves a handover comment naming its idle lane and the first writer parks it after its next check; `docs/WORKFLOW.md` to replace the direct claim, specify parking, ready selection, resumption and each wake's German status and `lane-watch.log` count; and `tools/claude-code/README.md` to describe the display. The orchestrator reinstalls through `tools/claude-code/install.sh` where applicable. These held paths are never assigned to the implementation attempt.

No existing file is deleted. Do not edit actual tracker records as fixtures, delete branches or worktrees, create a scheduler, alter tracker ownership or park a lane merely for age. Preserve existing work on a failed operation; expose failures rather than claiming success.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_stale_claims.py tests/test_new_change_claims.py tests/test_beads_start.py tests/test_handover_entry.py tests/test_kit.py
python3 scripts/jobs.py start -- make verify
```

The detached full run must finish green before phase 6.

## Criterion ledger

- 1: tests/test_stale_claims.py::test_start_reports_stale_and_branchless_claims — missing branch or exact 168-hour boundary is omitted.
- 2: tests/test_stale_claims.py::test_wake_uses_same_stale_check — wake names or count differ.
- 3: tests/test_stale_claims.py::test_failed_fetch_reports_cached_refs — cache is used without disclosure.
- 4: tests/test_stale_claims.py::test_incomplete_reads_are_visible — a failed read looks clean.
- 5: tests/test_stale_claims.py::test_parking_opens_bead_and_records_branch — status, label or note is missing.
- 6: tests/test_new_change_claims.py::test_resume_reuses_branch_and_clears_parked — resumption starts a different branch or retains the label.
- 7: tests/test_handover_entry.py::test_handover_lists_all_in_progress_beads — a claim or its branch, age or stale marker is omitted.
- 8: not a test — phase-6 review checks the documented start and resume entry point.
- 9: tests/test_new_change_claims.py::test_lane_creation_couples_claim_branch_and_folder — a partial failure is reported as success or strands a claim.
- 10: tests/test_new_change_claims.py::test_missing_tracker_is_reported — a skipped tracker write is silent.
- 11: tests/test_new_change_claims.py::test_both_limits_count_all_claims — either cap is exceeded by an ordinary start or resume.
- 12: tests/test_new_change_claims.py::test_limit_refuses_and_names_parked_lanes — an in-progress or parked lane is omitted or the lists are combined.
- 13: tests/test_new_change_claims.py::test_exception_is_single_use_and_records_reason — a blank or inherited reason succeeds or a required note is missing.
- 14: tests/test_new_change_claims.py::test_exception_parks_oldest_and_handover_shows_it — a younger eligible lane is parked or handover omits it.
- 15: tests/test_new_change_claims.py::test_exception_stops_on_running_job_or_refused_write — a claim is made when the N cap blocks after a refused park or without an eligible lane.

- 16: not a test — phase-6 review checks the session-end and night-run procedures call the park command for stopped idle lanes; either omission refutes it.
- 17: tests/test_new_change_claims.py::test_new_branch_is_pushed — creation succeeds without an origin branch.
- 18: tests/test_stale_claims.py::test_missing_origin_branch_is_reported_immediately — a missing origin branch is counted stale or parked.
- 19: tests/test_new_change_claims.py::test_claim_note_records_branch_and_utc_time — either line is absent.
- 20: tests/test_new_change_claims.py::test_non_first_writer_cannot_park_or_override — a forbidden write succeeds.
- 21: tests/test_new_change_claims.py::test_export_fallback_discloses_lag_and_skips_writes — a missing export or skipped write looks successful.
- 22: tests/test_new_change_claims.py::test_failed_claim_preserves_assets_and_resume_retries — assets disappear or retry cannot claim them.
- 23: tests/test_new_change_claims.py::test_unneeded_override_is_refused — an unneeded override succeeds.
- 24: tests/test_new_change_claims.py::test_total_cap_override_does_not_park — an override parks or refuses solely for the total cap.

- 25: not a test — phase-6 review checks the non-first session handover procedure requires the comment; omission goes red.
- 26: tests/test_stale_claims.py::test_handover_comment_lists_lane_for_first_writer — the lane is omitted or automatically parked.
- 27: tests/test_new_change_claims.py::test_park_branchless_bead — parking fails or invents a branch.
- 28: tests/test_new_change_claims.py::test_resume_branchless_bead_requires_branch — resume guesses or proceeds without a branch.
- 29: tests/test_new_change_claims.py::test_creation_commits_folder_and_index_before_push — the pushed commit omits either asset.
- 30: tests/test_new_change_claims.py::test_failed_push_preserves_assets_and_resume_retries — failure claims, removes assets or prevents retry.
- 31: tests/test_handover_entry.py::test_handover_lists_parked_and_recent_exceptions — a parked bead or recent exception is absent.
- 32: tests/test_new_change_claims.py::test_parking_and_exception_note_formats — a required prefix or field is absent.
- 33: tests/test_stale_claims.py::test_tracker_source_and_export_fallback — the live tracker is ignored or fallback is silent.

## Explore route

Stage-1 route: explore · model claude-haiku-5-5 · reason: not recorded in `research.md`.

## Runner route — 2026-12-08

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-06 22:34:06–22:36:46 UTC, 160 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-06 22:44:47–22:47:27 UTC, 161 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-06 22:54:04–22:56:24 UTC, 140 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 13:08:25–13:10:29 UTC, 124 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 14:08:42–14:41:49 UTC, 1986 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `harness-limits.yaml` is an input kind the targeted selector does not cover · measured by the runner
2026-12-08 11:11:23–11:14:41 UTC, 198 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 11:16:39–11:20:18 UTC, 218 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 11:22:05–11:31:44 UTC, 580 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
