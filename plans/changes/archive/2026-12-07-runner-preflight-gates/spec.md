---
title: "Spec — runner-preflight-gates"
status: accepted
implementation_status: done
date: 2026-11-23
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.3
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, stage-2, verification]
class: bounded
adr_files: []
---

# Spec — runner-preflight-gates

Before a draft, implementation or repair model starts, document gates check the starting tree so a fault the attempt cannot fix does not consume model calls (bead `coding-harness-yv9i.3`). Research: `research.md`. Decision: `decisions.md`.

## Problem

On 2026-11-23 a stale document date in an orchestrator's edit caused a draft to spend three attempts on a starting-tree fault outside the draft's writable scope (`decisions.md`, Q-1). At commit `90ce2ed4`, research identifies document checks after attempts, alongside existing per-call admission and leak checks; those checks do not prevent that waste (`research.md`, Runner exploration).

## Terms

**Writable scope:** draft may retain paths under its change folder except `decisions.md`, and its permitted new ADR; implement may fix paths except any change's `decisions.md` and `research.md`, the ADR answers, and held documents outside its change folder; repair uses one frozen scope of its taken, runner-eligible rows, for the entry check and the checkpoint alike, and the entry check leaves out any change's `decisions.md` and `research.md` and the ADR answers. Derived files the runner refreshes itself, including `plans/INDEX.md`, are fixable by the runner; their faults are reported on standard error only. Held paths remain held.

## Acceptance criteria

1. When a draft, implement or model-backed repair invocation starts, the locally runnable verify document gates selected by the existing selector and admitted by `ci_gates.declared_cheap` run to completion once on the entry tree before runner writes or model calls, with one `preflight:` line identifying the entry check.
   *Refuted by:* A selected gate is skipped, a hosted-only gate runs, or a retry prints a second `preflight:` line in the same invocation.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-3`.
2. When a blocking gate identifies a fault outside the writable scope and outside the runner's derived-file fixes, the invocation refuses before any model or fallback call.
   *Refuted by:* A gate naming stale `decisions.md` permits a model call, stale `research.md` permits an implement or repair call, or a missing ADR answer permits an implement or repair call for a feature.
   *Basis:* `decisions.md#Q-2`.
3. When a blocking gate identifies only fixable faults, the invocation proceeds to ordinary model-call admission and reports the red gate and failing files on standard error and in the attempt prompt.
   *Refuted by:* A stale `research.md` blocks draft, a stale `plan.md` blocks implement, a criterion-ledger fault naming the draft's `plan.md` blocks draft, or an in-scope fault is omitted from either report.
   *Basis:* `decisions.md#Q-2`.
4. When a blocking gate reports a fix command for a refusing fault, the refusal shows that command to the operator.
   *Refuted by:* A stale document date causes refusal without `python3 scripts/check_frontmatter_current.py --stamp`.
   *Basis:* `decisions.md#Q-1`.
5. When gate selection is empty or invalid, or a blocking gate cannot complete, the invocation refuses before any model call and identifies the failure.
   *Refuted by:* An empty selection, unavailable interpreter, launch failure or timeout permits a model call.
   *Basis:* `decisions.md#Q-1`.
6. When all blocking starting-tree document gates pass, the existing route proceeds to its ordinary model-call admission.
   *Refuted by:* A green starting tree stops a valid draft, implement or repair before its normal call.
   *Basis:* `decisions.md#Q-1`.
7. While the starting-tree check runs, it does not create, modify or delete tracked files or draft artifacts, or automatically apply a fix.
   *Refuted by:* The check changes a tracked file, creates a draft artifact, or stamps a document before the model call.
   *Basis:* `decisions.md#Q-1`.
8. When a nonblocking document gate reports a finding, the starting-tree check preserves its report-only enforcement.
   *Refuted by:* A report-only gate prevents a model call solely because it reports a finding.
   *Basis:* `decisions.md#Q-1`.
9. When a repair has only hand-assigned rows and makes no model call, it skips the starting-tree check.
   *Refuted by:* The entry check runs for a hand-only repair.
   *Basis:* `decisions.md#Q-3`.

## Non-goals

Changing gate definitions or enforcement, automatically fixing documents, checking availability receipts, changing model routing, replacing per-call leak checks or post-attempt verification, and running full `make verify` as the preflight are outside this change.

## Protected areas

The gate registry and endpoint declarations remain unchanged: the existing registry is the source of the checks. Runner-held paths remain under the existing ownership rules.

## Definition of Done

- `make verify` green; the targeted regressions exercise all three verbs without live model calls.
- Documents moved with code: this spec, `plan.md` and `findings.md`; no ADR is changed.
- The pull request's file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes bead `coding-harness-yv9i.3` and its last commit carries `Closes-Bead: coding-harness-yv9i.3`.
- Special runs: none.

## Open decisions

[DETAIL] Use the existing locally runnable document selector intersected with cheap gates, including report-only gates, to preserve the established selection. Incidental ignored caches are allowed because existing checks create them. The existing draft ADR-answer tolerance remains because only the maintainer supplies that answer. Read failing paths from each gate's own output; when its failing paths cannot be read, treat that gate as fixable and report it, rather than refuse on a guess. Run all selected gates before classifying any failures, so an earlier fixable fault cannot hide a later blocking fault. The ADR-answer tolerance applies only to draft; implement and model-backed repair refuse a named missing ADR answer outside their scope. The entry check runs before runner writes, after read-only classification of a hand-only repair; retries do not repeat it (Q-3). An empty selection refuses, matching the existing hand-off check.

[DETAIL] All selected gates share one deadline of the runner's tool limit plus 60 seconds; a blocking gate it leaves unfinished refuses the invocation by name (AC 5), and an unfinished report-only gate is noted. A blocking gate that reports it could not measure is reported on standard error and never handed to the attempt as a fault to fix; the start follows the unreadable-paths rule above, so it refuses only where the output names a file outside the writable scope. The check runs after the cheaper refusals (pre-existing changes, the secret read and a leak check over the tree and history), so a run those refuse starts no gate; every call keeps its own leak check of its exact prompt.
