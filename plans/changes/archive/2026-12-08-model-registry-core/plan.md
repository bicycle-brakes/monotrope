---
title: "Plan — model-registry-core"
status: superseded
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-wq1m
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, model-routing]
---

# Plan — model-registry-core

```text
For you:     Workflow models have one maintainer-held registry and every call is checked against provider terms.
Done when:   Route, fallback and admission fault tests pass and make verify is green.
Appetite:    16 hours of phase 4 including repair; stop at the limit.
Not now:     Hermes configuration, a graphical editor and automatic model selection.
Pre-mortem:  suppose it failed: most likely because one call path bypassed the shared admission check.
Starts unless you say stop.
```

## Files and steps

1. Before the implement attempt (orchestrator; the initial declaration exists at commit 9f71b42a5 and its follow-up): `model-registry.yaml` (held; orchestrator): declare versioned step and swarm-role routes with endpoint, model, transport, effort, data class, timeout, attempts and ordered fallbacks, adopting pull request #504 routes unchanged; manual phases have no timeout or attempt count, and research roles including topic author, finders, finder merge and judge retain `research-swarm-limits.yaml`; preserve current reviewer, availability-probe and spec-review limits and retry intervals, and represent existing unlimited work calls explicitly. Declare endpoint-specific exit-status and output patterns for limits and unreachable failures; cost-filled seats draw candidates from the declared endpoint’s admitted models; include every `.claude/agents/` model, the Sonnet draft fallback at medium effort, and a `stage1` set with Sonnet implement and repair and Haiku explore; reserve `spec_review.first_round` for the separate first-round spec-review change. `provenance.yaml` (held; orchestrator): reserve the registry as `human-decided`.
2. `scripts/model_registry.py` (new): validate and resolve the complete registry, rejecting missing or malformed route records. `scripts/model_admission.py` (new): consolidate endpoint, allowlist, exclusion, reading and expiry checks into one fail-closed call boundary; preserve the terms and public-data exceptions in spec criterion 3 and the documented interactive-session limitation. Announce a refused route and advance; advance on usage limits or an unreachable provider, and retain existing retry and fallback triggers for unmatched failures.
3. `scripts/stage2.py`, `scripts/stage2_go.py`, `scripts/stage2_availability.py`, `scripts/stage2_swarm.py`, `scripts/stage2_free.py`, `scripts/stage2_research_dispatch.py`, `scripts/stage2_research_run.py`, `scripts/stage2_research_judge.py`, and `scripts/stage2_session.py`: replace independent choices and admission paths with registry resolution and shared admission; preserve call retries, leak checks, snapshots and cost ordering. Enumerate every dispatch in these files before editing; pass every primary, retry, fallback, probe and swarm call through the same boundary. A route unavailable or refused must not become an unchecked call. `scripts/stage2_availability.py` and `scripts/stage2_research_run.py` validate the one-run `--seats` override against endpoint research-purpose admission and applicable terms, including the free exemption, and record it in the run record.
4. Moved to part 2 (bead `coding-harness-1nuy`): the kit registry skeleton and empty-repository probe.
5. `tests/test_model_registry.py` (new): compare all agent frontmatter models with their registry entries and exercise schema, every verb and role, routing, cost order and planted faults (drift tests: part 2). `tests/test_model_endpoints.py`, `tests/test_stage2.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_terms_expiry.py`, `tests/test_stage2_zai_terms.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_research_dispatch.py`, and `tests/test_stage2_research_judge.py`: adapt existing fixtures and add cross-route admission, fallback and leak-check regressions.
6. Moved to part 2 (bead `coding-harness-1nuy`): the broader WORKFLOW and AGENTS.md alignment and the blocking documentation check; the three draft prompt corrections are in step 10.
7. Moved to part 2 (bead `coding-harness-1nuy`): ADR 0027, the amendments of the routing ADRs, the `flash_swarm` removal and the runner drift test.
8. `plans/changes/model-registry-core/spec.md`, `plans/changes/model-registry-core/design.md`, `plans/changes/model-registry-core/plan.md`, and `plans/changes/model-registry-core/findings.md`: maintain review dispositions and evidence. Count added plus deleted lines in `scripts/` only, excluding tests and generated files: above 800 requires two independently reviewable pull requests, with the restructured endpoint declaration, registry reader, shared admission and adapted declaration readers first, runner routes second; the final one closes the bead.

Held registry and endpoint declaration edits are orchestrator bootstrap inputs before the implement attempt; prompt corrections follow the accepted attempt. The Stage-2 implement and repair attempts never edit or commit held paths. This change depends on the independently delivered Z.ai replacement (bead `coding-harness-364q`); verify its actual merged behavior before integration. This change builds the Sonnet draft fallback at medium effort; before it merges, two failed Codex drafts stop with a named reason instead of dispatching GLM. The OpenCode Go write route is deferred until a confined write-capable route exists. Split (maintainer, 2026-12-08, decisions.md#Q-35): this change is part 1 — a working registry, shared admission and every runner and swarm route resolved from it; the legacy `flash_swarm` block stays in `model-endpoints.yaml` until part 2 removes it, and part 1 removes every code read of it (Q-41). Part 2 (bead `coding-harness-1nuy`) carries criteria 10, 11, 13, 20 and 25.

9. Before the implement attempt, `model-endpoints.yaml` (held; orchestrator): consolidate each endpoint's models into one list with research, ladder, free, Flash and spec-review-fallback purpose membership, using live `-free` discovery with one shared exclusion list and cost-ordered Flash membership, preserving applicable terms; remove the obsolete spec-review block and duplicate research model fields when their readers migrate; retain the unread legacy Flash block. `model-registry.yaml` (held; orchestrator): add observed Codex and Claude limit and unreachable-failure patterns with the run identifier, date and matched log line beside each; copy evidence excerpts to `plans/changes/model-registry-core/research.md` and report empty lists there when no failure was observed. The implement attempt must not edit either held file. Completed on 2026-12-08 (decisions.md, "Held inputs completed after a stopped implement attempt"): the registry holds the `stage1` route set, the reviewer and availability-probe limits and the two spike paths under `manual`; the obsolete entries of `model-endpoints.yaml` stay during the attempt, whose code reads none of them, and the orchestrator removes them afterwards.
10. `prompts/02-spec.md`, `prompts/02b-design.md`, and `prompts/03-plan.md` (held; orchestrator): correct the draft fallback to Sonnet after the accepted attempt. The attempt does not edit these files.
11. Runner and swarm readers named above derive purpose sets from the endpoint list; remove every read of `flash_swarm`, read time limits, attempt counts and retry pauses only from the registry except research-swarm limits, and on route lists cancel remaining attempts and skip remaining routes on the endpoint after either recognized failure; cost-filled stages retain per-member dropping and replacement. Move only limits bounding model calls; keep tool, git, verify, red-first and kill-drain limits in code. The Flash subgroup contains every admitted paid ladder model; spec-review fallback uses `spec_review_fallback`, and `session` accepts membership in any endpoint purpose without a separate model list.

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
- 12: not a test — phase-6 review inspects the fixed registry and dispatch architecture; a new routing service or selection outside the declared cost policy refutes it.
- 14: not a test — pull request review measures the implementation diff and verifies the split when it exceeds 800 added plus deleted lines excluding tests and generated files; one larger pull request refutes it.

- 15: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 16: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 17: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 18: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 19: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").

- 21: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 22: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 24: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").

- 26: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 27: not a test — this change was re-sliced on 2026-12-08 and builds nothing; the criterion is carried by `model-registry-admission` or `model-registry-routes` (decisions.md, \"Re-slice along the 800-line border\").
- 28: not a test — review every pattern against its run identifier, date and matched line in the registry and its excerpt in research; confirm research reports empty lists where no failure was observed; include unreachable-failure patterns.
- 29: not a test — review the three prompt lines for the Sonnet draft fallback.

## Not touched

The first-round spec-review model and roles (bead `coding-harness-1ajx`), Hermes configuration, customer instances, provider data restrictions, leak-check policy, historical model names, graphical interfaces and per-project selection stay outside this change.

## Time used

2026-12-07 23:47:44–23:50:22 UTC, 158 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 00:17:26–00:20:29 UTC, 183 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 01:17:21–01:21:01 UTC, 221 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 11:02:39–11:08:46 UTC, 367 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 11:53:21–11:54:13 UTC, 52 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08 11:54:30–11:54:59 UTC, 29 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 12:17:15–12:18:40 UTC, 85 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08 12:19:05–12:19:37 UTC, 32 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
