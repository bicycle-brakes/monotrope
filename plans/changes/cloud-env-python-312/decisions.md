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

## Spec review round 2 — settled as details, no spec edit (orchestrator, 2026-12-07)

- **[DETAIL] S-6:** "kept" means the directory and its installed packages survive untouched: when the existing `lakeswitch-ai/.venv` already runs on 3.12, the venv step is skipped and `uv venv` is not run over it.
- **[DETAIL] S-7:** the check and the removal sit inside the per-repository guard (`requirements-ci.txt` present). A checkout without that file is left alone, its `.venv` included.
- **[DETAIL] S-8:** a description that still names an install or a version the script no longer makes (for example `uv python install 3.11 3.12`) refutes criterion 4.
- **[DETAIL] S-9:** the protected areas are shown untouched by the diff of `tools/cloud-env/setup.sh` — no changed line in the bd installation, the checksum, the tracker bootstrap, the PATH line or the dependency installation — not by the file list.

## Spec review round 3 — settled as a detail for the final draft (orchestrator, 2026-12-07)

- **[DETAIL] S-10:** choice B. When the removal of a non-3.12 `lakeswitch-ai/.venv` or the `uv venv` that follows it fails, setup says so and skips the dependency installation for that checkout; nothing is installed into an environment of the wrong interpreter. The condition stands around the two installation lines, which themselves stay unchanged; the script still ends with `exit 0`, as today.
