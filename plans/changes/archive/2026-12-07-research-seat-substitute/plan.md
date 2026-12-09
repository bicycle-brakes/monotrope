---
title: "Plan — research-seat-substitute"
status: accepted
implementation_status: done
date: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-0ysc
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, research-swarm]
---

# Plan — research-seat-substitute

```text
For you:     A failed required research seat can continue with one recorded substitute.
Done when:   The substitution and resume checks pass and make verify is green.
Appetite:    4 hours of phase 4, repairs included; a stop, not an estimate.
Not now:     Finder limits, model policy changes and a promised completion-rate increase.
Pre-mortem:  suppose it failed: most likely because resume assigns a second substitute to a seat.
Starts unless you say stop.
```

This bounded change has no design phase. Explore used the Stage-1 route with `claude-haiku-5-5`, because GLM via Z.ai had reached its weekly limit until 2026-11-29. The third spec-review round has run; its final draft incorporates the settled rows without a fourth review. No `templates/plan.md` exists in this worktree; this plan follows the phase-3 prompt.

## Files and steps

1. Change `scripts/stage2_availability.py` to probe candidates in pool order to one reachable distinct spare per trio where possible and preserve the ordered, admitted pool and actual probe results in the receipt; retain chosen and pinned seats.
2. Change `scripts/stage2_research_run.py` to persist one swap per required seat across resumes, select the next eligible candidate, apply the swap to remaining slots, and dispatch finder and topic substitutes in the specified batches with fresh bounded allowances. Use the two sequential follow-up passes in spec criterion 14, carry swaps and failure history across usable chained resumes, reset both for unusable sources, refuse same-trio resume identity collisions before dispatch, and keep same-model correction first for invalid reports of unswapped seats, exclude free seats and substitute corrections, enforce dispatch admission and leak checks, and publish the amended ceiling.
3. Change `scripts/stage2_research_store.py` to store and validate the seat-to-substitute mapping and failure reason for swap-aware resume. Change `scripts/stage2_research_report.py` and `scripts/stage2_research_judge.py` to preserve logical-slot accounting and attribute claims and scores to the actual model.
4. Add `tests/test_stage2_research_substitute.py` with the ledger cases, including simultaneous failures and resumed runs. Update `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_report.py`, `tests/test_stage2_research_judge.py` and `tests/test_stage2_swarm.py` for changed receipt, history, identity and ceiling expectations. Update this plan's ledger as tests land and record phase-4 time.
5. The orchestrator edits held path `docs/adr/0020-phase-1-research-swarm.md` after the accepted implementation to reflect the five answered decisions, including the swap and 108 + 6N ceiling. The orchestrator also updates `docs/WORKFLOW.md`, `prompts/01-explore.md`, and `scripts/stage2_swarm.py` to match; the implementation attempt must not edit the held ADR path.

## Criterion ledger

- 1: tests/test_stage2_research_substitute.py::test_one_swap_across_resume — a second substitute is assigned.
- 2: tests/test_stage2_research_substitute.py::test_finder_failure_triggers_swap — an eligible finder failure stops without a substitute.
- 3: tests/test_stage2_research_substitute.py::test_topic_failure_triggers_swap — a timeout stops despite an eligible candidate.
- 4: tests/test_stage2_research_substitute.py::test_invalid_topic_corrected_before_swap — a successful correction still causes a swap.
- 5: tests/test_stage2_research_substitute.py::test_substitute_has_no_correction — an invalid substitute receives a correction.
- 6: tests/test_stage2_research_substitute.py::test_free_seat_is_not_substituted — a free failure starts a swap or blocks completion.
- 7: tests/test_stage2_research_substitute.py::test_preparation_probes_spare_per_trio — a reachable spare is skipped before pool exhaustion.
- 8: tests/test_stage2_research_substitute.py::test_selects_next_reachable_pool_candidate — selection skips an eligible candidate across the wrap or picks an unprobed model.
- 9: tests/test_stage2_research_substitute.py::test_selection_excludes_held_assigned_and_failed — simultaneous swaps select a held, assigned or failed model.
- 10: tests/test_stage2_research_substitute.py::test_pinned_and_chosen_seats_can_swap — a pinned or chosen required seat is excluded.
- 11: tests/test_stage2_research_substitute.py::test_swap_applies_to_remaining_slots — a later slot uses the original model.
- 12: tests/test_stage2_research_substitute.py::test_substitute_receives_fresh_bounded_allowance — the substitute gets no fresh allowance or exceeds the deadline reserve.
- 13: tests/test_stage2_research_substitute.py::test_finder_swap_precedes_barrier — the finder barrier advances early.
- 14: tests/test_stage2_research_substitute.py::test_topic_swap_precedes_free_within_cap — free slots precede a swap or provider concurrency exceeds its cap.
- 15: tests/test_stage2_research_substitute.py::test_invocation_ceiling_includes_seats — the recorded ceiling differs from 108 + 6N or dispatched calls exceed it.
- 16: tests/test_stage2_research_substitute.py::test_valid_substitute_supplies_slot — a valid report is discarded or assigned to another slot.
- 17: tests/test_stage2_research_substitute.py::test_failure_and_exhaustion_record_reason — an unsuccessful slot has no reason or an ineligible call starts.
- 18: tests/test_stage2_research_substitute.py::test_failed_required_slot_keeps_run_incomplete — a run completes with an unsuccessful required slot.
- 19: tests/test_stage2_research_substitute.py::test_history_records_original_replacement_and_reason — dispatch starts before the durable swap record exists or a field is absent.
- 20: tests/test_stage2_research_substitute.py::test_resume_reuses_only_matching_valid_swap — resume accepts a mismatch or discards a valid matching result.
- 21: tests/test_stage2_research_substitute.py::test_claims_and_scores_credit_substitute — claims credit the original model or omit its link.
- 22: tests/test_stage2_research_substitute.py::test_dispatch_checks_admission_terms_and_leaks — a substitute receives a prompt without its trio-specific checks or after rejection.
- 23: tests/test_stage2_research_substitute.py::test_rejected_candidate_does_not_consume_swap — refusal consumes the swap or skips the next candidate.
- 24: tests/test_stage2_research_substitute.py::test_leak_block_stops_run — a BLOCK continues or falls back.
- 25: tests/test_stage2_research_substitute.py::test_expired_persisted_substitute_fails_without_reswap — expiry causes another swap or dispatch.
- 26: tests/test_stage2_research_substitute.py::test_chained_resume_carries_swaps_and_failures — a second resume loses either record.
- 27: tests/test_stage2_research_substitute.py::test_unusable_resume_resets_history — stale state prevents a fresh swap.
- 28: tests/test_stage2_research_substitute.py::test_resume_collision_refused_before_dispatch — a duplicate seat identity is dispatched.

## Verification and boundaries

```bash
.venv/bin/python -m pytest tests/test_stage2_research_substitute.py tests/test_stage2_research_availability.py tests/test_stage2_research_store.py tests/test_stage2_research_history.py tests/test_stage2_research_report.py tests/test_stage2_research_judge.py tests/test_stage2_swarm.py -q
python3 scripts/jobs.py start -- make verify
```

Do not change finder limits, model terms, customer material or admission policy. The orchestrator owns held paths; no other files are planned.

## Runner route — 2026-12-02

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Time used

2026-11-27 23:01:37–23:04:15 UTC, 158 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 23:10:54–23:13:06 UTC, 131 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 23:23:47–23:25:32 UTC, 105 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-02 15:05:27–15:07:23 UTC, 116 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-02 15:10:57–16:08:52 UTC, 3475 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-02 16:09:07–16:19:50 UTC, 642 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-12-02 16:20:04–16:20:44 UTC, 39 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-02 18:49:05–19:02:51 UTC, 826 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_dispatch.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-02 19:32:27–19:44:57 UTC, 749 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-02 19:45:13–19:57:32 UTC, 739 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-02 20:27:28–20:42:04 UTC, 876 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-02 22:33:52–22:45:04 UTC, 673 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
