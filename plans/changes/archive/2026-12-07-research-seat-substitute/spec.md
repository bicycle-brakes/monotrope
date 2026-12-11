---
title: "Spec — research-seat-substitute"
status: accepted
implementation_status: done
date: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-0ysc
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, research-swarm]
class: bounded
appetite: 4
adr_files: [docs/adr/0020-phase-1-research-swarm.md]
---

# Spec — research-seat-substitute

A required research seat can recover from a model failure through one recorded substitute (bead `coding-harness-0ysc`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- Research dated 2026-11-28 reports that failed finders and required topic seats stop the run without a substitute; its recorded baseline is 2 of 10 v2 runs completed as of 2026-11-25, not independently verified against run records.
- Research records two invalid finder reports stopping runs and a subsequent run completing after a manual model change (orchestrator report, 2026-11-27).
- The existing research-swarm decision forbids run-time swaps; the answered decisions amend that behavior.

## Terms

**Seat:** one required member of a repository or paid-online trio across its finder and topic slots, not a single slot. A swap applies to that seat's remaining slots.

## Acceptance criteria

1. When a required seat first qualifies for substitution, at most one substitute is assigned to that seat across the run and its resumes.
   *Refuted by:* A second substitute is assigned to that seat after a failure or resume.
2. When a required finder times out, fails, or returns an invalid report, an eligible substitute is attempted if time remains.
   *Refuted by:* A failed finder stops without an attempt despite an eligible candidate and time.
3. When a required topic call times out or fails, an eligible substitute is attempted if time remains.
   *Refuted by:* A timed-out required topic ends without an attempt despite an eligible candidate and time.
4. When an unswapped required seat returns an invalid topic report, same-model correction precedes substitution if that correction fails and a candidate and time remain.
    *Refuted by:* A successful correction triggers a swap, or a failed correction with an eligible candidate and time does not.
5. When a substitute returns an invalid topic report, it receives no correction call.
   *Refuted by:* A correction is dispatched to the substitute.
6. While a free online seat fails, it remains best-effort and receives no substitute.
   *Refuted by:* A free seat failure starts a substitute or alone makes the run incomplete.
7. When preparation fills a trio, it probes unheld candidates in pool order until one reachable spare is recorded or the pool is exhausted, preferring a spare distinct from the other trio’s designated spare.
    *Refuted by:* Preparation stops before finding an available reachable spare, or fails to record it.
8. When selecting a substitute, the runner searches the shared admitted pool filtered by the trio’s data class after the failed model, wraps to the head, or starts at the head if the model is outside the pool, and chooses the first eligible probed-reachable candidate.
    *Refuted by:* An earlier eligible candidate is skipped, including across the wrap, or an unprobed candidate is selected.
9. When selecting a substitute, the runner excludes models held by another seat in that trio, assigned to any swap in the run, or recorded failed in the usable resume chain.
    *Refuted by:* A held, assigned or previously failed model is selected.
10. When a pinned or maintainer-chosen required seat qualifies for substitution, the same selection and recorded swap rules apply.
    *Refuted by:* Such a seat is excluded solely because it was pinned or chosen, or its swap is not recorded.
11. When a seat is swapped, its substitute answers all unfinished and unsuccessful slots, including invalid slots, in deterministic topic order without returning to the original model.
    *Refuted by:* An unsuccessful slot is omitted despite time and eligibility, or a remaining slot uses the original model.
12. When a substitute is dispatched, it receives a fresh finder or topic role allowance capped by the run deadline less the judge reserve.
    *Refuted by:* A timeout leaves the substitute with the original's exhausted allowance, or its allowance exceeds the cap.
13. When a finder substitute is scheduled, it runs in the correction batch before the finder barrier.
    *Refuted by:* The finder barrier advances before the substitute finishes.
14. When topic follow-ups are scheduled, the first pass combines same-model corrections for unswapped seats with substitutes for already swapped seats, and the second pass handles swaps triggered by failed corrections, ahead of free slots within the provider cap.
    *Refuted by:* A follow-up pass overlaps another, skips an eligible slot, yields priority to a free slot, or exceeds the provider cap.
15. While a research run executes, its invocation ceiling is 108 + 6N, where N is the number of free online members.
    *Refuted by:* The published ceiling differs or calls exceed it.
16. When a substitute returns a valid report, the run uses it for the original seat's corresponding slot.
    *Refuted by:* A valid substitute report is discarded or credited to a different logical slot.
17. When a substitute fails or no eligible candidate or permitted call time remains, the reason is recorded and the affected required slot remains unsuccessful.
    *Refuted by:* The reason is missing, an ineligible call starts, or the failed slot is reported successful.
18. When a required slot remains unsuccessful, the run remains incomplete.
    *Refuted by:* The run completes despite that failed required slot.
19. When an eligible candidate passes admission and data-terms checks and is assigned, the state store durably records the original seat, replacement and failure reason before the first substitute dispatch, and the research audit records the swap.
    *Refuted by:* A rejected candidate is persisted as a swap, dispatch precedes durability, or a required record field or audit line is missing.
20. When a run resumes from a usable source, its stored substitute result is reused only if it matches the recorded swap and passes existing identity, prompt and validation checks.
    *Refuted by:* A mismatched or invalid result is reused, or a matching valid result is discarded.
21. When a substitute produces claims or judge scores, they use its own endpoint and model identity and link back to the original seat.
    *Refuted by:* The original model receives credit for the substitute's claims or the original seat link is absent.
22. Before each substitute call, admission and valid data terms are checked for the trio’s data class and the prompt passes the leak check.
    *Refuted by:* A call is sent without either check, or after either check rejects it.

23. When admission or data terms reject an unassigned candidate, the refusal and reason are recorded and the next eligible candidate is considered without consuming the seat's swap.
    *Refuted by:* Rejection consumes the swap, lacks a reason, or prevents an eligible next candidate.
24. When a leak check returns BLOCK, the entire run stops with exit 2 without fallback.
    *Refuted by:* Another candidate is tried or the run continues.
25. When a persisted substitute is no longer admitted or its data terms expire, its unfinished affected slots fail without a second swap.
    *Refuted by:* A second substitute is assigned or an inadmissible call is sent.
26. When a usable run resumes, active swaps and failure history are carried into its own durable state and override the fresh selection for unfinished slots.
    *Refuted by:* A chained resume loses a swap or failed-model exclusion, or an unfinished slot returns to the original model.
27. When the resume source is unusable, the run starts with a fresh swap budget and failure history.
    *Refuted by:* An unusable source prevents a fresh swap or excludes a model based on its old failure.
28. When a persisted swap would give two seats of the same trio the same model, the run refuses before dispatch with a named collision message.
    *Refuted by:* A colliding dispatch starts or the refusal omits the collision.

## Non-goals

- Changing finder limits, model terms, provider admission policy or the judge's standard of evidence.
- Substituting free online seats or promising a measured increase in completion rate.

## Protected areas

Model credentials, private customer material and existing admission and leak-check boundaries remain protected.

## Definition of Done

- `make verify` green at the implementation head.
- `docs/adr/0020-phase-1-research-swarm.md` and `docs/WORKFLOW.md` reconciled with the answered decisions in the same pull request; the five answered interview records meet the ADR-edit minimum.
- Protected areas untouched and non-goals unbuilt, as shown by the pull request's file list.
- The pull request closes bead `coding-harness-0ysc`; its last commit carries `Closes-Bead: coding-harness-0ysc`.
- Special runs: none required; later completion rates are observations, not a release gate.

## Open decisions

[DETAIL] Refuse a same-trio identity collision before dispatch: this prevents overwriting reports without silently changing the selected seats (decisions S-29).

[DETAIL] Record the substitute against the original logical seat while attributing claims to the substitute: the link preserves slot accounting and the identity preserves model attribution (decisions Q-5).
