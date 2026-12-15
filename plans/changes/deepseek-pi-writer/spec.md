---
title: "Spec — deepseek-pi-writer"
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
tags: [spec, spike, pi, opencode-go, implement, measurement]
class: spike
appetite: 4
adr_files: []
---

# Spec — deepseek-pi-writer

After this spike the maintainer holds a measured answer to one question: can
deepseek-v4.1-flash, driven by the pinned Pi on OpenCode Go with file tools
only, take the implement step when the Claude budget runs out (bead
coding-harness-363r.9). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- Since 2026-12-15 the Codex and Z.ai subscriptions have ended; `implement`
  runs on Sonnet through Claude Code alone and has no route when the Claude
  budget is spent (research, "What exists today", 1; bead text).
- Every Pi call in the runner is read-only or tool-free; there is no writing
  Pi path and no measured evidence that DeepSeek on Go finishes a multi-turn
  writing session through Pi (research, 2 and 6).
- The model is served on Go only over OpenAI chat completions with reasoning
  that earlier turns must return; the runner's overlay drops the catalog's
  `compat` block, so whether Pi's replay suffices is unknown (research, 6).

## Terms

- **Case** — one merged change rebuilt from the tree, spec and plan its first
  implement attempt saw (research, "The changes to rebuild").
- **Merged tests** — the change's test file(s) as they stand at the merged
  branch head, run against another tree's code.
- **Attempt** — one Pi call from the case's baseline; a second attempt starts
  from the restored baseline with the first attempt's failed checks as
  diagnostics, as the runner's retry does.

## Acceptance criteria

1. When the spike makes a DeepSeek call, it passes the runner's own checks
   first: the pinned Pi, the admission against the current declaration, the
   leak check (over this worktree with the prompt, and over the scratch clone
   the model reads), the refreshed and offline-validated overlay, the address
   assessment and the `dispatch_go` boundary.
   *Refuted by:* a call that reaches Go with one of these skipped, or a spike
   code path that builds its own key handling, address check or leak check.
2. While a DeepSeek attempt runs, its edit and write tools reach only paths
   inside its scratch clone and outside the clone's `.git`, and it has no
   shell.
   *Refuted by:* a changed file outside the clone after an attempt, a changed
   status of this worktree across an attempt, or an enabled `bash` tool.
3. When two or three cases have run, the report gives for each attempt the
   date, the baseline commit, the duration, the attempt number, the tokens
   and the cost Pi computed, and how the cost was measured.
   *Refuted by:* a case in the report without one of these, or a cost figure
   without its source.
4. When a case has run, the report says whether the model's own changed tests
   and ruff are green, and how many of the merged tests pass on the model's
   code, on Sonnet's first attempt and on the merged branch head.
   *Refuted by:* a "green" without the pytest summary behind it, or a
   comparison that omits Sonnet's attempt or the merge.
5. If an attempt fails at the transport (an HTTP error, a stalled or
   truncated turn, a refusal before the call), the report names the failure
   and its cause as far as the evidence shows it, and counts the attempt.
   *Refuted by:* a failed attempt left out of the counts or described without
   its evidence.
6. When the measurements are done, the report closes with a recommendation
   and lists every point that needs a maintainer decision before a real route
   can follow, each with its context and question.
   *Refuted by:* a recommendation not traceable to a measured number, or a
   needed declaration or ADR change that is not named.

## Non-goals

- No route switch, no change to `scripts/stage2.py`, `model-endpoints.yaml`,
  `model-registry.yaml`, ADRs or any other human-decided file; no runner verb.
- No path-checked Python tools as decided in pi-work-route Q-5: the spike
  confines writes with the runner's existing JavaScript path lock, extended to
  edit and write, which is the smallest safe stand-in for a measurement.
- No review loop, no repair and no phase 6 on the rebuilt code; the cases
  measure the implement step alone.
- No GLM or Codex comparison run: both subscriptions ended on 2026-12-15.

## Open decisions

- [DETAIL] The admission purpose is `any`: no `implement` purpose exists, so
  the spike checks membership of any declared subgroup and every other
  admission rule in full. A real route needs a declared purpose (reported as a
  maintainer question).
- [DETAIL] Cases A, B and C (research table): bounded, small, with a recorded
  Sonnet attempt; C was added for the runner's largest file.
- [DETAIL] At most two attempts per case, mirroring the runner's one retry;
  the retry stays on DeepSeek because Codex is gone.
- [DETAIL] The merged tests of case C are run only for the test functions the
  change added (`-k phase6_guard_evidence`, four tests), because the whole
  `tests/test_stage2.py` of that baseline measures much more than the change.
- [DETAIL] The merged branch heads are the last branch commit before the
  merge into main that touched the change's code (A `d06fd5f83`, B
  `3c7c4aa4a`, C `9e862f940`). In all three cases the merged test files are
  the ones Sonnet's first attempt wrote (no later commit touched them), so
  "merged tests on Sonnet's attempt" is green by construction; the report
  says so.
