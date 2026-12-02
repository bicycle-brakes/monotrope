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

## Orchestrator [DETAIL] decisions on spec review round 2 (2026-12-02, run 2026-12-01-a)

- [DETAIL] **S-14 (swapped seat never returns to original model):** Reading (b) — once a seat swaps to its substitute (e.g. after a timeout or call failure on one slot), every other unsuccessful or invalid slot of that same seat goes straight to the substitute without running a same-model correction on the failed original model.
- [DETAIL] **S-15 ("remaining slots" and exact `72 + 6N + S` math):** Reading (a) — in the topic stage, "remaining slots" means every slot of the swapped seat that ended unsuccessful (timed out, call failed, or invalid after same-model correction); the seat's one chosen substitute re-answers each of those slots (processed in deterministic topic-number order). Because only the single triggering invalid-report slot per seat can ever spend `initial + same-model correction + substitute` (+1 above 2), while every other failed slot of that seat skips same-model correction (S-14b) and substitutes themselves receive no correction (Q-4 / S-17a), `72 + 6N + S` (`S <= 6`, number of required seats) is an exact upper bound for the entire run.
- [DETAIL] **S-16 (non-overlapping topic follow-up passes):** Reading (a) — `dispatch` keeps a fixed slot list (no mid-batch mutation). After the initial topic batch, run at most two non-overlapping follow-up passes: (1) the correction pass (same-model corrections for unswapped seats' invalid reports + substitute calls for seats already swapped by timeout/call failure), then (2) a substitute follow-up pass for any seat whose swap was triggered by a failed same-model correction in pass 1 (and any remaining unsuccessful slots of that seat).
- [DETAIL] **S-17 (no corrections on a substitute model):** Reading (a) — Q-4's rule ("the substitute itself is never corrected") applies to every slot answered by a substitute model, including topic slots of a seat swapped at the finder stage (preserving the exact `72 + 6N + S` ceiling).
- [DETAIL] **S-18 (lazy spare probing until one reachable spare per trio):** Reading (b) — during `prepare-explore`, after filling a trio's seats, continue probing unheld candidates from that trio's eligible pool in pool order until **one reachable spare** is recorded for that trio (or the pool is exhausted). That probed spare is recorded in the receipt.
- [DETAIL] **S-19 (trio pool, spare ownership, and swap exclusivity):** Reading (a) with designated per-trio spares — "trio pool" is the admitted pool filtered by that trio's data class (`framework` for repository trio, `public-web` for paid-online trio). `prepare-explore` designates one distinct reachable spare per trio where possible (preferring a candidate not already designated for the other trio). Criterion 9's "already assigned to a swap" is run-wide (no model is assigned to two swaps in the same run), and a candidate held by another seat of the same trio is excluded.
- [DETAIL] **S-20 (wrap-around candidate search):** Reading (b) — candidate search starts after the failed model's position in pool order and wraps around to index 0 (or starts at index 0 for a pinned/non-pool model), selecting the first eligible probed-reachable candidate.
- [DETAIL] **S-21 (resume honors persisted swap):** Reading (a) — on resume, a persisted swap record in the state store overrides the fresh receipt's model for that seat on all unfinished slots, and any model recorded as failed in an earlier run of the same change's state store counts as previously failed under criterion 9. If the persisted substitute model is no longer admitted, the unfinished slots fail without assigning a second substitute.
- [DETAIL] **S-22 (durable swap store and write timing):** Persist each swap record into the change's research state store (`scripts/stage2_research_store.py`, alongside the durable slot records) **immediately when the swap is assigned**, before dispatching the first substitute call, and also emit the swap audit line in `research.md`.
- [DETAIL] **S-23 (data class per trio):** Reading (b) — at substitute dispatch, check admission and data-terms validity against **that trio's own data class** (`framework` for repository trio, `public-web` for paid-online trio), matching `_Selection.fill`.
- [DETAIL] **S-24 (dispatch rejection vs leak-check BLOCK):** Reading (b) for admission/terms rejection, hard stop for leak-check `BLOCK` — if the leak check returns `BLOCK`, stop the whole run immediately with exit 2 without fallback (ADR 0007). If the substitute's admission/data-terms check rejects a candidate, record that candidate as refused/ineligible with its reason without consuming the seat's one swap, and try the next eligible probed-reachable candidate (or leave the slot unsuccessful if none remains).

## Q-6 · Ambiguity S-25

asked: 2026-12-02
answer: "Raise ADR 0020 point 9 ceiling to 72 + 6N + 36 (= 108 + 6N) — maintainer answered on 2026-12-02 (AskUserQuestion): raise the invocation ceiling cleanly to 72 + 6N + 36 (covering up to 3 finder substitutes and 33 required topic substitutes) so every unsuccessful slot of a swapped seat is re-answered in the follow-up batch without hitting a premature cap."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 3 row S-25 of research-seat-substitute — invocation ceiling when multiple invalid topic reports of a seat all fail same-model correction in pass 1.
  Intention: allow a swapped seat's substitute to re-answer every unsuccessful slot of that seat without violating the ADR 0020 invocation ceiling.
  Today: ADR 0020 point 9 sets invocation_ceiling at 72 + 6N; Q-3 proposed 72 + 6N + S (S <= 6), which is exceeded if multiple slots of one seat fail same-model correction before swapping.
  Repository change: scripts/stage2_research_run.py (invocation_ceiling = 108 + 6N) and docs/adr/0020-phase-1-research-swarm.md point 9.
  Architecture change: amends docs/adr/0020-phase-1-research-swarm.md point 9 to 72 + 6N + 36 (= 108 + 6N).

In the context of parallel topic correction batches where multiple invalid reports of one seat can all fail correction before the seat swaps, facing a choice between dropping remaining substitute calls at 72+6N+S or raising the ceiling to cover all 36 required slots, we decided to raise ADR 0020 point 9 to 72 + 6N + 36 (= 108 + 6N), to achieve complete slot recovery for swapped seats without mid-batch serialization, accepting a higher worst-case call ceiling — 2026-12-02

## Q-7 · Ambiguity S-27

asked: 2026-12-02
answer: "Reading (b) — maintainer answered on 2026-12-02 (AskUserQuestion): check admission and data terms BEFORE assigning and persisting a swap so a rejected candidate never consumes the seat's swap or lands in the store; if an already-persisted substitute expires later mid-run, that slot fails without assigning a second substitute."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 3 row S-27 of research-seat-substitute — ordering of admission/terms check vs swap assignment and durable persistence.
  Intention: prevent an inadmissible candidate from burning a seat's one swap or poisoning a resumed run's state store.
  Today: no swap persistence or substitute dispatch check exists.
  Repository change: scripts/stage2_research_run.py and scripts/stage2_research_store.py check admission/terms before persisting the swap.
  Architecture change: none beyond ADR 0020 point 11 amendment.

In the context of durable swap records checked for admission before dispatch, facing a choice between persisting before checking or checking before persisting, we decided on Reading (b) (check admission/terms before assigning and persisting; later mid-run expiry of a persisted substitute fails that slot without a second swap), to achieve a clean state store and preserve the one-swap limit, accepting that a mid-run terms expiry leaves remaining slots of that seat failed — 2026-12-02

## Q-8 · Ambiguity S-28

asked: 2026-12-02
answer: "Carry swaps across chained resumes and reset on unusable resume_source (Reading b) — maintainer answered on 2026-12-02 (AskUserQuestion): when run B resumes run A, B copies A's active swap records into B's own store so a subsequent run C still honors them; if resume_source is unusable (worktree changed), treat it as a fresh run with a fresh swap budget."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 3 row S-28 of research-seat-substitute — swap persistence across chained resumes (A -> B -> C) and runs with an unusable resume_source.
  Intention: keep one-substitute accounting intact across multi-abort resumes while not locking an unrelated fresh run after worktree changes.
  Today: resume_source reads only the latest stored run and reuses nothing when its binding changed.
  Repository change: scripts/stage2_research_store.py and scripts/stage2_research_run.py carry active swaps forward into each resumed run's store and start fresh when resume_source is unusable.
  Architecture change: amends docs/adr/0020-phase-1-research-swarm.md point 12 for chained swap propagation.

In the context of multi-abort research runs where resume_source reads only the latest run, facing a choice between dropping swaps after the second abort or carrying swaps even across invalidated worktrees, we decided to propagate active swaps into each resumed run's store and start fresh when resume_source is unusable, to achieve reliable cross-resume one-swap enforcement without locking modified worktrees, accepting that a worktree edit resets swap history — 2026-12-02

## Q-9 · Ambiguity S-30

asked: 2026-12-02
answer: "Reading (a) — maintainer answered on 2026-12-02 (AskUserQuestion): any probed-reachable, admitted model in the trio's data-class-filtered pool that is not held by another seat of the same trio and not already assigned to a swap run-wide is eligible; preparation still probes one designated spare per trio."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 3 row S-30 of research-seat-substitute — candidate pool for a seat swap (all probed-reachable filtered pool models vs designated spare only).
  Intention: preserve wrap-around selection across all probed-reachable models of the trio's data class while preventing seat-id collisions.
  Today: preparation shares a single pool filtered by data class per trio.
  Repository change: scripts/stage2_availability.py probes one designated spare per trio; scripts/stage2_research_run.py selects from all probed-reachable admitted models in the trio's data-class pool not held in that trio and not already swapped run-wide.
  Architecture change: none beyond ADR 0020 point 11 amendment.

In the context of a shared pool filtered by data class where preparation probes seats and one spare per trio, facing a choice between restricting swaps to the one designated spare or allowing any eligible probed-reachable model in the filtered pool, we decided on Reading (a) (any eligible probed-reachable model in the trio's data-class pool, run-wide swap exclusivity, plus one probed spare per trio), to achieve higher failover coverage and meaningful wrap-around order, accepting that an early swap can claim a spare model probed for the other trio — 2026-12-02

- [DETAIL] **S-29 (resume seat-id collision refusal):** If a persisted swap overrides a seat to a model that the fresh receipt assigned to another seat of the same trio, the runner refuses cleanly before dispatch with a named message instead of overwriting finder or topic slots.
