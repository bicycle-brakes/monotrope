---
title: "Design — swarm-answer-reader"
category: design
created: 2026-11-16
updated: 2026-11-16
status: draft
implementation_status: none
date: 2026-11-16
last_reviewed: 2026-11-16
supersedes: null
superseded_by: null
bead: coding-harness-xsta
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: glm, version: "GLM 5.3, 2026-11-16"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, research-swarm, answer-reader, correction-prompt, quorum]
---

# Design — `swarm-answer-reader`

How the system is shaped for the change that `spec.md` describes, written from
`spec.md`, `research.md` and `decisions.md`. What the spec fixes is not decided
again here; what it leaves open is decided here, or goes back to
`decisions.md` as a `[DECISION]` — the two open `[DECISION]`s of the spec stay
with the maintainer and shape this design as stated alternatives.

## Alternatives

- `One reader and one repair path, generalized from what exists.`
  `payload_text` in `scripts/stage2_research_run.py` becomes the one shared
  reader (its acceptance boundary is the maintainer's answer to open decision
  1); `topic_report_payload` collapses into it; the topic stage's existing
  correction machinery (`correction_entry`, `correction_prompt`) generalizes
  into a repair call every structured stage can take; the quorum and the
  handover are small state changes in `stage_finders`, `merge_research_map`
  and the merge/judge wrappers; the counts land in `manifest_record`.
  Consequences: one code path to test and to reason about, which is what Q-1
  asks for; every stage changes in the same change, so a regression touches
  the whole swarm at once — held by the pinned tests of each stage.
- `Per-stage tolerance, staged over several changes.`
  Each stage keeps its reader and gains its own tolerance and retry, one
  change per stage. Consequences: smaller diffs and smaller blast radius per
  change, but two reading rules and two retry conventions live on for weeks —
  the exact state run `fc0e84ae` exposed — and the tests would pin the
  divergence they were meant to remove.

Chosen: `One reader and one repair path, generalized from what exists`,
because Q-1 names one reader for every structured answer and the conflict of
Q-1 and Q-6 is a boundary question (open decision 1), not a structural one.
The choice is a proposal; the merge of the pull request decides it.

## Interfaces

- Model call to runner (every structured swarm stage — finder, topic,
  merge, judge, and any other stage-2 path that parses a model's JSON
  answer): the model returns text; the shared reader
  `read_structured_answer(text) -> str | Refusal(reason)` lifts exactly one
  top-level JSON object's text out of it (boundary per open decision 1); the
  stage's existing schema validator receives what it receives today. Promised:
  one extraction rule everywhere, no validator loosened (spec criteria 1, 2).
- Repair call, same seat: the original brief plus the exact parse or schema
  error, in the manner of PR 392's citation feedback. Promised: one retry,
  error verbatim (spec criterion 3).
- Handover call, merge and judge only: the same packet and prompt, another
  admitted model of the role, one call, read and validated like the first
  (spec criterion 5; the model's source is open decision 2).
- Runner to records: the run manifest gains a per-model `answer_outcomes`
  mapping (`bare`, `fenced`, `repaired`, `refused`) and a `failed_finders`
  list; the record appended to `research.md` names a failed finder in its
  heading line. Promised: each structured answer counted exactly once (spec
  criteria 4, 6).
- Records to gate: `check_research_handoff.py` keeps parsing
  `research-swarm/v2` records; a two-finder merge and the new manifest keys
  must stay measurable (spec criterion 8).
- Configuration to runner: `model-endpoints.yaml` (held path) declares the
  single-call roles' handover model when open decision 2 chooses option 1;
  the orchestrator writes that entry as a bootstrap edit, the runner only
  reads it.

## Data model

- Run manifest (`manifest_record`, written by the runner in
  `scripts/stage2_research_run.py`): adds `answer_outcomes`, one
  `{bare, fenced, repaired, refused}` count per model, and `failed_finders`,
  the seats or models whose finder answer stayed refused after its retry;
  existing keys unchanged, so complete runs — past and future — parse
  unchanged (a missing key in old records reads as absent, never as zero:
  what could not be read is not read).
- Slot records (runner-owned state store outside the repository): each
  structured call gains its attempt role (`first`, `repair`, `handover`) and
  its outcome (`bare`, `fenced`, `refused`), and the correction accounting
  extends from topic reports to every structured stage; nothing else of the
  store's shape moves.
- `research.md` record heading: names a failed finder when the map was
  merged from two reports (Q-5); the appended record's body shapes stay
  `research-swarm/v2`.
- Nothing is stored outside the existing run store and records; no frozen
  snapshots, no new files on disk.

## ADR draft

`docs/adr/0026-swarm-answer-reading-and-repair.md` (drafted below in this
change's pull request) amends ADR 0020: one shared reader for every
structured answer (its boundary sentence states option 1 of open decision 1
and is replaced by the maintainer's answer if it differs), one repair retry
for every refused structured answer, a two-of-three finder quorum with the
failed finder named, one handover call for the merge and the judge, and the
invocation ceiling `79 + 6N`. Point 11's no-fallback-list rule for seats is
restated as untouched. The ADR is a proposal; the merge decides it, and the
answer to open decision 1 settles its reader sentence before phase 4.

## Architecture delta

```mermaid
flowchart LR
    seats["Container: research-swarm seats (finders, topics, merge, judge)"]
    seats --> reader["Component: shared answer reader (one boundary, one repair retry)"]
    reader --> validators["Component: schema validators (refusal set unchanged)"]
    reader --> manifest["Component: run manifest (answer_outcomes, failed_finders)"]
    finders["Component: finder stage (quorum: 2 of 3)"] --> merge["Component: map merge (2 or 3 reports)"]
    merge --> handover["Component: single-call handover (merge, judge; one call)"]
    manifest --> gate["Component: research-handoff gate (unchanged parse, new keys measurable)"]
```

**Added**

- The shared answer reader component, one extraction boundary for every
  structured swarm answer.
- The repair-retry call on finder, merge and judge answers (topics already
  had one).
- The single-call handover: one call to another admitted model of the role
  after a failed merge or judge retry.
- `answer_outcomes` (per model) and `failed_finders` in the run manifest;
  the failed finder's name in the `research.md` record heading.

**Changed**

- The finder stage continues on two valid answers (`require_ok` over
  finders becomes a quorum check); the map merge accepts two or three
  reports and unions exactly what it is given, each origin naming its
  finder.
- The invocation ceiling of ADR 0020 point 9, `72 + 6N`, becomes `79 + 6N`
  (ADR 0026 states the seven-call derivation); the correction machinery
  stops being topic-only.
- The `research-handoff` gate accepts the new manifest keys and
  two-finder merges as measurable complete runs.

**Removed**

- The two-reader split: `payload_text` and `topic_report_payload` become one
  function; the fence-only reading rule of swarm-report-format Q-7 no longer
  holds for any swarm stage.
