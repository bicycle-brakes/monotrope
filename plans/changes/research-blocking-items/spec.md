---
title: "Spec — research-blocking-items"
status: draft
implementation_status: none
date: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-12
supersedes: null
superseded_by: null
bead: coding-harness-6swr
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, research]
class: architectural
appetite: 12
adr_files: [docs/adr/0020-phase-1-research-swarm.md, docs/adr/0031-research-blocking-items-draft.md]
neighbours: [plans/changes/archive/2026-11-06-research-swarm/spec.md, plans/changes/archive/2026-12-07-research-synthesis/spec.md, plans/changes/review-fewer-rounds/spec.md]
---

# Spec — research-blocking-items

Research handoffs distinguish decisions that need an answer from recommendations for review (bead `coding-harness-6swr`). Research: `research.md`; decisions: `decisions.md`.

## Problem

On the baseline 02ce5ab325f4, the shared inventory and gate require an answer to every derived item; the research run produced 88 items for this change, and earlier runs produced many repeated or marginal questions (research topic and synthesis, 2026-12-11; decisions, 2026-12-12). Exact-text grouping alone does not fold equivalent questions; answers refer to positional item identifiers.

## Terms

**Blocking item:** a research handoff item requiring a maintainer answer before the spec proceeds. **Recommended item:** an item presented for review without that requirement.

## Acceptance criteria

1. When a new research run is subject to the changed rule, the judge first folds normalized equal-text groups of `[DECISION]` question IDs, then gives each resulting item exactly one `blocking` or `recommended` rating and at most one recommendation in its existing reconciliation answer; every source ID occurs exactly once.
   *Refuted by:* An item is missing a classification or has an unrecognised classification and the run is accepted.
   *Basis:* `decisions.md#Q-1`
2. When a recommended item is published, the judge supplies a nonempty recommendation that differs from every member question after the derivation’s normalization.
   *Refuted by:* An empty recommendation or one equal to any member question after normalization is accepted; the judge prompt requests an option and phase 6 reviews substantive quality.
   *Basis:* `decisions.md#Q-2`
3. When a blocking item lacks a linked maintainer answer, the research-handoff gate blocks the spec.
   *Refuted by:* An unanswered blocking item passes the gate.
   *Basis:* `decisions.md#Q-1`, `decisions.md#Q-7`
4. When a recommended item lacks a linked maintainer answer, that absence alone does not block the spec.
   *Refuted by:* An otherwise valid spec fails solely for an unanswered recommended item.
   *Basis:* `decisions.md#Q-2`
5. When a recommended item is published, the runner-rendered open-items section in `research.md` shows it separately from blocking items with its recommendation.
   *Refuted by:* The report omits the item or its recommendation.
   *Basis:* `decisions.md#Q-2`
6. When the maintainer raises a recommended item through `research_raise` in a maintainer-answered decision record, the item requires a linked maintainer answer before the spec proceeds; that record may also provide the link.
   *Refuted by:* A raised item without an answer passes the gate.
   *Basis:* `decisions.md#Q-1`
7. When the judge folds equivalent decision items within a run, shared derivation uses the fold and the resulting item retains every member’s sources, claim identifiers and summaries; the judge rates the resulting item once.
   *Refuted by:* A judge fold is ignored, or a folded item omits a source, claim identifier or summary.
   *Basis:* `decisions.md#Q-6`
8. When a new-rule run contains disagreements, its open-items inventory contains one item per disagreement claim set, listing each distinct summary for that set once.
   *Refuted by:* Two disagreements with the same claim set produce separate items, a distinct summary disappears, or an identical summary is repeated.
   *Basis:* `decisions.md#Q-6`
9. When items come from different runs, they are not folded together.
   *Refuted by:* One folded item combines sources from separate runs.
   *Basis:* `decisions.md#Q-6`
10. When a run lacks the new-rule marker recorded by the runner at its start, its stored evidence and identifiers remain unchanged and its items retain the existing answer requirement.
    *Refuted by:* An old run is re-rated, renumbered, rewritten, or an unanswered old item passes.
    *Basis:* `decisions.md#Q-5`, `decisions.md#Q-6`
11. When classification, source coverage, folding or a recommendation is malformed or incomplete, the runner publishes the run as incomplete with the rejected answer retained as partial evidence, and the gate exits 3 if a malformed complete record is stored.
    *Refuted by:* The runner publishes a complete run, or the gate measures a complete record, with a missing, duplicated or unknown source, invalid rating, malformed fold or malformed recommendation.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`, `decisions.md#Q-6`
12. When the rule changes, ADR 0020 receives a dated amendment as an indented note under decisions 7 and 8 pointing to the unchanged archived historical criteria.
    *Refuted by:* Either indented note or its pointer to archived criteria 31 and 32 is absent, or the old criteria or the existing sentences of ADR decisions 7 and 8 are rewritten.
    *Basis:* `decisions.md#Q-3`
13. When the changed rule is shipped, `decisions/gates.yaml`, `docs/WORKFLOW.md`, the explore, interview, spec and judge prompts, the spec template and the handover skill describe the same answer and review obligations.
    *Refuted by:* Phase 6 finds any named document requiring answers to all new recommendations, omitting blocking items, or misstating their review visibility.
    *Basis:* `decisions.md#Q-3`
14. When existing red gate examples are exercised without the new-rule marker, they remain blocking examples; new examples exercise both ratings under the new rule.
    *Refuted by:* A previously red example is reclassified to pass without its required answer.
    *Basis:* `decisions.md#Q-7`
15. When a new run contains a class mismatch, neighbour contradiction, judge disagreement or cross-run item, that item requires a maintainer answer.
    *Refuted by:* Any such item passes unanswered because of a judge rating.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-7`
16. Before a spec exists, the pending ask list contains only blocking or raised items.
    *Refuted by:* An unraised recommended item appears as an ask.
    *Basis:* `decisions.md#Q-2`

17. When the decision pull request amends ADR 0020, its missing change-log line is added.
    *Refuted by:* The amended ADR lacks that change-log line.
    *Basis:* `decisions.md#Q-7`

18. When the judge prompt instructs classification, it defines an item as blocking if its answer changes what the change delivers, a rule or gate, irreversible data or money, or if no option is clearly better, and directs the judge to block in doubt; it allows a recommendation only when one option is clearly better and a wrong choice is cheap to undo within the change.
    *Refuted by:* The prompt omits one of these conditions, permits doubtful items to be recommended, or instructs the judge to rate all items alike.
    *Basis:* `decisions.md#Q-1`, `decisions.md#Q-2`
19. When a spec author uses an unanswered recommendation, the author follows it or records the departure and its reason in the spec's Open decisions.
    *Refuted by:* A spec departs from an unanswered recommendation without recording the departure and reason.
    *Basis:* `decisions.md#Q-2`
20. When the decision pull request amends ADR 0020, the amendment states four things, each in a sentence that starts with its label: `Releasable items:` only an item of reason `decision` may be rated `recommended`, and class, neighbour, disagreement and cross-run items always block; `Blocking rule:` the rule of criterion 18; `Earlier runs:` a run without the new-rule marker keeps the old answer requirement; `Raising:` the maintainer raises a recommended item through `research_raise` in a maintainer-answered record.
    *Refuted by:* A test that reads ADR 0020 finds one of the four labelled sentences absent from the dated amendment, or one that does not name what this criterion names for it.
    *Basis:* `decisions.md#Q-10`

## Non-goals

No cross-run deduplication, migration of published runs, web research, new error format, library change or external comparison. The archived research criteria are not rewritten; the temporary ADR draft is removed before merge.

## Protected areas

Published research evidence and its checksums remain untouched; unrelated model routing and review loops remain unchanged.

## Definition of Done

- `make verify` green; the decision pull request amends `docs/adr/0020-phase-1-research-swarm.md` and carries the gate, instructions and historical pointer with the code.
- Protected areas and non-goals checked against the pull request file list.
- The pull request closes `coding-harness-6swr` and its last commit carries `Closes-Bead: coding-harness-6swr`.
- Special runs: none required beyond the tests and gates in the plan.

## Open decisions

[DETAIL] The implementation appetite is 12 hours including repair, a reversible stop chosen to bound this architectural change; it is not an estimate.

[DETAIL] The runner records the new contract at run start; absence of that marker retains the old contract, including resumed old runs, because frozen evidence cannot be restamped.

[DETAIL] Equal normalized question texts form one unit before judge folds; the resulting item receives one rating and at most one recommendation, avoiding conflicting ratings within a fold. Class, neighbour and disagreement items are never folded into a decision item.

[DETAIL] Recommendation shape is checked without semantic grading; phase 6 reviews its quality. A raise adds an obligation and cannot lower a blocking item. The handover skill requires a review list copied from the report; phase 6 checks that instruction because no gate reads a handover.

[DETAIL] A blocking item may carry a recommendation, which is shown but never required; an unknown raise or one targeting an unmarked run makes the gate exit 3, while raising an already blocking item changes nothing. These rules preserve evidence and fail closed.

[DETAIL] SR-12: the missing change-log line of criterion 17 is the ADR 0020 header bullet naming the 2026-12-01/02 amendment of point 9, which H-53 asked about; this change's own amendment gets its own bullet besides it.

[DETAIL] SR-13: a folded item keeps the first member's question as its summary and carries every member's source, claim identifiers and summary in a member list of the item.

[DETAIL] SR-14: criterion 9 is shown by the refusal of a fold that names a source unknown to the run, under criterion 11; no test widens the derivation to more than one run.

[DETAIL] SR-15: a recommendation on a blocking item is shown on that item's line in the open-items section.

[DETAIL] SR-22: the derivation forms equal-text units before the judge's folds; an answer that rates or folds members of one unit apart is malformed and the run is published incomplete.

[DETAIL] SR-24: the judge prompt must ask that a recommendation names one option; a prompt that does not is the refuting state, and the recommendation's quality is the final review's.

[DETAIL] SR-25: in criterion 18 the word recommendation means the rating `recommended`; a blocking item may still carry recommendation text.

[DETAIL] SR-26: criterion 19 is shown by the instruction in the spec prompt, the spec template and the workflow text, which the documents criterion covers.

[DETAIL] SR-27: `split` and `unrelated-given` neighbour items are neighbour items and always block.

[DETAIL] SR-28: the first member of a folded item is the one with the smallest question id, as item order is decided today.

[DETAIL] SR-29: the orchestrator removes the draft numbered 0031 and its header entry before the final review.

[DETAIL] SR-30: the `Blocking rule:` sentence restates the rule itself, with the blocking conditions, the block-in-doubt instruction and the two conditions for `recommended`; a pointer to the judge prompt does not satisfy it.

[DETAIL] SR-31: the four labelled sentences stand together in the indented note under decision 7; the note under decision 8 and the header bullet point to it.

[DETAIL] SR-32: the open-items section and the gate's message show the summary line of a folded item and, under it, every other member question.

[DETAIL] SR-33: an empty or question-equal recommendation on a blocking item counts as none: the run is accepted and nothing is shown; only for a recommended item is it malformed.
