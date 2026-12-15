---
title: "Plan — advisory-gate-summary"
category: plan
status: draft
implementation_status: none
date: 2026-12-15
created: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-rj7b
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, verification]
---

# Plan — advisory-gate-summary

```text
For you:     Local verification shows a short summary of nonblocking gate output and where to find the full output.
Done when:   Tests cover noisy and empty gates, blocking and CI output, and unchanged verdicts; make verify passes.
Appetite:    2 hours of phase 4 including repair; stop at the limit.
Not now:     Changing failure diagnostics or the runner split.
Pre-mortem:  suppose it failed: most likely because live gate output bypassed the summary.
Starts unless you say stop.
```

## Files and steps

1. `scripts/verify_run.py`: capture both live streams of local nonblocking gates to a gate-specific file in the checkout's git directory and print the count, first 20 lines and path before the existing verdict; handle the injected executor's returned output too, without double printing. Preserve the existing process-group cleanup, bounded drain, signal handling, gate outcomes and other output paths. Count a final unterminated line and preserve stream contents in received order; serialize concurrent writes. Keep files separate for concurrent runs and gate invocations, including repeated gates. An empty gate emits no summary. Do not send summary lines through the gate-frame prefix.
2. `tests/test_verify_cheap_first.py`: add the ledger tests using both a real subprocess and injected results, with temporary git directories; cover advisory and report gates, success and failure, output from both streams, more than 20 lines, a final unterminated line, empty output, multiple gates and concurrent runs. Check full retained output, console excerpt and count, paths, verdicts, exit codes and continuation; test blocking gates and `--ci` separately, including live output.
3. `plans/changes/advisory-gate-summary/spec.md`, `plans/changes/advisory-gate-summary/plan.md` and `plans/changes/advisory-gate-summary/findings.md`: retain the change's specification, plan and review record.

## Verification

```sh
.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_verify_cheap_first.py tests/test_ci.py
python3 scripts/jobs.py start -- make verify
```

Inspect `python3 scripts/jobs.py list` for the detached verification job's exit before phase 6.

## Criterion ledger

- 1: not yet written tests/test_verify_cheap_first.py::test_nonblocking_output_is_retained_per_gate — either stream is lost or two gates share a file.
- 2: not yet written tests/test_verify_cheap_first.py::test_nonblocking_output_count_matches_file — the count omits a line or an unterminated final line.
- 3: not yet written tests/test_verify_cheap_first.py::test_nonblocking_output_excerpt_and_path — line 21 leaks to the console or the path is absent.
- 4: not yet written tests/test_verify_cheap_first.py::test_empty_nonblocking_output_has_no_summary — an empty gate prints a count or path.
- 5: not yet written tests/test_verify_cheap_first.py::test_blocking_and_ci_output_remain_full — a blocking or CI gate loses or summarizes output.
- 6: not yet written tests/test_verify_cheap_first.py::test_summary_preserves_frames_and_banner — a summary mimics a frame or changes a verdict or banner.
- 7: not yet written tests/test_verify_cheap_first.py::test_summary_preserves_gate_outcomes_and_order — an advisory failure stops a following gate or changes its recorded result.

## What stays untouched

`scripts/stage2.py`, failure-diagnostic selection, gate definitions, enforcement and CI configuration remain untouched.

## Explore route

On 2026-12-15 exploration used the Stage-1 route `haiku`, model `claude-haiku-5-5`; the reason for the route is not recorded in `research.md`.

## Time used

2026-12-15 01:29:26–01:31:56 UTC, 151 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
