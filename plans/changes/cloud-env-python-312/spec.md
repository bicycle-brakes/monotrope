---
title: "Spec — cloud-env-python-312"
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
The setup documentation still describes the old requirement. The existing cloud
interpreter test covers only the coding-harness environment.

## Acceptance criteria

1. When cloud setup installs its Python interpreters, it requests Python 3.12 and does not request Python 3.11.
   *Refuted by:* The install command omits 3.12 or requests 3.11.
2. When cloud setup creates the lakeswitch-ai virtual environment, it selects Python 3.12.
   *Refuted by:* Its virtual environment command selects 3.11 or another version.
3. When cloud setup creates the coding-harness virtual environment, it selects Python 3.12.
   *Refuted by:* Its virtual environment command selects another version.
4. While the setup documentation describes the Python versions and requirements, it states Python 3.12 for both environments and the measured requirements of both repositories.
   *Refuted by:* The description omits either environment's version, or gives either requirement incorrectly.

## Non-goals

- Changing either repository's Python requirement or dependencies.
- Changing cloud setup outside its Python selection and corresponding documentation.
- Proving a fresh cloud session runs the script or that repositories are cloned at setup time; those observations require a cloud run.

## Protected areas

The bd installation, checksum, tracker bootstrap, PATH and dependency installation remain unchanged because this change concerns Python selection.

## Definition of Done

- `make verify` green.
- `tools/cloud-env/README.md` moves with `tools/cloud-env/setup.sh` in the same pull request; no ADR changes.
- The protected areas remain untouched and the non-goals unbuilt, as shown by the pull request's file list.
- The pull request closes `coding-harness-uxx` and its last commit carries `Closes-Bead: coding-harness-uxx`.
- Special runs: none.

## Open decisions

- [DETAIL] Install only Python 3.12 in this setup: both documented environments use it, so keeping the unused 3.11 request would add an unnecessary install.
- [DETAIL] A two-hour phase-4 appetite includes repairs and bounds this small update.
