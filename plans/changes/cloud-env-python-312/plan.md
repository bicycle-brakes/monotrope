---
title: "Plan — cloud-env-python-312"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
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
Done when:   Tests check both environments and the install request, the documentation agrees, and make verify is green.
Appetite:    2 hours of phase 4, repairs included — stop at the limit.
Not now:     Changing repository dependencies or proving a fresh cloud session.
Pre-mortem:  suppose it failed: most likely because the lakeswitch-ai environment still selects Python 3.11.
Starts unless you say stop.
```

## Files and sequence

1. Update `tools/cloud-env/setup.sh`: request only Python 3.12, select it for the lakeswitch-ai environment, and correct the interpreter comment; preserve the coding-harness selection and all other setup steps.
2. Update `tools/cloud-env/README.md`: state Python 3.12 for both environments and the measured requirements `>=3.12,<3.13` for lakeswitch-ai and `>=3.12` for coding-harness.
3. Update `tests/test_ci.py`: add checks for the install request and the lakeswitch-ai block; retain the existing coding-harness floor test. Verify the documentation against criterion 4 in phase 6. No files are deleted; this bounded change needs no design or ADR.

Do not change either repository's dependencies, the bd install and checksum, tracker bootstrap, PATH, or dependency installation commands.

## Verification

```sh
python3 -m pytest tests/test_ci.py -q
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: not yet written tests/test_ci.py::test_cloud_setup_installs_python_312 — the install request omits 3.12 or includes 3.11.
- 2: not yet written tests/test_ci.py::test_cloud_setup_lakeswitch_venv_uses_python_312 — the lakeswitch-ai block selects another version or omits its venv command.
- 3: tests/test_ci.py::test_the_cloud_environment_builds_the_venv_with_the_floor — the coding-harness block selects a version other than its declared floor, 3.12 at this change's cutoff.
- 4: not a test — phase-6 review compares the cloud README with the two versions and requirements in criterion 4; an omission or incorrect requirement fails review.

## Explore route

Explore used Stage 1, route `haiku`, model `claude-haiku-5-5`, on 2026-12-07; the reason Stage 2 was off is not recorded in `research.md`.

## Time used

2026-12-07 17:40:02–17:41:58 UTC, 116 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
