---
title: "Spec — identity-window-from-anchor-date"
status: accepted
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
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

Runner commits authored on or after the boundary without a required trailer remain findings; a lane still red for such a commit is expected, not a refutation. Receiving repositories with an anchor lacking a date must add it before taking the kit update.

## Acceptance criteria

1. When a non-merge commit in `anchor..HEAD` touching a human-decided path was authored before 00:00 UTC on the recorded anchor date, the identity check excludes it.
   *Refuted by:* An identity or trailer violation in such a commit is reported.
2. When a non-merge commit in `anchor..HEAD` touching a human-decided path was authored at or after 00:00 UTC on the recorded anchor date, the existing identity and runner-trailer rules check it.
   *Refuted by:* A violation in such a commit is omitted, including one at the boundary.
3. When author and committer timestamps put a commit on opposite sides of the boundary, the author timestamp determines its inclusion after conversion to UTC.
   *Refuted by:* A re-committed older change is checked because of its committer date, or a time-zone offset changes the result relative to the same UTC instant.
4. If a configured anchor names a commit, the live check and this repository’s CI anchor check require an unquoted YAML date, and, when the anchor can be checked, require it to equal the UTC calendar day of that commit’s committer timestamp; a violation is a named date fault.
   *Refuted by:* A missing date (including a plain-string anchor), a quoted or malformed date passes or skips either check, even in a shallow clone or when the anchor is absent or outside HEAD; or a different valid date passes or skips either check when the history is not shallow and contains its anchor. A missing date names the remedy: add `date: <the anchor commit’s committer day, UTC>`. The live check applies its existing shallow, unresolvable and outside-HEAD skips after checking date shape and before comparing the date with the commit; the CI anchor check retains its separate requirement that this repository's anchor resolves.
5. When no anchor commit is configured, the existing named skip and main-branch fallback remain available.
   *Refuted by:* A probe without an anchor fails for lacking a date, or a valid anchor on main is not read.
6. When the check reads the window, it still detects an incomplete or unreadable Git history instead of treating it as a valid filtered result.
   *Refuted by:* A malformed log record, mismatched record count, or Git read failure is accepted as an empty or complete window.
7. When the governance record describes the blocking identity check, its rule and a new MAJOR 13.0.0 §7 entry state the UTC author-date boundary as well as the anchor-history boundary.
   *Refuted by:* The current rule or new entry omits either boundary, the new entry has a different version, or the historical 11.0.0 entry is edited instead of preserved.
8. When the repository checks the size of the anchor window, it counts non-merge commits in `anchor..HEAD` authored on or after the recorded date at 00:00 UTC.
   *Refuted by:* A pre-boundary commit or merge is counted, or a boundary-or-later commit is omitted.
9. When the new governance history entry describes the kit update for a receiving repository, it tells the receiver to add the anchor date before taking the update, and that an already recorded date must equal the anchor commit's committer day in UTC and be corrected with the update if it differs.
   *Refuted by:* The required `lakeswitch-ai:` line omits either instruction.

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

[DETAIL] S-1: The date boundary does not exempt later runner commits without trailers; the adopted rule continues to apply to them.

[DETAIL] S-2: The recorded date must match the anchor committer’s UTC day, and the window count uses the same date boundary; this catches a well-formed typo that could hide the check.

[DETAIL] S-3: Add a new versioned governance entry and preserve 11.0.0 because the history is append-only.

[DETAIL] S-4: A plain-string anchor has no date and fails with the add-date remedy; the kit recipient needs this instruction before updating.

[DETAIL] S-5: Check the date's presence and shape before history skips, then compare it with the anchor's UTC committer day only when the history permits it; shape needs no history, equality does.

[DETAIL] S-6: The new entry is MAJOR 13.0.0 because the blocking rule's meaning narrows, as in the earlier 11.0.0 narrowing.

[DETAIL] Four hours is the phase-4 appetite, including repairs; the recorded decision sets no appetite and this bounded change modifies one reader and its check.

[DETAIL] S-7: The `lakeswitch-ai:` line of the new §7 entry also says that a date already recorded must equal the anchor commit's committer day in UTC; a receiver that recorded another day corrects it with the update.
