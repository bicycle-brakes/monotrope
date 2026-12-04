---
title: "Plan — implement-without-zai"
category: plan
status: draft
implementation_status: none
date: 2026-12-04
created: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-364q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, runner]
---

# Plan — implement-without-zai

```text
For you:     Implement and small-change exploration keep working after Z.ai expires, and draft has an independent final fallback.
Done when:   Route and safety tests pass with expired Z.ai terms and no credential, and the full verification passes.
Appetite:    4 hours for phase 4, including repairs; stop at the limit.
Not now:     The research swarm, review, repair, historical accounting and the model registry.
Pre-mortem:  suppose it failed: most likely because a retry bypassed an existing safety check.
Starts unless you say stop.
```

## Steps

1. In `scripts/stage2.py`, preflight normal implement on Sonnet, use Sonnet then a fresh writable Codex attempt with `CODEX_EFFORTS["implement"] = "medium"`, and retain the shared attempt loop, targeted checks and Stage-1 override. Route normal bounded/spike explore to Haiku, and the third draft attempt to Opus; remove only those paths' Z.ai key reads. Preserve per-attempt admission, leak checking, diagnostics and failure handling, including terminal refusals.
2. In `tests/test_stage2.py`, update displaced route assertions and add the ledger tests below. Exercise failed calls and post-checks, expired Z.ai terms and absent credentials; assert the actual model calls, fresh Codex session, audit records, safety refusals and targeted verification rather than only route constants. Preserve the existing Stage-1 reason and swarm tests.
3. In `docs/WORKFLOW.md` and `docs/how-it-works.md`, update current route descriptions, including the stale draft fallback description. The orchestrator, after accepting the implement attempt, updates held paths `AGENTS.md`, `prompts/01-explore.md`, `prompts/02-spec.md`, `prompts/02b-design.md`, `prompts/03-plan.md` and `prompts/04-implement.md` to the same routes. Do not instruct the implement attempt to edit held paths.
4. Run the targeted tests while implementing, then run `python3 scripts/jobs.py start -- make verify` and inspect the completed job result. The orchestrator checks held-path edits and reruns the appropriate checks after those edits.

Do not touch `model-endpoints.yaml`, `scripts/stage2_runs.py`, historical ADRs, the research swarm or repair and review routes. No design document is due for a bounded change.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_implement_starts_with_sonnet — a different first model fails.
- 2: not yet written tests/test_stage2.py::test_implement_retries_with_fresh_codex — wrong order or a resumed session fails.
- 3: not yet written tests/test_stage2.py::test_implement_ignores_expired_zai_and_missing_key — a Z.ai check prevents either call.
- 4: not yet written tests/test_stage2.py::test_implement_stage2_off_stays_single_sonnet — an extra call or missing reason fails.
- 5: not yet written tests/test_stage2.py::test_small_explore_uses_haiku_without_zai — wrong endpoint or Z.ai dependency fails.
- 6: not yet written tests/test_stage2.py::test_draft_falls_back_to_opus_without_zai — wrong fallback or Z.ai dependency fails.
- 7: not yet written tests/test_stage2.py::test_new_routes_keep_admission_and_checks — an unchecked call or accepted unchecked attempt fails.
- 8: not a test — phase-6 review compares the current route statements in the named documents with the runner.

## Time used

2026-12-04 18:52:15–18:54:01 UTC, 106 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
