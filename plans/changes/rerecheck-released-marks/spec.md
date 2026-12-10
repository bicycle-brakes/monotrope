---
title: "Spec — rerecheck-released-marks"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-s37r
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, phase-6]
class: bounded
appetite: 3
adr_files: []
neighbours: [plans/changes/review-scoped-recheck/spec.md]
---

# Spec — rerecheck-released-marks

A whole-change phase-6 review can renew unresolved marks on previously released loop rows while preserving their history (bead coding-harness-s37r). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On origin/main at `306a9b09a`, a review that releases no rows returns before requesting marks, so a later clean review leaves old disagreements blocking queue admission. On 2026-12-10 a fresh review of `review-scoped-recheck` left 22 disagreement occurrences in its findings; the research did not verify the associated log claim.

## Terms

**Latest row:** the last released row for an ID in file order across released blocks. **Old row:** a row released before the current review's release and mark step. **Whole-change review:** phase 6 whose scope reads the whole change, as opposed to a repair-scoped re-check.

## Acceptance criteria

1. When a whole-change review finishes its normal release and mark step, it requests a new mark for each old latest row whose mark is empty, missing, `—`, `no answer`, unrecognised by the queue's agreement rule, or begins `disagree`.
   *Refuted by:* An eligible old row is omitted, including when no rows are newly released.
2. When a latest released row has an accepted `agree` mark, it is excluded from new mark requests, including on an already-released record path.
   *Refuted by:* An agreed row appears in either request again.
3. When the current review releases rows, those rows receive their normal mark request at most once in that review.
   *Refuted by:* A newly released row is also requested by the re-mark call.
4. When a repair-scoped re-check finishes, it makes no re-mark request for old rows.
   *Refuted by:* A repair-scoped review asks to re-mark an old row.
5. When old rows qualify, one separately audited re-mark call resumes the verdict's reviewer thread and includes `MARK_FORMAT`, `READ_REQUEST`, and each requested row's Status and Broke a test cells.
   *Refuted by:* The call uses another thread, lacks the audit line or required prompt content, or occurs more than once.
6. When the re-mark call succeeds, a new dated released block after the verdict repeats exactly the requested latest rows, changing only their Phase 6 cells to the returned marks or `no answer` for omitted IDs.
   *Refuted by:* An old block changes, a row or non-mark cell differs, an omitted ID lacks `no answer`, or the block is missing or misplaced.
7. When a later whole-change review sees an omitted mark recorded as `no answer`, it requests that row again.
   *Refuted by:* The row is not requested again.
8. When no old row qualifies, the runner makes no re-mark call, adds no re-mark block and prints no re-mark message.
   *Refuted by:* Any of those actions occurs.
9. If the re-mark call fails, the verdict remains valid, existing marks remain unchanged and a standard-error line reports the failure.
   *Refuted by:* The review fails, a mark changes, or the failure is silent.
10. When a re-mark call succeeds, the runner reports the number of returned marks and requested rows as `review: N of M released rows re-marked`.
    *Refuted by:* The report is absent or its counts are wrong.
11. When queue admission reads a re-marked row, its existing latest-row rule evaluates the new mark and retains the old row as historical evidence.
    *Refuted by:* A latest `agree` remains blocked solely by an earlier `disagree`, or a latest `disagree` is admitted.

## Non-goals

Changing review scope selection, queue admission policy, the meaning of marks, or reinterpreting historical entries is outside this change. A repair-scoped review does not judge old rows; they wait for a whole-change review.

## Protected areas

Historical released blocks and unrelated review findings remain unchanged; their audit trail must survive.

## Definition of Done

- `make verify` green; targeted tests cover the ledger in `plan.md`.
- Documents, models and ADRs moved with code: none beyond this change's artifacts.
- Protected areas and non-goals checked against the pull request.
- The pull request closes bead `coding-harness-s37r`; its last commit carries `Closes-Bead: coding-harness-s37r`.
- Special runs: none.

## Open decisions

[DETAIL] The implementation appetite is three hours including repairs; it is a reversible stop boundary for this bounded change.
