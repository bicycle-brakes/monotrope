---
title: "Spec — implement-stop-report"
status: draft
implementation_status: none
date: 2026-12-09
last_reviewed: 2026-12-09
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-b46l
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, stage-2]
class: bounded
appetite: 3
adr_files: []
---

# Spec — implement-stop-report

An implement attempt that stops without work makes its reason available and ends the run distinctly (bead coding-harness-b46l). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- On 2026-12-09, research found that `implement` discards the model's answer, while repair saves a protected answer; no-work diagnostics therefore omit the model's reason (`research.md`, Runner exploration).
- The incidents recorded on 2026-12-07 through 2026-12-09 required manual investigation or another attempt because a stop report was not available (`research.md`, Topic and Pointer).

## Terms

**Complete stop report:** an answer containing the four ordered labels `expected:`, `found:`, `relevant:` and `proposal:`, each with nonblank content; content may span lines. These are the fields requested by the implementation prompt.

## Acceptance criteria

1. When a completed implement attempt leaves no model work, its complete answer is saved as protected evidence in the same worktree Git directory used for repair answers.
   *Refuted by:* the answer is absent, truncated, unprotected, or saved elsewhere.
2. When that evidence is saved, the runner prints its location to the caller.
   *Refuted by:* the caller receives no usable evidence location.
3. When a completed implement attempt leaves no model work and returns a complete stop report, the findings quote the report's four fields with their content in protected form.
   *Refuted by:* a field is missing from the quotation, its content is altered beyond protection, or a secret appears in it.
4. When a completed implement attempt leaves no model work and returns a complete stop report, the run ends as stopped with an exit code distinct from success, failure and refusal.
   *Refuted by:* it reports ordinary failure or success, or shares one of those exit codes.
5. When an implement run ends as stopped, it starts no further model attempt and creates no acceptance checkpoint.
   *Refuted by:* another route starts or a checkpoint accepts the stopped attempt.
6. When an implement call fails, even if its partial output resembles a complete stop report, it remains a failed call rather than a stopped run.
   *Refuted by:* partial output produces the stopped outcome.
7. When a completed implement attempt leaves no model work without a complete stop report, the existing no-work failure and retry behavior applies.
   *Refuted by:* an incomplete or unrelated answer ends the run as stopped.
8. When a completed implement attempt leaves model work, a stop-report-shaped answer alone does not classify it as stopped.
   *Refuted by:* a report overrides the existing work and verification verdict.
9. If evidence cannot be protected or saved, the run fails without an acceptance checkpoint or a further model attempt.
   *Refuted by:* it claims a stop was recorded, accepts work, or retries after the evidence failure.

## Non-goals

- Judging whether the model's reason is correct, resuming automatically, or changing the implement prompt.
- Changing repair outcomes or resolving the separate issue of a verified tree rejected as no work.

## Protected areas

The model registry, prompts and other maintainer-held paths are outside this change; no policy or model routing change is needed.

## Definition of Done

- `make verify` green; spec, plan, runner and tests move together in the pull request.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes the stop-report bead `coding-harness-b46l`; its last commit carries `Closes-Bead: coding-harness-b46l`.
- Special runs: none.

## Open decisions

[DETAIL] Recognize the prompt's four ordered, nonempty fields even when their content spans lines: this allows the longer report already requested by the prompt without treating an incomplete answer as a stop.

[DETAIL] The implementation appetite is three hours including repairs; it is a reversible stop limit for this bounded change.
