---
title: "Plan — research-synthesis"
status: draft
implementation_status: none
date: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-0yui
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, research]
---

# Plan — research-synthesis

```text
For you:     Research shows its useful findings without burying them in raw records.
Done when:   Synthesis, evidence, resume and compatibility checks pass and make verify is green.
Appetite:    8 hours of phase 4, repairs included; a stop, not an estimate.
Not now:     Migrating old records or changing research model policy.
Pre-mortem:  suppose it failed: most likely because a resumed run binds different evidence bytes.
Starts unless you say stop.
```

This bounded change has no design phase. No `templates/plan.md` exists in this worktree; this plan follows the phase-3 prompt.

## Files and steps

1. Add `scripts/research_records.py` as the single strict reader of inline envelopes and referenced sidecars; validate change-relative path confinement, the digest of envelope bytes excluding frontmatter, run identity, orphan and duplicate sidecars, and record structure, retaining legacy parsing semantics. Change `scripts/check_research_handoff.py`, `scripts/research_census.py`, `scripts/stage2.py` and `scripts/stage2_research_run.py` to use it, including resume-brief envelope removal and census ordering by publication position; update `tests/test_provenance.py` so the existing journal-citation exemption covers sidecar records and synthesis envelopes.
2. Change `scripts/stage2_research_run.py` to write the complete original envelope into a registry-compliant sidecar before publishing its relative reference and envelope digest inside the research run envelope; render the reconciliation, cited claim evidence and derived open inventory without another model call, make model control syntax inert, or render one incomplete status line with eligible failures, refused slots and the count of cancelled and never-started slots inside the publication envelope. Name unknown claim IDs while preserving known claim evidence. Bind the run’s own evidence and research to resume, preserving reuse when unchanged and rejecting changed or missing evidence. Change `scripts/stage2_research_store.py` and `scripts/stage2_research_snapshot.py` as needed to persist and validate that binding, including chained resumes; ignore generated `plans/INDEX.md` and sidecar frontmatter in the binding. At the next start, report and remove orphan sidecars and republish their stored runs; regenerate `plans/INDEX.md` as part of publication.
3. Change `scripts/stage2.py` to exclude evidence paths from paid diffs before truncation, leaving leak scanning intact. Add `.gitattributes` for generated active and archived sidecars; leave Markdown lint unchanged.
4. Add `tests/test_research_synthesis.py` for the ledger cases and update `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py` and `tests/test_provenance.py` for reader, publication and resume integration (the files whose publications now carry an evidence sidecar). Update the ledger as tests land.
5. After the accepted implementation, the orchestrator updates held `prompts/01-explore.md` to describe the publication and evidence reader; the orchestrator also updates `docs/WORKFLOW.md` to match. The implementation attempt does not edit the held prompt. Update this plan's ledger and time used.

## Criterion ledger

- 1: tests/test_research_synthesis.py::test_complete_synthesis — An item is omitted or altered beyond making control syntax inert, or rendering calls a model.
- 2: tests/test_research_synthesis.py::test_claim_sources — A cited ID or evidence entry is missing or changed.
- 3: tests/test_research_synthesis.py::test_uncited_facts — The fact is omitted or lacks the marker.
- 4: tests/test_research_synthesis.py::test_incomplete_summary — The summary spans multiple lines or omits a field.
- 5: tests/test_research_synthesis.py::test_failed_slots — A rescued or optional free slot is named, or an eligible failure or refusal is omitted or mislabelled.
- 6: tests/test_research_synthesis.py::test_sidecar_envelope — Any envelope content is lost or changed, compressed, or stored elsewhere.
- 7: tests/test_research_synthesis.py::test_relative_reference_digest — The reference is missing, resolves differently after the folder moves, or its digest does not match the envelope bytes.
- 8: tests/test_research_synthesis.py::test_archive_and_stamp — A header update or folder move makes an unchanged envelope fail validation.
- 9: tests/test_research_synthesis.py::test_shared_reader — A consumer bypasses the shared reader or rejects either supported form.
- 10: tests/test_research_synthesis.py::test_invalid_sidecars — Such evidence is silently accepted or ignored.
- 11: tests/test_research_synthesis.py::test_orphan_sidecars — The orphan is ignored, including after interrupted publication or reference deletion.
- 12: tests/test_research_synthesis.py::test_publication_order — A reference becomes visible before its sidecar.
- 13: tests/test_research_synthesis.py::test_legacy_inline — A valid legacy publication loses its existing result or invalid records become valid.
- 14: tests/test_research_synthesis.py::test_resume_unchanged — The run repeats valid work solely because its own unchanged sidecar was published.
- 15: tests/test_research_synthesis.py::test_resume_changed — The run reuses prior work despite changed or missing envelope bytes.
- 16: tests/test_research_synthesis.py::test_synthesis_envelope — The run store cannot recognize the publication or a fresh run brief includes the earlier synthesis.
- 17: tests/test_research_synthesis.py::test_inert_model_text — Model text is interpreted as publication control syntax.
- 18: tests/test_research_synthesis.py::test_census_attribution — The census misses the publication or reports a different program or day.
- 19: tests/test_research_synthesis.py::test_paid_diff — Evidence occupies the review diff or displaces another eligible change.
- 20: tests/test_research_synthesis.py::test_leakcheck — A known leak placed in a sidecar is missed.
- 21: tests/test_research_synthesis.py::test_generated_attribute — Either path form lacks the generated attribute.
- 22: tests/test_research_synthesis.py::test_sidecar_header — The registry rejects its header or the provenance value differs.

- 23: tests/test_research_synthesis.py::test_mixed_claim_citations — An unknown ID is not named or known evidence is lost.
- 24: tests/test_research_synthesis.py::test_not_completed_slots — Cancelled or never-started slots are omitted or optional seats counted.
- 25: tests/test_research_synthesis.py::test_publication_regenerates_index — Publication leaves the registry index stale.
- 26: tests/test_research_synthesis.py::test_resume_after_index_and_header_updates — Index regeneration or restamping alone repeats valid work.
- 27: tests/test_research_synthesis.py::test_orphan_reference_is_restored — A failed publication leaves a permanent orphan or recovery is silent.
- 28: tests/test_research_synthesis.py::test_journal_citation_exemption — An exempt citation in a sidecar or synthesis fails provenance validation.

## Verification and boundaries

```bash
.venv/bin/python -m pytest tests/test_research_synthesis.py tests/test_stage2_swarm.py tests/test_stage2_terms_expiry.py tests/test_stage2_research_deep_review.py tests/test_stage2_research_substitute.py tests/test_provenance.py -q
python3 scripts/jobs.py start -- make verify
```

Do not migrate old research or change model policy, `provenance.yaml`, `decisions/gates.yaml`, registry requirements or customer material. The orchestrator owns held paths.

## Runner route — 2026-12-05

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Runner route — 2026-12-05

Stage-1 route: implement · model claude-sonnet-5-5 · reason: Z.ai answered unrecognized_model for glm-5.3-flash on 2026-12-05.

## Runner route — 2026-12-05

Stage-1 route: implement · model claude-sonnet-5-5 · reason: Z.ai answered unrecognized_model for glm-5.3-flash on 2026-12-05.

## Runner route — 2026-12-05

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-05

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-06

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-04 02:20:39–02:24:11 UTC, 212 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 02:31:05–02:34:10 UTC, 185 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 02:40:00–02:43:03 UTC, 183 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 04:46:30–05:39:48 UTC, 3199 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-05 05:40:08–05:59:05 UTC, 1137 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-12-05 05:59:26–06:01:02 UTC, 97 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-05 06:25:11–06:30:24 UTC, 313 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-05 09:49:54–09:57:41 UTC, 467 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-05 15:14:32–15:36:47 UTC, 1335 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 15:37:03–15:58:31 UTC, 1288 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 15:58:47–16:23:51 UTC, 1504 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-05 16:44:47–16:46:33 UTC, 107 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 16:46:49–16:48:44 UTC, 115 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 16:49:00–16:50:40 UTC, 101 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-06 15:46:34–15:47:23 UTC, 49 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-06 15:47:40–15:57:23 UTC, 583 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-06 15:57:44–16:29:20 UTC, 1896 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-06 17:34:50–17:54:54 UTC, 1204 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_pi_contract.py`, `tests/test_provenance.py`, `tests/test_research_capture.py`, `tests/test_research_handoff.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_snapshot.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-06 18:29:02–18:39:19 UTC, 617 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_pi_contract.py`, `tests/test_provenance.py`, `tests/test_research_capture.py`, `tests/test_research_handoff.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_snapshot.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-06 19:18:37–19:29:47 UTC, 671 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-06 20:38:02–20:58:00 UTC, 1198 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-06 21:33:10–21:42:24 UTC, 554 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_pi_contract.py`, `tests/test_provenance.py`, `tests/test_research_capture.py`, `tests/test_research_handoff.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_snapshot.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-06 22:41:41–22:56:45 UTC, 905 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_pi_contract.py`, `tests/test_provenance.py`, `tests/test_research_capture.py`, `tests/test_research_handoff.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_snapshot.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-06 23:22:21–23:29:59 UTC, 458 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_pi_contract.py`, `tests/test_provenance.py`, `tests/test_research_capture.py`, `tests/test_research_handoff.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_snapshot.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-07 02:37:44–03:00:41 UTC, 1377 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_pi_contract.py`, `tests/test_provenance.py`, `tests/test_research_capture.py`, `tests/test_research_handoff.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_snapshot.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-07 03:28:21–03:36:40 UTC, 499 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_explore_provenance.py`, `tests/test_pi_contract.py`, `tests/test_provenance.py`, `tests/test_research_capture.py`, `tests/test_research_handoff.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_snapshot.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
