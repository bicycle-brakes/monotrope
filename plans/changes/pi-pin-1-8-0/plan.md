---
title: "Plan — pi-pin-1-8-0"
status: draft
implementation_status: partial
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-11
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
For you:     Pi 1.9.0 makes its newer Go catalog available to the existing free swarm.
Done when:   The exact install, retained model evidence and offline contracts pass verification.
Appetite:    2 hours of phase 4, repairs included — a stop, not an estimate.
Not now:     New paid model admissions, live model-answer guarantees or runtime redesign.
Pre-mortem:  suppose it failed: most likely because Pi 1.9.0 breaks an existing offline contract.
Starts unless you say stop.
```

## Build sequence and files

0. Retarget (`decisions.md` Q-7, 2026-12-10). The branch already holds the move to 1.8.0: the pin, the lock, the Q-1 and Q-6 strikes, and the tests.
   - Move that state on to 1.9.0. The comparison base for "new id" stays the 1.5.0 lock of `main`.
   - Rename `tests/test_pi_pin_1_8_0.py` to `tests/test_pi_pin_1_9_0.py`, and every `1_8_0` test name to `1_9_0`.
   - Change the renamed-test note in `plans/changes/archive/2026-11-06-pi-catalog-move/plan.md` to name `test_real_catalog_move_uses_locked_pi_1_9_0`.
   - Measure first whether the 1.9.0 bundle still lacks every id Q-1 and Q-6 strike, and whether it ships `muse-ember-1.1-free`.
   - An id dropped beyond those strikes stops the build and is reported, as FS-4 says.
   - `muse-ember-1.1-free` replaces nothing. It is the preferred new id for the completions-ledger criterion when the bundle ships it.
1. Inspect `tools/pi/.node-version`, the 1.9.0 package engines and the installed 1.5.0 bundled provider data before moving the pin. Save the five terms records for byte comparison. A different Node major, a runtime-contract failure or no bundled `-free` collision ID stops the whole move: report versions and output to the orchestrator and maintainer; no part of the change ships and no pull request closes the bead.
2. Change `tools/pi/package.json` to exact 1.9.0; regenerate `tools/pi/package-lock.json` with the command below and install via the existing installer. Inspect the 1.9.0 bundled provider data, compare the two completions rosters, and run the offline contracts.
3. In `tests/test_pi_contract.py`, update current-version literals, names and prose; keep historical statements. Check at least three literal IDs per Go wire API with API and base against installed bundled data, replacing asserted IDs only when absent; include one newly bundled completions ID if available, adding it as a fourth if all three old IDs remain. Re-read the Go and Zen bundled base facts. Plant an actually bundled `-free` literal as paid in the copied declaration for the existing offline collision contract and preserve all its fault cases. Do not repin runtime behavior.
4. In `tests/test_model_endpoints.py`, update the two mimo-specific guards for Q-1 while retaining the rule that a 410 alone does not authorize removal; use a planted declaration if needed. Keep the date-shift case on a remaining or planted marked declaration. Add offline witnesses for the one free rule `free_stage`, its shared exclusion list and the five `uebersprungen` marks with their Q-1/Q-6 and Q-9 reasons (Q-9; the night run's main merge of 2026-12-10 already wrote them in `tests/test_pi_pin_1_9_0.py`). Record any catalog assertion changes and the absence of a new completions ID in the pull request.
5. The held path `model-endpoints.yaml` is the orchestrator's (Q-9): main has no `modelle` list since #537, so the five records stay in `modelle_terms` and carry `uebersprungen: "2026-12-10"` and a `grund` citing Q-1 (Q-6 for `glm-5.2`) and Q-9; their other lines, main's three 2026-10-30 comments and the shared exclusion list stay unchanged. The orchestrator wrote this when merging main on 2026-12-10 (commit c55b2e7ab); an implementation attempt does not edit the file.
6. Update the current-pin comment in `scripts/stage2.py` to 1.9.0. If only the bundled catalog data path moves and its JSON schema is unchanged, adjust the test read paths in `tests/test_pi_contract.py` and `tests/test_stage2_go_access.py`; a schema change, doubled Go wire API, changed `--list-models` header, or affected production code stops the entire change.
7. Update `plans/changes/pi-pin-1-8-0/plan.md` ledger entries when tests exist; record execution evidence in `plans/changes/pi-pin-1-8-0/findings.md` and time below. After the build is accepted, the implementer or repair sets `implementation_status: partial` in the change documents and regenerates the index. No files are deleted. The runner regenerates the index and makes the commit.

Leave `tools/pi/.node-version`, installer and wrapper, `tests/test_pi_install.py`'s synthetic fixture, other scripts, other providers, other change folders and ADRs untouched. Phase 1 used Stage 1 route `haiku`, model `claude-haiku-5-5`; research records no reason for this route.

## Verification

```sh
npm --prefix tools/pi install --package-lock-only --ignore-scripts
bash tools/pi/install.sh
tools/pi/pi --version
.venv/bin/python3 -m pytest tests/test_pi_install.py tests/test_pi_contract.py tests/test_model_endpoints.py tests/test_pi_pin_1_9_0.py -q
python3 scripts/check_interview_minimums.py --change pi-pin-1-8-0
python3 scripts/check_criterion_ledger.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached verification job's exit and output with `python3 scripts/jobs.py list`. Run targeted tests again after the held-path edit; run the full gate after that edit and ledger updates. Phase 6 reviews the diff for preserved runtime contracts and byte-identical records. Live availability of the two new free IDs is not measured; say so in the pull request.

## Criterion ledger

- 1: tests/test_pi_contract.py::test_real_catalog_move_uses_locked_pi_1_9_0 — a version mismatch passes
- 2: tests/test_pi_contract.py::test_real_catalog_move_contains_new_go_models — a completions ID or its API/base is wrong and passes
- 2: tests/test_pi_contract.py::test_real_catalog_move_keeps_messages_catalog_base — a messages ID or its API/base is wrong and passes
- 3: not a test — compare the saved 1.5.0 and installed 1.9.0 bundles and review the asserted literals; report if no new ID exists
- 4: not a test — run the complete Pi contract suite and review its diff for weakened or skipped runtime and provider contracts
- 5: tests/test_pi_contract.py::test_shipped_catalog_prepares_both_swarms_offline — a paid collision is admitted as free; retain the planted-fault tests
- 6: tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_go_declarations_remove_obsolete_models — a struck ID loses its mark or its reason
- 7: tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_go_declarations_remove_obsolete_models — a retained terms record differs from the merge base beyond the strike fields
- 8: tests/test_model_endpoints.py::test_inconclusive_results_do_not_authorize_removal — a 410 alone permits removal
- 8: tests/test_model_endpoints.py::test_marked_models_remain_declared — a remaining or planted guarded model is removed
- 9: tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_keeps_free_exclusions — an exclusion disappears from `free_stage.exclude`
- 10: tests/test_pi_pin_1_9_0.py::test_pi_1_9_0_new_free_models_follow_suffix_policy — `free_stage` rejects either fixture ID
- 11: not a test — phase-6 review checks current-pin names, docstrings and comments in the Pi suite and `scripts/stage2.py`
- 12: not a test — the orchestrator checks the stopped build's evidence and that no part ships and the bead is not closed

- 13: tests/test_model_endpoints.py::test_marked_models_remain_declared — a shifted date passes or the case is removed
- 14: tests/test_pi_pin_1_9_0.py::test_retained_comments_match_main — a retained preceding comment differs from the merge base

## Time used

2026-12-10 10:37:23–10:39:35 UTC, 131 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 10:53:32–10:56:03 UTC, 151 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 11:23:53–11:25:58 UTC, 125 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 11:38:20–11:39:03 UTC, 42 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 11:39:24–11:40:52 UTC, 88 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 11:53:04–11:56:52 UTC, 227 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 11:57:20–11:58:39 UTC, 79 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 12:41:39–12:43:44 UTC, 125 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 12:59:44–13:34:01 UTC, 2057 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 13:34:23–13:52:08 UTC, 1066 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 16:00:52–16:31:58 UTC, 1867 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 16:32:20–16:33:36 UTC, 76 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 22:27:46–22:28:59 UTC, 74 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 22:29:47–22:31:17 UTC, 90 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-10 23:38:17–2026-12-11 00:25:08 UTC, 2811 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-11 11:20:04–11:23:58 UTC, 234 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_pi_contract.py`, `tests/test_pi_pin_1_9_0.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-11 15:57:52–16:03:55 UTC, 363 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_pi_pin_1_9_0.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-11 17:35:18–17:53:21 UTC, 1083 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_pi_pin_1_9_0.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
