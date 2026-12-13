---
title: "Plan — advance-verb"
category: plan
created: 2026-11-24
updated: 2026-12-13
status: accepted
implementation_status: done
date: 2026-11-24
last_reviewed: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-z40g
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-24"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, stage-2, lanes]
---

# Plan — `advance-verb`

```text
For you: Local lanes can start the runner's named next step without a hand start.
Done when: The driver and night routine respect the runner’s instruction, stops and step limit, and verification passes.
Appetite: 8 hours for phase 4, including repairs; stop at the limit.
Not now: Producing the next-step instruction, external triggers and lifecycle updates.
Pre-mortem: suppose it failed: most likely because the driver misreads the runner's handoff.
Starts unless you say stop.
```

## Prerequisites and steps

1. Wait for `ladder-next-step` (bead coding-harness-hwll) to land with its schema-validated `next.json` instruction contract, including hand actions; inspect its contract and integrate it without a second decision engine. Do not implement until it exists.
2. Create `scripts/lanes.py`: read `${XDG_STATE_HOME:-~/.local/state}/coding-harness/lanes.json` as a schema-validated ordered JSON array of objects with `change`, `worktree` and optional `park_reason`; a missing file is an empty list, while an invalid existing file or duplicate changes refuses the call. Provide `add`, `remove`, `clear` and `hold` subcommands as the sole writers of operator changes, using the same locks and atomic file replacement as `advance`. Try a per-lane lock without blocking; skip a contended lane as nothing to do and report the reason on stderr. Under that lock reread the current entry and mark before acting; hold a file lock for each read-modify-write, preserving concurrent updates. Run one lane at a time, validate its worktree, read `next.json` beside its own loop record and invoke its own runner as a child. Park on exit 1, signal termination (including 128 plus signal or no exit code), hand instruction, invalid instruction or invalid worktree; report the reason and contribute exit 1. Runner exit 2 stops without parking and contributes exit 1. A missing instruction, parked lane, or unchanged instruction content after success ends the lane without a new park. When a successful step reaches either limit, end as advanced before reading the new instruction. Clear a park through the `clear` subcommand.
3. Create `lane-driver.yaml` as the central configuration: `allowed` initially `[repair, review, review-loop, release-loop, prepare-loop, implement]`, `counted` initially `[implement, repair, review]`, `per_lane_limit` initially `2`, and `all_steps_limit` initially `6`. Validate the verify-bearing limit as an integer in 1–5 and the all-step limit as an integer in 1–20; validate both verb lists before running. The verify-bearing limit defaults to two if absent; absent or malformed lists, unknown runner verbs, or a counted list outside the allow list refuse the call. Return 0 when all selected lanes advance or have nothing to do, 1 when any lane stops, and 2 for a refused call.
4. Create `tests/test_lanes.py` with isolated state, distinct worktrees and a fake runner; exercise the ledger and verify no unexpected invocation occurs. Preserve the runner's admission, locks, commits and push behavior.
5. Orchestrator only: the amendment of `docs/adr/0021-review-swarms-until-clean.md` (the proposal in `design.md`, all existing stops retained) was carried by the orchestrator on this branch on 2026-11-24 (decisions.md Q-26); no new ADR exists. The implement attempt must not touch held paths, ADR 0021 included.
6. Change `docs/WORKFLOW.md` to replace the per-run free-text lanes file and hand-start routine with `python3 scripts/lanes.py advance`, using the one machine-local file shared by concurrent runs under the locks; add each lane when work starts and remove its entry before its worktree. Run `make verify`. The behavior-preserving split in `scripts/next_step.py` shares its schema engine without changing the next-step producer. Repair of F-3 (decisions.md Q-28, Q-29): `scripts/next_step_schema.json` permits `repair`, `review`, `review-loop`, `prepare-loop`, `implement` and `hand`; `lane-driver.yaml` drops `release-loop` from its allow list; the next-step producer writes `implement` after a spec review that admits it and `prepare-loop` after an accepted implement, each with a test that is red first, and a test that the driver refuses `release-loop`. Beyond these two instructions the producer’s behavior, the runner verb registries, the thirteen-verb prose and its pinned tests stay; do not introduce external triggers or a lifecycle writer.
7. Repair of R-2 (Q-30, criteria 37 and 38): in `scripts/lanes.py`, after a `prepare-loop` child that exits 0, take the availability report id from the runner's own output or record for that change, hold the lane with a reason naming that id and where the report is read, and add the acknowledgement subcommand (same locks as `advance`) that stores the id the session hands back; the next `advance` then starts `review-loop --availability-reported <id>` for that lane. What the runner writes as the next step stays unchanged. Add both ledger tests to `tests/test_lanes.py` and the acknowledgement step to the night routine in `docs/WORKFLOW.md`.

The review did not settle what happens when the driver itself is terminated during a step; phase 6 must treat this as a named limit, not as a settled child-exit case.

The change artifacts `spec.md`, `design.md`, `plan.md` and `findings.md` record the specification, design, plan and review disposition; the decision is the ADR 0021 amendment (Q-4, Q-26).

## Criterion ledger

- 1: tests/test_lanes.py::test_listed_lanes — The driver reads entries out of order or omits one.
- 2: tests/test_lanes.py::test_target_exclusive — Another or unlisted change runs.
- 3: tests/test_lanes.py::test_invalid_file_refused — A malformed file starts a step or is not refused.
- 4: tests/test_lanes.py::test_worktree_isolation — A record or execution belongs to another checkout.
- 5: tests/test_lanes.py::test_latest_instruction — The driver reads loop.md or ignores a valid next.json.
- 6: tests/test_lanes.py::test_invalid_instruction — The driver guesses or starts the instruction.
- 7: tests/test_lanes.py::test_child_process — A different step runs or the runner is called in-process.
- 8: tests/test_lanes.py::test_allow_list — A listed verb is refused as disallowed or another verb is accepted.
- 9: tests/test_lanes.py::test_counted_list — One of these is not counted or an unlisted verb is counted.
- 10: tests/test_lanes.py::test_per_lane_limit — The new instruction is read, another step starts, or reaching either limit parks the lane.
- 11: tests/test_lanes.py::test_default_limit — The default differs from two.
- 12: tests/test_lanes.py::test_invalid_limit — An invalid value is accepted or a step starts.
- 13: tests/test_lanes.py::test_hand_and_failure — A subsequent step starts in the stopped lane.
- 14: tests/test_lanes.py::test_park_persists — A later call retries a parked lane without clearing it or the reason is missing.
- 15: tests/test_lanes.py::test_sequential_lanes — A stop aborts the remaining lanes or lanes overlap.
- 16: tests/test_lanes.py::test_stop_reporting — Standard error lacks the reason.
- 17: tests/test_lanes.py::test_exit_codes — An outcome has a different exit code.
- 18: tests/test_lanes.py::test_lifecycle_untouched — The driver itself changes such a field.
- 19: not a test — phase-6 review checks the ADR amendment against the criterion and existing stops.

- 20: tests/test_lanes.py::test_missing_record_or_instruction — A missing next.json parks the lane.
- 21: tests/test_lanes.py::test_used_instruction — The same instruction starts twice in one call.
- 22: tests/test_lanes.py::test_parked_lane_skipped — A parked lane runs, counts as a stop, or its reason is not reported.
- 23: tests/test_lanes.py::test_runner_refusal — Exit 2 retries or parks the lane, or does not contribute exit 1.
- 24: tests/test_lanes.py::test_lane_lock — Concurrent calls work on the same lane, or contention blocks or returns a stop rather than being skipped with a reason.
- 25: tests/test_lanes.py::test_lanes_file_lock — Concurrent park writes lose a mark, corrupt the file or expose partial JSON.
- 26: tests/test_lanes.py::test_invalid_worktree_lane_local — A bad worktree refuses all lanes, is not parked, or does not contribute exit 1.
- 27: tests/test_lanes.py::test_invalid_verb_lists — A missing, invalid or inconsistent list starts a step.
- 28: not a test — phase-6 review checks the night routine against the criterion.
- 29: tests/test_lanes.py::test_state_subcommands_lock — An operator write loses a concurrent update or bypasses locking.
- 30: not a test — phase-6 review checks that the night routine adds and removes entries in the required order.
- 31: tests/test_lanes.py::test_all_steps_limit — A sequence of changing uncounted steps exceeds the limit.
- 32: tests/test_lanes.py::test_initial_all_steps_limit — The initial limit is not six.
- 33: tests/test_lanes.py::test_invalid_all_steps_limit — An invalid value permits a step.
- 34: tests/test_lanes.py::test_missing_lanes_file — An untargeted call on a fresh machine refuses or starts a step.
- 35: tests/test_lanes.py::test_reread_lane_under_lock — A concurrently parked or removed lane runs from stale state.
- 36: tests/test_lanes.py::test_signalled_child_parks — A signalled child does not park its lane and contribute exit 1.
- 37: tests/test_lanes.py::test_prepare_loop_success_holds_the_lane_with_the_report_id — A second advance starts prepare-loop again, or the held reason omits the report id.
- 38: tests/test_lanes.py::test_acknowledged_report_starts_review_loop — An acknowledged lane does not start review-loop with the held id, a wrong id is accepted, or review-loop starts without an acknowledgement.

## Runner route — 2026-12-02

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Runner route — 2026-12-05

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Runner route — 2026-12-08

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-11-24 13:13:43–13:15:49 UTC, 126 s — draft · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-24 13:42:29–13:45:58 UTC, 209 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-24 14:27:02–14:29:57 UTC, 175 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-24 15:17:01–15:19:39 UTC, 158 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-24 15:37:51–15:40:00 UTC, 129 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-24 17:38:44–17:41:24 UTC, 161 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-02 19:36:56–20:16:15 UTC, 2359 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-02 20:16:31–20:24:06 UTC, 454 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-12-02 20:24:21–20:44:06 UTC, 1185 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-03 23:57:27–2026-12-04 00:07:05 UTC, 577 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-04 00:07:31–00:19:44 UTC, 734 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_findings_per_model.py`, `tests/test_frontmatter_current.py`, `tests/test_lanes.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-04 00:30:07–00:41:23 UTC, 675 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-04 00:41:47–01:24:38 UTC, 2570 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_lanes.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-05 02:06:01–02:07:12 UTC, 71 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 02:07:33–02:08:53 UTC, 80 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 02:09:13–02:11:39 UTC, 145 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08 12:39:02–13:05:56 UTC, 1614 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `lane-driver.yaml` is an input kind the targeted selector does not cover · measured by the runner
2026-12-08 14:40:50–14:42:21 UTC, 91 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 14:42:46–14:44:20 UTC, 94 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-08 14:44:48–14:46:38 UTC, 110 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08 15:54:51–16:28:05 UTC, 1994 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/lanes_schema.json` is an input kind the targeted selector does not cover · measured by the runner
2026-12-08 18:52:49–19:14:09 UTC, 1280 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_lanes.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
