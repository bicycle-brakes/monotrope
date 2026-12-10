---
title: "Plan — no-work-lost"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-fbv8
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, work-preservation]
---

# Plan — no-work-lost

```text
For you:     Checkpoint commits are pushed promptly and a single inventory exposes work still at risk.
Done when:   Push and inventory tests pass and handover instructions include the inventory result.
Appetite:    6 hours for implementation and repairs; stop at the limit.
Not now:     Automatic WIP commits, parked-branch merges and worktree removal.
Pre-mortem:  suppose it failed: most likely because the inventory mistakes an unmeasurable remote state for a clean one.
Starts unless you say stop.
```

## Steps

1. Change `scripts/stage2.py`: after a successful validated checkpoint push the current owned lane branch as `HEAD:refs/heads/<branch>` to origin, never through its upstream or by force. Skip and report main, detached and unowned branches. Preserve the successful commit if push fails; report `push of <branch> failed: <last line of git's error>` to stderr and the applicable loop record, without creating a spurious loop record for a call without one; report a record-write failure on stderr too. Apply this one path to runner and hand-step checkpoints.
2. Create `scripts/worktree_inventory.py`: list registered worktrees using the existing NUL-safe `worktree_records` parser in `scripts/machine_facts.py`, and enumerate local lane branches, including branches without a current worktree. Compare same-named refs against one fresh `git ls-remote --heads origin`; use local Git objects for commit counts and report exit 2 if a required object or any status cannot be read, never fetch or mutate. For every registered worktree under `.claude/worktrees/`, report branch, remote presence, missing commit count, tracked-change count and non-ignored untracked-file count. Name detached or stale registrations and report unmeasurable states rather than clean. For branches missing on origin count commits not reachable from the advertised origin heads when those objects are available; otherwise say not measured and exit 2. Use 0 clean, 1 work found, 2 unmeasurable. Include paths and branch names safely even when they contain whitespace.
3. Change `tests/test_stage2.py` and create `tests/test_worktree_inventory.py` for the ledger, with temporary local bare origins and no real remote pushes. Cover origin/main as the upstream, diverged and missing branches, a lane without a worktree, dirty and untracked files, ignored files, stale or detached worktrees, missing remote objects, remote and status failures, and unchanged refs and files.
4. After the accepted implementation attempt, the orchestrator changes `docs/WORKFLOW.md` for hand repairs, session handover and night-run end, and `prompts/04b-review-loop.md` for hand repairs: push each hand commit and run `python3 scripts/worktree_inventory.py` at handover and run end, carrying output or the unmeasured error into the handover. `prompts/04b-review-loop.md` is held and is never edited by the implementation attempt. The orchestrator follows the repository's pre-change check for a handover-convention edit. The existing `tools/claude-code/hooks/handover.sh`, `scripts/pr_sync.py` and its separate parser remain untouched; parser consolidation is later work.
5. Run `python3 -m pytest tests/test_stage2.py tests/test_worktree_inventory.py`, then `python3 scripts/jobs.py start -- make verify` and inspect the job's exit. Include the documentation changes in the same pull request.

Explore route: Haiku 5.5 via `claude-code-plan`, as recorded in `research.md`; that record does not state why this route was used.

## Criterion ledger

- 1: tests/test_stage2.py::test_checkpoint_pushes_owned_branch_without_upstream — the push targets upstream or is omitted.
- 2: tests/test_stage2.py::test_hand_step_checkpoint_pushes — the hand-step commit is not pushed.
- 3: tests/test_stage2.py::test_failed_checkpoint_push_preserves_commit — a rejected push fails or rolls back the checkpoint.
- 4: tests/test_stage2.py::test_failed_checkpoint_push_is_reported — stderr or the applicable loop record loses the failure.
- 5: tests/test_stage2.py::test_checkpoint_skips_unowned_main_and_detached — a protected state pushes or skips silently.
- 6: not a test — phase-6 review checks both hand-repair and night-run instructions for the immediate push.
- 7: tests/test_worktree_inventory.py::test_inventory_uses_live_origin_not_upstream — an origin/main upstream hides a local-only lane.
- 8: tests/test_worktree_inventory.py::test_inventory_reports_missing_and_ahead_branches — a lane is omitted or its measurable count is wrong.
- 9: tests/test_worktree_inventory.py::test_inventory_counts_tracked_and_untracked_work — either count is wrong or ignored files count.
- 10: tests/test_worktree_inventory.py::test_inventory_reports_unmeasurable_state — failed reads or missing objects report clean.
- 11: tests/test_worktree_inventory.py::test_inventory_exit_codes — clean or dirty results get the wrong exit.
- 12: tests/test_worktree_inventory.py::test_inventory_is_read_only — refs, index, files or remote change.
- 13: not a test — phase-6 review checks both documented routines call the command and retain output or failure in the handover.

## Time used

2026-12-10 15:40:46–15:43:45 UTC, 179 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-10 22:17:28–22:23:35 UTC, 367 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-10 22:24:16–22:49:47 UTC, 1531 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
