---
title: "Plan — runner-caller-profile"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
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
Done when:   Tests show the selected profile reaches Claude calls and their probe while GLM stays isolated.
Appetite:    3 hours for implementation and repairs; stop at the limit.
Not now:     Changing model routing, usage limits, or Claude profile behavior.
Pre-mortem:  suppose it failed: most likely because the probe and the actual call use different profiles.
Starts unless you say stop.
```

## Steps

1. Change `scripts/stage2.py`: provide one subscription-Claude environment builder based on the existing allow-list, adding `CLAUDE_CONFIG_DIR` only when present; use it for the keyless work route. Keep `glm_env` and other foreign environments isolated.
2. Change `scripts/stage2_research_run.py` and `scripts/stage2_availability.py` to use that same builder for Claude swarm calls and the Claude probe. Leave Pi routes untouched.
3. Change `tests/test_stage2.py`, `tests/test_stage2_swarm.py` and `tests/test_stage2_availability.py` to exercise the actual launch environments with synthetic profiles, unset variables, GLM isolation and non-Claude controls; use existing fake launchers and fixtures. Adjust the test file names only if the existing probe tests live elsewhere, and update the ledger accordingly.
4. Change `docs/WORKFLOW.md` to explain that subscription Claude calls and their probe use the caller's selected profile when set, sharing its limit and profile behavior, while keyed GLM keeps its temporary profile. The implementation attempt may edit this path; no held path requires an edit.
5. Run `python3 -m pytest tests/test_stage2.py tests/test_stage2_swarm.py tests/test_stage2_availability.py` and `python3 scripts/jobs.py start -- make verify`; inspect the detached job's result before phase 6.

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_subscription_claude_uses_caller_profile — a keyless work call drops or changes the selected path.
- 2: not yet written tests/test_stage2_swarm.py::test_claude_swarm_uses_caller_profile — a Claude seat drops or changes the selected path.
- 3: not yet written tests/test_stage2_availability.py::test_claude_probe_uses_caller_profile — the probe drops or changes the selected path.
- 4: not yet written tests/test_stage2.py::test_subscription_claude_omits_unset_profile — a keyless work call synthesizes a path.
- 4: not yet written tests/test_stage2_swarm.py::test_claude_swarm_omits_unset_profile — a seat synthesizes a path.
- 4: not yet written tests/test_stage2_availability.py::test_claude_probe_omits_unset_profile — the probe synthesizes a path.
- 5: not yet written tests/test_stage2.py::test_glm_keeps_temporary_profile — a keyed GLM call receives the caller's profile or a nonempty directory.
- 6: not yet written tests/test_stage2.py::test_other_children_do_not_inherit_claude_profile — Codex, Pi or verification receives the caller's profile through the runner.

## Do not touch

Leave model routing, retries, credentials, actual profiles, GLM isolation and held paths alone.

## Time used

2026-12-05 05:15:09–05:17:05 UTC, 116 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
