---
title: "Plan — runner-preflight-gates"
status: accepted
implementation_status: done
date: 2026-11-23
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.3
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, stage-2, verification]
---

# Plan — runner-preflight-gates

```text
For you:     Draft, implement and repair stop before model calls when a blocking document fault is outside their scope.
Done when:   Fake-model tests show refusals, fixable faults and green paths, and make verify is green.
Appetite:    4 hours of phase 4 including repairs; a stop, not an estimate.
Not now:     Automatic fixes, new gate policy, model routing changes or replacing later verification.
Pre-mortem:  suppose it failed: most likely because a starting check rejects a legitimate draft before its files exist.
Starts unless you say stop.
```

Class bounded: no design or ADR. Exploration used Stage 2, GLM 5.3 Flash; no Stage-1 fallback is recorded.

## Files and steps

1. `scripts/stage2.py` — add a shared read-only entry check using `document_gates()`, `ci_gates.declared_cheap`, `document_gate_env()` and a gate executor that collects every selected result without the early return in `run_gates`; invoke once before writes on draft, implement and model-backed repair, after read-only hand-only classification. Use `draft_keep`'s path rule, implement's entry scope (all paths except any change's decisions and research, the ADR answers and held documents outside the change folder), repair's one frozen eligible-row scope (the entry check excluding any change's decisions and research and the ADR answers), and runner-derived files (reported on stderr only) to distinguish fixable faults. Bound all gates by one shared deadline; a blocking gate it leaves unfinished refuses by name. Report a gate that could not measure on stderr, never as prompt work. Run the check after the cheaper refusals, a tree-and-history leak check included. Read failing paths from each gate's full output; treat unreadable paths as fixable and report the gate, and refuse on empty selection or execution failure; retain fix commands and report fixable gate failures and paths on stderr and in the model prompt. Apply the ADR-answer tolerance only to draft; preserve report-only enforcement, retries, admission, leak checks and post-attempt checks. Do not prepare derived files or stamp during this check.
2. `tests/test_stage2_preflight_gates.py` (new) — exercise the entry check with fake model calls and real gate diagnostics, including all routes and a hand-only repair; do not make network calls.
3. `plans/changes/runner-preflight-gates/findings.md` — the orchestrator records subsequent reviews and outcomes.

Do not change gate declarations, endpoint declarations, prompts, templates, ADRs or existing verification policy; the orchestrator owns held paths.

## Criterion ledger

- 1: tests/test_stage2_preflight_gates.py::test_entry_selection_and_retry_boundary — a gate after a red gate is skipped or a fallback prints a second preflight line.
- 2: tests/test_stage2_preflight_gates.py::test_outside_scope_stops_all_verbs — a named stale protected document or missing ADR answer permits a call.
- 3: tests/test_stage2_preflight_gates.py::test_fixable_fault_is_reported_and_proceeds — a stale implement plan or in-scope criterion-ledger fault blocks, or a fixable or unattributable fault is omitted from stderr or prompt.
- 4: tests/test_stage2_preflight_gates.py::test_refusal_preserves_fix_command — the stale-date fix command is missing.
- 5: tests/test_stage2_preflight_gates.py::test_unavailable_or_empty_checks_refuse — an empty selection or failed execution permits a call.
- 6: tests/test_stage2_preflight_gates.py::test_green_start_proceeds_for_all_verbs — a valid route is blocked.
- 7: tests/test_stage2_preflight_gates.py::test_starting_check_does_not_write_tree — a tracked file or draft artifact changes.
- 8: tests/test_stage2_preflight_gates.py::test_report_only_gate_does_not_block — a report-only failure prevents a call.
- 9: tests/test_stage2_preflight_gates.py::test_hand_only_repair_skips_preflight — the entry check runs for a repair with no model call.

## Verification

```sh
.venv/bin/python -m pytest -q tests/test_stage2_preflight_gates.py
python3 scripts/jobs.py start -- make verify
```

## Runner route — 2026-12-01

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Runner route — 2026-12-01

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-01

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-11-23 17:16:42–17:19:19 UTC, 156 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-23 17:30:30–17:31:54 UTC, 85 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-23 17:45:51–17:47:37 UTC, 105 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 22:16:47–22:18:56 UTC, 128 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 22:23:55–22:25:39 UTC, 104 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 22:26:08–22:56:39 UTC, 1832 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-11-30 22:57:03–23:41:16 UTC, 2653 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-11-30 23:41:30–2026-12-01 00:29:15 UTC, 2865 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-01 01:03:13–01:04:18 UTC, 65 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 01:04:37–01:40:09 UTC, 2131 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 01:40:30–02:28:25 UTC, 2875 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-01 04:42:29–05:28:52 UTC, 2782 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 05:29:14–06:14:16 UTC, 2702 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 06:14:34–06:53:37 UTC, 2343 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
