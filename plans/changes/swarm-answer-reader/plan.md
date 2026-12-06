---
title: "Plan — swarm-answer-reader"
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
tags: [plan, research-swarm, answer-reader, correction-prompt, quorum]
---

# Plan — swarm-answer-reader

```text
For you:     A research run survives a badly wrapped or invalid structured answer — one shared reader reads every stage's answer, one repair retry carries the exact error back, two of three finders carry the map, a failed merge or judge hands its call to another model once, and the run records per model how each answer arrived.
Done when:   make verify is green with the criterion tests of the ledger, and the research-handoff gate measures a run merged from two finders that carries the new per-model counts.
Appetite:    16 hours of phase 4, repair rounds included — stop at the limit.
Not now:     a format probe in prepare-explore (withdrawn 2026-11-15), any change to the availability probe, schema relaxation, seat fallback lists, and either open decision's unchosen option.
Pre-mortem:  suppose it failed: most likely because the shared reader's acceptance rule (open decision 1) was built before you answered, and the pinned tests kept the old fence-only oracle.
Starts unless you say stop.
```

Phase 4 starts only after the maintainer answers the two open decisions of
`spec.md` ("Open decisions"): the reader's acceptance boundary settles the
oracle of criterion 2 and the reader sentence of ADR 0026, and the handover
model's source settles where criterion 5's model comes from.

## Files and sequence

1. `tests/test_stage2_swarm.py` — write the ledger's new tests first against
   today's red, and move the pinned fence-only reader expectations
   (`test_topic_report_preserves_bare_and_exact_fence`,
   `test_topic_report_preserves_bare_and_exact_fence_refuses_other_labels_and_shorter_closing_fence`,
   `test_topic_report_payload_ignores_objects_in_prose_around_one_fence`) to
   the boundary the answered decision 1 states.
2. `scripts/stage2_research_run.py` — `payload_text` becomes the one shared
   reader (boundary per answered decision 1) and `topic_report_payload`
   collapses into it; the topic correction machinery (`correction_entry`,
   `correction_prompt`) generalizes into one repair retry per refused
   structured answer carrying the exact parse or schema error; `stage_finders`
   takes the two-of-three quorum; the merge and judge wrappers take the one
   handover call from the answered decision 2's source;
   `manifest_record` gains per-model `answer_outcomes` counts and
   `failed_finders`, and states the `79 + 6N` ceiling; the record appended to
   `research.md` names a failed finder in its heading line.
3. `scripts/stage2_research_map.py` — `merge_research_map` accepts two or
   three valid finder reports and takes the exact union of the reports given,
   each origin naming its finder.
4. `scripts/check_research_handoff.py` — only if its parse needs it, accept
   the new manifest keys and two-finder merges with no rule weakened; a green
   criterion-8 test without touching this file leaves it unchanged.
5. `tests/test_stage2_research_map.py` and `tests/test_research_handoff.py` —
   the merge-on-two test and the gate-compatibility test of the ledger.
6. `docs/WORKFLOW.md` — the passage stating the topic-only correction and
   "`72 + 6N` sequential-by-queue invocations" states the retries for every
   structured answer, the handover and `79 + 6N`, citing ADR 0026; the
   allowances of `research-swarm-limits.yaml` and every time limit stay.
7. `plans/changes/swarm-answer-reader/plan.md` — replace each `not yet
   written` marker as its test is defined (this file).
8. `docs/adr/0026-swarm-answer-reading-and-repair.md` — drafted with this
   change and moved in this pull request; committed and edited by the
   orchestrator only (held path), its reader sentence settled by answered
   decision 1.

No file is deleted; `payload_text` and `topic_report_payload` reduce to one
function inside `scripts/stage2_research_run.py`.

## What you do not touch

- `scripts/stage2_availability.py`: the probe and its emptiness check stay
  exactly as they are, with their pinning test unchanged.
- The validators' refusal sets (`validate_locator_report`, the topic report
  and judge validators): not one refusal changes.
- `research-swarm-limits.yaml`, every role allowance and every time limit.
- `plans/changes/swarm-report-format/` and every other change's records.
- No format probe anywhere, and no seat fallback list for any seat.

## Held paths — orchestrator

Every stage-2 implement or repair attempt leaves these to the orchestrator,
as bootstrap edits after an accepted attempt: the commit of
`docs/adr/0026-swarm-answer-reading-and-repair.md`; the "Amended 2026-11-16
(ADR 0026)" note in `docs/adr/0020-phase-1-research-swarm.md`; the
`model-endpoints.yaml` handover entry when decision 2 chooses the declared
fallback; and every other held path the phase-3 prompt lists. The runner owns
`Time used` entries, `findings.md` and `plans/INDEX.md`; this draft changes
none of those derived records.

## Verification

```sh
.venv/bin/python3 -m ruff check scripts/stage2_research_run.py scripts/stage2_research_map.py scripts/check_research_handoff.py tests/test_stage2_swarm.py tests/test_stage2_research_map.py tests/test_research_handoff.py
.venv/bin/python3 -m pytest tests/test_stage2_swarm.py tests/test_stage2_research_map.py tests/test_research_handoff.py -q
make verify
```

`make verify` is the final gate; the focused runs above do not replace it.

## Criterion ledger

- 1: not yet written tests/test_stage2_swarm.py::test_every_structured_stage_reads_through_the_shared_reader — a stage keeping its own extraction, or a second reader with a different rule remaining, fails.
- 2: not yet written tests/test_stage2_swarm.py::test_shared_reader_accepts_one_object_anywhere_and_refuses_zero_or_several — a single object inside prose refused, or an answer with zero or several objects accepted, fails.
- 2: tests/test_stage2_research_map.py::test_finder_validation_refuses_malformed_reasons — a locator report with a malformed reason being accepted fails; the schema refusals stay unchanged.
- 3: not yet written tests/test_stage2_swarm.py::test_refused_answer_gets_one_retry_with_the_exact_error — no retry, a second retry, or a retry prompt without the verbatim parse or schema error fails.
- 4: not yet written tests/test_stage2_research_map.py::test_merge_accepts_two_or_three_valid_finder_reports — two valid reports refused, or the union dropping an origin of a kept report, fails.
- 4: not yet written tests/test_stage2_swarm.py::test_failed_finder_named_in_manifest_and_record_heading — the run stopping although two finder answers are valid, or the failed finder unnamed in the manifest or the research.md heading, fails.
- 5: not yet written tests/test_stage2_swarm.py::test_single_call_stage_hands_over_once_then_ends — the run ending before the handover, a second handover call, or a handover answer skipping the shared reader or a validator, fails.
- 6: not yet written tests/test_stage2_swarm.py::test_manifest_counts_per_model_answer_outcomes — a model without counts, an unrecorded outcome, or one answer counted under two outcomes, fails.
- 7: tests/test_stage2_swarm.py::test_topic_corrections_account_for_every_invocation — a retry or handover call missing from the manifest's slot records and correction accounting fails.
- 7: not yet written tests/test_stage2_swarm.py::test_budget_ceiling_is_79_plus_6n — the manifest still stating `72 + 6N` fails.
- 8: not yet written tests/test_research_handoff.py::test_complete_run_with_two_finders_and_outcome_counts_measures — such a run record failing the gate's parse or shape checks fails.
- 9: tests/test_stage2_research_availability.py::test_probes_send_only_the_fixed_text_without_tools — a probe asking for an object, changing its fixed text, or checking more than a non-empty answer fails.

## Route and draft checks

Research used the research swarm of ADR 0020 (`research.md`: run `0df71f24`
incomplete, run `7c55fc9965322b68d10cf5ee6a685c29` complete, 33 reports,
class architectural); no Stage-1 explore fallback is recorded. This draft is
attempt 3 of `stage2.py draft`, route `glm` (GLM 5.3), after two refused
Codex attempts (`findings.md`).

Two things outside this draft's allowed paths hold the gates red until the
orchestrator or the maintainer acts, and this section records them so the
next session sees them:

- The `answer:` values of Q-4, Q-5, Q-6 and Q-7 in
  `plans/changes/swarm-answer-reader/decisions.md` contain unquoted colons,
  so `check_research_handoff.py` cannot parse the file and exits 3 ("answer
  is not readable"). The fix is to wrap each of those four values in quotes —
  an edit of `decisions.md`, which no draft or implement attempt makes; the
  orchestrator does it, or the maintainer.
- Every research item of the complete run (`7c55fc99…/H-1` through `H-83`)
  still needs a maintainer-answered record that links it under
  `research_items` before the spec is final (`prompts/01a-interview.md`;
  gate `research-handoff`).

## Time used
