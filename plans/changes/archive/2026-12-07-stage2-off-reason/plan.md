---
title: "Plan — stage2-off-reason"
status: accepted
implementation_status: done
date: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-73gi.6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, stage-2]
---

# Plan — stage2-off-reason

```text
For you:     Turning off Stage 2 requires an explicit reason in the command.
Done when:   Parser, recording, process-report and instruction checks pass and make verify is green.
Appetite:    Two hours of phase 4 including repairs; stop at the limit.
Not now:     Changing fallback models or rewriting historical records.
Pre-mortem:  suppose it failed: most likely because a reason that matches a change name is mistaken for the change.
Starts unless you say stop.
```

## Build sequence and files

1. In `scripts/stage2.py`, remove `nargs` and `const` from the flag, delete the consumed-change guard, and update the module docstring, help and runtime next-step messages. Preserve the supported-verb check, existing routes, and call-record writers; let argparse raise `SystemExit(2)` as before.
2. In `scripts/run_report.py`, distinguish job-record argument arrays from whitespace-split `ps` lines at `_stage2_row`: consume the flag value for job records, including a known change name and the `--stage2-off=REASON` form; retain the existing `ps` token rule. The latter can misidentify a reason equal to a known change as the change; multi-word reasons can also be misread because `ps` loses argument boundaries. Preserve all five cases in `test_stage2_off_without_reason_preserves_change`.
3. In `tests/test_stage2.py`, delete the obsolete guard test; cover missing values, missing change, both argument orders, routes and call records; pass a reason in `test_stage2_off_is_only_for_work_verbs`. Update `flash_runner_doctrine_problems` to require `--stage2-off <REASON>` in the workflow and two prompts, while accepting either old or new spelling in `AGENTS.md`. Update the four additional literal checks named in the spec to require the new spelling in the same locations. In `tests/test_stage2_session.py`, pass a reason in `test_the_session_switches_belong_to_no_other_verb`. In `tests/test_run_report.py`, add job-record and `ps` tests, including a reason that is a known change and multi-word reasons.
4. Update current syntax and the bare next-step example in `docs/WORKFLOW.md`. After the accepted attempt, the orchestrator updates the held paths `prompts/01-explore.md`, `prompts/04-implement.md`, and `README.md`; the attempt must not edit them. Propose the corresponding `AGENTS.md` wording in the pull request body; do not edit it.
5. The orchestrator maintains `plans/changes/stage2-off-reason/findings.md` and `plans/changes/stage2-off-reason/plan.md` for review outcomes, ledger and time, and regenerates `plans/INDEX.md` if required. No design or ADR is due for a bounded change.

Leave `docs/adr/0015-glm-5-3-repairs-taken-findings.md`, `docs/adr/0017-codex-repairs-taken-findings.md`, archived changes, handovers, `scripts/stage2_session.py` and fallback routing unchanged.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_stage2.py tests/test_stage2_session.py tests/test_run_report.py
python3 scripts/jobs.py start -- make verify
```

Inspect the detached verification job's exit before phase 6.

## Criterion ledger

- 1: tests/test_stage2.py::test_stage2_off_requires_a_value — a bare flag starts a call, succeeds, or the parser exit is caught.
- 2: tests/test_stage2.py::test_stage2_off_required_reason_preserves_routes — a supported verb loses its reason or selects a different route.
- 3: tests/test_stage2.py::test_stage2_off_reason_remains_in_call_record — the existing phase artefact loses or moves the reason.
- 4: tests/test_stage2.py::test_stage2_off_reason_without_change_refuses — a call starts without a positional change or the old guard remains.
- 5: tests/test_stage2.py::test_stage2_off_is_only_for_work_verbs — an unsupported verb with a reason starts a call or exits other than 2.
- 5: tests/test_stage2_session.py::test_the_session_switches_belong_to_no_other_verb — the session verb accepts the flag with a reason.
- 6: tests/test_run_report.py::test_stage2_off_job_record_uses_original_arguments — a known change used as reason is reported instead of the positional change.
- 7: tests/test_run_report.py::test_stage2_off_without_reason_preserves_change — one of the existing five `ps` cases changes result.
- 7: tests/test_run_report.py::test_stage2_off_ps_known_change_token_rule — a known change following the flag is consumed as the reason.
- 8: tests/test_stage2.py::test_stage2_off_current_instructions_require_reason — a current invocation presents the reason as optional.

## Explore fallback

On 2026-11-28 explore used the Stage-1 route, `claude-haiku-5-5`, because GLM through Z.ai had reached its weekly limit until 2026-11-29 (`research.md`).

## Runner route — 2026-11-30

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Runner route — 2026-11-30

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-11-28 14:14:51–14:16:59 UTC, 128 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 18:11:28–18:13:30 UTC, 121 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-11-30 18:13:58–18:27:48 UTC, 830 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-11-30 18:28:02–18:43:59 UTC, 956 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-11-30 18:44:12–18:44:57 UTC, 45 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-11-30 19:25:03–19:51:43 UTC, 1600 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-11-30 21:19:15–21:43:30 UTC, 1455 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-11-30 21:43:50–22:07:10 UTC, 1400 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-11-30 22:07:36–22:49:39 UTC, 2523 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
