---
title: "Findings — question-frontier"
category: findings
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-e4zd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — question-frontier

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1411 files, 6722 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6724 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:62bfdc4d112ef5cf69913f6e824b25017370ec6f7b97ab824f359d1e269e4a5b

Spec review commit: f3c00ba5024bb49e912b7b8602c04dbec75ef300

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1–AC4 ("the protocol", "the interview and spec prompts"); Definition of Done, second bullet | It is unclear which questions the three rules cover. Reading A: they cover every question an agent puts to a person, as ADR 0018's context rule does (docs/WORKFLOW.md lines 215–218; AGENTS.md lines 105–106 list interviews, spec decisions, review ambiguities, plan cards and conversation). Then AGENTS.md line 110 ("one decision at a time, with a recommendation and its consequence") must change too. So must the yes/no ADR question, the merge requests in the 15:00 block, and the review `[AMBIGUITY]` rows, where the reviewer names readings and must not recommend. That is more than the three files the DoD names. Reading B: they cover only interview questions and the spec's `[DECISION]`s. Then the WORKFLOW section has to say these rules reach less far than its context rule, and AGENTS.md keeps "a recommendation" with no alternatives. The two readings give different file lists, so the DoD's file-list check passes under one and fails under the other. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC3; decisions.md Q-1 answer ("Mache a, aber gebe 2 Alternativen") | The maintainer's words "gebe 2 Alternativen" ("give 2 alternatives") can be read two ways. Reading A: two alternatives besides the recommendation, so three options per question. This is the recorded paraphrase and AC3. A decision with only two real options must then be padded with an invented third, for example a `[DECISION]` of "two plausible readings" or the yes/no ADR question. The singular "What is lost: <what the other option would have given>" in the prompts/02-spec.md form also stops fitting. Reading B: two options in all, one of them recommended. Then the protocol needs a recommendation plus at least one alternative, and a protocol written that way is refuted by AC3 as drafted. research.md, "What is unclear", left this open, and only the recorder's paraphrase settles it. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC1 and AC5 ("retains one question at a time"); Non-goals, second bullet; docs/WORKFLOW.md "One decision block a day" | The WORKFLOW section has no "one question at a time" rule to retain. That rule is only in prompts/01a-interview.md line 33 and AGENTS.md line 110. Instead the section collects every question into one block at 15:00, and urgent ones are "asked at once". Reading A: the frontier rule orders questions inside the interview only, and the 15:00 block still collects several questions. Those can include several from one change's frontier, which is the whole-frontier round the Non-goals exclude. Reading B: the frontier rule also governs the block. Each block then carries at most one frontier question per change, so an interview of N dependent questions takes N days, and AC5 brings "one question at a time" into WORKFLOW. Under either reading, the urgent "asked at once" exception lets a question be asked before its prerequisites are settled. Read literally, that already refutes AC1 unless the spec says whether the exception stands. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | base | spec.md, AC2 and AC5; prompts/02-spec.md lines 88, 99 and 107; docs/WORKFLOW.md line 208; prompts/01a-interview.md lines 55–61 | Today the accepting answer is "ok": the 02-spec.md form has `If you say "ok"`, and its answers are "ok · option N · change criterion N to … · no, because …". Each question also "asks which downside the maintainer accepts". The spec does not say whether "yes" replaces "ok", sits beside it as a synonym, or only describes how the last line of the question is worded. It also does not say whether a yes accepts the recommended option's shown downside too, or whether the downside still needs its own answer. A "which downside" question cannot be answered with yes. The implementer has to decide both points, and that choice decides whether AC5 ("contradicts the downside requirement") goes red. | Opus | in spec | — |
| S-5 | [AMBIGUITY] | SPEC | base | spec.md, AC4 ("While the question protocol is restated … those forms carry the same three rules"); Definition of Done, first and second bullets | Reading A: each prompt states all three rules in its own text. Then prompts/02-spec.md gains a frontier rule even though it writes the spec's `[DECISION]`s as a list in one document and today only points to WORKFLOW for the protocol (line 97). Reading B: the "While" clause applies only to rules a prompt already restates, and a pointer to WORKFLOW counts as carrying a rule. Then 02-spec.md changes only its question form, and the frontier rule lives in 01a-interview.md and WORKFLOW. A 02-spec.md with no frontier sentence passes AC4 under B and fails it under A. The DoD's "tests that detect missing protocol rules" check different files under each reading. | Opus | in spec | — |
| S-6 | MINOR | SPEC | base | spec.md, Terms; AC1 ("the question that unblocks the most") | The spec defines the frontier but not what "unblocks" counts. It could be the open questions that join the frontier once this one is settled, every question below it in the design tree, or the build work it frees. Nothing says what decides between two equal candidates. Whoever writes the WORKFLOW sentence will pick one without saying so, or copy the phrase and leave the choice to every later interviewer. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6727 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6729 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:d03ab96c7ac915c6d2858dc098f734f50fad0273fa4a7020b5a4b7274cecb1c0

Spec review commit: 27fd585f482f8863c480e6f46e021155dec790b5

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-7 | MAJOR | SPEC | base | spec.md, AC2, AC3 and AC5 (first clause of each *Refuted by:*); Non-goals, first bullet; Definition of Done, first bullet | Each of these criteria says "the protocol requires", but its refuting case is something that happens while questions are being asked: "a candidate that brings fewer questions onto the frontier is selected", "an equally ranked candidate blocking less build work … is selected", "a real second alternative is omitted". Nothing in this change can see such an event. The Non-goals rule out automating judgments about prerequisites and unblocking and checking the quality of single questions, and the DoD's tests read only the protocol text. A WORKFLOW section that leaves out the ranking or the alternatives produces no "selection" for a test to catch, and a section that has them does not stop an agent from choosing badly. AC1, AC4 and AC7 instead state their refuting case as a property of the text ("is eligible", "must wait"). As written, AC2, AC3 and AC5 have no input and state that make them fail, and phase 3 cannot name the fault their tests must catch (prompts/03-plan.md, criterion ledger). | Opus | in spec | — |
| S-8 | MAJOR | SPEC | base | spec.md, Definition of Done, first bullet; AC8 | "Tests that detect missing or inconsistent declared protocol rules" relies on a declaration that does not exist. research.md found nothing that checks question order or wording, and decisions/gates.yaml has no such entry. Whoever builds it has to decide four things. (a) Where a rule is declared: a registry file, markers in the prose, or a list inside the test. (b) What "inconsistent" means between the WORKFLOW prose and a prompt's restatement: the same sentence, a shared key phrase, or something else. (c) Which files are scanned: the four the DoD names, every file under prompts/, AGENTS.md, or the handover skill. (d) Whether this becomes a gate in decisions/gates.yaml or stays a test under make verify. Choice (b) alone decides whether AC8's "a restated rule conflicts with the workflow" can be detected: a key-phrase check passes a restatement that keeps the phrase and contradicts it in the next sentence. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | base | spec.md, preamble of the acceptance criteria, AC4, AC5, Definition of Done second bullet; docs/WORKFLOW.md lines 216–218; prompts/03-plan.md lines 32, 36–37 and 45–47 | The spec covers "every question an agent puts to a person, across phases", and WORKFLOW counts showing the plan card as one of them. Today the card ends "Starts unless you say stop." and needs no "ok"; only a card that widens the scope asks for one. Reading A: the card is a question under AC4 and AC5. It then needs a recommendation, up to two real alternatives and a last line that yes or Ja accepts, and the widening card accepts yes or Ja as well as "ok". That changes prompts/03-plan.md, which the DoD does not list. Reading B: a notice the maintainer can veto is not a question in the sense of AC4 and AC5. Then 03-plan.md stays as it is, and WORKFLOW has to say these two rules reach less far than the context rule. The DoD's file-list check passes under one reading and fails under the other. | Opus | in spec | — |
| S-10 | [AMBIGUITY] | SPEC | base | spec.md, preamble of the acceptance criteria, AC4; docs/WORKFLOW.md lines 450–467 | The ADR question asks whether the change needs an ADR (an architecture decision record), and `harness.py decide adr` records the literal answer: `y`/`n` typed in the terminal, or `--answer yes\|no` recorded "exactly as stated" from the conversation. Reading A: AC4 covers this question when an agent asks it in conversation. When the proposal is "no", the question is worded so that yes means going without an ADR. A stated "yes" then has to be recorded as `--answer no`, which breaks "recorded exactly as stated", and the WORKFLOW section on the ADR question changes. Reading B: the ADR question keeps its literal yes/no meaning and is exempt from AC4. Then the protocol has to name that exemption. The two readings produce different WORKFLOW text. | Opus | in spec | — |
| S-11 | [AMBIGUITY] | SPEC | base | spec.md, Definition of Done second bullet ("the proposed human-written AGENTS.md wording"), AC8 ("the workflow and prompts"); AGENTS.md lines 110–111; provenance.yaml lines 250–251 and 289–290 | Reading A: the pull request edits AGENTS.md, and "proposed" means the maintainer accepts the text by merging. That is how the prompts are handled, and provenance.yaml also allows them only as human-written. AGENTS.md is then in the file list. Reading B: the pull request only proposes the text, for example in its description, and AGENTS.md stays unchanged until the maintainer writes it. AGENTS.md then still says "with a recommendation and its consequence" (line 110), and questions in bead notes still carry only "context and recommendation" (line 111), with no alternatives, while WORKFLOW requires up to two. AC8 covers only "the workflow and prompts", so no criterion fails under either reading, and "move together" is met under A but not under B. | Opus | in spec | — |
| S-12 | MAJOR | SPEC | base | spec.md, AC7; docs/WORKFLOW.md lines 201–202 | AC7 keeps urgent questions immediate and forbids asking one before its prerequisites are settled. It is silent on an urgent question whose prerequisite is still open, for example a security question that depends on one nobody has answered yet. Either the prerequisite inherits the urgency and is asked at once, or it waits for the 15:00 block and the urgent question waits a day with it. Both satisfy AC7 as written, because a question with an open prerequisite is not "eligible". The builder has to choose, and the choice decides how long a leak-check block, or a stop that blocks every lane, can last. | Opus | in spec | — |
| S-13 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("frontier order"); Terms | Terms defines the frontier as a set, and "frontier order" is defined nowhere. Reading A: the ranking from AC2 and AC3, which puts first the question that brings the most questions onto the frontier, then the one blocking the most build work, then the oldest. Reading B: only frontier questions, each answerable on its own, in any sequence. AC6's refuting case tests only B: a question whose prerequisite is open, or one that depends on another question in the same block. A block that lists its frontier questions from lowest rank to highest breaks AC6 under A, yet passes the refuting case as written, so the ordering half of AC6 cannot fail. | Opus | in spec | — |
| S-14 | [AMBIGUITY] | SPEC | base | spec.md, AC6, AC9 ("one-question-at-a-time … remain in force"), Non-goals second bullet ("Ask the whole frontier at once"); AGENTS.md line 110 | Every question on a frontier has its prerequisites settled, so under AC6 a change with three such questions can put all three into one 15:00 block. Reading A: this is allowed. The block then asks that change's whole frontier at once, which the Non-goals exclude, and "one question at a time" holds only inside an interview, although AC9 keeps it in force and AGENTS.md line 110 says "one decision at a time" for all asking. Reading B: a block carries at most one frontier question per change. A change with k open questions then needs k days. The WORKFLOW sentence on the block differs under each reading. | Opus | in spec | — |
| S-15 | MINOR | SPEC | base | spec.md, AC3 ("blocking more build work", "the older one") | Neither tie-breaker has a measure. "Build work" could be counted in lanes, beads, plan steps or hours of appetite. "Older" needs a date that the question already has. During an interview, a question not yet asked has no record (decisions.md sets `asked:` only when it is asked), while a parked question carries the date of its bead note. Whoever writes the WORKFLOW sentence either picks a measure without saying so or copies the words and leaves the choice to everyone who asks later. AC3's refuting case cannot be judged without a measure. | Opus | in spec | — |
| S-16 | MINOR | SPEC | base | spec.md, AC5 ("up to two real alternatives") | AC5 covers one or two real alternatives. It is silent where three or more exist: which two are named, and whether the question says that others were left out. Its refuting case ("a real second alternative is omitted") does not catch a third alternative dropped without a word. That is exactly the case where cutting the list down narrows what the maintainer can choose. | Opus | in spec | — |
| S-17 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC6, Definition of Done second bullet; AGENTS.md line 111; tools/claude-code/skills/handover/SKILL.md lines 69–70 | AGENTS.md requires every open question for the maintainer to be written into its bead's notes at once, and the handover collects them under "Needed from the maintainer", each with its recommendation and consequence. Reading A: writing a question into a bead note or a handover counts as putting it to a person. A question whose prerequisite is open may then not be written there yet, which contradicts "written at once". The handover lists only frontier questions, in frontier order and with alternatives, so the handover skill changes too, and the DoD does not list that file. Reading B: bead notes and handovers are a parking record, and the frontier rule applies only once a question is actually put to the maintainer, in an interview, a 15:00 block or a conversation. The handover then still lists questions under "Needed from the maintainer" that cannot be answered yet. The two readings change different files. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6731 commits, 12 rules.

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6735 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1414 files, 6738 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-12-05

Spec fingerprint: sha256:62a96f89fa8fe4ca6118aedd442e3d1d3e7b39b9a2904fa8d5006f6b12b708f3

Spec review commit: 02d8ea184e226ed3a98ae06b5061755771ee6098

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-18 | [AMBIGUITY] | SPEC | base | spec.md, preamble ("a widening card asks a question"); AC4, AC5, AC9; Definition of Done, second bullet; prompts/03-plan.md lines 41–47 | Making a widening plan card a question brings it under every rule below: AC4's yes-or-Ja equal to ok, AC5's recommendation with up to two real alternatives, and the retained context and downside requirements. prompts/03-plan.md today gives the card six fixed lines (`For you:` … `Starts unless you say stop.`) with no context parts, options, recommendation or downside, and its widening variant only asks for the maintainer's "ok" in its last line. Reading A: the widening card is restated as a full protocol question, so prompts/03-plan.md is rewritten and moves with the other files. Reading B: the card keeps its form and only the last line gains yes/Ja, so context parts and alternatives stay off the card. The Definition of Done names three files, neither reading's edit; the form a widening card takes is left for phase 4 to invent, and "move together" is judged differently under each reading. | deepseek-v4.1-flash | in spec | — |
| S-19 | MINOR | SPEC | base | spec.md, preamble ("Recording a question in bead notes or a handover parks it immediately"); AC3 | AC3 measures age by the date a question was "first recorded in a bead note or `asked:`", while the preamble counts a handover as a place where a question is recorded. Two readings: a question standing only in a handover's "Needed from the maintainer" (tools/claude-code/skills/handover/SKILL.md lines 69–70) is recorded and its date counts in the tie-break, or it is unrecorded and ranks after recorded ones. AC3's refuting case accepts either sentence, so the WORKFLOW wording and the tie-break test settle silently which recordings carry a date. | deepseek-v4.1-flash | in spec | — |
| S-20 | MINOR | SPEC | base | spec.md, AC5 and AC10 ("up to two real alternatives"; "only one real alternative exists") | Neither criterion covers a question with no real alternative — one where the recommendation is the only defensible option, as a security or repo-fact decision can be. AC5 requires the limitation to be stated only when exactly one alternative exists, and its refuting case tests the one- and two-alternative cases, so a question naming a recommendation alone is neither required to say so nor refuted. Whoever writes the alternatives sentence must decide whether the zero case is stated the way the one case is, and no test distinguishes the two choices. | deepseek-v4.1-flash | in spec | — |
| S-21 | MINOR | SPEC | base | spec.md, AC6 ("including at most the first frontier question per change"); preamble ("across phases and conversation") | AC6 caps a 15:00 block at one frontier question per change, but the preamble puts ordinary conversation questions in scope, and such a question can concern no change or several. Reading A: a question belonging to no change is unconstrained, so the block may carry any number of them. Reading B: every question is attributed to one change, so the cap still binds. The block sentence and its test differ under the two, and a block of several unattributed questions passes under A. | deepseek-v4.1-flash | in spec | — |

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6740 commits, 12 rules.
## Phase 2a — Opus 5.5 (Opus re-check of the fallback review, same round), 2026-12-05

Spec fingerprint: sha256:62a96f89fa8fe4ca6118aedd442e3d1d3e7b39b9a2904fa8d5006f6b12b708f3

Spec review commit: 02d8ea184e226ed3a98ae06b5061755771ee6098

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-22 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("would bring the most open questions onto the frontier"); decisions.md, detail S-6 | Which open questions join the frontier once a question is settled often depends on the answer. In a design tree, answering "A" opens the questions under A and makes the ones under B moot. Reading A: count the questions that join if the recommended answer is taken. Reading B: count every open question that has this one as a prerequisite, whatever the answer. Example: Q-X opens one question if its recommendation is taken and four if its alternative is, while Q-Y opens two under any answer. Reading A asks Q-Y first; reading B asks Q-X first. The WORKFLOW sentence and every later ranking differ between the two. AC2's refuting case ("a candidate that brings fewer questions onto the frontier") cannot be judged until a reading is chosen. | Opus | in spec | — |
| S-23 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("listing them", "independently answerable", "at most the first frontier question per change") and AC9; decisions.md, detail S-14 ("'one question at a time' holds per change"); prompts/01a-interview.md line 33; AGENTS.md line 110 | Reading A: the 15:00 block is shown all at once as a list holding at most one question per change. "Independently answerable" and S-14's "holds per change" point this way. Under A, the existing rule ("A list of twelve gets one answer for the first and silence for the rest"; "Ask one decision at a time") stops applying across changes. A WORKFLOW or 01a text that says so is a changed instruction that narrows the rule, so it refutes AC9. Reading B: the block is a ranked queue that is still put to the maintainer one question at a time. AC9 then holds unchanged, but S-14's per-change scope is written nowhere. The spec cites neither S-14 nor that scope, so the block sentence and 01a's "One question at a time" come out differently under each reading. Under A, AC6 and AC9 cannot both be green. | Opus | in spec | — |
| S-24 | [AMBIGUITY] | SPEC | base | spec.md, preamble ("every question an agent puts to a person, across phases"), AC4, AC5, AC8, AC10; Definition of Done, second bullet; prompts/04-implement.md lines 74–98 | By day, phase 4 "asks with the block below" once twice the appetite is reached. The block proposes continue, cut, park or drop and recommends one, so every such question shows three alternatives. "Continue" also needs the maintainer to name a new appetite as a total ("Only the maintainer answers continue"). Reading A: this stop is a question under the new rules. The block then names only the two strongest alternatives plus how many it left out (AC10). A yes to a recommended "continue" (AC4) then has to accept an appetite the proposal names, which takes setting the new total away from the maintainer. prompts/04-implement.md, which the DoD does not list, would then change. Reading B: like the plan card, the stop is a checkpoint outside these rules, and the preamble would have to name it the way it names the plan card. If 04-implement.md is left as it is, it is a restatement that conflicts with the workflow under A (refuting AC8) and passes under B. | Opus | in spec | — |
| S-25 | MINOR | SPEC | base | spec.md, AC6 ("When questions are collected in the 15:00 decision block"); docs/WORKFLOW.md lines 198–200 | WORKFLOW collects "Questions and merge requests" into the 15:00 block, "each in the protocol's form". The spec does not say whether a merge request is a question under AC6. If it is, it counts toward the change's one-question cap and takes a place in the ranking of criteria 2 and 3, where it brings no question onto the frontier and so ranks after every question that does. If it is not, merge requests stand outside the ranking and the cap. Whoever writes the block sentence picks one without saying so, and no refuting case tells the two apart. | Opus | in spec | — |
| S-26 | MINOR | SPEC | base | spec.md, AC8 ("the workflow and prompts"), AC6, AC11; Definition of Done, second bullet; templates/agents-working-pace.md lines 1–5 and 17–21; scripts/kit/manifest.yaml lines 353–355 | The kit template's header calls it "the portable form of the working-pace rules in this repository's docs/WORKFLOW.md". It restates the decision block: questions are collected "each with its context and a recommendation", and a security question, leak-check block or every-lane stop "is asked at once". After this change, WORKFLOW's block has a ranking, a one-question-per-change cap and alternatives, and an urgent question's open prerequisite is asked first. AC8 covers only "the workflow and prompts" and the DoD names three files, so nothing says whether the template changes with them. The implementer has to decide that alone. If it is left unchanged, repositories that adopt the kit get the old block rule, and no criterion goes red either way. | Opus | in spec | — |

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1443 files, 6853 commits, 12 rules.

Stage-2 call, 2026-12-07: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1443 files, 6856 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_question_frontier.py::test_adr_answer_remains_literal` (not yet written)
> `tests/test_question_frontier.py::test_decision_block_frontier_order` (not yet written)
> `tests/test_question_frontier.py::test_existing_question_safeguards_remain` (not yet written)
> `tests/test_question_frontier.py::test_extra_alternatives_are_counted` (not yet written)
> `tests/test_question_frontier.py::test_first_appetite_checkpoint` (not yet written)
> `tests/test_question_frontier.py::test_frontier_maximizes_new_questions` (not yet written)
> `tests/test_question_frontier.py::test_frontier_requires_settled_prerequisites` (not yet written)
> `tests/test_question_frontier.py::test_frontier_tie_breaks` (not yet written)
> `tests/test_question_frontier.py::test_kit_points_to_decision_block` (not yet written)
> `tests/test_question_frontier.py::test_merge_requests_are_separate` (not yet written)
> `tests/test_question_frontier.py::test_no_defensible_alternative_is_information` (not yet written)
> `tests/test_question_frontier.py::test_question_rule_restatements_agree` (not yet written)
> `tests/test_question_frontier.py::test_real_alternatives` (not yet written)
> `tests/test_question_frontier.py::test_second_appetite_checkpoint` (not yet written)
> `tests/test_question_frontier.py::test_unattached_question_grouping` (not yet written)
> `tests/test_question_frontier.py::test_urgent_prerequisite_inherits_urgency` (not yet written)
> `tests/test_question_frontier.py::test_urgent_questions_keep_frontier` (not yet written)
> `tests/test_question_frontier.py::test_widening_card_yes` (not yet written)
> `tests/test_question_frontier.py::test_yes_and_ok_accept_shown_downside` (not yet written)
> ```

Stage-2 call, 2026-12-07: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1443 files, 6856 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_question_frontier.py::test_adr_answer_remains_literal` (not yet written)
> `tests/test_question_frontier.py::test_decision_block_frontier_order` (not yet written)
> `tests/test_question_frontier.py::test_existing_question_safeguards_remain` (not yet written)
> `tests/test_question_frontier.py::test_extra_alternatives_are_counted` (not yet written)
> `tests/test_question_frontier.py::test_first_appetite_checkpoint` (not yet written)
> `tests/test_question_frontier.py::test_frontier_maximizes_new_questions` (not yet written)
> `tests/test_question_frontier.py::test_frontier_requires_settled_prerequisites` (not yet written)
> `tests/test_question_frontier.py::test_frontier_tie_breaks` (not yet written)
> `tests/test_question_frontier.py::test_kit_points_to_decision_block` (not yet written)
> `tests/test_question_frontier.py::test_merge_requests_are_separate` (not yet written)
> `tests/test_question_frontier.py::test_no_defensible_alternative_is_information` (not yet written)
> `tests/test_question_frontier.py::test_question_rule_restatements_agree` (not yet written)
> `tests/test_question_frontier.py::test_real_alternatives` (not yet written)
> `tests/test_question_frontier.py::test_second_appetite_checkpoint` (not yet written)
> `tests/test_question_frontier.py::test_unattached_question_grouping` (not yet written)
> `tests/test_question_frontier.py::test_urgent_prerequisite_inherits_urgency` (not yet written)
> `tests/test_question_frontier.py::test_urgent_questions_keep_frontier` (not yet written)
> `tests/test_question_frontier.py::test_widening_card_yes` (not yet written)
> `tests/test_question_frontier.py::test_yes_and_ok_accept_shown_downside` (not yet written)
> ```

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1444 files, 6862 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1444 files, 6864 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1444 files, 6864 commits, 12 rules.

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1444 files, 6866 commits, 12 rules.
