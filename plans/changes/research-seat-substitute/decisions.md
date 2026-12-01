---
title: "Decisions — research-seat-substitute"
category: decisions
status: draft
implementation_status: none
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-12-01
updated: 2026-12-02
supersedes: null
superseded_by: null
bead: coding-harness-0ysc
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: antigravity, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, research-swarm]
---

# Decisions — research-seat-substitute

Phase-1a and round-1 review decisions for `research-seat-substitute` (bead `coding-harness-0ysc`, amends `docs/adr/0020-phase-1-research-swarm.md`).

## Q-1 · Unit of substitution (S-1)

asked: 2026-12-01
answer: "Per seat across the run — maintainer answered on 2026-12-01 (AskUserQuestion): the first qualifying failure of a seat swaps that seat's model for all of its remaining slots in the run, with at most one substitute per seat per run."
answered_by: maintainer
status: answered
context: |
  Topic: whether a research-swarm seat substitute applies to one topic slot or to the whole seat for the remainder of the run (spec-review S-1).
  Intention: catch the measured pattern where one model fails repeatedly across topics without multiplying substitute calls.
  Today: a timed-out or failing seat leaves its slots failed and marks the run incomplete.
  Repository change: scripts/stage2_research_run.py (seat-level swap map across remaining slots) and plans/changes/research-seat-substitute/spec.md.
  Architecture change: amends docs/adr/0020-phase-1-research-swarm.md point 11 to permit one logged substitute swap per seat.

In the context of single models timing out across multiple topics of a research swarm run, facing a choice between per-slot substitution or per-seat substitution for the rest of the run, we decided on per-seat substitution (one substitute per seat per run), to achieve fewer calls while covering repeated failures of one model, accepting that an isolated transient failure on one topic still moves the seat's remaining topics to the substitute — 2026-12-01

## Q-2 · Candidate selection, probing, and pinned seats (S-2, S-3, S-4)

asked: 2026-12-01
answer: "Next free reachable probed model in pool order — maintainer answered on 2026-12-01 (AskUserQuestion): choose the next model in the prepared pool order that no seat in the trio already holds, that was not already assigned to another swap or failed in this run, and that preparation probed reachable; prepare-explore probes one spare per trio for this; pinned seats (such as Haiku) and maintainer-chosen --seats are substituted too (starting from the head of the trio's pool if outside the pool), and the run record logs the swap."
answered_by: maintainer
status: answered
context: |
  Topic: which pool candidate becomes a seat's substitute, how reachability is established without mid-run probing, and whether pinned or maintainer-chosen seats qualify (spec-review S-2, S-3, S-4).
  Intention: keep dispatch deterministic without mid-run probes and prevent seat-id collisions across the trio.
  Today: preparation probes lazily only until seats fill, leaving spares unprobed; ADR 0020 point 11 forbids mid-run swaps and silent replacement of pinned/chosen seats.
  Repository change: scripts/stage2_availability.py (probe one spare per trio in prepare-explore), scripts/stage2_research_run.py (deterministic unheld/unfailed spare selection and logged swap), and docs/adr/0020-phase-1-research-swarm.md.
  Architecture change: amends docs/adr/0020-phase-1-research-swarm.md point 11 so preparation probes one spare per trio and a logged substitute may replace a failed pinned or chosen seat.

In the context of lazy preparation probing that leaves no probed spare and pinned seats that can fail mid-run, facing a choice between skipping pinned seats or probing spares up front for every required seat, we decided that prepare-explore probes one spare per trio and every failed required seat (pinned or chosen included) takes the next unheld, unfailed reachable spare with the swap logged, to achieve deterministic failover without mid-run probing or seat collisions, accepting one extra static probe per trio during preparation — 2026-12-01

## Q-3 · Time budget, scheduling batch, and invocation ceiling (S-5, S-6, S-7)

asked: 2026-12-01
answer: "Fresh role allowance in the correction batch, ceiling 72+6N+S — maintainer answered on 2026-12-01 (AskUserQuestion): the substitute gets a fresh role allowance (topics or finders limit from research-swarm-limits.yaml) bounded by the run deadline minus the judge reserve; it runs in the correction batch (for finders before the finder barrier; for topics ahead of free slots under the per-provider concurrency cap); ADR 0020 point 9 invocation ceiling is amended to 72 + 6N + S where S is the number of seats (at most 6)."
answered_by: maintainer
status: answered
context: |
  Topic: time allowance, scheduling stage, and ADR 0020 invocation ceiling for substitute calls (spec-review S-5, S-6, S-7).
  Intention: ensure a timed-out seat (zero remaining topic allowance) can actually run its substitute while preserving the run deadline and judge reserve.
  Today: corrections inherit only remaining topic allowance, and ADR 0020 point 9 fixes invocation_ceiling at 72 + 6N with no other retry allowed.
  Repository change: scripts/stage2_research_run.py (fresh bounded allowance, correction-batch scheduling, updated invocation_ceiling), docs/adr/0020-phase-1-research-swarm.md point 9, and tests/test_stage2_swarm.py.
  Architecture change: amends docs/adr/0020-phase-1-research-swarm.md point 9 to raise the invocation ceiling to 72 + 6N + S (S <= 6).

In the context of timed-out seats that have zero remaining role allowance and a fixed 72+6N invocation ceiling, facing a choice between reusing exhausted allowance or granting a fresh bounded allowance with an amended ceiling, we decided on a fresh role allowance capped by run deadline minus judge reserve, dispatched in the correction batch with ADR 0020 point 9 amended to 72+6N+S (S <= 6), to achieve working timeout recovery without starving the judge, accepting up to S extra substitute calls in the ceiling — 2026-12-01

## Q-4 · Invalid topic reports and free online seats (S-8, S-9)

asked: 2026-12-01
answer: "Option A — maintainer answered on 2026-12-01 (AskUserQuestion): an invalid topic report first gets today's same-model correction, and triggers a substitute only if that correction also fails (while a timeout or call failure triggers the substitute directly); the substitute itself is never given a correction call; free online seats remain best-effort and are never substituted."
answered_by: maintainer
status: answered
context: |
  Topic: how invalid topic reports interact with same-model correction and whether substitutes or free online seats get retries (spec-review S-8, S-9).
  Intention: avoid wasting a seat's one substitute on a minor JSON formatting error that same-model correction already fixes, and keep call depth bounded.
  Today: invalid topic reports get one same-model correction; free online seats are best-effort.
  Repository change: scripts/stage2_research_run.py (trigger substitute after failed same-model correction or direct timeout/call failure; skip correction on substitute; skip substitution for free online seats).
  Architecture change: amends docs/adr/0020-phase-1-research-swarm.md to keep substitute depth bounded at one un-corrected swap for required seats only.

In the context of invalid topic reports that often self-correct on the same model and best-effort free online seats, facing a choice between immediate swap on invalid reports or same-model correction first with no correction of the substitute, we decided on Option A (same-model correction first, substitute only if that fails, no correction of the substitute, no substitute for free seats), to achieve minimal unnecessary swaps and bounded depth, accepting that a malformed substitute report ends that slot — 2026-12-01

## Q-5 · Resume reuse and claim namespacing (S-10, S-12)

asked: 2026-12-01
answer: "Reuse matching swap entries and namespace under substitute model — maintainer answered on 2026-12-01 (AskUserQuestion): on resume, a stored substitute result is reused when its model matches the recorded swap entry for that seat; the 'one substitute per seat' budget counts across resumed runs of one change; claims and judge scores are namespaced under the substitute's own endpoint/model (research_seat_id) and linked to the original seat in the run record."
answered_by: maintainer
status: answered
context: |
  Topic: how resumed runs reuse stored substitute results and which seat identity namespaces substitute claims and judge scores (spec-review S-10, S-12).
  Intention: prevent resumed runs from discarding valid substitute work or launching a second substitute, and keep per-model attribution truthful.
  Today: resume reuse requires exact match against the new selection's model; claims namespace by research_seat_id(endpoint, model).
  Repository change: scripts/stage2_research_run.py (swap-aware resume reuse, cross-resume one-swap accounting, substitute seat_id namespacing with original-seat link) and docs/adr/0020-phase-1-research-swarm.md point 12.
  Architecture change: amends docs/adr/0020-phase-1-research-swarm.md point 12 for swap-aware resume identity and substitute attribution.

In the context of resumed runs with fresh receipts and per-model judge attribution, facing a choice between discarding substitute results or crediting the failed model versus swap-aware reuse with substitute attribution, we decided on swap-aware reuse across resumes with cross-resume one-swap counting and substitute endpoint/model namespacing linked to the original seat, to achieve idempotent resumes and truthful model attribution, accepting that judge reports show the substitute's seat id — 2026-12-01

## Orchestrator [DETAIL] notes on remaining round-1 rows (2026-12-01, run 2026-12-01-a)

- [DETAIL] **S-11 (dispatch checks before launching a substitute):** Before dispatching any substitute call, the runner runs the leak check over the substitute prompt and verifies that the substitute model is admitted with valid data terms in `model-endpoints.yaml` (using the same admission/expiry guard that preparation uses). If either check rejects the substitute, the substitute call is refused/skipped and recorded as refused with its reason — the model never receives the prompt.
- [DETAIL] **S-13 (interview minimum satisfied):** The SKIP block is replaced by `Q-1..Q-5` above (`status: answered`, `answered_by: maintainer`), paying the 5-record interview minimum for claiming `docs/adr/0020-phase-1-research-swarm.md`.
