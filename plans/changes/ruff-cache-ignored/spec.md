---
title: "Spec — ruff-cache-ignored"
status: draft
implementation_status: done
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

All three criteria hold in a repository whose only ignore rules are a byte copy of this repository's tracked root `.gitignore`, with `.git/info/exclude` and `core.excludesFile` holding nothing. A **cache** is an untracked `.ruff_cache/` directory at the repository root or in a subdirectory that no other rule ignores, such as `scripts/`, with or without the ignore file Ruff writes inside it.

1. When a cache exists, Git ignores every file in it.
   *Refuted by:* Git lists a file of the cache as untracked.
2. When an attempt starts from a tree that carries the rule and creates a cache, the list of new files the scope check returns (`attempt_new_files`) holds no file of the cache.
   *Refuted by:* A file of the cache, Ruff's own ignore file included, appears in that list.
3. When a file of a cache holds a denylist match, the leak check does not block on it.
   *Refuted by:* The match causes a blocked leak-check verdict.

## Non-goals

Changing the runner or leak-check code, relocating Ruff's cache, and adding rules for other caches (`.pytest_cache/` included) are outside this change. Ignoring tracked or forcibly staged cache files is also outside scope. An attempt that itself adds the rule is not covered: the scope check judges by the rules from before the attempt. Why the leak check of 2026-12-09 still saw the cache is not established here (`research.md`, "What is unclear", item 1); the rule covers an untracked cache in either state.

## Protected areas

The runner and leak-check implementation remain unchanged as recorded in `decisions.md`.

## Definition of Done

- `make verify` green.
- A regression test for criteria 1 to 3 that reads this repository's root `.gitignore` and fails when the `.ruff_cache/` line is removed.
- Documents moved with the change: this spec, `plan.md` and `findings.md`; no ADR or design is due for a bounded change.
- Protected areas and non-goals checked against the pull request's file list.
- The pull request closes bead coding-harness-dt11 and its last commit carries `Closes-Bead: coding-harness-dt11`.
- Special runs: none.

## Open decisions

None. The test setup stands above the acceptance criteria.

[DETAIL] S1-1: criterion 3 covers a cache outside the folder of the change under check; the leak check reads that folder whole without asking git, so a cache inside it stays scanned, and changing that is a non-goal (no gate or runner step runs ruff there).

[DETAIL] S2-1: the regression test skips, with that reason, in a tree that has no root `.gitignore` (the kit probe's copy); where the file stands, it fails when the line is removed. No kit manifest entry and no gate exception list changes.
