---
title: "Decisions — cloud-env-python-312"
category: decisions
status: draft
implementation_status: none
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-uxx
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — cloud-env-python-312

## SKIP · interview

status: skipped
reason: bounded change with a fixed scope in the bead — tools/cloud-env installs Python 3.11 for lakeswitch-ai, which requires 3.12; the maintainer made it part of the proof's preparation on 2026-12-07 (direction decision, bead notes); no choice is left for an interview.

## Spec review round 1 — settled as details (orchestrator, 2026-12-07)

- **[DETAIL] S-1:** "the setup documentation" is `tools/cloud-env/README.md` and the step comment in `tools/cloud-env/setup.sh` that states the two repositories' requirements; both name 3.12 and the measured requirements. A stale comment refutes criterion 4.
- **[DETAIL] S-2:** the measured requirement is the one a cloud session clones. Measured on 2026-12-07 through the GitHub API: `pyproject.toml` on the default branch of `lakeswitch-ai` at `fda6ce1f0` (2026-12-04) states `requires-python = ">=3.12,<3.13"` (line 10), the same as the local checkout at `e19df17`. The precondition of the bead has landed.
- **[DETAIL] S-3:** the install step installs Python 3.12 and no other version; an added version refutes criterion 1, not only 3.11.
- **[DETAIL] S-4:** the `uv venv` step for `lakeswitch-ai` stays; a script without it refutes criterion 2.
- **[DETAIL] S-5:** an existing `lakeswitch-ai/.venv` whose interpreter is not 3.12 is removed and created anew; one that is already on 3.12 is kept (the step stays safe to run twice). Writing a 3.12 environment into a 3.11 one is refuted.
