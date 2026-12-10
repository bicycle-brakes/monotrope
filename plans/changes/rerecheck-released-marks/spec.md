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
- Documents, models and ADRs moved with code: `docs/WORKFLOW.md`, the phase-6 paragraph on releasing and marking loop rows ([DETAIL] F1-7).
- Protected areas and non-goals checked against the pull request.
- The pull request closes bead `coding-harness-s37r`; its last commit carries `Closes-Bead: coding-harness-s37r`.
- Special runs: none.

## Open decisions

[DETAIL] The implementation appetite is three hours including repairs; it is a reversible stop boundary for this bounded change.

The Flash spec round of 2026-12-10 (deepseek-v4.1-flash, 21 rows) asked 15 questions. The orchestrator answered each once below during night run 2026-12-10-a. The rows that ask the same question point to the row named here.

[DETAIL] F1-1: **Eligibility is the mark rule alone.** An old latest row is requested when its Phase 6 cell fails `enqueue_pr.agreed()`. That covers an absent cell (a row narrower than `RELEASED_COLUMNS`), an empty cell, `—`, `no answer`, any `disagree…` and any unrecognised text. The row's Status plays no part: a status the queue refuses stays refused, and a re-mark cannot settle it. Reason: the change renews marks, not dispositions, and "the queue's agreement rule" is `agreed()` (answers F2-3).

[DETAIL] F1-2: **The already-released record path keeps today's behaviour.** The rows that `_release_locked` returns from its "record was released already" branch count as released by this review. The normal mark call asks them and `fill_marks` writes them, as today. The re-mark call excludes their ids. Reason: that branch finishes an interrupted release of the same record. Its block is the one this release would have written, so marking it is not a rewrite of an older review's marks (answers F2-2, F3-1, F5-3).

[DETAIL] F2-4: **The re-mark block has its own fixed shape, and the release readers skip it.**
- Shape:
  - the heading `## Phase 4b — loop rows, released (re-marked by phase 6, <YYYY-MM-DD>)`;
  - one line `Re-marked on the phase 6 verdict <reviewer> <thread>; earlier blocks unchanged.`;
  - the table;
  - the end marker `<!-- End of re-marked loop rows -->`.
- It carries no `Rounds run`, `Cut rounds`, `Loop state`, `Record digest`, `Record identity` or `Kept from the loop record` line. It stands after the verdict, and after the release block if this review appended one.
- These readers skip any heading that contains `(re-marked by phase 6`:
  - `_last_release`
  - `released_digest`
  - `released_identity`
  - `matches_released_identity`
  - `fill_marks`
  - the crash reconciliation in `_release_locked`

  So "the last released block" still means the last real release.
- Only `scripts/enqueue_pr.py::released_problems` and `_disputed_loop_rows` read the block. Both take the latest row per id.
- A test plants a re-mark block after a release block and checks that digest, identity and `fill_marks` still find the release block (answers F1-3, F5-2).

[DETAIL] F2-5: **The counting readers skip re-mark blocks**: `stage2_runs.measure`, `findings_rows`, `history_rounds`, `rounds_run` and `taken_awaiting_refusal`. A re-mark is not a loop round and adds no row. Their counts stay what they were before the block was appended, and a test pins that for `stage2_runs.measure`.

[DETAIL] F1-5: **The scope reader takes the newest mark too.** `_disputed_loop_rows` reads the latest row per id, so a returned `disagree` makes the next re-check read the whole change, and a returned `agree` lifts that. The non-goal "review-scope selection is unchanged" means the scope rule is unchanged; it reads newer data. Reason: the queue and the scope reader must agree on what a row's mark is.

[DETAIL] F2-1: **Only blocks under `## Phase 4b — loop rows, released` hold old rows.** Rows under `## Phase 4b — GLM loop rows, released` are neither requested nor repeated. Reason: the queue does not read them, and this change does not widen what the queue admits.

[DETAIL] F1-4: **A call that returns an answer is a success, whatever it parses to.**
- Every requested id without a parsed mark gets `no answer`, the block is written, and the line reads `review: 0 of M released rows re-marked` when nothing parsed.
- The call fails only when the call itself fails: an error, a timeout, or a refused prompt. Then no block is written and one standard-error line names the failure.

[DETAIL] F3-2: **N counts the requested ids that received a parsed mark.** A mark for an id that was not requested is ignored and not counted. The first occurrence per id wins, as in `parse_marks`. So N never exceeds M.

[DETAIL] F3-3: **A superseded loop does not re-mark.** When `release()` takes the `superseded by` branch, the review makes no re-mark call and writes no block. "No rows are newly released" in criterion 1 means only the outcome where the record had nothing new to release.

[DETAIL] F5-1: **The re-mark call resumes the thread of the verdict this review just appended**, for a re-check that is the fresh session. It never uses a thread named in an old block. Reason: that session is the one that read the whole change.

[DETAIL] F5-4: **The listing repeats each requested row whole**, the cells the existing mark call lists: id, severity, dimension, origin, where, finding, status and broke a test. Status and Broke a test are the minimum, not the limit.

[DETAIL] F2-7: **The audit artifact is the call line `review (re-mark released rows)`**, written through `begin_call`, plus the printed line `review: N of M released rows re-marked`. A test asserts both texts, and asserts that one review writes the call line at most once.

[DETAIL] F2-6: **Criterion 11's history half is tested on bytes.** Every block that stood before the review must be byte for byte the same after it, the old `disagree` row included. A planted findings file with a `disagree` row, a clean whole-change review and the re-mark `agree` must give an unchanged older block, a new block holding `agree`, and a queue check that admits the row.

[DETAIL] F1-6: **Only the runner re-marks.** A phase-6 review conducted by hand has no runner call. WORKFLOW says that a hand whole-change review leaves stale marks for the next runner review, or for the maintainer's `--maintainer` admission.

The Opus spec round of 2026-12-10 (3 rows) is answered below.

[DETAIL] S-1: **`findings_reader` stays unchanged; the two readers recognise the re-mark block themselves.**
- The shared kit pattern `RELEASE_HEADING_PATTERN` and `heading_kind` are not widened. The re-mark block stays kind `other` there, so `attribute_rows` and every other module reader never count it.
- `stage2.py` gains one pattern, `REMARK_HEADING`, which fully matches `## Phase 4b — loop rows, released (re-marked by phase 6, <YYYY-MM-DD>)`.
- `_disputed_loop_rows` reads the rows of release blocks and of re-mark blocks in file order and keeps the latest mark per id. `enqueue_pr.released_problems` does the same (see S-2).
- A test pins F1-5 both ways:
  - a re-mark `disagree` after an older `agree` makes the next re-check whole-change;
  - a re-mark `agree` after an older `disagree` no longer forces it.
- A second test pins that `attribute_rows` counts are unchanged by a re-mark block.

[DETAIL] S-2: **A re-mark block overrides the Phase 6 mark only.**
- It still repeats the whole row, for the reader's sake.
- Status and Broke a test are always read from the latest row in a real release block. The mark is read from the latest row across release and re-mark blocks.
- `resolve_finding_rows` joins F2-4's skip list. A later repair therefore writes `fixed — …` into the release block, as today, and no older block changes beyond today's repair writes.
- A test plants an old row with `taken — …` and `disagree`, re-marks it `agree`, then settles it by repair. The queue must admit it.

[DETAIL] S-3: **Criterion 2 rules on the already-released record path.** The normal mark call there drops every id whose latest mark is already an accepted `agree`, and `fill_marks` receives only the rest. This is the one change to today's mark step on that path. F1-2's "as today" holds for every other row it returns. A test plants L2-1 `agree` and L2-2 `—` on that path, and only L2-2 is asked.

[DETAIL] S-4: **The re-mark selector is the third reader, with the same rule.**
- It takes each id's latest mark across release and re-mark blocks in file order, as `_disputed_loop_rows` and `released_problems` do (reading B). F2-4's "only" means these three readers.
- In `stage2.py` the selector and `_disputed_loop_rows` share one helper, `latest_released_marks(text)`.
- A test feeds the same findings text to that helper and to `enqueue_pr.released_problems` and asserts they agree on every id's mark.
- A row whose re-mark returned `agree` is not asked again. A re-marked `no answer` is asked again.

[DETAIL] S-5: **The review learns the release branch from a return value, not from the file.**
- A new `release_outcome(root, change)` returns the rows and one of `released`, `already-released`, `superseded`, `nothing-new` and `did-not-run`.
- `release()` stays a thin wrapper that returns the rows only, so the `release-loop` verb is unchanged.
- `review()` calls `release_outcome` and skips the re-mark call for `superseded` alone.
- A test plants a `Loop rows: superseded by <key>` line left by an earlier attempt, then repeats the supersession. No call and no block may follow. The same test with nothing new to release must make the call.

[DETAIL] S-6: **The listing and the new block take Status and Broke a test from the latest real release row** (reading B), and the mark from S-4's rule. A copy in an earlier re-mark block never supplies a Status. Criterion 6's "latest rows" means this combined row. A test plants R1 `taken`/`disagree`, a re-mark block with `taken`/`no answer`, and then a repair that writes `fixed` into R1. The next whole-change review must list and copy `fixed`.

[DETAIL] S-7: **`_disputed_loop_rows` keeps its window** (reading A). `latest_released_marks(text)` takes whatever text its caller passes. The scope reader passes the preceding verdict's section, which holds the re-mark block appended after that verdict. The selector and the queue-agreement test pass the whole file. Consequence, accepted: when a whole-change review's re-mark call fails, a later scoped re-check does not re-mark, and the stale row waits for the next whole-change review or the maintainer's `--maintainer` admission. The marks already standing in earlier sections are renewed by the first whole-change review after this change, because the selector reads the whole file.

[DETAIL] S-8: **The listing keeps today's format and adds the row's current mark.** The format stays `- <ID> [<Severity>, <Dimension>] <Where>: <Finding> | Status: … | Broke a test: …`, with ` | Current mark: <Phase 6 cell>` appended, so the reviewer sees its earlier `disagree` and its reason. Origin and Reviewer are not listed. This corrects F5-4's list of eight cells.

[DETAIL] S-9: **A line narrower than `RELEASED_COLUMNS` is not a row** (reading B). It is never requested, and the queue keeps reporting it as an unrecognised table line. Its id's mark is whatever a well-formed row says, or nothing. This drops F1-1's "an absent cell" clause. A test plants a nine-cell `L2-1` line: no call follows, and no block is written.

[DETAIL] F1-7: **The WORKFLOW phase-6 paragraph moves with the code.** It currently says the `review` verb "releases the loop rows and has Codex mark each one". It gains one sentence on the re-mark call, the block and the whole-change-only rule (Q-1). The Definition of Done names the file.

[DETAIL] S-10: **A leak-check block on the re-mark prompt stops the review** (reading B). Only the endpoint failing the call (`CallFailed`: an error, a timeout or a refusal by the endpoint) is F1-4's "refused prompt" and ends in one standard-error line with exit 0; a leak-check `Refused` is a safety stop and propagates as it does for the language retry, after the verdict and the normal marks are written. Criterion 9 covers the endpoint failures only.

[DETAIL] S-11: **The helper reads every released block; the selector drops GLM rows itself** (reading B with the filter in the selector). `latest_released_marks` reads every block `findings_reader` classifies as `released`, GLM blocks included, so `_disputed_loop_rows` keeps today's input and the scope rule is unchanged (F1-5, non-goal). The re-mark selector filters out ids of GLM release blocks itself (F2-1), and S-4's agreement test compares the helper's marks with `released_problems` on the non-GLM ids only.

[DETAIL] S-12: **No call for an empty listing** (reading A). When S-3's filter leaves no row to ask, the normal mark call is not made: no `review (loop marks)` call line and no print. In `review: N of M loop rows marked`, M counts the rows actually asked, not the rows `release()` returned.
