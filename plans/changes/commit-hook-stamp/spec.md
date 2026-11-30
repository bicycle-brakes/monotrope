---
title: "Spec — commit-hook-stamp"
status: draft
implementation_status: none
date: 2026-11-23
last_reviewed: 2026-11-23
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.2
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, commit-hook]
class: bounded
appetite: 3
adr_files: []
---

# Spec — commit-hook-stamp

A normal commit stamps its staged held documents without relying on a person remembering the date (bead `coding-harness-yv9i.2`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-11-23, research found that the frontmatter currency gate reports stale `updated:` dates but the pre-commit hook does not stamp them; recorded midnight incidents left verification red and consumed work. The maintainer recorded a stale hand edit that cost three draft attempts (`decisions.md#Q-1`).

## Terms

**Held document:** a Markdown path for which the provenance map requires frontmatter. **Staged content:** the version Git will commit, which can differ from the working file.

## Acceptance criteria

1. When an installed pre-commit hook runs for any Git commit, including a runner checkpoint, it stamps each staged added or modified held document classified as missing, stale or future with the host's local date (`date.today()`).
   *Refuted by:* such a staged document is committed without the host's date, or an unstaged restored checkpoint path is stamped.
2. When a held document is partially staged, stamping preserves all other staged content and excludes unstaged edits from the commit.
   *Refuted by:* an unstaged edit enters the commit or other staged content changes.
3. When all stamps succeed, the hook updates a working file to the stamped content only if it matched the staged content before stamping, and otherwise leaves it unchanged with a path-naming notice on standard error.
   *Refuted by:* a matching file retains the old stamp, a different file changes, or the notice lacks its path or goes elsewhere.
4. If a staged held document has no frontmatter, duplicate `updated:` lines, an unreadable date, or cannot be safely stamped, the hook refuses the commit and reports the path, reason and applicable fix on standard error.
   *Refuted by:* such a document commits, or the diagnostic omits the path, reason or fix.
5. When the pre-commit hook runs, the existing Beads tracker integration retains its execution and failure behavior.
   *Refuted by:* tracker execution is skipped or a tracker failure that previously stopped a commit is ignored.
6. When a staged path is deleted or is not a held document, stamping leaves it alone.
   *Refuted by:* a deletion is restored or a non-held staged path changes.
7. If currency measurement cannot run, including a shallow clone, an empty held set, missing Python 3 or missing PyYAML, the stamping step exits zero, reports the reason on standard error and leaves the index and working files unchanged.
   *Refuted by:* any listed condition blocks the commit, changes content or lacks a diagnostic.
8. If any stamping or post-stamp validation fails, the hook leaves the entire index and all working files as they were before stamping.
   *Refuted by:* an earlier file or index entry remains changed after a later failure.
9. When repository Beads hooks are installed or reinstalled, the repository installer ensures the pre-commit hook invokes the stamping step even after the Beads hook was regenerated.
   *Refuted by:* a fresh installation or simulated regeneration followed by the installer leaves the invocation absent.
10. When a staged date is later than tomorrow UTC, the hook uses the currency gate's future classification.
    *Refuted by:* a later date is not classified future, or a date no later than tomorrow UTC is classified future solely for exceeding the local date.
11. When a kit copy is assembled, it includes the staged-document stamping script and its installation dependencies.
    *Refuted by:* the assembled kit lacks a required script or installer.
12. When stamping prepares staged documents, the hook checks the resulting staged blobs of staged held paths only against the currency gate's applicable rules before allowing the commit.
    *Refuted by:* invalid staged output commits, an unstaged working copy is measured, or an untouched held path blocks the commit.
13. When a commit is aborted for another reason after stamping succeeds, the stamped index remains in place.
    *Refuted by:* a later commit-message abort rolls back the successful stamp.
14. When the hook installation check finds a pre-commit hook without the stamping invocation, it reports the missing invocation.
    *Refuted by:* the check passes silently for a hook without that invocation.
15. When a staged held document has a current date, the hook leaves its content unchanged.
    *Refuted by:* a current staged checkpoint document is modified by stamping.

## Non-goals

Changing the currency gate's CI policy, the meaning of `last_reviewed:`, other existing stamp writers, hook-bypassed Git commands, or the tracker hook's managed section is outside this change. Custom hook configurations and commits made with hooks explicitly disabled remain outside the hook's reach. A host whose local timezone differs from the committer offset can still produce a date the currency gate reports stale.

## Protected areas

The Beads managed hook section and tracker database are protected to preserve tracker integration and shared data. Customer instances are outside the framework boundary.

## Definition of Done

- `make verify` green and the temporary-repository commit tests pass.
- Updated hook and installer, `scripts/hooks/stamp_staged.py`, `scripts/kit/manifest.yaml`, tests and workflow documentation move in the same pull request; no ADR is due.
- Protected areas and non-goals are checked against the pull request file list.
- The pull request closes `coding-harness-yv9i.2` and its last commit carries `Closes-Bead: coding-harness-yv9i.2`.
- Special runs: none.

## Open decisions

None open. The maintainer confirmed the previously provisional choices in `decisions.md#Q-2`.

[DETAIL] The diagnostic for a partially staged working file names its path on standard error, consistent with the confirmed hook diagnostics and independently testable.
