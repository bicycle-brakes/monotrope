---
title: "Spec — runner-call-time-limits"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, runner]
class: bounded
adr_files: []
---

# Spec — runner-call-time-limits

Every covered runner model call has a configurable finite time limit, and a timeout is recognizable in its records (bead `coding-harness-yv9i.7`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `5546c4a3a`, the exploration identifies unbounded Codex and work-model calls for the covered verbs, while the existing launch mechanism already stops a process group on timeout. A stopped call is caught as a general call failure and does not have a distinct attempt result; its default timeout message can name the wrong duration (`research.md`, 2026-12-10).

## Terms

**Covered calls:** `run_codex` for draft, implement, repair and review (phase-6 review, language retry and loop-mark), and `run_work_model` for explore, draft, implement and repair. Spec review and Pi review-loop reviewers are separate.

**Effective minutes:** the configured whole-minute limit for the verb, or its default. **Route:** the route label on the call line, or the endpoint name for review calls that have no route label.

## Acceptance criteria

1. When a covered call has no configured limit for its verb, it receives 30 minutes for explore, draft or review and 60 minutes for implement or repair.
   *Refuted by:* a covered call receives no limit or a different default.
2. When a covered call has a configured positive whole-minute limit, it uses that verb's value from the top-level `call_limits` mapping in `model-endpoints.yaml`.
   *Refuted by:* a call ignores its configured value or uses another verb's value.
3. If `call_limits` is absent or a verb key is absent, the runner uses the default for each absent key.
   *Refuted by:* an absent block or key causes refusal or a different limit.
4. If `call_limits` is not a mapping, has a key other than explore, draft, review, implement or repair, or has a value other than a positive integer (excluding booleans), every covered call refuses before its model starts and identifies `call_limits` for a bad block or `call_limits.<key>` for a bad key or value.
   *Refuted by:* a model starts with any invalid entry, or the refusal omits the offending setting.
5. When a covered call reaches its limit, a child remaining in its process group is gone when the call returns within the existing five-second drain bound.
   *Refuted by:* such a child survives or the bounded drain is exceeded.
6. When a covered call times out, the artefact carrying its existing call line gains exactly one separate timeout line directly below it with date, verb, route and effective minutes.
   *Refuted by:* a missing, duplicate, misplaced or incomplete timeout line, or a modified existing call line.
7. When a draft, implement or repair attempt times out, its attempt block separately identifies the outcome as timed out with verb, route and effective minutes.
   *Refuted by:* a missing or ordinary failure outcome or a missing detail in the attempt block.
8. When a covered call times out, its timeout error text names the verb and effective minutes.
   *Refuted by:* the exception text, quoted attempt diagnostic or escaping standard-error diagnostic names a different verb or limit.
9. When a covered attempt times out, its changes are restored and the existing attempt chain continues as for a failed call, subject to existing safety refusals.
   *Refuted by:* retained attempt changes or a skipped available retry without a safety refusal.
10. When a covered call times out, the runner does not classify it as rate-limited.
    *Refuted by:* rate-limit handling accepts the timeout.
11. When a covered verb makes multiple calls, each call receives its own full limit.
    *Refuted by:* a later call inherits elapsed time from an earlier call.
12. When spec review runs, it retains its separate configured limit.
    *Refuted by:* a covered-verb setting changes the spec-review limit.

## Non-goals

Research swarm seats and research capture, a whole-job limit, the supervisor's 90-minute job cap and 20-minute turn, the future unified configuration, and implementing route-limit support are separate work.

## Protected areas

The existing spec-review and research-swarm limit policies remain unchanged. `model-endpoints.yaml` is held: the orchestrator adds the five defaults before the implementation attempt; the attempt uses test fixtures and does not edit it.

## Definition of Done

- `make verify` green.
- `model-endpoints.yaml` moves with the code; no ADR changes.
- Protected areas and non-goals are respected, shown by the pull request's file list.
- The pull request closes `coding-harness-yv9i.7` and its last commit carries `Closes-Bead: coding-harness-yv9i.7`.
- Special runs: none.

## Open decisions

[DETAIL] `run_work_model` receives a required verb from each caller; this makes the applicable limit explicit. Spec review retains its independent limit.

[DETAIL] The fixed call-line grammar and `## Time used` grammar remain unchanged; failed calls receive no elapsed-time entry, preserving existing readers. The separate timeout line and, for chained verbs, attempt block make both records independently checkable.
