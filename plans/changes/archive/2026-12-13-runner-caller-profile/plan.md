---
title: "Plan — runner-caller-profile"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-m77s
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, runner]
---

# Plan — runner-caller-profile

```text
For you:     Runner Claude calls use the profile selected by your calling session.
Done when:   Tests show the selected profile reaches Claude calls and their probe, receipts reject a different profile, and GLM stays isolated.
Appetite:    3 hours for implementation and repairs; stop at the limit.
Not now:     Changing model routing, usage limits, or Claude profile behavior.
Pre-mortem:  suppose it failed: most likely because the probe and the actual call use different profiles.
Starts unless you say stop.
```

## Steps

1. In `scripts/stage2.py`, resolve the nonempty caller profile once against the runner's startup working directory and supply it through a shared subscription-Claude environment builder; use that builder for keyless work routes, leaving keyed GLM and other child environments isolated.
2. In `scripts/stage2_research_run.py` and `scripts/stage2_availability.py`, use the same selected profile for Claude swarm seats and probes. Bind the research availability receipt to that profile including unset, and reject mismatched or older unbound receipts before research starts; preserve its existing integrity, freshness and input checks.
3. In `tests/test_stage2.py`, isolate every Claude test world from the real caller profile with a temporary synthetic profile; exercise work routes, unset and empty values, relative paths, keyed GLM and non-Claude controls. In `tests/test_stage2_swarm.py` and `tests/test_stage2_research_availability.py`, exercise swarm launch and probe environments and receipt matching, mismatch and missing binding, including unset and relative profiles.
4. In `docs/WORKFLOW.md`, explain the selected subscription profile, shared usage limit, receipt binding and retained GLM isolation.
5. Run `python3 -m pytest tests/test_stage2.py tests/test_stage2_swarm.py tests/test_stage2_research_availability.py` and `python3 scripts/jobs.py start -- make verify`; inspect the detached job result before phase 6.

## Criterion ledger

- 1: tests/test_stage2.py::test_subscription_claude_uses_caller_profile — a spec-review, fallback or explicit Stage-1 route drops the profile.
- 2: tests/test_stage2_swarm.py::test_claude_swarm_uses_caller_profile — a Claude seat drops the profile.
- 3: tests/test_stage2_research_availability.py::test_claude_probe_uses_caller_profile — the probe drops the profile.
- 4: tests/test_stage2_research_availability.py::test_relative_profile_resolves_at_runner_start — a scratch directory changes the selected profile.
- 5: tests/test_stage2.py::test_subscription_claude_omits_unset_profile — an empty or unset value reaches a work call.
- 5: tests/test_stage2_research_availability.py::test_probe_omits_unset_profile — an empty or unset value reaches the probe.
- 5: tests/test_stage2_swarm.py::test_claude_swarm_omits_unset_profile — an empty or unset value reaches a seat.
- 6: tests/test_stage2.py::test_glm_keeps_temporary_profile — a keyed GLM call receives the caller's profile or a nonempty directory.
- 7: tests/test_stage2.py::test_other_children_do_not_inherit_claude_profile — Codex, Pi or verification receives the caller's profile through the runner.
- 8: tests/test_stage2_research_availability.py::test_research_receipt_records_profile — the receipt omits or misstates the selected profile or unset state.
- 9: tests/test_stage2_research_availability.py::test_research_receipt_rejects_profile_mismatch — a changed or missing binding permits research calls.
- 10: tests/test_stage2.py::test_world_never_reads_caller_claude_profile — a fake Claude sees or lists the real profile.
- 4: tests/test_stage2.py::test_subscription_claude_expands_a_leading_tilde — decision L1-1: a leading tilde is expanded.
- 1: tests/test_stage2.py::test_subscription_claude_refuses_a_profile_that_is_no_directory — decision L1-2: a missing profile directory is refused by name.

## Do not touch

Leave model routing, retries, credentials, actual profiles, GLM isolation and held paths alone. No ADR or design is due for this bounded change.

## Runner route — 2026-12-08

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-05 05:15:09–05:17:05 UTC, 116 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 05:22:27–05:24:23 UTC, 116 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 05:32:55–05:46:33 UTC, 818 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-05 05:46:53–06:15:54 UTC, 1741 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-08 12:41:40–12:43:37 UTC, 117 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 12:44:14–12:46:41 UTC, 147 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 12:47:44–12:50:00 UTC, 136 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08, committed 12:55 UTC — repair · hand acceptance of attempt 3 by the orchestrator (one lint fix, PTH111), commit 84c24bd03; full `make verify` green on that commit (job 684875) · time of the hand edit not measured
2026-12-08 15:12:17–15:14:55 UTC, 158 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 15:15:19–15:42:51 UTC, 1653 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-08 18:52:54–19:01:55 UTC, 541 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_stage2_free.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-08 19:52:10–20:33:51 UTC, 2500 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 20:34:15–21:53:10 UTC, 4735 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
