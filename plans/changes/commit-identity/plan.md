---
title: "Plan — commit-identity"
status: draft
implementation_status: none
date: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-12-04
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
3. `scripts/ramp_valves.py`: remove only the commit-identity ramp and record its closure.
4. `docs/governance/regelwerk.md`: the orchestrator performs this held, human-decided edit after the accepted attempt: split the checked scope at level 4 from the remaining rule at its existing level, name the enforcer, and update the major version, date and four-line sync history. An anchor move requires a decision pull request naming excluded commits. The maintainer merges the decision pull request.
5. `plans/INDEX.md`: the orchestrator regenerates it with `python3 scripts/plans_registry.py --index` after the change headers are final.
6. `plans/changes/commit-identity/spec.md`, `plans/changes/commit-identity/plan.md`, and `plans/changes/commit-identity/findings.md`: incorporate the decision and review, keep the ledger aligned, and record implementation time.

Do not touch `tests/test_ramp_valves.py`, the ownership ramp, generated CI configuration, or create a CODEOWNERS file. Explore ran on 2026-11-30 via Stage 2 Flash, model `glm-5.3-flash`; no fallback was recorded.

Verification: `python3 scripts/jobs.py start -- make verify`

## Criterion ledger

- 1: not yet written tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers — actual in-scope history fails.
- 2: not yet written tests/test_repo_settings.py::test_commit_identity_goes_red_on_a_planted_invalid_identity — an unrelated identity passes.
- 3: not yet written tests/test_repo_settings.py::test_commit_attribution_goes_red_on_a_planted_missing_trailer — a runner commit without attribution passes.
- 4: not yet written tests/test_repo_settings.py::test_roster_commit_without_assistance_is_accepted — an unattributed hand-made roster commit fails.
- 5: not yet written tests/test_repo_settings.py::test_runner_commit_with_assistant_trailer_is_accepted — either accepted trailer is rejected.
- 6: not yet written tests/test_repo_settings.py::test_out_of_scope_identity_violations_are_ignored — a violation outside the boundary fails.
- 7: not yet written tests/test_repo_settings.py::test_shallow_history_skips_with_reason — shallow history passes silently or fails.
- 8: not yet written tests/test_repo_settings.py::test_missing_anchor_skips_with_reason — a missing anchor fails or passes silently.
- 9: not yet written tests/test_repo_settings.py::test_unreadable_history_goes_red — a history-reading error passes or skips.
- 10: not yet written tests/test_repo_settings.py::test_commit_identity_rule_names_blocking_enforcer — the rule does not name this enforcer at level 4.
- 11: tests/test_regelwerk.py::test_every_named_ramp_exists_and_no_valve_is_orphaned — the removed ramp remains referenced or registered.
- 12: not yet written tests/test_repo_settings.py::test_commit_identity_reader_goes_red_on_real_git_fault — the actual history or trailer reader is bypassed.

- 13: not yet written tests/test_stage2_attempts.py::test_checkpoint_has_assistant_trailer — a checkpoint omits or misidentifies its writer.
- 14: not yet written tests/test_repo_settings.py::test_ci_anchor_missing_goes_red — this repository’s CI passes without its anchor.
- 15: not yet written tests/test_repo_settings.py::test_receiving_repository_can_configure_anchor — an alternate anchor cannot be set in one place.
- 16: not a test — decision pull request review checks that an anchor move names excluded commits; omission is a finding.

## Time used

2026-11-30 01:36:36–01:37:54 UTC, 77 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 09:16:03–09:18:43 UTC, 161 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 09:22:49–09:24:53 UTC, 124 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
