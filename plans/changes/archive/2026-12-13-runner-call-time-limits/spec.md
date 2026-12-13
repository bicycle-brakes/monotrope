---
title: "Spec — runner-call-time-limits"
status: accepted
implementation_status: done
date: 2026-12-10
last_reviewed: 2026-12-13
updated: 2026-12-13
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
2. When a covered call has a configured whole-minute limit from 1 through 1440, it uses that verb's value from the top-level `call_limits` mapping in `model-endpoints.yaml`.
   *Refuted by:* a call ignores its configured value or uses another verb's value.
3. If `call_limits` or a verb key is absent or null, the runner uses the default for each absent or null key.
   *Refuted by:* an absent or null block or key causes refusal or a different limit.
4. If a non-null `call_limits` is not a mapping, has a key other than explore, draft, review, implement or repair, or has a non-null value other than an integer from 1 through 1440 (excluding booleans), every covered call refuses before writing its call line or starting its model and identifies `call_limits` for a bad block or `call_limits.<key>` for a bad key or value.
   *Refuted by:* a call line is written or a model starts with any invalid entry, or the refusal omits the offending setting.
5. When a covered call reaches its limit, a child remaining in its process group is gone when the call returns within the existing five-second drain bound.
   *Refuted by:* such a child survives or the bounded drain is exceeded.
6. When a covered call times out, the artefact carrying its existing call line gains exactly one separate line beginning `Stage-2 timeout, <date>: ` as the runner’s next record after that call line, with the call-line label, route and effective minutes, except when implement or repair recovery refuses its safety preflight before any write.
   *Refuted by:* a missing (except on that refusal), duplicate, out-of-order or incomplete timeout line, a line beginning `Stage-2 call`, a modified existing call line, or a timeout line written before the implement or repair recovery safety check.
7. When a draft attempt times out and takes the ordinary failed-call path, its attempt block separately identifies the outcome as timed out with verb, route and effective minutes.
   *Refuted by:* a missing or ordinary failure outcome or a missing detail in the attempt block.
8. When a covered call times out, its timeout error text names the verb and effective minutes, except where the existing draft credential or moved-HEAD safety stop replaces that diagnostic.
   *Refuted by:* the exception text, quoted attempt diagnostic or escaping standard-error diagnostic omits or names a different verb or limit.
9. When a covered call times out, the runner follows the existing failed-call path for that verb: draft restores its eligible changes and proceeds to the next route, implement and repair restore their eligible changes and stop with restart advice, explore and the initial review and loop-mark calls fail as before, and a language retry retains the first verdict with its notice.
   *Refuted by:* a retained change that the failed-call path restores, draft skipping an available route without a safety refusal, implement or repair continuing to another route, explore or an initial review or loop-mark call following a different failure path, or a language retry losing the first verdict or its notice.
10. When a covered verb makes multiple calls, each call receives its own full limit.
    *Refuted by:* a later call inherits elapsed time from an earlier call.
11. When spec review runs, it retains its separate configured limit without reading or validating `call_limits`.
    *Refuted by:* the covered-verb configuration changes its limit or an invalid `call_limits` prevents spec review.
12. When a review call times out and only review audit records differ from the committed findings, the same review and a subsequent review accept its timeout line as an audit record.
    *Refuted by:* the same review or a subsequent review refuses solely because of the timeout line.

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

[DETAIL] The fixed call-line grammar and `## Time used` grammar remain unchanged; failed calls receive no elapsed-time entry. The review audit reader accepts the new timeout line so a later review can run. Only draft has an attempt block for a failed call; implement and repair use the timeout line and raised diagnostic.

[DETAIL] 2a-11: reading B. Criterion 7 applies to a draft attempt whose failed call takes the ordinary failed-call path. The two safety stops of a draft attempt — the credential refusal of a GLM attempt and the stop after a call that moved HEAD — keep today's path and text, as criterion 9 already excepts a safety refusal; neither writes an attempt block.

[DETAIL] 2a-12: reading B. A timed-out language retry keeps today's path: the first verdict is recorded with its notice. The widened `review_audit_only` acceptance of the timeout line applies to the same run's tree check after the reviewer call as well as to a later review, so the run's own check does not end it.

[DETAIL] 2a-13: reading A. The timeout line repeats the label of the call line above it — `review (language retry)`, `review (loop marks)` — while the limit, the effective minutes and the verb criterion 8 names are review's.

[DETAIL] 2a-14: a configured value above 1440 minutes (one day) is refused by name like any other invalid value, before the call line is written. The limit stays far below the range in which the process wait raises an error of its own.

[DETAIL] 2a-15: criterion 8 is also refuted by a raised text that names no verb or no limit at all, not only by one that names a different verb or limit.

[DETAIL] 2a-16: reading A. A timed-out call takes exactly the failed-call path its verb and route take today; criterion 9's "restart advice" holds only where that path gives it today (implement on a normal route). A repair call and a `--stage2-off` implement call stop with today's message and no advice; the timeout adds the limit to the text (criterion 8), not new advice.

[DETAIL] 2a-17: reading A, for every verb. The moved-HEAD stop and the HEAD-unreadable stops of draft, implement and repair keep today's path and text — no restore beyond what they do today, no advice, draft's remaining routes skipped as today. Criterion 8's exception for the moved-HEAD safety stop covers them all, and criterion 9 does not apply to them because they are safety refusals, as [DETAIL] 2a-11 already settled for draft.

[DETAIL] 2a-18: reading B. A refusal under criterion 4 names every offending entry, sorted by key (`call_limits` alone when the block itself is bad); a refusal that names only some of them meets the refutation.
