---
title: "Spec — supersedes-guard"
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-ets4
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, plans-registry]
class: bounded
appetite: 2
adr_files: []
---

# Spec — supersedes-guard

The registry reports invalid `supersedes` pointers without crashing or silently accepting them (bead `coding-harness-ets4`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `2bd8a72e2`, research found that the registry resolves a truthy `supersedes` value as a path without checking its type. A truthy non-string can raise a `TypeError`; falsy invalid values pass silently. This is a code reading, not a reproduced run (`research.md`, 2026-12-13).

## Acceptance criteria

1. When a `supersedes` value is present, not null, and not one path string, the registry reports the existing missing-target BLOCK for that artefact, with the existing sentence and the raw value in it, and completes its check. A path string is a nonempty string without a NUL character.
   *Refuted by:* a list, mapping, number, boolean, empty string or string with a NUL character causes a traceback, passes silently or gets another message, or a finding of another artefact in the same run is lost.
2. When `supersedes` is absent or null, the registry emits no missing-target BLOCK for that pointer.
   *Refuted by:* an absent or null value produces such a BLOCK.
3. When `supersedes` is a path string, the registry resolves it exactly as today, joined to the repository root, and reports the existing missing-target BLOCK if the target does not exist or the lookup itself raises `OSError` (a path component over the name limit, an unreadable directory); the check then completes.
   *Refuted by:* an existing root-relative target is rejected, a missing target is accepted, or a lookup that raises ends the run.

## Non-goals

Changing what `superseded_by` reports, mutuality, lifecycle rules, historical records or the set of paths the registry scans is outside this change; a shared type test that leaves every `superseded_by` verdict as it is does not count as changing it. A path string that is absolute or leaves the repository is resolved as today; restricting it is not part of this change.

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Tests in the registry's test file, each red on the planted fault it names: each of the six value kinds of criterion 1, with a second artefact whose own finding still appears; an absent and a null value (2); an existing path, a missing path and a name over the file system's limit (3). The NUL case already behaves so today; its planted fault is a guard that skips such a string or gives it another message.
- Documents, models and ADRs moved with the code: none beyond these change artefacts.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-ets4` and its last commit carries `Closes-Bead: coding-harness-ets4`.
- Special runs: none.

## Open decisions

[DETAIL] SR-3: the artefact with the bad pointer keeps all its later checks; the tests include one of a closed bead with a bad pointer that still gets both the BLOCK and the closed-bead line.
[DETAIL] The phase-4 appetite is two hours including repairs: this bounds a small guard and its tests and can be revised.
