---
title: "Spec — swarm-answer-reader"
status: draft
implementation_status: none
date: 2026-11-16
last_reviewed: 2026-11-16
updated: 2026-11-16
supersedes: null
superseded_by: null
bead: coding-harness-xsta
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: glm, version: "GLM 5.3, 2026-11-16"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, research-swarm, answer-reader, correction-prompt, quorum]
class: architectural
appetite: 16  # hours of phase 4, repair rounds included — a stop, not an estimate
adr_files: [docs/adr/0026-swarm-answer-reading-and-repair.md]
neighbours:
  - plans/changes/research-free-paid/spec.md
  - plans/changes/swarm-citation-feedback/spec.md
  - plans/changes/swarm-report-format/spec.md
---

# Spec — swarm-answer-reader

The goal in one sentence: a structured model answer that misses its wrapper or
its schema no longer stops a research run — one shared reader reads it, one
repair retry carries the exact error back, a two-of-three finder quorum and one
model handover keep the run alive, and the run records per model how each
answer arrived (bead `coding-harness-xsta`). Research: `research.md` (complete
run `7c55fc9965322b68d10cf5ee6a685c29`). Decisions: `decisions.md` (Q-1 to
Q-7, 2026-11-15).

## Problem

Each point names where it was read.

1. Run `fc0e84ae` (2026-11-15, change review-loop-flash-after-free) stopped in
   its finder stage: `claude-haiku-5-5` wrote a valid object behind a sentence
   of prose and a fence and was refused; `deepseek-v4.1-flash` wrote invalid
   JSON inside its fence; only `mimo-v2.6-flash` passed (decisions.md, "Where
   these answers come from").
2. Two readers with different wrapper rules read the swarm's answers:
   `payload_text` (finders, merge, judge) accepts the bare object or a fence
   that is the whole answer; `topic_report_payload` (topic reports) also
   accepts one fence with prose around it (`scripts/stage2_research_run.py`,
   read 2026-11-15; claim
   `7c55fc9965322b68d10cf5ee6a685c29/1/claude-code-plan:claude-haiku-5-5/C1`).
3. Only a topic report gets a correction call; a refused finder, merge or
   judge answer stops the run with no second call (claim
   `7c55fc9965322b68d10cf5ee6a685c29/1/opencode-go:deepseek-v4.1-flash/C2`).
4. One failed finder stops the run (`Run.require_ok` over `stage_finders`) and
   the merge refuses unless exactly three finder reports are given (claim
   `7c55fc9965322b68d10cf5ee6a685c29/2/opencode-go:deepseek-v4.1-flash/C3`).
5. The merge and the judge are one call each, and no role declares a second
   model, so one bad answer ends the run there (claim
   `7c55fc9965322b68d10cf5ee6a685c29/1/opencode-go:deepseek-v4.1-flash/C1`).
6. The run manifest records outcomes and correction counts but not the shape
   of each model's answers (claim
   `7c55fc9965322b68d10cf5ee6a685c29/1/opencode-go:deepseek-v4.1-flash/C3`).
7. ADR 0020 point 9 allows one correction for a topic report only, says "No
   other retry is allowed" and fixes the invocation ceiling at `72 + 6N`;
   point 2 fixes three finders with an exact-union merge (claim
   `7c55fc9965322b68d10cf5ee6a685c29/2/opencode-go:deepseek-v4.1-flash/C5`).
   The maintainer's answers Q-2, Q-5 and Q-7 each state that an amendment is
   needed before the build.

## Terms

- **Structured answer** — a model answer that a swarm stage parses as one
  JSON object (finder locator report, merged map, topic report, judge
  reconciliation).
- **Shared reader** — the one function every swarm stage uses to lift the
  JSON object text out of a structured answer before schema validation.
- **Bare** — the accepted answer holds the object with no code fence around
  it.
- **Fenced** — the accepted object stands inside a code fence.
- **Repaired** — the seat's accepted answer came at its repair retry, not at
  its first attempt.
- **Refused** — neither the answer nor its repair retry (nor, for merge and
  judge, the handover call) yielded an acceptable object.
- **Handover** — the one call another admitted model of the stage's role
  takes over after the merge's or judge's repair retry failed.

## Acceptance criteria

1. When any swarm stage reads a structured answer, it reads it through the
   one shared reader; finder, merge, topic and judge use no other extraction.
   *Refuted by:* a stage keeps its own extraction path, or two readers with
   different rules remain in the runner.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-6`,
   `7c55fc9965322b68d10cf5ee6a685c29/1/claude-code-plan:claude-haiku-5-5/C1`.

2. When the shared reader is given an answer that holds exactly one top-level
   JSON object — bare, fenced or embedded in prose — it accepts that object
   and ignores fences and surrounding prose; an answer holding zero or several
   top-level objects is refused; the schema checks behind the reader refuse
   exactly what they refuse today.
   *(This criterion states option 1 of open decision 1; an answer for option 2
   rewrites this sentence to the fence-only rule before phase 4 starts.)*
   *Refuted by:* a single object inside prose is refused, an answer with two
   candidate objects is accepted, or a schema check lets through what it
   refuses today.
   *Basis:* `decisions.md#Q-1`,
   `7c55fc9965322b68d10cf5ee6a685c29/7/claude-code-plan:claude-haiku-5-5/C1`.

3. When a structured answer is refused by the shared reader or a schema
   check, the same seat answers once more, and the retry prompt carries the
   exact parse or schema error in the manner of the citation feedback of PR
   392 (bead `coding-harness-t2wm`).
   *Refuted by:* a refused answer receives no retry, a second retry, or a
   retry prompt that omits the exact error.
   *Basis:* `decisions.md#Q-2`,
   `7c55fc9965322b68d10cf5ee6a685c29/1/opencode-go:deepseek-v4.1-flash/C2`.

4. While at least two of three finder answers are valid, the run continues:
   the map merge accepts two or three valid finder reports, and the failed
   finder is named in the run manifest and in the heading line of the record
   appended to `research.md`.
   *Refuted by:* one failed finder stops a run that holds two valid finder
   answers, the merge refuses two valid reports, or the failed finder goes
   unnamed in either record.
   *Basis:* `decisions.md#Q-5`,
   `7c55fc9965322b68d10cf5ee6a685c29/2/opencode-go:deepseek-v4.1-flash/C3`,
   `7c55fc9965322b68d10cf5ee6a685c29/2/opencode-go:deepseek-v4.1-flash/C5`.

5. When the merge or the judge fails its repair retry, another admitted model
   of the stage's role takes that same call once, and its answer is read and
   validated like the first; if that call also fails, the run ends and keeps
   its stored results for resume.
   *(Which model, and where it is declared, is open decision 2.)*
   *Refuted by:* the run ends before the handover, the handover model is given
   more than one call, or its answer skips the shared reader or a schema
   check.
   *Basis:* `decisions.md#Q-7`,
   `7c55fc9965322b68d10cf5ee6a685c29/1/opencode-go:deepseek-v4.1-flash/C1`.

6. When a run writes its manifest, it holds, per model, the four outcome
   counts — bare, fenced, repaired, refused — with each structured answer
   counted exactly once.
   *Refuted by:* a model's counts are absent from the manifest, one of the
   four outcomes is unrecorded, or one answer is counted under two outcomes.
   *Basis:* `decisions.md#Q-4`,
   `7c55fc9965322b68d10cf5ee6a685c29/1/opencode-go:deepseek-v4.1-flash/C3`.

7. While the repair retries and handover calls count as invocations, the
   invocation ceiling is the amended `79 + 6N` — stated in ADR 0026, mirrored
   in the run manifest — and every retry and handover call appears in the
   manifest's slot records and correction accounting.
   *Refuted by:* the manifest or the ADR still states `72 + 6N`, a call the
   amendment allows is refused, or a retry or handover call is missing from
   the accounting.
   *Basis:* `decisions.md#Q-2`, `decisions.md#Q-7`,
   `7c55fc9965322b68d10cf5ee6a685c29/1/opencode-go:deepseek-v4.1-flash/C3`.

8. When a complete run holds two finder reports in its map merge or per-model
   outcome counts in its manifest, the gate `check_research_handoff` still
   measures it.
   *Refuted by:* such a run record fails the gate's parse or shape checks.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-5`,
   `7c55fc9965322b68d10cf5ee6a685c29/8/opencode-go:glm-5.3-flash/C3`.

9. While the preparation probes candidate models, the probe text and its
   emptiness check stay exactly as they are.
   *Refuted by:* the probe asks for an object, changes its fixed text, or
   checks more than a non-empty answer.
   *Basis:* `decisions.md#Q-3`.

## Non-goals

- No format probe in `prepare-explore`: the maintainer withdrew Q-3's answer
  the same day (decisions.md addendum, 2026-11-15).
- No change to the availability probe shared with the review loop
  (`PROBE_TEXT`, `probe_go`, `probe_claude` in `scripts/stage2_availability.py`).
- No relaxation of schema validation: every validator keeps the refusal set
  it has today; only the extraction before it changes.
- No constrained-decoding or third-party repair library; the repository path
  stays read, validate, retry (reason with the details below).
- No change to seat selection, free-model admission or the catalog rules of
  ADR 0020 point 11.
- No rewrite of another change's artifacts: the records of
  `plans/changes/swarm-report-format/` stay as they are; this change's tests
  replace the fence-only expectations its criteria pinned, and this spec names
  its Q-7 rule superseded for every swarm stage.

## Protected areas

- `scripts/stage2_availability.py` (the probe): shared with the review loop,
  protected by Q-3's withdrawal.
- `model-endpoints.yaml` and the other held paths: no implement attempt edits
  them; a fallback entry for open decision 2, if chosen, is the
  orchestrator's bootstrap edit after an accepted attempt.
- The `research-swarm/v2` record shapes the gate `check_research_handoff`
  parses: the manifest's new key of criterion 6 must keep every existing
  record measurable (criterion 8).

## Definition of Done

- `verify` green.
- Moved in the same pull request: `docs/adr/0026-swarm-answer-reading-and-repair.md`
  (the ADR 0020 amendment this change needs), the routing numbers in
  `docs/WORKFLOW.md` that mirror the invocation ceiling, and the criterion
  tests — no other documents.
- The protected areas untouched and the non-goals unbuilt, shown by the pull
  request's file list.
- Bead: the pull request closes `coding-harness-xsta`, and its last commit
  carries the trailer `Closes-Bead: coding-harness-xsta`
  (`prompts/07-commit.md`).
- Special runs, each with its commit in the pull request body — none.

## Open decisions

Classify first, then ask. Two decisions go to the maintainer; the details
below them are decided here, each with its reason.

[DECISION] 1 — the shared reader's acceptance boundary

Topic: which answer shapes the swarm's one shared reader accepts without
another model call.

Intention: Q-1 and Q-6, both answered 2026-11-15, state different boundaries,
and the run's judge left the conflict open as a maintainer decision
(`research.md`, run `7c55fc9965322b68d10cf5ee6a685c29`, item H-79); the spec
cannot fix criterion 2 without the answer.

Today: finders, merge and judge are read by `payload_text` (the bare object,
or a fence that is the whole answer); topic reports by
`topic_report_payload` (the bare object, or exactly one fence with prose
around it, text outside the fence never read); a bare object inside prose is
refused by both.

Repository change: the chosen rule becomes the shared reader's acceptance
boundary and the oracle of the pinned reader tests.

Architecture change: every structured swarm stage shares that one boundary;
the fence-only rule of swarm-report-format Q-7 is superseded for every swarm
stage either way, because both options accept the prose-then-fence answer
that stopped run `fc0e84ae`.

Goal in one sentence: decide which answer shapes the shared reader accepts.

Options:

1. One object anywhere — the reader accepts exactly one top-level JSON
   object wherever it stands (bare, fenced or in prose) and refuses zero or
   several. Consequence for users and operations: the most tolerance for
   wrappers; the risk that prose around a fence holding a second object makes
   an answer ambiguous and refused.
2. Fence rule everywhere — the reader accepts the bare object or exactly one
   code fence and never reads text outside the fence. Consequence: the proven
   topic-reader rule; an object embedded in unfenced prose is refused, as
   today.

Recommendation: Option 1 — because Q-1, the later and more specific answer,
states it as the rule of the one reader, and the case that stopped run
`fc0e84ae` is accepted under both.

If you say "ok": the shared reader implements option 1, and criterion 2
stands as written.

What is lost: option 2's guarantee that prose around the fence can never
compete with the fenced object.

Downside you accept: option 1 — a valid fenced answer is refused when its
surrounding prose holds another object; option 2 — a valid object inside
unfenced prose is refused and costs a repair retry.

Which downside do you accept?

[DECISION] 2 — where the handover model comes from

Topic: which model takes the one handover call when the merge or the judge
fails its repair retry.

Intention: Q-7 orders the handover to "another admitted model of the stage's
role", but `model-endpoints.yaml` declares one judge model (the merge falls
back to it) and one topic author, and ADR 0020 point 11 allows no fallback
list for seats, so the handover has no selection source today.

Today: no single-call role has a second model; a failed merge or judge answer
ends the run.

Repository change: the chosen source names the handover model; option 1 adds
a fallback entry to `model-endpoints.yaml`, a held path the orchestrator
edits as a bootstrap edit after an accepted attempt.

Architecture change: none beyond ADR 0026's handover rule; point 11's
no-fallback-list rule for seats is read as untouched, the handover being a
retry target, not a seat.

Goal in one sentence: decide where the handover model comes from.

Options:

1. Declared fallback per single-call role — `model-endpoints.yaml` names one
   fallback model for the merge and judge roles. Consequence: a real second
   model and one more paid call per failed stage; a held-path edit by the
   orchestrator.
2. The run's other paid model — the handover goes to the topic author's
   model, the only other paid research model, with no configuration change.
   Consequence: no edit, but today both roles run `claude-opus-5-5`, so the
   "other model" is the same model answering afresh until the configuration
   ever differs.

Recommendation: Option 1 — because "another model" that is the same model
contradicts Q-7's intent, and a declared fallback is explicit and auditable.

If you say "ok": the orchestrator adds the fallback entry for merge and judge
naming `claude-sonnet-5-5` (the cheapest admitted Claude paid model after
Opus), unless your answer names another model.

What is lost: option 2 needs no configuration change.

Downside you accept: option 1 — one more paid model in the configuration and
a held-path edit; option 2 — the handover retries the same model until the
configuration differs.

Which downside do you accept?

[DETAIL] decisions recorded here, each with its reason:

- The finder prompt keeps its "exactly one JSON object and nothing else"
  wording: the prompt states the preference, the reader the boundary;
  changing frozen prompts would break stored reuse hashes for no criterion
  (research item H-15).
- The four outcome counts partition the answers — each structured answer
  counts exactly once — so a repaired answer counts as repaired, not again as
  bare or fenced (Q-4 names the four; the partition avoids double counting).
- The new retries and handovers live inside their role allowances and the run
  deadline, as the topic correction already does, keeping point 9's "the time
  limits stay as they are" (research item H-62).
- The invocation ceiling rises by the worst case of seven added calls — three
  finder repair retries, one merge repair retry, one judge repair retry, two
  handovers — from `72 + 6N` to `79 + 6N` (ADR 0026 states the derivation).
- The map merge on two reports takes the exact union of the reports given,
  each origin naming its finder; locators only the failed finder held are
  absent from the map, and the failure names them (research items H-63,
  H-65).
- No constrained-decoding or third-party repair library: no retrieved source
  compares the strategies on evidence, and the PR 392 correction precedent is
  already in the repository (research items H-6, H-72, H-73).
