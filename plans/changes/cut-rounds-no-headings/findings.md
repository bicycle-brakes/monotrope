---
title: "Findings — cut-rounds-no-headings"
category: findings
status: draft
implementation_status: none
date: 2026-12-01
created: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-02
supersedes: null
superseded_by: null
bead: coding-harness-jmtl
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — cut-rounds-no-headings

Stage-2 call, 2026-12-01: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1379 files, 6442 commits, 12 rules.

Stage-2 call, 2026-12-01: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1382 files, 6446 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-01

Spec fingerprint: sha256:a0b9cf2621cb275fcf23653ae158729df7e1e9537e4dd565fdf0e5a568c999cd

Spec review commit: a7d9ce8a0f1c4314d712192efca730c107da00fb

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | MAJOR | SPEC | base | spec.md Acceptance criteria 4 and 5 | [AMBIGUITY] "Heading-less record" can be read two ways, and the readings give different results. (a) The record has the runner's furniture and a valid `Loop state:` line but no valid round heading. `release_block` and `review_loop` both call `read_state` before `cut_rounds`/`round_was_cut`, and that call passes, so fixing the `cut_rounds` guard alone makes criteria 4 and 5 pass. (b) The record is any non-empty text without a heading, e.g. `x` followed by `The diff was cut: …`. Here `read_state` (scripts/stage2.py:5827) raises `Refused("the loop record has no Loop state line…")` before cut detection runs; `restarted_fresh` never applies when a record exists. Release rendering then "raises an exception", so criterion 5 is refuted after the fix, and so is criterion 4 if tested through `review_loop`. Avoiding that would mean changing the `read_state` refusal or the release/review-loop policy, which the non-goals exclude. The spec also does not say whether a named `Refused` counts as the refuting "exception"; the bead itself accepts a refusal as a valid outcome. | Opus | in spec | — |
| S-2 | MINOR | SPEC | base | spec.md Acceptance criteria 2 and 3 | [AMBIGUITY] The spec does not say whether a line that fails the grammar still ends the previous round. Take the record `## Round 1 — a, 2026-12-01`, then `## Round 2 — x`, then `The diff was cut: …`. Reading A: the rejected line is ordinary content of round 1, because spans run only between valid headings (as `_record_lines` treats them). The marker then marks round 1 and the result is `[1]`. Reading B: the rejected line ends round 1 without starting a new round, because spans are cut at every loose `## Round N —` line and then filtered by the strict grammar. The marker belongs to no round and the result is `[]`. Both readings satisfy criterion 2 as worded. Criterion 3 ("a marked round is omitted / an unmarked round is included") fails under whichever reading the test does not use. The readings also differ on round 1's clean stop and on the release's `Cut rounds:` line. | Opus | in spec | — |
| S-3 | MINOR | SPEC | base | spec.md Open decisions; decisions.md "Heading-less non-empty record" | The spec says the empty-list choice is "recorded in `decisions.md`", but decisions.md records the opposite: `cut_rounds` "returns an empty set (`set()`) when `heads` is empty". An implementer following that record would return a set for a heading-less record, against the declared `list[int]` return type. The record the spec cites as its authority contradicts the spec. | Opus | in spec | — |

Stage-2 call, 2026-12-01: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6449 commits, 12 rules.

Stage-2 call, 2026-12-01: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1382 files, 6451 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-01

Spec fingerprint: sha256:eefca9642de9710925014d33d78ea63609c58cc7b8365041a8645e4a29f37f14

Spec review commit: a3399e9a6f33e5107f21117dead8d06088743e8c

Opus reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.

Stage-2 call, 2026-12-01: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1382 files, 6452 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1382 files, 6459 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1382 files, 6459 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1382 files, 6459 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1382 files, 6461 commits, 12 rules.

Stage-2 call, 2026-12-02: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6464 commits, 12 rules.

Runner restoration, 2026-12-02: repair · attempt 1 · route codex — lifecycle fields: plans/changes/cut-rounds-no-headings/plan.md, plans/changes/cut-rounds-no-headings/spec.md — unchanged
