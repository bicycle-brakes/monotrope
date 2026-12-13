---
title: "Plan — commit-identity"
status: accepted
implementation_status: done
date: 2026-11-30
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-5ane.21
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-30"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, provenance]
---

# Plan — commit-identity

```text
For you:     Commit identity and assistant attribution are checked on new decision-path commits.
Done when:   In-scope history passes, planted violations fail, excluded commits pass, and the rule blocks with its ramp closed.
Appetite:    4 hours for phase 4, including repairs; stop at the limit.
Not now:     The separate ownership rule, a new agent account and rewriting history.
Pre-mortem:  suppose it failed: most likely because the check mistakes incomplete history for a clean result.
Starts unless you say stop.
```

## Prerequisite

Resolve the open decision and review ambiguities in `spec.md`, incorporate the maintainer’s answers and obtain a current spec review before implementation. Do not infer assistance from an absent trailer. This bounded change has no design phase.

## Steps and files

1. `tests/test_repo_settings.py`: add the reserved top-level live test, a shared history and trailer reader, and tests using real temporary Git commits. Record the newest `origin/main` anchor and its date at implementation time; read current exclusive `human-decided` prefixes and roster identities from `provenance.yaml`. Exercise both accepted trailers, excluded commits, shallow and missing-anchor skips, this repository’s CI anchor check, configurable receiving-repository anchors and read errors. Apply the maintainer's answer to the unresolved identity fields and observable evidence.
2. `scripts/stage2.py`: ensure runner checkpoint commits carry an accepted assistant trailer, preserving existing message and trailers; `tests/test_stage2_attempts.py` verifies that the checkpoint actually produces it.
3. `scripts/ramp_valves.py`: keep the commit-identity ramp registered, retargeted to the unchecked remainder (RB-P6, level 2, its dated deadline and its reserved enforcer), and record that the checked scope (RB-P4) left it (spec criterion 11).
4. `docs/governance/regelwerk.md`: the orchestrator performs this held, human-decided edit after the accepted attempt: split the checked scope at level 4 from the remaining rule at its existing level, name the enforcer, and update the major version, date and four-line sync history. An anchor move requires a decision pull request naming excluded commits. The maintainer merges the decision pull request.
5. `plans/INDEX.md`: the orchestrator regenerates it with `python3 scripts/plans_registry.py --index` after the change headers are final.
6. `plans/changes/commit-identity/spec.md`, `plans/changes/commit-identity/plan.md`, and `plans/changes/commit-identity/findings.md`: incorporate the decision and review, keep the ledger aligned, and record implementation time.
7. Before phase 6, after the last repair (the web-merge fix of review row L1-20 and every later repair included): the full `make verify` runs on the final head. `python3 scripts/stage2.py review commit-identity` runs it itself (`require_fresh_full_verification`), calls no reviewer while it is red, and prints the green result with the short head it measured; that line is the Definition of Done's evidence (review row L2-10). A rejected attempt's diagnostics are no result for this head.

Do not touch `tests/test_ramp_valves.py`, the ownership ramp, generated CI configuration, or create a CODEOWNERS file. Explore ran on 2026-11-30 via Stage 2 Flash, model `glm-5.3-flash`; no fallback was recorded.

Verification: `python3 scripts/jobs.py start -- make verify`

## Criterion ledger

- 1: tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers — actual in-scope history fails.
- 2: tests/test_repo_settings.py::test_commit_identity_goes_red_on_a_planted_invalid_identity — an unrelated identity passes.
- 3: tests/test_repo_settings.py::test_commit_attribution_goes_red_on_a_planted_missing_trailer — a runner commit without attribution passes.
- 4: tests/test_repo_settings.py::test_roster_commit_without_assistance_is_accepted — an unattributed hand-made roster commit fails.
- 5: tests/test_repo_settings.py::test_runner_commit_with_assistant_trailer_is_accepted — either accepted trailer is rejected.
- 6: tests/test_repo_settings.py::test_out_of_scope_identity_violations_are_ignored — a violation outside the boundary fails.
- 7: tests/test_repo_settings.py::test_shallow_history_skips_with_reason — shallow history passes silently or fails.
- 8: tests/test_repo_settings.py::test_missing_anchor_skips_with_reason — a missing anchor fails or passes silently.
- 9: tests/test_repo_settings.py::test_unreadable_history_goes_red — a history-reading error passes or skips.
- 10: tests/test_repo_settings.py::test_commit_identity_rule_names_blocking_enforcer — the rule does not name this enforcer at level 4.
- 11: tests/test_regelwerk.py::test_every_named_ramp_exists_and_no_valve_is_orphaned — the removed ramp remains referenced or registered.
- 12: tests/test_repo_settings.py::test_commit_identity_reader_goes_red_on_real_git_fault — the actual history or trailer reader is bypassed.

- 13: tests/test_stage2_attempts.py::test_checkpoint_has_assistant_trailer — a checkpoint omits or misidentifies its writer.
- 14: tests/test_repo_settings.py::test_ci_anchor_missing_goes_red — this repository’s CI passes without its anchor.
- 15: tests/test_repo_settings.py::test_receiving_repository_can_configure_anchor — an alternate anchor cannot be set in one place.

## Runner route — 2026-12-05

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Runner route — 2026-12-05

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-05

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-06

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-11-30 01:36:36–01:37:54 UTC, 77 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 09:16:03–09:18:43 UTC, 161 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 09:22:49–09:24:53 UTC, 124 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 04:59:21–05:29:43 UTC, 1822 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-05 05:29:57–05:37:32 UTC, 455 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-12-05 05:37:47–05:59:24 UTC, 1298 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-05 16:11:47–16:12:42 UTC, 55 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 16:13:02–16:13:56 UTC, 53 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 16:14:17–16:56:06 UTC, 2509 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-05 17:07:13–17:10:10 UTC, 177 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 17:10:30–17:13:03 UTC, 153 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 17:13:23–17:19:08 UTC, 345 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-06 16:39:08–17:32:13 UTC, 3185 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-06 17:32:34–18:05:02 UTC, 1948 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-06 18:05:23–18:33:33 UTC, 1690 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-06 19:43:35–20:10:13 UTC, 1598 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-06 21:39:42–22:11:09 UTC, 1887 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
