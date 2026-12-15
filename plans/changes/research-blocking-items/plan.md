---
title: "Plan — research-blocking-items"
status: draft
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-6swr
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, research]
---

# Plan — research-blocking-items

```text
For you:     Research asks you to answer blocking items and presents the remaining recommendations for review.
Done when:   New and historical runs, grouping, answer requirements and review lists pass their counterexample tests and make verify is green.
Appetite:    12 hours of phase 4 including repairs; stop at the limit.
Not now:     Migration of old research, cross-run grouping, new libraries or external comparisons.
Pre-mortem:  suppose it failed: most likely because a missing source was silently classified as non-blocking.
Starts unless you say stop.
```

## Files

The implementation attempt owns the scripts and tests below; the orchestrator alone performs every held-path edit after the accepted attempt. No published research evidence is edited.

| File | Change |
|---|---|
| `scripts/research_handoff.py` | Derive stable candidates, validate exact per-run source coverage and grouping, and retain the old derivation for old runs. |
| `scripts/research_records.py` | Read both record generations strictly and expose the validated new fields to consumers. |
| `scripts/stage2_research_judge.py` | Validate judge classifications, groups, disagreements and concrete recommendations, failing closed. |
| `scripts/stage2_research_run.py` | Supply candidate identities to the judge, persist the versioned result and render separate blocking and recommended items with sources. |
| `scripts/check_research_handoff.py` | Apply historical or new obligations, including maintainer-raised items, using the shared validated record. |
| `scripts/stage2.py` | Preserve repair routing when gate diagnostics distinguish blocking items from recommendations. |
| `scripts/kit/manifest.yaml` | Carry any new shared reader dependencies into the kit. |
| `tests/test_research_handoff.py` | Cover gating, historical evidence, invalid coverage, raised items and cross-run separation. |
| `tests/test_stage2_research_judge.py` | Cover valid and invalid judge ratings, recommendations and source mappings. |
| `tests/test_research_synthesis.py` | Cover published blocking and recommendation lists and source visibility. |
| `tests/test_stage2_swarm.py` | Cover the runner-to-judge contract and frozen old-run resume. |
| `tests/test_kit.py` | Confirm the changed mechanism and dependencies travel together. |
| `tests/test_ci.py` | Confirm the generated gate catalogue still runs the changed gate. |
| `docs/WORKFLOW.md` | Explain the new obligations and old-run boundary. |
| `docs/adr/0020-phase-1-research-swarm.md` | Orchestrator adds the dated amendment as an indented note under decisions 7 and 8, preserves their sentences, and corrects the missing change-log line. |
| `docs/adr/0031-research-blocking-items-draft.md` | Orchestrator transfers this temporary draft into ADR 0020 and removes it before merge, as the maintainer chose. |
| `plans/changes/archive/2026-11-06-research-swarm/spec.md` | Leave unchanged; the ADR amendment points to its historical criteria. |
| `decisions/gates.yaml` | Orchestrator updates the research-handoff contract. |
| `prompts/01-explore.md` | Orchestrator updates the research output contract. |
| `prompts/01a-interview.md` | Orchestrator describes blocking, raised and recommended items. |
| `prompts/02-spec.md` | Orchestrator updates the new-run answer obligation and tells the spec author to follow a recommendation or record a reasoned departure, while retaining old-run rules. |
| `prompts/research-swarm/judge.md` | Orchestrator requests complete classifications, grouping and recommendations, with the blocking and doubt rule in criterion 18. |
| `templates/spec.md` | Orchestrator aligns the research handoff instruction. |
| `tools/claude-code/skills/handover/SKILL.md` | Orchestrator requires the recommendation review list in the handover. |
| `.github/workflows/ci.yml` | Orchestrator regenerates from the gate catalogue if its generated output changes. |
| `plans/changes/research-blocking-items/plan.md` | Replace pending ledger entries as tests land and record phase-4 time. |

## Build sequence

1. Independently derive all existing candidate types before judge grouping; freeze a new-rule marker at run start and preserve the original reader and derivation for records without it. Require exactly one membership per decision candidate, valid references, one rating and at most one recommendation per resulting item after equal-text grouping and judge folds, with recommendations distinct from every member question after normalization and fail closed on invalid or incomplete results. Keep class, neighbour, disagreement and cross-run items blocking. Keep one disagreement item per claim set with each distinct summary once and never group across runs.
2. Publish malformed judge results as incomplete with rejected partial evidence; on malformed stored records the gate exits 3. Persist and render validated groups; use the validated representation for the gate and report; the handover instruction requires copying the report’s recommendations into its review list. Count `research_raise` only in maintainer-answered records, allow that record to link the answer, reject unknown or old-run raises with exit 3, and leave an already blocking item unchanged. Preserve existing unmarked red examples; add new-rule examples for both ratings.
3. Test old and new records, resumed runs, source mutations, presentation and kit travel. Measure once whether the judge packet accommodates all candidates (decisions Q-7, research item H-78); if not, stop and resolve capacity rather than truncate.
4. After the accepted implementation attempt, the orchestrator edits held files, regenerates generated catalogue output through its existing entry point and updates the ledger. Amend ADR 0020 in the decision pull request; do not merge the temporary ADR draft.

Verification command:

```sh
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: tests/test_stage2_research_judge.py::test_every_candidate_has_valid_rating — an omitted or unknown rating is accepted
- 2: tests/test_stage2_research_judge.py::test_recommended_item_requires_recommendation — an empty recommendation is accepted
- 3: tests/test_research_handoff.py::test_unanswered_blocking_item_blocks — an unanswered blocking item passes
- 4: tests/test_research_handoff.py::test_unanswered_recommendation_does_not_block — its missing answer alone fails
- 5: tests/test_research_synthesis.py::test_recommendations_appear_in_report — the report omits a recommendation
- 6: tests/test_research_handoff.py::test_raised_recommendation_requires_answer — a raised unanswered item passes
- 7: tests/test_stage2_research_judge.py::test_folded_group_lists_all_sources — a source disappears
- 8: tests/test_stage2_research_judge.py::test_group_preserves_disagreement — identical claim sets produce multiple items, lose a distinct summary or repeat an identical summary
- 9: tests/test_research_handoff.py::test_groups_never_cross_runs — a group combines runs
- 10: tests/test_research_handoff.py::test_old_run_keeps_evidence_ids_and_obligations — an old record changes or an unanswered item passes
- 11: tests/test_research_handoff.py::test_invalid_group_coverage_fails_closed — missing, duplicate or unknown sources pass
- 12: not a test — phase-6 review checks the ADR amendment and unchanged historical criteria with pointer
- 13: not a test — phase-6 review compares the gate catalogue and instructions with criteria 3–6
- 14: tests/test_research_handoff.py::test_a_lost_research_decision_turns_the_gate_red — a previously blocking lost decision passes
- 15: tests/test_research_handoff.py::test_non_decision_obligations_always_block — a class, neighbour, disagreement or cross-run obligation passes unanswered
- 16: tests/test_research_handoff.py::test_pending_asks_exclude_recommendations — an unraised recommendation appears as an ask
- 17: not a test — phase-6 review checks the missing ADR 0020 change-log line is present
- 18: not a test — phase-6 review checks the judge prompt against each blocking and recommendation condition; an omitted condition fails
- 19: not a test — phase-6 review checks the spec instructions require a reasoned departure; silence about a departure fails
- 20: tests/test_research_handoff.py::test_adr_amendment_states_the_rule — a missing or hollow labelled sentence passes. It reads ADR 0020 once the amendment holds a label or the temporary draft 0031 is gone; until then only its planted counterexamples run, because the orchestrator writes the amendment after the implement attempt

## Out of scope

Do not change existing evidence, unrelated routing, libraries or error formats. Do not edit held paths in a stage-2 implementation attempt.

## Time used

2026-12-12 18:28:20–18:31:42 UTC, 202 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 18:50:26–18:53:18 UTC, 172 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 19:13:21–19:15:11 UTC, 110 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-12 21:59:06–22:01:15 UTC, 130 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-13 00:35:59–00:51:57 UTC, 958 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_atomic_test_log.py`, `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_enqueue_pr.py`, `tests/test_explore_provenance.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_model_registry_admission.py`, `tests/test_outcome_test.py`, `tests/test_pi_contract.py`, `tests/test_provenance.py`, `tests/test_question_frontier.py`, `tests/test_research_capture.py`, `tests/test_research_handoff.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_judge.py`, `tests/test_stage2_research_snapshot.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_standin_call_counter.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
