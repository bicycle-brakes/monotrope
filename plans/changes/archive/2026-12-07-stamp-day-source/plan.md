---
title: "Plan — stamp-day-source"
status: accepted
implementation_status: done
date: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-5v6t
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, frontmatter]
---

# Plan — stamp-day-source

```text
For you:     Runner checkpoints keep document dates current across midnight.
Done when:   The midnight and +0100 commit tests pass, and make verify is green.
Appetite:    3 hours for phase 4, repairs included — a stop, not an estimate.
Not now:     Changing historical date rules or manual Git commits.
Pre-mortem:  suppose it failed: most likely because the commit and stamp still read different instants.
Starts unless you say stop.
```

## Scope and sequence

The change is bounded, so no design or ADR is due. Explore used Stage 1, endpoint `claude-code-plan`, model `claude-haiku-5-5`, because GLM through Z.ai was at its weekly limit until 2026-11-29 (`research.md`, 2026-11-28).

1. In `scripts/stage2.py`, bind the checkpoint's runner-maintained document stamps and Git committer timestamp to one captured, offset-aware instant at the checkpoint boundary. Refresh eligible changed documents after the last runner writes and before staging; pass the same instant to Git as its committer date. A verification crossing midnight must not create a stale checkpoint. Preserve the existing single clock boundary, held-path restoration, scope checks, and failure handling; refuse the checkpoint if the date or stamp cannot be established. Use one UTC clock reading, derive its process-local date and offset, and set both Git author and committer dates to that instant. Do not use a separate fresh clock read for the commit. Track documents stamped during the attempt and their stamp days; rerun the frontmatter check only for those documents, using the checkpoint day for refreshed documents and the writing day for protected ones. A red rerun refuses the checkpoint. Draft and work-loop refusals save the attempt, rewrite its persisted time line to rejected, and stop without a next route. Refuse symlinks, aliases, hard links and paths outside the worktree as named failures before writing, using the same safety rules as `prepare_derived`.
2. In `tests/test_stage2.py`, exercise a real temporary Git checkpoint across midnight, including 00:30 +0100 (23:30 UTC), and check its committed header against its actual `%cs` and the frontmatter check. Exercise a stamp failure and a held-path case. The earlier preparation and later checkpoint must use independently controlled instants so the crossing is real in the test.
3. In `scripts/check_frontmatter_current.py`, add a way for the checkpoint to check an explicit attempt-scoped set with the relevant per-document day while preserving the ordinary full-tree check and its future bound. In `tests/test_frontmatter_current.py`, cover that selection and retain the recorded-offset and merge tests.
4. Update `plans/changes/stamp-day-source/plan.md` for completed ledger entries and `## Time used`, and `plans/changes/stamp-day-source/spec.md` for implementation status. The runner owns the generated `plans/INDEX.md`; do not edit it by hand. No held paths require an implementation edit.

The refresh changes only the `updated:` line on eligible runner-maintained documents and must not admit a held path to the checkpoint. If a refresh after verification changes bytes, rerun the relevant frontmatter check on the final bytes before committing; do not silently commit when that check fails. Do not touch historical commits, unrelated clocks or other change folders.

Scope note (orchestrator, 2026-11-28): spec [DETAIL] S-4 is read under S-12 — the refusal for a document without frontmatter applies only to runner-maintained documents (held, `frontmatter: required`, outside every `human-decided` prefix). A generated or headerless file such as `plans/INDEX.md` is exempt only because the provenance map does not declare it `frontmatter: required`; a headerless file under a required prefix refuses the checkpoint. Implement attempt 1 was rejected because it refused every checkpoint on `plans/INDEX.md`.

Fixture note (repair of the review findings, 2026-12-01): the test world's provenance map holds everything below `plans/`, `findings.md`, `third.md` and `notes.md` included, so those fixtures carry headers. Only the generated `plans/INDEX.md` is declared `frontmatter: optional`.

Repair note (round-two findings, orchestrator decisions, 2026-12-01): a document under a human-decided prefix that the attempt itself created is restamped to the checkpoint day; the preparation hands its stamp day to the checks that follow (`HARNESS_STAMP_DAY`, today or the day before only), and that day reaches only the documents it stamped (`HARNESS_STAMPED`, phase-6 P6-1); the attempt-scoped rerun requires exactly the registered day.

## Verification

```sh
.venv/bin/python3 -m pytest tests/test_frontmatter_current.py tests/test_stage2.py -q
python3 scripts/check_interview_minimums.py --change stamp-day-source
python3 scripts/check_criterion_ledger.py
python3 scripts/plans_registry.py --check
make verify
```

The runner starts the full `make verify` through `python3 scripts/jobs.py start -- make verify` and owns the checkpoint.

## Criterion ledger

- 1: tests/test_stage2.py::test_checkpoint_stamp_matches_recorded_commit_day — the committed stamp precedes the checkpoint's recorded day
- 2: tests/test_stage2.py::test_checkpoint_stamp_survives_midnight — a pre-midnight stamp remains stale after the post-midnight checkpoint
- 3: tests/test_stage2.py::test_checkpoint_stamp_uses_commit_offset_at_half_past_midnight — 00:30 +0100 is stamped with the previous UTC day
- 4: tests/test_frontmatter_current.py::test_the_committers_own_offset_decides_the_day — the checker uses UTC instead of the recorded offset
- 4: tests/test_frontmatter_current.py::test_a_merge_commit_never_counts — a merge replaces the last non-merge reference
- 5: tests/test_stage2.py::test_checkpoint_stamp_failure_prevents_commit — a failed stamp still produces a checkpoint
- 6: tests/test_stage2.py::test_checkpoint_stamp_preserves_content_and_held_paths — refresh changes other content or commits a protected path

- 7: tests/test_stage2.py::test_checkpoint_check_is_scoped_to_attempt_stamps — an unrelated stale document makes the rerun fail
- 8: tests/test_stage2.py::test_draft_protected_stamp_checked_on_writing_day — midnight alone refuses the draft checkpoint
- 9: tests/test_stage2.py::test_checkpoint_refusal_records_work_and_draft_attempts — a refusal is unsaved or still recorded as accepted
- 10: tests/test_stage2.py::test_checkpoint_refresh_refuses_unsafe_paths — a linked, aliased or outside path is written or the refusal omits its path or reason

## Runner route — 2026-11-28

Stage-1 route: implement · model claude-sonnet-5-5 · reason: GLM through Z.ai at its weekly limit until 2026-11-29.

## Runner route — 2026-11-30

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Runner route — 2026-12-01

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-01

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-11-28 00:14:51–00:16:51 UTC, 120 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-28 03:15:14–03:40:47 UTC, 1534 s — implement · attempt 1 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-11-30 19:19:46–19:21:43 UTC, 117 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 19:22:06–19:51:50 UTC, 1784 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-11-30 19:52:05–20:02:21 UTC, 616 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-11-30 20:02:34–20:28:13 UTC, 1539 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-11-30 23:46:30–2026-12-01 00:26:00 UTC, 2369 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 00:26:15–00:28:31 UTC, 136 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 00:28:50–01:52:26 UTC, 5016 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-01 04:42:10–05:05:51 UTC, 1421 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 05:06:14–05:50:28 UTC, 2654 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-01 05:50:48–06:43:17 UTC, 3148 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
