---
title: "Decisions — cloud-env-python-312"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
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

## Review loop round 1 — decisions by the orchestrator (2026-12-08)

- **L1-1 taken (MAJOR):** the 3.12 check no longer runs a file from inside the checkout; it reads the version the venv records in `pyvenv.cfg` (`version` or `version_info`, written by venv or uv) and requires `bin/python` to exist. Red-first: `tests/test_cloud_env.py::test_cloud_setup_does_not_trust_a_venv_interpreter_that_merely_exits_zero` fails against the earlier check and passes with the new one.
- **L1-2, L1-5, L1-8 taken (one mechanism, MINOR):** the plan's file sequence and verification command name `tests/test_cloud_env.py`.
- **L1-3 rejected — accepted limit:** the coding-harness block (`uv venv --allow-existing --python 3.12`) is outside this change; its environment is the repository's own and built by `make venv` from the lock. Named as a limit here.
- **[DETAIL] L1-4 (AMBIGUITY):** criterion 2's "virtual environment creation step is absent" refutes a run that leaves no 3.12 environment; a run that keeps an existing, recorded 3.12 environment satisfies criterion 2 through criterion 6 (decision S-6). No spec edit.
- **L1-6, L1-7 taken (evidence):** after the hand finish the moved tests ran green (10 passed in `tests/test_cloud_env.py`, plus the floor test in `tests/test_ci.py`), and the kit probe is run in the gate form at this head; the result is recorded below once it ends.
- **[DETAIL] L1-9:** criterion 8's guard reindents the two dependency installation lines; "untouched" for the protected dependency installation means the commands themselves are unchanged, which the spec's Protected areas clause already allows ("the installation commands may be guarded"). No spec edit.

## Phase 6, second re-check — row P6-4 not taken (orchestrator, 2026-12-08)

- **P6-4 (MAJOR, SPEC) — rejected.** The reviewer asks that an existing 3.12 venv built with copied executables be kept. Its `bin/python` is then a file inside the checkout, and keeping the venv means the install that follows runs that file. Row P6-3 fixed the opposite rule: the setup runs no interpreter inside the checkout, because a checkout can carry a planted file. Both cannot hold. The stricter rule stays; a venv of that form is removed and rebuilt, which costs a reinstall of its packages and nothing else. The script itself creates venvs with `uv venv`, which links to an interpreter outside the checkout, so its own venvs are kept. Named in the pull request for the maintainer, since it weighs a spec sentence against a safety rule.
