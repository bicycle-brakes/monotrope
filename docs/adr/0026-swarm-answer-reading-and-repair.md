---
title: "ADR 0026 — The research swarm reads one shared answer, repairs it once, continues on two finders, and hands a single call over once"
category: adr
status: accepted
created: 2026-11-16
last_reviewed: 2026-11-16
updated: 2026-11-16
owner: framework-architect
provenance: human-decided
produced_by: {kind: llm-session, name: glm, version: "2026-11-16"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, research-swarm, answer-reader, correction-prompt, quorum]
---

# ADR 0026 — The research swarm reads one shared answer, repairs it once, continues on two finders, and hands a single call over once

* Status: accepted by the merge of the pull request that carries this file.
  Until that merge, open is proposed and closed is rejected. Amends ADR 0020
  points 2 and 9; supersedes no ADR. Amends no D- or O-number.
* Review: the maintainer answered the interview of the change
  `swarm-answer-reader` in the conversation on 2026-11-15
  (`plans/changes/swarm-answer-reader/decisions.md`, Q-1, Q-2, Q-4, Q-5, Q-6
  and Q-7; Q-3 withdrawn the same day by addendum) · the acceptance is the
  merge commit and is written nowhere else, so the header's `review` stays
  empty: no agent writes an approval for a merge that has not happened ·
  Decider: maintainer · prepared by GLM 5.3 (stage 2)
* Date: 2026-11-16 · takes effect on merge.

## Context

Research run `fc0e84ae` (2026-11-15, change review-loop-flash-after-free)
stopped in its finder stage because two of three finder answers were refused:
`claude-haiku-5-5` wrote a valid object behind a sentence of prose and a
fence, refused only for the wrapper; `deepseek-v4.1-flash` wrote invalid JSON
inside its fence; only `mimo-v2.6-flash` passed (read from the run's stdouts
on 2026-11-15, notes of bead coding-harness-xsta).

At commit `49162f8f` two readers with different wrapper rules read the
swarm's answers: `payload_text` (finders, merge, judge) accepts the bare
object or a fence that is the whole answer; `topic_report_payload` (topic
reports) also accepts one fence with prose around it, never reading text
outside the fence. Only the topic stage has a correction call.

ADR 0020 point 9 as amended 2026-11-10 allows one correction for a topic
report only, states "No other retry is allowed", fixes the budget at
`72 + 6N` invocations, and lets a failed finder, merge or topic-author stage
prevent later stages. Point 2 fixes the three finder seats with an
exact-union merge of three reports. The merge and the judge are each one
call, and no role declares a second model, so one refused answer there ends
the run.

## Decision Drivers

* A format fault costs one call, not the run (answer Q-2, 2026-11-15).
* One model alone does not end a run (answers Q-5 and Q-7, 2026-11-15).
* The run records per model how each answer arrived, as evidence for later
  model choices (answer Q-4, 2026-11-15).
* The invocation ceiling stays explicit and checkable, and the time limits
  stay as they are (answer Q-2; ADR 0020 point 9, 2026-11-10).
* Preparation probes stay as they are; a format probe was withdrawn on
  2026-11-15, and the per-model counts take its place (Q-3 addendum).

## Considered Options

* Amend ADR 0020 as this record states — one shared reader, one repair retry
  for every refused structured answer, a two-of-three finder quorum, one
  handover call for the merge and the judge, ceiling `79 + 6N`.
* Keep the state of the 2026-11-10 amendment — topic-only correction, any
  other refusal ends the run. Rejected: the failure class of run `fc0e84ae`
  keeps stopping runs.
* A format probe in preparation, dropping models that cannot answer in the
  shape before seats are shown. Withdrawn by the maintainer on 2026-11-15:
  the recorded faults lay deep in long answers, and the per-model counts of
  Q-4 show the same evidence without another point at which a run can stop.

## Decision

Chosen option: "Amend ADR 0020: one shared reader, one repair retry, a
two-of-three finder quorum and one handover call", because the maintainer
answered all four rules on 2026-11-15 and a run should survive one model's
format fault.

1. Every structured answer of the swarm — finder locator report, topic
   report, map merge, judge reconciliation, and any other stage-2 path that
   parses a model's JSON answer — is read by one shared reader that accepts
   exactly one top-level JSON object anywhere in the answer and ignores
   fences and surrounding prose, refusing answers that hold zero or several
   top-level objects; every schema check behind the reader stays strict and
   unchanged. (This sentence states option 1 of the open decision "the
   shared reader's acceptance boundary" in `plans/changes/swarm-answer-reader/spec.md`;
   an answer for option 2 — the bare object or exactly one fence, text
   outside the fence never read — replaces this sentence before the merge.)
   Either way, the fence-only reading rule of `plans/changes/swarm-report-format/decisions.md`
   Q-7 no longer holds for any swarm stage.
2. An answer refused by the shared reader or a schema check gets one repair
   retry by the same seat, and the retry prompt carries the exact parse or
   schema error, in the manner of PR 392's citation feedback. This extends
   point 9's 2026-11-10 correction from topic reports to every structured
   answer.
3. The finder stage continues while at least two of three finder answers are
   valid. The map merge accepts two or three valid reports and takes the
   exact deduplicated union of the reports it is given, each origin naming
   its finder; the failed finder is named in the run manifest and in the
   heading line of the record appended to `research.md`. This amends point 2
   (the three seats stand; the union is of the reports given) and point 9
   (a failed finder with two valid answers no longer prevents later stages).
4. When the map merge or the judge also fails its repair retry, another
   admitted model of the stage's role takes that same call once, and its
   answer is read and validated like the first; if that call also fails, the
   run ends and keeps its stored results for resume. Point 11 is unchanged:
   no seat gains a fallback list — the handover model is a retry target of a
   single-call role, declared separately in `model-endpoints.yaml`.
5. With the repair retries and handover calls, and no other change to point
   9's calls, the budget is at most `79 + 6N` invocations: `72 + 6N` plus at
   most seven calls — three finder repair retries, one merge repair retry,
   one judge repair retry, and two handover calls. "No other retry is
   allowed" and the time limits keep their 2026-11-10 meaning: the retries
   and handovers count as invocations and run inside the per-role and total
   deadlines.
6. The run manifest counts per model the bare, fenced, repaired and refused
   answers, each structured answer counted exactly once, and the
   `research-handoff` gate keeps measuring complete runs — including those
   merged from two finder reports and those carrying the new counts.

The rest of ADR 0020 stands unchanged.

## Consequences

* A refused wrapper or a schema fault costs one retry call instead of the
  run; the invocation ceiling rises to `79 + 6N`.
* A map may be built from two finders, with the third named as missing in
  the run manifest and the `research.md` heading; locators only the failed
  finder held are absent from the map.
* The merge and judge roles gain a declared handover model — one more paid
  model in `model-endpoints.yaml`, a held path the orchestrator edits as a
  bootstrap edit when the change's open decision 2 chooses that source.
* The pinned tests of the fence-only reading rule change with the reader.
* The per-model outcome counts are the evidence for later model choices that
  the withdrawn format probe would have collected earlier.

## Validation

* The criterion tests of the change `swarm-answer-reader`
  (`plans/changes/swarm-answer-reader/plan.md`, criterion ledger) hold each
  rule; `make verify` is green on its pull request.
* The gate `research-handoff` measures complete runs with two-finder merges
  and per-model outcome counts; CI runs the full suite.
* The merge of the decision pull request that carries this file accepts the
  ADR; until then the points above are a proposal.
