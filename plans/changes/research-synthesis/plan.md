---
title: "Plan — research-synthesis"
status: draft
implementation_status: none
date: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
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

1. Add `scripts/research_records.py` as the single strict reader of inline envelopes and referenced sidecars; validate path confinement, file digest, run identity, duplicate runs and record structure, retaining legacy parsing semantics. Change `scripts/check_research_handoff.py`, `scripts/research_census.py`, `scripts/stage2.py` and `scripts/stage2_research_run.py` to use it, including resume-brief envelope removal and census ordering by publication position.
2. Change `scripts/stage2_research_run.py` to write the original fenced records into a registry-compliant sidecar and render the complete reconciliation and derived open inventory into research, or one incomplete status line; publish and bind the research and evidence bytes together, and refuse partial, mismatched or missing evidence on resume. Change `scripts/stage2_research_store.py` and `scripts/stage2_research_snapshot.py` as needed to persist and validate that binding, including chained resumes and failed publication recovery.
3. Change `scripts/stage2.py` to exclude evidence paths from paid diffs before truncation, leaving leak scanning intact. Add `.gitattributes` for generated active and archived sidecars and `.markdownlint-cli2.jsonc` to exclude those paths without changing the gate declaration; ensure both local and hosted lint honor it.
4. Add `tests/test_research_synthesis.py` for the ledger cases and update `tests/test_research_handoff.py`, `tests/test_explore_provenance.py`, `tests/test_stage2_research_store.py`, `tests/test_stage2_swarm.py` and `tests/test_ci.py` for reader, publication, resume and lint integration. Update the ledger as tests land.
5. After the accepted implementation, the orchestrator updates held `prompts/01-explore.md` to describe the publication and evidence reader; the orchestrator also updates `docs/WORKFLOW.md` to match. The implementation attempt does not edit the held prompt. Update this plan's ledger and time used.

## Criterion ledger

- 1: not yet written tests/test_research_synthesis.py::test_complete_synthesis_preserves_reconciliation — a fact, source, item or comparison is lost or a model is called.
- 2: not yet written tests/test_research_synthesis.py::test_incomplete_summary_is_one_line — a failed slot or required field is absent.
- 3: not yet written tests/test_research_synthesis.py::test_sidecar_preserves_fenced_records — a record changes or is compressed.
- 4: not yet written tests/test_research_synthesis.py::test_summary_names_evidence_digest — the recorded path or digest differs.
- 5: not yet written tests/test_research_synthesis.py::test_consumers_share_record_reader — a consumer bypasses the reader or rejects a supported form.
- 6: not yet written tests/test_research_synthesis.py::test_invalid_sidecars_fail_closed — missing, modified, malformed, duplicate or escaping evidence is accepted.
- 7: not yet written tests/test_research_synthesis.py::test_legacy_inline_results_remain_equivalent — legacy handoff or census results change.
- 8: not yet written tests/test_research_synthesis.py::test_resume_binds_evidence_bytes — changed or missing sidecar is reused.
- 9: not yet written tests/test_research_synthesis.py::test_census_attributes_sidecar_publication — the program or day is wrong.
- 10: not yet written tests/test_research_synthesis.py::test_paid_diff_excludes_evidence_before_limit — evidence displaces an eligible diff.
- 11: not yet written tests/test_research_synthesis.py::test_leakcheck_scans_sidecar — a planted leak is missed.
- 12: not yet written tests/test_research_synthesis.py::test_generated_attribute_covers_sidecars — either path is not generated.
- 13: not yet written tests/test_research_synthesis.py::test_markdownlint_excludes_sidecars — either sidecar's violation is reported.
- 14: not yet written tests/test_research_synthesis.py::test_sidecar_header_passes_registry — registry rejects the header or provenance differs.

## Verification and boundaries

```bash
.venv/bin/python -m pytest tests/test_research_synthesis.py tests/test_research_handoff.py tests/test_explore_provenance.py tests/test_stage2_research_store.py tests/test_stage2_swarm.py tests/test_ci.py -q
python3 scripts/jobs.py start -- make verify
```

Do not migrate old research or change model policy, `provenance.yaml`, `decisions/gates.yaml`, registry requirements or customer material. The orchestrator owns held paths.

## Time used

2026-12-04 02:20:39–02:24:11 UTC, 212 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
