---
title: "Decisions — rerecheck-released-marks"
category: decisions
class: bounded
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-s37r
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview, review-loop, phase-6, night-run]
---

# rerecheck-released-marks — Decisions

Class: bounded (bead coding-harness-s37r). It owes one counted record or a reasoned skip. Q-1 below is the maintainer's answer of 2026-12-10, recorded in the bead's notes. The orchestrator copied it here during night run 2026-12-10-a.

## Q-1 · May a re-check scoped to the repair re-mark old released rows?

asked: 2026-12-10
answer: "only a phase-6 review that reads the whole change re-marks released loop rows; a re-check scoped to the repair does not" — interview in the watch session's window, 2026-12-10, as recorded in bead coding-harness-s37r notes.
answered_by: maintainer
status: answered
context: |
  Topic: which phase-6 reviews may ask for new marks on loop rows that an earlier review already released.
  Intention: stale `disagree` marks block the queue (`scripts/enqueue_pr.py::released_problems`). On 2026-12-10, 67 such marks stood over five lanes, and four pull requests needed the maintainer's hand. It came up now because change review-scoped-recheck (bead coding-harness-har2) introduced re-checks that read only the repair.
  Today: a mark is written only by the review that releases the rows. A later review that releases nothing returns before the mark call.
  Repository change: `scripts/stage2.py` (`review()` and the mark step), and tests.
  Architecture change: none.

In the context of stale released-row marks that block the queue, facing re-checks that read only the repair, we decided that only a phase-6 review of the whole change asks for new marks on old released rows, to achieve that a mark judges what the reviewer actually read, accepting that a scoped re-check leaves stale marks for the next whole-change review. — 2026-12-10

## Decided by the agent

[DETAIL] **Which rows are asked.** At the end of a whole-change phase-6 review, the runner asks for marks on every released loop row whose latest mark is one of these:
- missing, `—` or empty;
- `no answer`;
- not of the `MARK_FORMAT` form;
- beginning with `disagree`.

"Latest mark" means the last row per id across all released blocks, in file order, which is the same rule `scripts/enqueue_pr.py::released_problems` applies. A row whose latest mark is `agree` (with or without a reason) is never asked again, whichever path released it. This includes rows the current review releases itself: their marks come from today's mark call, not a second one. Reason: the reader that refuses a mark and the writer that renews it must agree on what "latest" means.

[DETAIL] **Where the new marks go.** New marks never rewrite an older block. They go into a new block appended after the review's verdict, under the heading `## Phase 4b — loop rows, released (re-marked by phase 6, <YYYY-MM-DD>)`. `enqueue_pr.py` matches the heading by its prefix. The block repeats exactly the asked rows, with every cell byte for byte the same except the `Phase 6` cell. Reason: change phase6-mark-meaning (criterion 8, [DETAIL] S-9) keeps historical marks as written. The maintainer's request in this bead (option B, 2026-12-10) wants them judged again. A new latest row satisfies both: the old mark stays visible, and the reader takes the new one.

[DETAIL] **One call, same thread, audited.** The re-mark request is one call on the verdict's own reviewer thread. It carries `MARK_FORMAT`, the listing of the asked rows with their `Status` and `Broke a test` cells, and `READ_REQUEST`, like today's mark call. It has a call line of its own, `begin_call(ctx, "review (re-mark released rows)", …)`, and prints `review: N of M released rows re-marked`. An id the reviewer leaves out gets `no answer`, and the next whole-change review asks it again. There is no cap, because each review makes at most one such call.

[DETAIL] **Nothing to ask, nothing to call.** When no released row qualifies, the runner makes no call, writes no block and prints nothing extra. A failed re-mark call does not fail the review: the verdict stands, one standard-error line names the failure, and the marks stay as they were.

[DETAIL] **Scoped re-checks.** A review whose scope is the repair only (`review_scope` other than `WholeChange`) never makes the re-mark call (Q-1).

## Q-2 · Fourth spec-review round

asked: 2026-12-10
answer: "authorized — a fourth spec-review round for rerecheck-released-marks (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
context: |
  Topic: whether a fourth spec-review round may run for this change after three rounds.
  Intention: the answered spec is reviewed once more, so implement may run, instead of re-slicing the change.
  Today: three spec-review rounds ran (S-1..S-9; round 2 was a fallback block), and every row is answered as [DETAIL] in spec.md, Open decisions. Implement refuses because commit 8e702b976 wrote S-7 and S-8 with bullet continuation lines; after a review the spec may only gain [DETAIL] lines and blank lines (detail_body_transition), and the single-line fix e307d2eeb cannot repair the history. The orchestrator asked through the watch session at 19:25Z and recommended yes, naming the cause; the maintainer chose "Ja, vierte Runde (Empfohlen)" in the watch session's dialog at about 22:08Z.
  Repository change: one more spec-review round on this change.
  Architecture change: none.

In the context of a spec whose review went stale through a formatting mistake in two answers, facing a runner that refuses implement until a fourth round runs or the change is re-sliced, we decided to authorize one fourth spec-review round, to achieve a reviewed spec without re-slicing, accepting one more review call. — 2026-12-10
