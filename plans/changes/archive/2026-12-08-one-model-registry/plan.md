---
title: "Plan — one-model-registry"
status: superseded
implementation_status: none
date: 2026-12-03
last_reviewed: 2026-12-03
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-03"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, model-routing]
---

# Plan — one-model-registry

```text
For you:     Workflow models have one maintainer-held registry and every call is checked against provider terms.
Done when:   Route, drift, fallback and admission fault tests pass and make verify is green.
Appetite:    16 hours of phase 4 including repair; stop at the limit.
Not now:     Hermes configuration, a graphical editor and automatic model selection.
Pre-mortem:  suppose it failed: most likely because one call path bypassed the shared admission check.
Starts unless you say stop.
```

## Files and steps

1. Done before this attempt (orchestrator, commit 9f71b42a5 and its follow-up): `model-registry.yaml` (held; orchestrator): declare versioned step and swarm-role routes with endpoint, model, transport, effort, data class, timeout, attempts and ordered fallbacks, adopting pull request #504 routes unchanged; manual phases have no timeout or attempt count, and research roles including topic author, finders, finder merge and judge retain `research-swarm-limits.yaml`; preserve current reviewer, availability-probe and spec-review limits and retry intervals, and represent existing unlimited work calls explicitly. Declare endpoint-specific exit-status and output patterns for limits and unreachable failures; cost-filled seats draw candidates from the declared endpoint’s admitted models; include every `.claude/agents/` model and the Sonnet draft fallback at medium effort. `provenance.yaml` (held; orchestrator): reserve the registry as `human-decided`.
2. `scripts/model_registry.py` (new): validate and resolve the complete registry, rejecting missing or malformed route records. `scripts/model_admission.py` (new): consolidate endpoint, allowlist, exclusion, reading and expiry checks into one fail-closed call boundary; preserve the terms and public-data exceptions in spec criterion 3 and the documented interactive-session limitation. Announce a refused route and advance; advance on usage limits or an unreachable provider, and retain existing retry and fallback triggers for unmatched failures.
3. `scripts/stage2.py`, `scripts/stage2_go.py`, `scripts/stage2_availability.py`, `scripts/stage2_swarm.py`, `scripts/stage2_free.py`, `scripts/stage2_research_dispatch.py`, `scripts/stage2_research_run.py`, and `scripts/stage2_research_judge.py`: replace independent choices and admission paths with registry resolution and shared admission; preserve call retries, leak checks, snapshots and cost ordering. Enumerate every dispatch in these files before editing; pass every primary, retry, fallback, probe and swarm call through the same boundary. A route unavailable or refused must not become an unchecked call. `scripts/stage2_availability.py` and `scripts/stage2_research_run.py` validate the one-run `--seats` override against registry membership and read, valid terms, and record it in the run record.
4. Moved to part 2 (bead `coding-harness-1nuy`): the kit registry skeleton and empty-repository probe.
5. `tests/test_model_registry.py` (new): compare all agent frontmatter models with their registry entries and exercise schema, every verb and role, routing, cost order and planted faults (drift tests: part 2). `tests/test_model_endpoints.py`, `tests/test_stage2.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_stage2_zai_terms.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_research_dispatch.py`, and `tests/test_stage2_research_judge.py`: adapt existing fixtures and add cross-route admission, fallback and leak-check regressions.
6. Moved to part 2 (bead `coding-harness-1nuy`): aligning the held prompt, WORKFLOW and AGENTS.md model lines and the blocking documentation check.
7. Moved to part 2 (bead `coding-harness-1nuy`): ADR 0027, the amendments of the routing ADRs, the `flash_swarm` removal and the runner drift test.
8. `plans/changes/one-model-registry/spec.md`, `plans/changes/one-model-registry/design.md`, `plans/changes/one-model-registry/plan.md`, and `plans/changes/one-model-registry/findings.md`: maintain review dispositions and evidence. Count added plus deleted implementation lines excluding tests and generated files: above 800 requires two independently reviewable pull requests with a verified boundary; the final one closes the bead.

Held files are orchestrator bootstrap edits after the accepted implementation attempt, never assigned to the Stage-2 implement or repair attempt. The orchestrator supplies the registry and provenance edits as input before dependent integration verification, without making the attempt commit held paths. This change depends on the independently delivered Z.ai replacement (bead `coding-harness-364q`); verify its actual merged behavior before integration. This change builds the Sonnet draft fallback at medium effort; before it merges, two failed Codex drafts stop with a named reason instead of dispatching GLM. The OpenCode Go write route is deferred until a confined write-capable route exists. Split (maintainer, 2026-12-07, decisions.md#Q-35): this change is part 1 — a working registry, shared admission and every runner and swarm route resolved from it; the legacy `flash_swarm` block stays in `model-endpoints.yaml` until part 2 removes it, and no part-1 code may depend on it being present or absent beyond today's readers. Part 2 (bead `coding-harness-1nuy`) carries criteria 10, 11, 13, 20 and 25.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_model_registry.py tests/test_model_endpoints.py tests/test_stage2_terms_expiry.py tests/test_stage2_go_access.py tests/test_stage2_research_dispatch.py tests/test_kit.py tests/test_kit_probe.py
python3 scripts/jobs.py start -- make verify
```

Check the detached job's exit using `python3 scripts/jobs.py list`; starting it is not evidence that it passed.

## Criterion ledger

- 1: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 2: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 3: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 4: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 5: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 6: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 7: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 8: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 9: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 10: not a test — moved to part 2 (bead coding-harness-1nuy, decisions.md#Q-35); this change does not prove it.
- 11: not a test — moved to part 2 (bead coding-harness-1nuy, decisions.md#Q-35); this change does not prove it.
- 12: not a test — phase-6 review inspects the fixed registry and dispatch architecture; a new routing service or selection outside the declared cost policy refutes it.
- 13: not a test — moved to part 2 (bead coding-harness-1nuy, decisions.md#Q-35); this change does not prove it.
- 14: not a test — pull request review measures the implementation diff and verifies the split when it exceeds 800 added plus deleted lines excluding tests and generated files; one larger pull request refutes it.

- 15: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 16: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 17: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 18: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 19: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 20: not a test — moved to part 2 (bead coding-harness-1nuy, decisions.md#Q-35); this change does not prove it.

- 21: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 22: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 23: not a test — moved to the catalog-sync change (bead coding-harness-zypf, decisions.md#Q-34); this change does not prove it.
- 24: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 25: not a test — moved to part 2 (bead coding-harness-1nuy, decisions.md#Q-35); this change does not prove it.

## Not touched

Hermes configuration, customer instances, provider data restrictions, leak-check policy, historical model names, graphical interfaces and per-project selection stay outside this change.

## Time used

2026-12-03 22:18:47–22:22:28 UTC, 221 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 04:47:12–04:49:52 UTC, 160 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 03:46:10–03:49:35 UTC, 205 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 13:08:53–13:11:32 UTC, 159 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 14:12:57–14:13:47 UTC, 50 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-07 14:14:06–14:14:38 UTC, 32 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
