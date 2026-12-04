---
title: "Findings — implement-without-zai"
category: findings
status: draft
implementation_status: none
date: 2026-12-04
created: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-364q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — implement-without-zai

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1404 files, 6623 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/implement-without-zai/plan.md` +49 -0
> - `plans/changes/implement-without-zai/spec.md` +69 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 45 characters left out …]
> - `plan.md` does not open with the plan card (For you:, Done when:, Appetite:, Not now:, Pre-mortem:)
> ```

Stage-2 call, 2026-12-04: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1407 files, 6624 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6625 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:f6175c5070605290b0c749f19ee8e26f81b1feb218d645dfbbe092252b905e11

Spec review commit: 2848c4bdeaefbff0940403ffc5a2e454250e4307

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("fails a retryable call or post-run check") | No implement call is retryable today: `run_attempts` restores the tree and stops when a call fails, and docs/WORKFLOW.md §4 says a failed model process "stops instead of silently changing route". Reading A: a failed Sonnet call, such as an exhausted Claude quota or a timeout, now moves on to Codex. The spec does not say which failures count as retryable. Reading B: the existing stop stays and only a failed post-run check reaches Codex, so an exhausted Claude quota ends implement with exit 1. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC2 and AC6; Non-goals | Both new fallback authors are also the reviewers of that work. Opus 5.5 would draft the spec that Opus 5.5 reviews in 2a, although ADR 0016 and docs/WORKFLOW.md §4 say no model reviews its own draft. Codex would implement the change that Codex reviews in phase 6, and ADR 0017 accepts the same model only for repairs. Reading A: the reviewers stay and a fresh context is enough. Reading B: a fallback-authored artefact goes to a different reviewer, which needs routing the spec does not mention. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC8; Definition of Done, second bullet; Protected areas | "The route documentation" has two readings. Reading A: only the eight files in the Definition of Done. README.md:246-251 then still says Z.ai explores small changes and implements. Reading B: every current route statement. The `glm-coding-plan` remark (model-endpoints.yaml:144-157) also assigns explore, implement and the draft fallback to Z.ai, but the spec protects that file, so AC8 cannot be met. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("existing … leak checks … and applicable post-run checks"); AC3 | Today normal implement and the last draft attempt scan changed files for the `GLM_KEY` value after the call. `run_attempts` and `draft` skip that scan when no key was read. Reading A: the scan goes away with the Z.ai route, as in `repair`, and AC7 taken literally is refuted. Reading B: the key is still read when present, only for the scan, and its absence does not block. The two build different code. "Applicable" does not say which checks a test must hold. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC2; Open decisions | The spec does not say what a Codex implement attempt may do; research.md ("What is unclear about it") left this for the spec to settle. `run_codex` gives a writing call a shell in the `workspace-write` sandbox, while `implementation_prompt` and prompts/04-implement.md tell the implementer it cannot run commands. The builder must choose between a file-only instruction and repair's rule (may run tests and `make verify`, never commit). Only the effort is decided. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md, AC6; Non-goals, third bullet; Protected areas | ADR 0016 is accepted and in force. Its decision 4 names `glm-5.3` as the last draft attempt, and it rejected an Opus fallback because that spends Claude tokens exactly when Codex fails. AC6 reverses this, while the spec treats ADRs as historical and out of scope. It does not say whether a new or amending ADR records the reversal, so the builder must either invent that or leave an accepted decision contradicting the code. | Opus | in spec | — |
| S-7 | MINOR | SPEC | base | spec.md, AC1, AC4, AC5 and AC7 ("attempt records") | The spec names no route labels or retry reason, and does not say where AC4's reason is recorded. In `run_attempts` the label `stage-1` writes a "Stage-1 route … reason" block into plan.md. If the normal first Sonnet attempt reuses that label, every normal run records "reason: None" as a Stage-1 override. The same choice is open for normal Haiku exploration against `--stage2-off`. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6626 commits, 12 rules.
