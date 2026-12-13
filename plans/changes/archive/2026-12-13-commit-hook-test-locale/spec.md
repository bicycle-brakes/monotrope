---
title: "Spec — commit-hook-test-locale"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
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

The commit-hook test helper supplies a stable C locale unless a caller explicitly overrides it (bead `coding-harness-2mou`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

Research on 2026-12-12 found three assertions in two tests that depend on Git's English `Aborting` diagnostic, while `_env` inherits locale settings. The recorded night run of 2026-12-09 reported German output and failures; its log was not available to the researcher. The cause of the separately reported failure in `test_commit_stamps_staged_held_documents` was not established.

## Acceptance criteria

1. When `_env` inherits `LC_ALL=de_DE.UTF-8`, `LANG=de_DE.UTF-8`, `LC_MESSAGES=de_DE.UTF-8` and `LANGUAGE=de`, its returned environment has `LC_ALL=C`.
   *Refuted by:* The returned `LC_ALL` is not `C`.
2. When `_env` inherits those four values, its returned environment has no `LANGUAGE` entry.
   *Refuted by:* The returned environment contains `LANGUAGE`.
3. When a caller explicitly passes `LC_ALL=de_DE.UTF-8` to `_env`, the returned environment retains that value.
   *Refuted by:* The returned `LC_ALL` differs from the explicit value.
4. When a regression test supplies the four inherited values, it checks the returned environment and the explicit `LC_ALL` override without relying on an installed locale or Git message catalogue.
   *Refuted by:* The test needs an installed locale or catalogue, or fails to check any of those results.

## Non-goals

- Changing the commit hook, installer, production Git behavior, or launcher locale.
- Changing launches that do not pass `_env`; they continue to inherit their environment.
- Diagnosing unrelated failures, including the unestablished cause of the reported held-documents failure. If the full check fails for another reason, stop and report it.

## Protected areas

Production hook and installer files remain untouched: the defect addressed is in the test environment.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond this change's artifacts.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes `coding-harness-2mou` and its last commit carries `Closes-Bead: coding-harness-2mou`.
- Special runs: none.

## Open decisions

[DETAIL] Set `LC_ALL=C` and remove inherited `LANGUAGE` before applying explicit caller overrides; this preserves the helper’s existing override convention. Leave `LANG` and other `LC_*` variables inherited. The one-hour phase-4 appetite is a reversible stop for this bounded test fix.
