---
title: "Spec — commit-hook-test-locale"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-2mou
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, tests]
class: bounded
appetite: 1
adr_files: []
---

# Spec — commit-hook-test-locale

The commit-hook tests run Git with a stable C locale regardless of the inherited locale (bead `coding-harness-2mou`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-12, research found that the test environment inherits locale settings while two tests assert Git's English `Aborting` diagnostic. The recorded night run of 2026-12-09 reported German output and failures; its log was not available to the researcher. The cause of the separately reported failure in `test_commit_stamps_staged_held_documents` was not established.

## Acceptance criteria

1. When the test helper prepares a Git subprocess environment with inherited locale variables, it sets `LC_ALL` to `C`.
   *Refuted by:* An inherited non-C `LC_ALL` reaches Git through the helper.
2. When Git aborts a commit with an empty message through the test helper under conflicting inherited locale settings, its diagnostic contains `Aborting`.
   *Refuted by:* The abort diagnostic lacks `Aborting` under those settings.
3. When the commit-hook test file runs with conflicting inherited locale settings, its existing tests pass.
   *Refuted by:* A test in that file fails under those settings.

## Non-goals

- Changing the commit hook, installer, production Git behavior, or launcher locale.
- Diagnosing unrelated failures, including the unestablished cause of the reported held-documents failure.

## Protected areas

Production hook and installer files remain untouched: the defect addressed is in the test environment.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond this change's artifacts.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes `coding-harness-2mou` and its last commit carries `Closes-Bead: coding-harness-2mou`.
- Special runs: the commit-hook test file under conflicting inherited locale settings, with the tested commit recorded in the pull request.

## Open decisions

[DETAIL] Use `LC_ALL=C` for the helper: the recorded scope names it and the repository already uses it to stabilize Git diagnostics. The one-hour phase-4 appetite is a reversible stop for this bounded test fix.
