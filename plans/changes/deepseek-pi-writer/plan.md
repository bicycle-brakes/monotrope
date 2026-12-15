---
title: "Plan — deepseek-pi-writer"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-363r.9
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, spike, pi, opencode-go]
---

# Plan — deepseek-pi-writer

```text
For you:     A measured answer whether DeepSeek V4.1 Flash through Pi can implement when Claude runs out.
Done when:   Two or three merged changes are rebuilt, measured against their merged tests, and the report recommends.
Appetite:    4 hours of phase 4; a stop, not an estimate.
Not now:     Switching a route, a declaration or ADR edit, path-checked Python tools, repair and review of rebuilt code.
Pre-mortem:  suppose it failed: most likely because Go answers HTTP 400 on replayed reasoning in a long tool session.
Starts unless you say stop.
```

## Files and steps

1. `plans/changes/deepseek-pi-writer/spike/pi_writer.py` — spike-only code,
   imported by nothing. `run` clones the case's baseline into a scratch
   directory outside every worktree (`git clone --shared`, no hooks), builds
   the runner's own implement prompt (`implementation_prompt`) from that tree,
   passes `checked_prompt` (admission with purpose `any`, leak check) and a
   second leak check over the clone, refreshes the catalog (`discover_free`),
   activates and validates the overlay, and launches the pinned Pi through
   `dispatch_go` with `--mode json`, the tools `read,grep,find,ls,edit,write`
   and the runner's path lock extended to edit and write. It records the
   scrubbed event stream, duration, tokens, cost, tool calls, the diff, and
   whether this worktree's status stayed unchanged. `evaluate` runs ruff and
   the model's own changed tests, then the merged tests on the model's code,
   on Sonnet's first attempt and on the merged branch head.
2. Run cases A, B and C detached through `scripts/jobs.py`; a second attempt
   only when the first one's own checks are red.
3. The measured records under `plans/changes/deepseek-pi-writer/measurements/`
   (per case: `attempt-<n>.json`, `attempt-<n>.diff`, `evaluation-<n>.json`).
   The measurement report with recommendation and maintainer questions goes
   to the parent session as the sub-agent's report (the sub-agent harness
   refuses a report file); the parent session decides where it is recorded.

## Criterion ledger

- 1: not a test — code review of `spike/pi_writer.py` against the runner functions it calls; a Go call outside `dispatch_go` or a check of its own fails
- 2: not a test — the patched lock is driven by node with inside, outside, `~`, `..` and `.git` paths before any call; each attempt records `repo_status_unchanged` and its changed paths
- 3: not a test — the report table is checked against each `attempt-<n>.json`
- 4: not a test — the report table is checked against each `evaluation.json`
- 5: not a test — every attempt directory appears in the report, failed ones included
- 6: not a test — review of the report's recommendation and questions

## Verification

```sh
.venv/bin/python -m ruff check plans/changes/deepseek-pi-writer/spike/
.venv/bin/python -m ruff format --check plans/changes/deepseek-pi-writer/spike/
.venv/bin/python scripts/check_interview_minimums.py --change deepseek-pi-writer
.venv/bin/python scripts/check_criterion_ledger.py
.venv/bin/python scripts/check_frontmatter_current.py
.venv/bin/python scripts/plans_registry.py --index
git diff --check
```

The spike adds no file under `scripts/` or `tests/`; local `make verify` is
not owed by the spike and is left to CI.

## Do not touch

`scripts/`, `tests/`, `prompts/`, `templates/`, `docs/adr/`,
`model-endpoints.yaml`, `model-registry.yaml`, `AGENTS.md`, the tracker, the
main checkout and every other worktree.

## Time used

2026-12-15 17:08:56–17:10:50 UTC, 114.5 s — spike case A (supersedes-guard) · attempt 1 · model deepseek-v4.1-flash through Pi 1.9.0 on opencode-go · own checks green · measured by `spike/pi_writer.py`
2026-12-15 17:12:16–17:15:34 UTC, 198.1 s — spike case B (census-producer-kind) · attempt 1 · model deepseek-v4.1-flash · own test red (one case) · measured by `spike/pi_writer.py`
2026-12-15 17:16:38–17:22:11 UTC, 333.2 s — spike case C (phase6-guard-evidence) · attempt 1 · model deepseek-v4.1-flash · own checks green · measured by `spike/pi_writer.py`
2026-12-15 17:18:07–17:21:43 UTC, 215.8 s — spike case B (census-producer-kind) · attempt 2 · model deepseek-v4.1-flash · own checks green · measured by `spike/pi_writer.py`
