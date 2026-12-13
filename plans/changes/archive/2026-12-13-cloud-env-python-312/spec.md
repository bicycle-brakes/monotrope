---
title: "Spec — cloud-env-python-312"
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
tags: [spec, cloud-env]
class: bounded
appetite: 2
adr_files: []
---

# Spec — cloud-env-python-312

The cloud setup prepares Python 3.12 for both repositories that need it (bead
`coding-harness-uxx`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-07 the research found that the cloud setup installs Python 3.11 and
uses it for the lakeswitch-ai virtual environment, although the separately
measured local lakeswitch-ai checkout at `e19df17` requires `>=3.12,<3.13`.
On 2026-12-07 the default branch revision `fda6ce1f0` was also measured with
the same requirement (decisions.md, S-2). The setup documentation still describes
the old requirement. The existing cloud interpreter test covers only the
coding-harness environment.

## Acceptance criteria

1. When cloud setup installs its Python interpreters, it requests Python 3.12 only.
   *Refuted by:* The request omits 3.12 or includes any other version.
2. When the lakeswitch-ai checkout has its `requirements-ci.txt` present, cloud setup ensures its virtual environment uses Python 3.12.
   *Refuted by:* Its virtual environment creation step is absent or selects another version.
3. When cloud setup creates the coding-harness virtual environment, it selects Python 3.12.
   *Refuted by:* Its virtual environment command selects another version.
4. While `tools/cloud-env/README.md` and the Python step comment in `tools/cloud-env/setup.sh` describe the Python versions and requirements, they state Python 3.12 for both environments and the measured requirements `>=3.12,<3.13` for lakeswitch-ai and `>=3.12` for coding-harness.
   *Refuted by:* Either description omits a version, states either requirement incorrectly, or describes an interpreter version or install request that setup no longer makes.
5. When the lakeswitch-ai checkout has `requirements-ci.txt` and its virtual environment already exists with an interpreter other than Python 3.12, successful setup removes it and creates a new Python 3.12 environment.
   *Refuted by:* Setup retains the old environment or writes the new environment into it without first removing it.
6. When the lakeswitch-ai checkout has `requirements-ci.txt` and its virtual environment already uses Python 3.12, setup retains its directory and installed packages without running `uv venv` over it.
   *Refuted by:* Setup removes the environment, changes its installed packages during the venv step, or runs `uv venv` over it.
7. When the lakeswitch-ai checkout lacks `requirements-ci.txt`, setup leaves its virtual environment untouched.
   *Refuted by:* Setup checks, removes, creates, or changes that virtual environment.
8. If removal of a mismatched lakeswitch-ai environment or creation of its replacement fails, setup reports the failure and skips dependency installation for that checkout.
   *Refuted by:* Setup omits the failure report or runs either dependency installation command after either failure.

## Non-goals

- Changing either repository's Python requirement or dependencies.
- Changing cloud setup outside its Python selection and corresponding documentation.
- Proving a fresh cloud session runs the script or that repositories are cloned at setup time; those observations require a cloud run.

## Protected areas

The bd installation, checksum, tracker bootstrap, PATH and dependency installation commands remain unchanged because this change concerns Python selection; the installation commands may be guarded as criterion 8 requires.

## Definition of Done

- `make verify` green.
- `tools/cloud-env/README.md` moves with `tools/cloud-env/setup.sh` in the same pull request; no ADR changes.
- The protected areas remain untouched, as shown by the `tools/cloud-env/setup.sh` diff, and the non-goals remain unbuilt, as shown by the pull request diff.
- The pull request closes `coding-harness-uxx` and its last commit carries `Closes-Bead: coding-harness-uxx`.
- Special runs: none.

## Open decisions

- [DETAIL] Install only Python 3.12 in this setup: both documented environments use it, so keeping the unused 3.11 request would add an unnecessary install.
- [DETAIL] An unreadable or missing interpreter in an existing environment is treated as not confirmed to be Python 3.12, because reuse cannot establish the required version.
- [DETAIL] On removal or creation failure, report it and skip dependency installation for that checkout, while preserving the existing final `exit 0`; this prevents installation into the wrong environment (decisions.md, S-10).
- [DETAIL] A two-hour phase-4 appetite includes repairs and bounds this small update.
