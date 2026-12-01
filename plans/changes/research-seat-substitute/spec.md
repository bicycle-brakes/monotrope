---
title: "Spec — research-seat-substitute"
status: draft
implementation_status: none
date: 2026-11-28
last_reviewed: 2026-12-02
updated: 2026-12-02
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
4. When a required topic report is invalid, the existing same-model correction precedes substitution, which occurs only if that correction fails and a candidate and time remain.
   *Refuted by:* A corrected report triggers a swap, or a failed correction with an eligible candidate and time does not.
5. When a substitute returns an invalid topic report, it receives no correction call.
   *Refuted by:* A correction is dispatched to the substitute.
6. While a free online seat fails, it remains best-effort and receives no substitute.
   *Refuted by:* A free seat failure starts a substitute or alone makes the run incomplete.
7. When preparation selects seats, it probes one spare per trio for reachability.
   *Refuted by:* An available spare is left unprobed after selection.
8. When a substitute is selected, it is the next prepared, reachable, admitted candidate in the failed seat's trio pool after the failed model, or from the pool head when that model is outside the pool.
   *Refuted by:* Selection skips an earlier eligible candidate, crosses trios, or selects an unprobed or unreachable candidate.
9. When a substitute is selected, it is neither held by another seat in that trio nor already assigned to a swap nor previously failed in the run.
   *Refuted by:* A held, assigned, or previously failed model is selected.
10. When a pinned or maintainer-chosen required seat qualifies for substitution, the same selection and recorded swap rules apply.
    *Refuted by:* Such a seat is excluded solely because it was pinned or chosen, or its swap is not recorded.
11. When a seat is swapped, the substitute takes that seat's remaining slots in the run.
    *Refuted by:* A remaining slot is assigned to the original model after the swap.
12. When a substitute is dispatched, it receives a fresh finder or topic role allowance capped by the run deadline less the judge reserve.
    *Refuted by:* A timeout leaves the substitute with the original's exhausted allowance, or its allowance exceeds the cap.
13. When a finder substitute is scheduled, it runs in the correction batch before the finder barrier.
    *Refuted by:* The finder barrier advances before the substitute finishes.
14. When topic substitutes are scheduled, they run in the correction batch ahead of free slots within the per-provider concurrency cap.
    *Refuted by:* A queued free slot takes priority over a substitute, or the provider cap is exceeded.
15. While a research run is executed, its invocation ceiling is `72 + 6N + S`, where N is the number of free online members and S the number of required seats, at most six.
    *Refuted by:* The published ceiling differs or calls exceed it.
16. When a substitute returns a valid report, the run uses it for the original seat's corresponding slot.
    *Refuted by:* A valid substitute report is discarded or credited to a different logical slot.
17. When a substitute fails or no eligible candidate or permitted call time remains, the reason is recorded and the affected required slot remains unsuccessful.
    *Refuted by:* The reason is missing, an ineligible call starts, or the failed slot is reported successful.
18. When a required slot remains unsuccessful, the run remains incomplete.
    *Refuted by:* The run completes despite that failed required slot.
19. When a swap is assigned, the research state store durably records the original seat, replacement model and failure reason before the first substitute call is dispatched.
    *Refuted by:* A substitute call starts before the record is durable, or the record lacks any of those fields.
20. When a run resumes, a stored substitute result is reused only if it matches the recorded seat swap and passes the existing identity, prompt and validation checks.
    *Refuted by:* A mismatched or invalid result is reused, or a matching valid result is discarded.
21. When a substitute produces claims or judge scores, they use its own endpoint and model identity and link back to the original seat.
    *Refuted by:* The original model receives credit for the substitute's claims or the original seat link is absent.
22. Before each substitute call, admission and valid data terms are checked for the framework data class and the prompt passes the leak check.
    *Refuted by:* A call is sent without either check, or after either check rejects it.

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

[DETAIL] Record the substitute against the original logical seat while attributing claims to the substitute: the link preserves slot accounting and the identity preserves model attribution (decisions Q-5).
