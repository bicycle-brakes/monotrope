---
title: "Findings — question-frontier"
category: findings
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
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
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1–AC4 ("the protocol", "the interview and spec prompts"); Definition of Done, second bullet | It is unclear which questions the three rules cover. Reading A: they cover every question an agent puts to a person, as ADR 0018's context rule does (docs/WORKFLOW.md lines 215–218; AGENTS.md lines 105–106 list interviews, spec decisions, review ambiguities, plan cards and conversation). Then AGENTS.md line 110 ("one decision at a time, with a recommendation and its consequence") must change too. So must the yes/no ADR question, the merge requests in the 15:00 block, and the review `[AMBIGUITY]` rows, where the reviewer names readings and must not recommend. That is more than the three files the DoD names. Reading B: they cover only interview questions and the spec's `[DECISION]`s. Then the WORKFLOW section has to say these rules reach less far than its context rule, and AGENTS.md keeps "a recommendation" with no alternatives. The two readings give different file lists, so the DoD's file-list check passes under one and fails under the other. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC3; decisions.md Q-1 answer ("Mache a, aber gebe 2 Alternativen") | The maintainer's words "gebe 2 Alternativen" ("give 2 alternatives") can be read two ways. Reading A: two alternatives besides the recommendation, so three options per question. This is the recorded paraphrase and AC3. A decision with only two real options must then be padded with an invented third, for example a `[DECISION]` of "two plausible readings" or the yes/no ADR question. The singular "What is lost: <what the other option would have given>" in the prompts/02-spec.md form also stops fitting. Reading B: two options in all, one of them recommended. Then the protocol needs a recommendation plus at least one alternative, and a protocol written that way is refuted by AC3 as drafted. research.md, "What is unclear", left this open, and only the recorder's paraphrase settles it. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC1 and AC5 ("retains one question at a time"); Non-goals, second bullet; docs/WORKFLOW.md "One decision block a day" | The WORKFLOW section has no "one question at a time" rule to retain. That rule is only in prompts/01a-interview.md line 33 and AGENTS.md line 110. Instead the section collects every question into one block at 15:00, and urgent ones are "asked at once". Reading A: the frontier rule orders questions inside the interview only, and the 15:00 block still collects several questions. Those can include several from one change's frontier, which is the whole-frontier round the Non-goals exclude. Reading B: the frontier rule also governs the block. Each block then carries at most one frontier question per change, so an interview of N dependent questions takes N days, and AC5 brings "one question at a time" into WORKFLOW. Under either reading, the urgent "asked at once" exception lets a question be asked before its prerequisites are settled. Read literally, that already refutes AC1 unless the spec says whether the exception stands. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-4 | MAJOR | SPEC | base | spec.md, AC2 and AC5; prompts/02-spec.md lines 88, 99 and 107; docs/WORKFLOW.md line 208; prompts/01a-interview.md lines 55–61 | Today the accepting answer is "ok": the 02-spec.md form has `If you say "ok"`, and its answers are "ok · option N · change criterion N to … · no, because …". Each question also "asks which downside the maintainer accepts". The spec does not say whether "yes" replaces "ok", sits beside it as a synonym, or only describes how the last line of the question is worded. It also does not say whether a yes accepts the recommended option's shown downside too, or whether the downside still needs its own answer. A "which downside" question cannot be answered with yes. The implementer has to decide both points, and that choice decides whether AC5 ("contradicts the downside requirement") goes red. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-5 | [AMBIGUITY] | SPEC | base | spec.md, AC4 ("While the question protocol is restated … those forms carry the same three rules"); Definition of Done, first and second bullets | Reading A: each prompt states all three rules in its own text. Then prompts/02-spec.md gains a frontier rule even though it writes the spec's `[DECISION]`s as a list in one document and today only points to WORKFLOW for the protocol (line 97). Reading B: the "While" clause applies only to rules a prompt already restates, and a pointer to WORKFLOW counts as carrying a rule. Then 02-spec.md changes only its question form, and the frontier rule lives in 01a-interview.md and WORKFLOW. A 02-spec.md with no frontier sentence passes AC4 under B and fails it under A. The DoD's "tests that detect missing protocol rules" check different files under each reading. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
| S-6 | MINOR | SPEC | base | spec.md, Terms; AC1 ("the question that unblocks the most") | The spec defines the frontier but not what "unblocks" counts. It could be the open questions that join the frontier once this one is settled, every question below it in the design tree, or the build work it frees. Nothing says what decides between two equal candidates. Whoever writes the WORKFLOW sentence will pick one without saying so, or copy the phrase and leave the choice to every later interviewer. | Opus | answered — [DETAIL] (decisions.md, round 1) | — |
