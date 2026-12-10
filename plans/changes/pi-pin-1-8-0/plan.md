---
title: "Plan — pi-pin-1-8-0"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-r2cn
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, pi, model-catalog]
---

# Plan — pi-pin-1-8-0

```text
For you:     Pi 1.8.0 makes its newer Go catalog available to the existing free swarm.
Done when:   The exact install, retained model evidence and offline contracts pass verification.
Appetite:    2 hours of phase 4, repairs included — a stop, not an estimate.
Not now:     New paid model admissions, live model-answer guarantees or runtime redesign.
Pre-mortem:  suppose it failed: most likely because Pi 1.8.0 breaks an existing offline contract.
Starts unless you say stop.
```

## Build sequence and files

1. Check the installed Node version against `tools/pi/.node-version` (26.9.0) and the new package's engine requirements; if a different major is required, stop and report evidence. Run the existing contracts after installation and report failures, including any evidence about live answers if independently available; do not make a live answer a gate.
2. Change `tools/pi/package.json` to exact 1.8.0 and regenerate `tools/pi/package-lock.json` with the command below, then install through the existing installer. Do not edit the lock by hand.
3. Update `tests/test_pi_contract.py`'s version constant, version-specific test name and stale present-tense version comment. Inspect the installed 1.8.0 shipped Go provider data and replace obsolete model expectations only with actual shipped IDs, retaining API/base assertions and all other contracts; investigate and report any failure instead of weakening or skipping it. Add ledger-named tests for the Go declarations, preserved terms and both exclusion lists, comparing the four terms records with their pre-change values, and for suffix admission of each named free model using the existing selection path.
4. After the accepted implementation attempt, the orchestrator edits held path `model-endpoints.yaml`: remove exactly the four Q-1 IDs from `opencode-go`'s `modelle` list, retain their dated `modelle_terms` records verbatim and leave both exclusion lists intact. Coordinate conflicts with the two model-registry changes by merging main; do not reproduce their work.
5. Update `plans/changes/pi-pin-1-8-0/spec.md` and `plans/changes/pi-pin-1-8-0/plan.md` status and ledger markers as evidence permits; the runner records execution evidence in `plans/changes/pi-pin-1-8-0/findings.md` and time below. No files are deleted. The runner regenerates the index and makes the commit.

Leave `tools/pi/.node-version`, installer and wrapper, `tests/test_pi_install.py`'s synthetic fixture, scripts, other providers, other change folders and ADRs untouched. A required change outside the listed scope returns to the orchestrator. Phase 1 used Stage 1 route `haiku`, model `claude-haiku-5-5`; the research records no reason for this route, so the reason is not known.

## Verification

```sh
npm --prefix tools/pi install --package-lock-only --ignore-scripts
bash tools/pi/install.sh
tools/pi/pi --version
.venv/bin/python3 -m pytest tests/test_pi_install.py tests/test_pi_contract.py -q
python3 scripts/check_interview_minimums.py --change pi-pin-1-8-0
python3 scripts/validate_change_artefacts.py --check
python3 scripts/jobs.py start -- make verify
```

Inspect the detached verification job's exit and output with `python3 scripts/jobs.py list`. Run the targeted tests again after the orchestrator's held-path edit; the full gate runs after that edit and ledger updates.

## Criterion ledger

- 1: tests/test_pi_contract.py::test_real_catalog_move_uses_locked_pi_1_5_0 — a mismatched manifest, lock, installation or wrapper is accepted; rename the test for 1.8.0 and update this entry when implemented
- 2: tests/test_pi_contract.py::test_real_catalog_move_contains_new_go_models — a required shipped ID or its API/base is wrong and passes
- 3: not a test — the complete `tests/test_pi_contract.py` suite must pass without weakened or skipped existing contracts; phase-6 review checks the diff
- 4: not yet written tests/test_pi_contract.py::test_pi_1_8_0_go_declarations_remove_obsolete_models — any of the four IDs remains declared
- 5: not yet written tests/test_pi_contract.py::test_pi_1_8_0_preserves_historical_go_terms — a dated record changes or disappears
- 6: not yet written tests/test_pi_contract.py::test_pi_1_8_0_keeps_free_exclusions — an exclusion disappears from either list
- 7: not yet written tests/test_pi_contract.py::test_pi_1_8_0_new_free_models_follow_suffix_policy — a named model is rejected solely for missing explicit inclusion or unknown terms

## Time used

2026-12-10 10:37:23–10:39:35 UTC, 131 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
