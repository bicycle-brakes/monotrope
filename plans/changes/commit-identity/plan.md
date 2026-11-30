---
title: "Plan — commit-identity"
status: draft
implementation_status: none
date: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-11-30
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
For you:     Commit identity and assistant attribution become enforceable.
Done when:   The agreed checks pass on compliant history and reject planted violations, and the rule names the enforcer.
Appetite:    4 hours for phase 4, including repairs; stop at the limit.
Not now:     The separate ownership rule, a new agent account and rewriting history.
Pre-mortem:  suppose it failed: most likely because the evidence cannot reliably identify missing assistant attribution.
Starts unless you say stop.
```

## Prerequisite

Do not implement until the open decision in `spec.md` is answered and the criteria specify the history boundary, invalid identities, and observable evidence for required attribution. Revise this plan and its tests to match that answer; do not infer assistance from an absent trailer.

## Steps and files

1. `tests/test_repo_settings.py`: add the reserved top-level live test and isolated planted-fault tests against the agreed rules; fail explicitly if required history cannot be read, and isolate any kit-probe behavior according to the agreed scope.
2. `scripts/ramp_valves.py`: remove only the commit-identity ramp and record its closure.
3. `docs/governance/regelwerk.md`: the orchestrator performs this held, human-decided edit after the accepted attempt, raising the rule to the agreed enforcement level, naming the enforcer, and updating version, date and four-line sync history; the decision pull request is merged only by the maintainer.
4. `plans/INDEX.md`: regenerate using `python3 scripts/plans_registry.py --index` after the change headers are final.
5. `plans/changes/commit-identity/spec.md` and `plans/changes/commit-identity/plan.md`: revise the provisional criteria, ledger and instructions after the decision and spec review; record implementation time below.

Do not touch `tests/test_ramp_valves.py`, the ownership ramp, generated CI configuration, or create a CODEOWNERS file.

Verification: `python3 scripts/jobs.py start -- make verify`

## Criterion ledger

- 1: not yet written tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers — compliant in-scope history is rejected.
- 2: not yet written tests/test_repo_settings.py::test_commit_identity_goes_red_on_a_planted_invalid_identity — a disallowed identity is accepted.
- 3: not yet written tests/test_repo_settings.py::test_commit_attribution_goes_red_on_a_planted_missing_trailer — missing required attribution is accepted.
- 4: tests/test_regelwerk.py::test_every_named_ramp_exists_and_no_valve_is_orphaned — the removed ramp remains referenced or the registered ramp is orphaned.
- 4: tests/test_regelwerk.py::test_rules_at_level_three_or_higher_name_an_existing_enforcer — the raised rule names a missing test.

## Time used

2026-11-30 01:36:36–01:37:54 UTC, 77 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
