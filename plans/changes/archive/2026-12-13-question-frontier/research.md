---
title: "Research — question-frontier"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-e4zd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: bounded
---

# question frontier — Research

## Topic (bead coding-harness-e4zd)

> Class: bounded, unless the change amends ADR 0018's text — then feature with an ADR addendum, decided in a decision PR; bundle with bead coding-harness-04xk (the same protocol, one more context line) so the maintainer decides both at once.
>
> Why: the question protocol (ADR 0018, docs/WORKFLOW.md "The question protocol") fixes the form of a question and one question at a time, but not which question comes next or how cheap the answer is. A question asked before its prerequisites are settled is asked again; a question that needs a typed answer costs more attention than a yes.
>
> Source: Matt Pocock's grilling skill (mattpocock/skills, skills/productivity/grilling/SKILL.md, read 2026-11-02): decisions form a design tree; the frontier is every question whose prerequisites are settled; each question carries a recommended answer and is "worded so 'yes' accepts" it; facts are found by the agent, never asked. Its practice of asking the whole frontier in one round is rejected here: one question at a time stays. Evaluation: docs/research/2026-11-02-mattpocock-skills-and-sandcastle.md (PR #311).
>
> What: two sentences in the question protocol — (1) the next question is one from the frontier (its prerequisites settled), the one that unblocks most; (2) the question is worded so that "yes" accepts the stated recommendation. Proposed text first; the maintainer decides.

Stage-2 call, 2026-12-05: explore · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-haiku-5-5 · reason Z.ai answered unrecognized_model for glm-5.3-flash on 2026-12-05 · leak check clean over 1411 files, 6720 commits, 12 rules.

## Runner exploration — 2026-12-05

The research below is ready to append to `plans/changes/question-frontier/research.md`. I did not edit that file; the runner writes it.

## What exists today

- **The question protocol** is in `docs/WORKFLOW.md`, section "The question protocol". It sorts every open point before asking into `[DECISION]` (to the person), `[GAP]` (to explore, not asked) and `[DETAIL]` (agent decides and records the reason). It then sets one decision block a day at 15:00 local time, the form of a question (goal, options as consequences, recommendation, what "ok" means), and the five-part context form required by ADR 0018. I read this section through its end of the context-form paragraph. It contains no frontier rule and no "yes accepts the recommendation" wording.
- **ADR 0018** (`docs/adr/0018-every-question-carries-its-context.md`, status accepted) fixes the five context parts (Topic, Intention, Today, Repository change, Architecture change) and the rule that every question to the maintainer carries them. It says nothing about which question comes next or how the answer is worded.
- **The interview prompt** `prompts/01a-interview.md`, section "How you ask", restates the protocol. It has "One question at a time", the `[DECISION]`/`[GAP]`/`[DETAIL]` classification, "Every question carries its consequence", "Every question asks which downside the maintainer accepts", the ADR 0018 context form, and "Stop when the design tree has no unresolved branch left". The last one is the closest existing text to a frontier rule: it names the stop condition, not the order of questions.
- **The spec prompt** `prompts/02-spec.md` restates the question form. Around its line 97 it points back to `docs/WORKFLOW.md`, "The question protocol", and around line 99 it repeats the downside rule. `prompts/02b-design.md` (around lines 39–43) refers to the ADR question.
- **The mechanical check on questions** is the gate `question-context` in `decisions/gates.yaml`, run by `scripts/check_question_context.py`. It requires one non-blank `context` value in every answered interview record from the adoption day on. It checks presence only; it does not check question order, the position of the question, or its wording.
- **The change's own record** is `plans/changes/question-frontier/decisions.md`. Its entry Q-1 has `status: answered`, `answered_by: maintainer`, dated 2026-12-04. The recorded answer is: "A, with two alternatives". The wording is that a question is worded so that yes accepts the recommendation, the next question is the one from the frontier that unblocks most, and each question names the recommendation plus two alternatives. The Q-1 decision line reads "frontier rule with yes-accepts wording and two named alternatives".
- **The bead's own description** is quoted in `research.md` under "Topic (bead coding-harness-e4zd)". Its "What" names two sentences: (1) the next question is one from the frontier, (2) "yes" accepts the recommendation. The two named alternatives appear only in the maintainer's recorded answer in `decisions.md`, not in the bead text quoted in `research.md`.
- **The source note** is `docs/research/2026-11-02-mattpocock-skills-and-sandcastle.md`. Its adoption table (around the "Question protocol" item) records the frontier rule and the yes-wording as "a proposal for the maintainer, since it touches ADR 0018's protocol". The same note records that the one-question-at-a-time rule is kept and the whole-frontier round is rejected. The note also says the skill set is not installed, partly because its grilling mode "contradicts one question at a time".
- **The sibling bead** is coding-harness-04xk. It is named in `research.md`, in `docs/research/2026-11-02-mattpocock-skills-and-sandcastle.md`, in `docs/research/2026-10-22-night-run-plan.md`, and in two handovers. I found no change folder for it under `plans/changes/`.
- **The index** `plans/INDEX.md` lists both `decisions.md` and `research.md` of this change as draft, with bead coding-harness-e4zd.

## Where it lives

- Protocol text: `docs/WORKFLOW.md` ("The question protocol"), `prompts/01a-interview.md` ("How you ask"), `prompts/02-spec.md` (question form, around line 97).
- Decision: `docs/adr/0018-every-question-carries-its-context.md`; its own text does not mention order or wording.
- Mechanical check: `decisions/gates.yaml` entry `question-context`, script `scripts/check_question_context.py`.
- This change: `plans/changes/question-frontier/research.md` (skeleton, with a Stage-2 call note) and `plans/changes/question-frontier/decisions.md`.

## What is unclear

- **Whether the two named alternatives belong to the change.** The bead text says two sentences; the recorded answer adds a third element, "each question names the recommendation plus two alternatives". The bead text quoted in `research.md` does not contain this element. The record is the maintainer's words in chat, dated 2026-12-04, so it is not in doubt that the maintainer said it. What is open is whether the recorded text is the text to write into the protocol.
- **Whether the protocol text is a spec-level change.** The bead says the class is `bounded` "unless the change amends ADR 0018's text". The research shows the rule would sit in `docs/WORKFLOW.md` and the prompts, and the ADR's text is not named as changed. The Q-1 record says "Architecture change: none; ADR 0018's text stays". I did not check whether the 04xk change, which the bead pairs with this one, has an ADR addendum.
- **Where the frontier rule would be enforced.** Nothing read so far checks question order or wording. The `question-context` gate checks presence only. Whether the rule is meant to be prose only is not stated in any file I read.
- **The `neighbours:` header.** The skeleton `research.md` has no `neighbours:` header. The explore prompt says a missing header refuses the swarm; this run is a single explorer, not a swarm, so the header is not checked here. The runner or the author should add it before a swarm run.
- **The `provenance` field.** The skeleton `research.md` says `provenance: human-written`, but this run is model-produced. The skeleton's own note says whoever fills it with a language model sets `ai-drafted-reviewed` with `produced_by:` and `review:`. This is for the runner to set, not for this explorer.
- **Not read:** the bodies of `prompts/02-spec.md` and `prompts/02b-design.md` beyond the lines cited, `docs/WORKFLOW.md` after its context-form paragraph, and the 04xk sources in the other handovers. These may contain further restatements of the protocol.

## Files a change would have to touch

- `docs/WORKFLOW.md`, section "The question protocol": the two sentences (frontier order, yes-wording), and possibly the alternatives sentence if the maintainer's answer is kept.
- `prompts/01a-interview.md`, section "How you ask": it restates the rules and would need the same wording, or a pointer to WORKFLOW.
- `prompts/02-spec.md`, question form around line 97: it already points to WORKFLOW; check whether its own text needs the change too.
- `docs/adr/0018-every-question-carries-its-context.md`: only if the change amends ADR 0018's text, which the bead says would make the change `feature` with an ADR addendum. Current evidence (Q-1: "ADR 0018's text stays") points away from editing it.
- `plans/changes/question-frontier/decisions.md` and `spec.md`, when it exists, to carry the Q-1 answer into the spec.
- `plans/INDEX.md` (its rows for this change) when the change's status moves.
- No code path is named. `decisions/gates.yaml` and `scripts/check_question_context.py` are read-only context: they check presence of context, not order or wording.
