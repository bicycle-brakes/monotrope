---
title: "Spec — identity-window-from-anchor-date"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-vxe6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, commit-identity]
class: bounded
appetite: 4
adr_files: []
---

# Spec — identity-window-from-anchor-date

The commit identity check excludes commits authored before the anchor's recorded day, including old work brought in from a long-lived branch (bead `coding-harness-vxe6`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-08 the reported check on `feat/review-fewer-rounds` included branch commits older than the anchor because `anchor..HEAD` excludes the anchor's history, not all older work. `research.md` records that the check currently ignores the anchor's date and that an old runner commit without an assistant trailer can therefore fail the check after main is merged. The checked-out reader at commit `16f1d192b` reads the anchor commit but not its date.

## Acceptance criteria

1. When a non-merge commit in `anchor..HEAD` touching a human-decided path was authored before 00:00 UTC on the recorded anchor date, the identity check excludes it.
   *Refuted by:* An identity or trailer violation in such a commit is reported.
2. When a non-merge commit in `anchor..HEAD` touching a human-decided path was authored at or after 00:00 UTC on the recorded anchor date, the existing identity and runner-trailer rules check it.
   *Refuted by:* A violation in such a commit is omitted, including one at the boundary.
3. When author and committer timestamps put a commit on opposite sides of the boundary, the author timestamp determines its inclusion after conversion to UTC.
   *Refuted by:* A re-committed older change is checked because of its committer date, or a time-zone offset changes the result relative to the same UTC instant.
4. If a configured anchor names a commit but its date is missing or invalid, the check fails with a reason naming the date fault.
   *Refuted by:* A missing or unreadable date silently passes, skips, or opens the whole history window.
5. When no anchor commit is configured, the existing named skip and main-branch fallback remain available.
   *Refuted by:* A probe without an anchor fails for lacking a date, or a valid anchor on main is not read.
6. When the check reads the window, it still detects an incomplete or unreadable Git history instead of treating it as a valid filtered result.
   *Refuted by:* A malformed log record, mismatched record count, or Git read failure is accepted as an empty or complete window.
7. When the rule is read in the repository's governance record, it states that the blocking identity check applies from the recorded anchor date as well as outside the anchor's history.
   *Refuted by:* The rule or its current history entry still promises that the check covers all decision-path commits without that boundary.

## Non-goals

- Changing the anchor commit or date, the roster, the accepted trailers, or the paths the check covers.
- Detecting deliberate manipulation of author timestamps; the decision accepts that limitation.
- Rewriting the archived `commit-identity` change or changing the existing skips for shallow history and an anchor outside HEAD.

## Protected areas

`decisions/adoption.yaml` remains unchanged: the recorded anchor is the source of the boundary, not a value to move. The archived `commit-identity` artifacts remain historical records.

## Definition of Done

- `make verify` green on the implementation head.
- `docs/governance/regelwerk.md` moves with the code; its held edit is made by the orchestrator and makes this a decision pull request.
- Protected areas and non-goals are checked against the pull request's file list.
- The pull request closes `coding-harness-vxe6` and its last commit carries `Closes-Bead: coding-harness-vxe6`.
- Special runs: none.

## Open decisions

[DETAIL] Four hours is the phase-4 appetite, including repairs; the recorded decision sets no appetite and this bounded change modifies one reader and its check.
