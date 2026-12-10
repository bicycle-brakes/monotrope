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

## Acceptance criteria

1. When a covered call starts without a configured limit for its verb, its limit is 30 minutes for explore, draft and review and 60 minutes for implement and repair.
   *Refuted by:* a covered call receives no limit or a different default.
2. When a positive finite number of minutes is configured for a covered verb, each covered call of that verb uses that limit.
   *Refuted by:* a call uses the default or another verb's value.
3. If a configured covered-verb limit is not a positive finite number, the runner refuses it by name before starting the model.
   *Refuted by:* zero, a negative number, a boolean, a non-number or a non-finite value starts a model or is not named in the refusal.
4. When a covered model call reaches its limit, its process group is stopped using the existing bounded cleanup.
   *Refuted by:* a surviving child process or a cleanup that does not return within the existing drain bound.
5. When a covered call times out, the phase artefact records it as timed out with the verb, route and effective minutes.
   *Refuted by:* an ordinary failure record, a missing timeout record or missing identifying information.
6. When a covered attempt times out, its attempt record identifies the timeout with the verb, route and effective minutes.
   *Refuted by:* an attempt record that calls it only a failure or omits any of those details.
7. When a covered call times out, the diagnostic names the verb and the actual limit in minutes.
   *Refuted by:* a diagnostic naming another verb or duration, including the unrelated 45-minute reviewer default.
8. When a covered attempt times out, its changes are restored and the existing attempt chain continues as for a failed call, subject to the existing safety refusals.
   *Refuted by:* retained attempt changes or a skipped available retry without a safety refusal.
9. When a covered call times out, the runner does not classify it as rate-limited.
   *Refuted by:* the rate-limit handling path accepts the timeout.
10. When a covered verb makes multiple calls, each call receives its own full limit.
    *Refuted by:* a later call inherits elapsed time from an earlier call.
11. When a route has its own declared limit, that limit takes precedence over the per-verb fallback once route limits are available.
    *Refuted by:* the per-verb value overrides the route's limit.
12. When spec review runs, it retains its separate configured limit.
    *Refuted by:* a covered-verb setting changes the spec-review limit.

## Non-goals

Research swarm seats and research capture, a whole-job limit, the supervisor's 90-minute job cap and 20-minute turn, the future unified configuration, and implementing route-limit support are separate work.

## Protected areas

The existing spec-review and research-swarm limit policies remain unchanged. The model endpoint configuration is held for the orchestrator's edit.

## Definition of Done

- `make verify` green.
- `model-endpoints.yaml` moves with the code; no ADR changes.
- Protected areas and non-goals are respected, shown by the pull request's file list.
- The pull request closes `coding-harness-yv9i.7` and its last commit carries `Closes-Bead: coding-harness-yv9i.7`.
- Special runs: none.

## Open decisions

[DETAIL] The attempt record is the runner-owned attempt diagnostic in the phase artefact; it carries a distinct timeout outcome. The fixed elapsed-time grammar remains unchanged because it records accepted or rejected completed work, while a failed model call currently has no elapsed-time entry. This preserves existing readers while making a timeout identifiable in its own attempt record.
