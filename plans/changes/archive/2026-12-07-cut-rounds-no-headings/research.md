---
title: "Research — cut-rounds-no-headings"
status: accepted
implementation_status: done
date: 2026-12-01
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-jmtl
class: bounded
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-01", model: "glm-5.3-flash"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# cut rounds no headings — Research

## Topic (bead coding-harness-jmtl)

> Class: bounded. Seen by research review 2 of the cloud session on 2026-10-25, on main: the strict zip in cut_rounds raises ValueError when a loop record carries no round heading. Expected: the record is read as having no rounds, or refused with a named reason.

Stage-2 call, 2026-12-01: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1378 files, 6440 commits, 12 rules.

## Runner exploration — 2026-12-01

Exploration complete. Here is the research, ready for the runner to append to `plans/changes/cut-rounds-no-headings/research.md` under the four required headings.

---

## What exists today

The strict zip is in `scripts/stage2.py`, function `cut_rounds` ("The numbers of the record's rounds whose diff was cut", beside the `CUT_LINE = "The diff was cut:"` constant). It collects every `^## Round (\d+) —` match as `heads`, builds `ends = [head.start() for head in heads[1:]] + [len(record)]`, and iterates `zip(heads, ends, strict=True)`. The arithmetic only balances for a record with one or more round headings: then `ends` has the same length as `heads`. For a **non-empty record with zero round headings**, `heads` is empty while `ends` keeps its single `len(record)` entry, so `zip(..., strict=True)` raises `ValueError` ("argument 2 is longer than argument 1"). The leading `if not record` guard covers only `None` and the empty string, not a heading-less text. This is the crash the bead names (bead coding-harness-4t8 is unrelated; this is coding-harness-jmtl).

Two readers reach `cut_rounds`. `round_was_cut(record, round_number, findings_text)` ORs the record's cut rounds with `released_cut_rounds(findings_text)` (the `Cut rounds:` lines of released blocks — that branch cannot crash); `round_was_cut` is called once, in `review_loop`'s stop logic, guarded by `last > floor` where `last = max(max(history, default=0), rounds_run(record, findings_text))`. Because `rounds_run` (function `highest_assigned_round`) counts released `Rounds run:` and restart lines from findings.md in addition to the record's headings, `last` can be positive while the record itself carries no heading — so the guard does not exclude a heading-less record, and the `ValueError` fires *before* the `CleanStop` check, blocking the very stop ADR 0021 and `docs/WORKFLOW.md` §4b ("a round over a cut diff never counts as clean", R-12/R-15) define. The second reader is `release_block`, called by `release-loop`'s `_release_locked` in both its crash-reconciliation branch and its main append branch; the refusals ahead of it (`origin_refusal`, `released_overlap_refusal`, `undecided_refusal`) all pass for a record with no rows and no headings, so `release-loop` reaches the crash too. `main`'s dispatch catches only `CleanStop`, `RestorationRefused`, `Refused` and `CallFailed` — a raw `ValueError` surfaces as a Python traceback, not as the runner's `refused:` (exit 2) or `failed:` (exit 1) shape.

In the runner's own writes a heading-less record should not arise: only `write_round` creates `loop.md`, atomically writing the furniture (`RECORD_HEADING`, `RECORD_INTRO`, the `Loop state:` line) together with the round block, which always starts `## Round N — members, date`; `remove_loop_record` deletes the file at release. But the code paths deliberately tolerate outside-written records — the `replace_record` comment names "fresh external records", and `record_rows`, `_record_lines`, `record_identity`, `rounds_run` and even `write_round`'s state-pinning fallback (no `STATE_LINE` and no `ROUND_HEADING` match → append the state line at the end) all read a heading-less record without error. `cut_rounds` is the one reader that raises. One nuance: `cut_rounds`'s heading pattern (`^## Round (\d+) —`) is looser than the `ROUND_HEADING` constant (`^## Round \d+ — \S+,`) used by `record_rows`/`rounds_run`/`_record_lines`, so the two disagree on a line like `## Round 1 — x` without the comma — one round to `cut_rounds`, no round to `rounds_run`.

Tests: `tests/test_stage2.py` exercises `cut_rounds` in `test_a_free_round_over_a_cut_file_is_never_clean`, `test_review_diff_4000_cut_record` and `test_review_diff_4000_free_overshoot_reaches_round_and_probe`, and plants cut rounds through the `ns_write_rounds` helper's `cut` parameter — every planted record carries round headings. A search for empty rounds maps and heading-less phrasing finds nothing: **no test plants a record without round headings** (that is "not there", verified by query).

Documentation trail: seen by research review 2 on 2026-10-25 on main (`docs/journal/handover/2026-10-25-cloud-runner-fixes.md`, in both the review-2 list and "Seen but not reported as findings"); item 5 of `docs/research/2026-10-25-night-run-plan.md`; the handover of 2026-11-02 states "the ValueError is still on main"; `docs/research/2026-11-07-night-run-plan.md` records the maintainer packaging jmtl with coding-harness-m98e and y125 in one pull request (set 2026-10-27); the 2026-11-16 night handover names jmtl in the approved backup order, again "one package with m98e". `plans/INDEX.md` already lists this research.md as draft. **No repository evidence shows the crash has occurred in a real run** — it was noted as a potential, not observed (that is "not found").

## Where it lives

`scripts/stage2.py` — `cut_rounds` (the faulty zip), its callers `round_was_cut` and `release_block`, the `review_loop` stop logic, and `main`'s exception dispatch. `tests/test_stage2.py` — the cut-round tests and the `ns_write_rounds` fixture helper. Neighbouring specs: `plans/changes/review-diff-4000/spec.md` (bounded, coding-harness-mwzv.4, draft — introduced the shared 4,000-line bound whose cut note `cut_rounds` reads), `plans/changes/ladder-next-step/spec.md` (bounded, coding-harness-hwll, draft — the `review_loop` stop/next-step logic that calls `round_was_cut`), `plans/changes/adr-0021-consumed-ladder/spec.md` (bounded, coding-harness-hwll, accepted — the clean-round semantics `clean_round` cites), and `plans/changes/review-loop-deep-a/spec.md` (bounded, bead "to be filed", draft — its research carries DL-A-1 on `round_was_cut` and the cut note).

## What is unclear

- The bead states the expected behaviour as "read as having no rounds, **or** refused with a named reason" — which of the two is an open decision for the interview, not settled in any artifact I read.
- Whether `cut_rounds`'s loose heading pattern and the strict `ROUND_HEADING` must agree is stated nowhere; a change to one without the other shifts which records count as "no rounds".
- Whether the "one package with m98e" packaging from the 2026-10-27 decision still governs this change now that it has its own folder and branch (`fix/cut-rounds-no-headings`) is not recorded in the change folder.

## Which files a change would have to touch

`scripts/stage2.py` — the guard and zip in `cut_rounds` at minimum; if the refusal route is chosen, the refusal belongs at a named choke point (either inside `cut_rounds`'s callers `round_was_cut`/`release_block` or in `main`'s dispatch, which today has no `ValueError` arm). `tests/test_stage2.py` — a red-first test planting a heading-less record, near the existing cut-round tests or via `ns_write_rounds` with an empty rounds map. No other file is forced; the change folder, `plans/INDEX.md` row and `research.md` header already exist.

---

**Neighbours** (for the `neighbours:` header): `plans/changes/review-diff-4000/spec.md` · `plans/changes/ladder-next-step/spec.md` · `plans/changes/adr-0021-consumed-ladder/spec.md` · `plans/changes/review-loop-deep-a/spec.md`

I designed nothing and judged nothing; the read-as-empty-vs-refuse choice stays with the interview.
