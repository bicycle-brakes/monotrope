---
title: "Spec — stamp-during-merge"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-y6h0
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, frontmatter]
class: bounded
appetite: 3
adr_files: []
---

# Spec — stamp-during-merge

During an unfinished merge, the frontmatter currency check dates documents as their content warrants without adding stamps to inherited versions (bead `coding-harness-y6h0`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-11-23 a merge was followed by roughly twenty stamp-only changes to other changes' documents, plus stamps on two handovers and the gate catalog (merge `6228348b`; `research.md`). At commit `75fbd5b99`, the currency check dates modified working files today even during an unfinished merge, although its history walk already excludes merge commits and the commit hook skips staged content equal to a merge parent (`research.md`). The precise caller behind the recorded incident has not been established.

## Terms

**Parent:** `HEAD` or any commit named in `MERGE_HEAD` for the unfinished merge. **Held document:** a present Markdown file whose frontmatter is required by the provenance map.

## Acceptance criteria

1. While a merge is unfinished, a held document whose working content equals a parent's version is measured against the newest non-merge change in the history of the first matching parent in merge-parent order, with `HEAD` first.
   *Refuted by:* An inherited document is dated today or against a different parent's history.
   *Basis:* `decisions.md#Q-1`.
2. While a merge is unfinished, a held document whose working content differs from every parent is measured as an uncommitted change under the existing today and stated-stamp-day rules.
   *Refuted by:* A conflict resolution, unstaged edit or new document differing from every parent receives an inherited history date, or loses the applicable stated stamp day.
   *Basis:* `decisions.md#Q-1`.
3. While a merge is unfinished, `--stamp` leaves a held document whose working content equals a parent byte-for-byte unchanged, even if its header is reported as needing repair.
   *Refuted by:* The command edits an inherited document, including one with a stale, missing, unreadable or future date.
   *Basis:* `decisions.md#Q-1`.
4. While a merge is unfinished, `--stamp` applies the existing stamp and refusal rules to held documents whose working content differs from every parent.
   *Refuted by:* A stampable changed document is not stamped, or a header the existing rules refuse is silently repaired.
   *Basis:* `decisions.md#Q-1`.
5. If the check cannot determine the merge parents, compare content, or obtain the matching parent's history, it reports that it could not measure and `--stamp` writes no files.
   *Refuted by:* A failed or unreadable merge input produces a guessed date, a successful verdict, or a partial stamp.
6. When no merge is unfinished, the check and `--stamp` retain their existing handling of clean, modified and untracked documents.
   *Refuted by:* A normal dirty document receives a historical date or existing ordinary stamp and history tests fail.

## Non-goals

- Identifying which caller caused the 2026-11-23 incident or changing `pr_sync`.
- Changing the commit hook, the runner's stamp-day contract, or the date rule for committed merges.
- Redefining the UTC versus local date rule or globally restricting ordinary `--stamp` to differences from `origin/main`.

## Protected areas

The commit hook and its staged-index behavior remain unchanged; this change measures working content in the currency check. The provenance map and kit manifest remain unchanged: the existing check is already carried by the kit.

## Definition of Done

- `make verify` green; the targeted merge and ordinary-operation tests pass.
- Documents, models and ADRs moved with code: none beyond the change artifacts.
- Protected areas and non-goals checked against the pull request file list.
- The pull request closes `coding-harness-y6h0`; its last commit carries `Closes-Bead: coding-harness-y6h0`.
- Special runs: none.

## Open decisions

[DETAIL] If content matches more than one parent, use the first matching parent with `HEAD` first: this mirrors the existing committed-merge history walk and makes the result deterministic.

[DETAIL] Retain findings for inherited documents that genuinely need header repair, but do not stamp them during the merge: reporting preserves the check's meaning while the parent-content rule prevents foreign edits.

[DETAIL] The phase-4 appetite is three hours including repairs; this bounds the history and merge-state change and its regression tests.
