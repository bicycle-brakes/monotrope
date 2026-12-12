---
title: "Plan — cloud-env-python-312"
status: accepted
implementation_status: done
date: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-uxx
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, cloud-env]
---

# Plan — cloud-env-python-312

```text
For you:     The cloud setup prepares Python 3.12 for both repositories.
Done when:   Tests check both environments, safe reruns and the install request, the documentation agrees, and make verify is green.
Appetite:    2 hours of phase 4, repairs included — stop at the limit.
Not now:     Changing repository dependencies or proving a fresh cloud session.
Pre-mortem:  suppose it failed: most likely because an old environment is reused with the wrong interpreter.
Starts unless you say stop.
```

## Files and sequence

1. Update `tools/cloud-env/setup.sh`: request only Python 3.12, correct the Python step comment, and retain the lakeswitch-ai `uv venv` step; inside the existing `requirements-ci.txt` guard inspect an existing `.venv` interpreter before it, keep a confirmed 3.12 environment without running venv creation over it, and remove and recreate any other existing environment, including one whose interpreter cannot be read; create it when absent. If removal or creation fails, report it and skip both dependency installation commands for that checkout; retain their text and the final `exit 0`, and preserve the coding-harness selection and other setup steps.
2. The orchestrator updates the held path `tools/cloud-env/README.md` after the accepted implementation attempt: state Python 3.12 for both environments and the measured requirements `>=3.12,<3.13` for lakeswitch-ai and `>=3.12` for coding-harness; explain replacement of an existing mismatched environment.
3. Update `tests/test_cloud_env.py` (stays home; `tests/test_ci.py` travels with the kit and must not gain tests that read `tools/cloud-env/setup.sh`): test the install request and the lakeswitch-ai venv step, and exercise reruns with temporary fake environments and stubbed commands for mismatched, unreadable and matching interpreters, including failed removal or creation and a checkout without `requirements-ci.txt`; retain the existing coding-harness floor test. Verify both documentation locations against criterion 4 in phase 6. No files are deleted; this bounded change needs no design or ADR.

Do not change either repository's dependencies, the bd install and checksum, tracker bootstrap, PATH, or dependency installation command text; guard the installation commands as required by criterion 8; review the setup script diff to verify those protected areas.

## Verification

```sh
python3 -m pytest tests/test_cloud_env.py tests/test_ci.py -q
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: tests/test_cloud_env.py::test_cloud_setup_installs_python_312 — the install request omits 3.12 or includes any other version.
- 2: tests/test_cloud_env.py::test_cloud_setup_lakeswitch_venv_uses_python_312 — the lakeswitch-ai block selects another version or omits its venv command.
- 3: tests/test_ci.py::test_the_cloud_environment_builds_the_venv_with_the_floor — the coding-harness block selects a version other than its declared floor, 3.12 at this change's cutoff.
- 4: not a test — phase-6 review compares the cloud README and setup step comment with the versions and requirements in criterion 4; an omission, incorrect requirement, or stale install or version description fails review.

- 5: tests/test_cloud_env.py::test_cloud_setup_replaces_mismatched_lakeswitch_venv — on success an old or unreadable environment is reused or not removed before creation.
- 6: tests/test_cloud_env.py::test_cloud_setup_keeps_matching_lakeswitch_venv — a matching environment is removed, its packages are changed by the venv step, or `uv venv` is called over it.
- 7: tests/test_cloud_env.py::test_cloud_setup_skips_lakeswitch_venv_without_requirements — setup checks or changes the existing environment without the guard file.
- 8: tests/test_cloud_env.py::test_cloud_setup_reports_venv_failure_and_skips_install — failed removal or creation is not reported, or either dependency installation runs afterward.

## Explore route

Explore used Stage 1, route `haiku`, model `claude-haiku-5-5`, on 2026-12-07; the reason Stage 2 was off is not recorded in `research.md`.

## Runner route — 2026-12-08

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-07 17:40:02–17:41:58 UTC, 116 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 18:40:44–18:42:46 UTC, 122 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 19:42:48–19:44:23 UTC, 95 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 20:39:48–20:41:12 UTC, 85 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 21:10:16–21:32:33 UTC, 1337 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-07 21:32:50–21:54:15 UTC, 1286 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner

Orchestrator hand finish, 2026-12-08: the implement attempt's `tools/cloud-env/setup.sh` change is kept unchanged. Its nine new tests were red in the kit probe's throwaway repository, because `tests/test_ci.py` travels with the kit while `tools/cloud-env/setup.sh` stays home; they move unchanged to `tests/test_cloud_env.py`, which stays home (`tests/` is `bestand` in `scripts/kit/manifest.yaml`). No `REIST_NICHT` entry and no cap change. The cloud README states 3.12 for both repositories.
2026-12-08 00:45:19–01:06:37 UTC, 1277 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 01:06:54–01:30:38 UTC, 1424 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 01:31:10–02:04:36 UTC, 2006 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
