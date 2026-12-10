---
title: "Research — rerecheck-released-marks"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-s37r
class: bounded
neighbours: [plans/changes/review-scoped-recheck/spec.md]
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-10", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# rerecheck released marks — Research

## Topic (bead coding-harness-s37r)

> Class: bounded
>
> Asked for by the maintainer through the watch session on 2026-12-10 ('ja, bitte die nachtsession um ein bead'); option B of the night session's question of 2026-12-10 13:05 UTC.
>
> Why: PR #535 (bead coding-harness-h9a7) changed what the phase-6 mark judges, but a mark is written only in the review that releases the rows. In scripts/stage2.py, function review (origin/main 306a9b09a): 'released = release(root, change); if not released: return' — the mark call runs only over rows this review releases. A later review releases nothing, returns before the mark call, and old marks stay. scripts/enqueue_pr.py::released_problems takes the latest row per id and refuses any mark beginning 'disagree'. Measured 2026-12-10 by the night session on review-scoped-recheck: a fresh phase-6 review gave no finding on 71b951751, 'disagree' still stood 22 times in findings.md, and the log had no 'loop rows marked' line. Five lanes held 67 such marks (29, 18, 9, 6, 5; counts by the watch session); four needed pull requests the maintainer admits by hand with --maintainer (#536 to #539).
>
> Wanted: when a phase-6 review ends and the findings hold released rows whose latest mark is missing, unrecognised or begins with disagree, the runner asks the same reviewer thread for marks on exactly those rows, with MARK_FORMAT and the Status and Broke-a-test cells, and writes them; rows marked agree are not asked again. The call is audited as a call line of its own.
>
> Refuted by: a planted findings file with one released row marked disagree and a later clean review after which the mark is unchanged; or a row marked agree that is asked again.
>
> Open for the maintainer: whether a re-check scoped to the repair (change review-scoped-recheck, bead coding-harness-har2) may judge old rows at all, or only a review of the whole change.

Stage-2 call, 2026-12-10: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1533 files, 7471 commits, 12 rules.

## Runner exploration — 2026-12-10

Research for `rerecheck-released-marks` (bead coding-harness-s37r). Read-only; `research.md` is not edited here. The runner writes it.

**What exists today**

- **Mark call, `scripts/stage2.py`, `review()`.** Phase 6 appends the verdict, then calls `release(root, change)`. If that returns no rows, `review()` returns before any mark request (`review()`, the `if not released: return` directly after `release(...)`). Only when rows come back does it build `marks_prompt` from `MARK_FORMAT`, the listing of those rows, and `READ_REQUEST`. It sends that prompt on the verdict's own thread (`run_codex(..., resume=thread)`), parses the answer with `parse_marks`, and writes it with `fill_marks(ctx.findings, [r[0] for r in released], marks)`. The call prints `review: N of M loop rows marked`. The call itself is recorded with `begin_call(ctx, "review (loop marks)", ...)`.
- **Which rows get asked.** `release()` → `_release_locked()` returns the rows of the record it just appended (`release_block`), so the list is the new rows only. Some paths return `[]` and therefore ask nothing: a record that is `None` (no-loop line, superseded), and the first-return path that says `superseded by`. One path returns the record's rows without appending: the "record was released already" branch, which runs `record_rows(record)` and the record is removed.
- **Where marks are written.** `fill_marks()` edits only the last released block: it starts at `_last_release(text)` and rewrites only cells whose id is in `ids` and whose row has `RELEASED_COLUMNS` length. Any id the reviewer omits gets the text `no answer`. Rows that are not in the listing are not touched.
- **Block format.** `RELEASED_COLUMNS = [*ROW_COLUMNS, "Phase 6"]` (last cell is the mark). `release_block()` fills the mark cell from earlier released rows with the same id (`verdicts.get(row[0], "—")`), otherwise `—`.
- **Mark parsing.** `parse_marks()` accepts `<ID>: agree` and `<ID>: disagree — reason`, first occurrence per id wins; the id pattern is `L\d+-\d+`. Tests: `tests/test_stage2.py::test_parse_marks_reads_agreement_and_disagreement`; `fill_marks` is covered in `tests/test_stage2.py` around line 8045.
- **The queue check, `scripts/enqueue_pr.py::released_problems(text)`.** Scans the `## Phase 4b — loop rows, released` sections, keeps the latest row per id (across all released blocks, in file order), and reports: status not `fixed`/`rejected`; mark `—`, `no answer` or empty (`no answer`); mark beginning `disagree`; mark not matching `agreed()` (`agree` with optional reason). Tests: `tests/test_enqueue_pr.py` around lines 421–484 and 1376–1408.
- **Phase-6 disputed rows.** `review_scope()` calls `_disputed_loop_rows(text, heading)` on the preceding `## Phase 6` block. Any released row whose latest mark begins `disagree` forces a whole-change re-check (`WholeChange("the preceding verdict disagrees with released loop rows: …")`). That is the rule that already reads old `disagree` marks, in a different place from the queue check.
- **Neighbour specs.**
  - `plans/changes/review-scoped-recheck/spec.md`: S-15 (the preceding `disagree` counts as a serious round, so the re-check reads the whole change).
  - `plans/changes/phase6-mark-meaning/spec.md`: criterion 8 says a previously released mark is not automatically rewritten or reinterpreted; the S-9 `[DETAIL]` says old `disagree` marks stay as written and are refused as written. This is the closest prior decision and it points the opposite way to the wanted behaviour, so the maintainer has to settle it.
- **The bead's measurement.** `plans/changes/review-scoped-recheck/findings.md` contains 22 lines with `disagree` (counted with rg, case-sensitive). I did not verify the bead's claim about the missing `loop rows marked` line in a log; the code at `review()` prints that line only on a path that has released rows.

**What is unclear**

- Where a re-check's new mark would be written. `fill_marks` only edits the last released block. A row released in an earlier block would need either an edit to an older block or a new block. Neither is decided, and criterion 8 of `phase6-mark-meaning` constrains the rewrite.
- Whether a row whose mark is `no answer` (reviewer omitted it) is re-asked on every later review with no cap. The wanted text says "missing" is re-asked but gives no limit.
- Whether the bead's "rows marked agree are not asked again" also covers the "record was released already" path, which currently returns the record's rows and so would ask those rows.
- The open maintainer question stays open: whether a repair-scoped re-check (`review_scope`) may judge old rows at all, or only a whole-change review.

**Files a change would have to touch (by what the code does now)**

- `scripts/stage2.py`: `review()` (the mark step after `release`), `fill_marks()` (which block it edits), and possibly `release()`/`_release_locked()` if the mark step is moved out of the release path.
- `scripts/enqueue_pr.py`: `released_problems()` would be unchanged if the new marks are written as the latest row per id; it is listed because it is the reader that refuses `disagree`.
- `tests/test_stage2.py` and `tests/test_enqueue_pr.py`: the planted-findings tests the bead asks for (a `disagree` row followed by a clean review with the mark unchanged; an `agree` row not asked again).
- `plans/changes/rerecheck-released-marks/research.md`: the header still says `provenance: human-written`. The phase's own note says the language-model author sets `ai-drafted-reviewed` with `produced_by:` and `review:`; I have not changed it.
