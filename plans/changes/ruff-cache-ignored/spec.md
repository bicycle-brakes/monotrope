---
title: "Spec — ruff-cache-ignored"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-dt11
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-14"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, ruff-cache]
class: bounded
adr_files: []
---

# Spec — ruff-cache-ignored

Ruff's untracked cache does not obstruct an attempt's scope check or the leak check (bead coding-harness-dt11). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-09 a Ruff cache stopped a repair twice: the scope check treated its files as new outside-scope files, and a leak check matched a cache file. The machine-local exclude is not shared with other checkouts (`research.md`, incident record). On 2026-12-14 research found no root ignore rule for `.ruff_cache/`; Ruff's own cache ignore file appears too late for the scope check's baseline.

## Acceptance criteria

1. When an untracked Ruff cache exists without its own ignore file, the repository's root ignore rules ignore its contents.
   *Refuted by:* Git lists a cache file as untracked with local and global excludes disabled.
2. When an attempt creates an untracked Ruff cache after its scope baseline, the scope check excludes its files from new-file candidates using the root rule present at the baseline.
   *Refuted by:* A cache file, including its self-generated ignore file, appears among the attempt's new-file candidates.
3. When an untracked Ruff cache without its own ignore file contains a denylist match, the leak check excludes that cache file from its scan.
   *Refuted by:* The cache match causes a blocked leak-check verdict.

## Non-goals

Changing the runner or leak-check code, relocating Ruff's cache, and adding rules for other caches are outside this change. Ignoring tracked or forcibly staged cache files is also outside scope.

## Protected areas

The runner and leak-check implementation remain unchanged as recorded in `decisions.md`.

## Definition of Done

- `make verify` green.
- Documents moved with the change: this spec, `plan.md` and `findings.md`; no ADR or design is due for a bounded change.
- Protected areas and non-goals checked against the pull request's file list.
- The pull request closes bead coding-harness-dt11 and its last commit carries `Closes-Bead: coding-harness-dt11`.
- Special runs: none.

## Open decisions

[DETAIL] Test with local and global Git excludes disabled and remove Ruff's own cache ignore file where applicable: this isolates the repository rule and makes the regression independent of machine settings.
