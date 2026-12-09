---
title: "Findings — phase6-mark-meaning"
category: findings
status: draft
implementation_status: none
date: 2026-12-09
created: 2026-12-09
last_reviewed: 2026-12-09
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-h9a7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — phase6-mark-meaning

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1492 files, 7194 commits, 12 rules.

Stage-2 call, 2026-12-09: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1495 files, 7199 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-09

Spec fingerprint: sha256:52d1e5e98b1c3fc00a82c3503684417a02705dec68b31d2151df05a5aa0a839d

Spec review commit: fee669e8081872e93971568a01dec23bf44e9ed6

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, Terms, AC1 and AC3; decisions.md Q-1 | The spec does not say what `agree` judges when a row's status is right but its recorded reason is not. Terms defines the disposition as the status "and its supporting reason". decisions.md Q-1 defines it as "its status: fixed or rejected". Reading A (status only): a row `rejected — unreachable: <reason X>` that the reviewer finds harmless for a different reason is marked `agree`. So is a row `fixed — tests/…::test_x` whose fault is gone although the named test does not exercise it. The queue admits both. Reading B (status and reason): both rows are marked `disagree`, and the queue refuses the change. A `fixed` row whose finding the reviewer judges was never a fault splits the same way. Under A it is `agree`, because no fault remains. Under B it is `disagree`, because the recorded fix claims a fault that did not exist. The instruction text that AC1 and AC3 require has to pick one reading, and that choice decides whether such changes reach the queue. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC6; scripts/enqueue_pr.py:660-661 | AC6 can be read as needing a new diagnostic or as needing none. Today `released_problems` refuses with "phase 6 disagrees with released loop row L1-3: disagree — …", which names neither the disposition nor the original finding. Reading A (the Refuted-by line decides): this message already passes, `scripts/enqueue_pr.py` needs no change for AC6, and the test only pins the refusal. Reading B (the clause "refuses it as a disagreement with its disposition" decides): the message has to name the recorded disposition, such as the row's Status cell, so the code changes. Under B the spec still states no refuting case for a message that names neither the disposition nor the finding, so that half of the criterion cannot go red. | Opus | in spec | — |
| S-3 | MINOR | SPEC | base | spec.md, AC4 | AC4's refutation does not cover the queue half of the criterion. Take a workflow text that deletes "Nothing is netted: the reviewer's view of the loop's rows is the information", states the disposition meaning of both marks, and says nothing about the queue. It does not present disagreement as "merely informational" and gives no other meaning, so it passes the Refuted-by line. It still fails the requirement that the text state that disagreement prevents queue admission. The spec names no input that turns this half red. | Opus | in spec | — |
| S-4 | MINOR | SPEC | base | spec.md, AC1 and AC2; scripts/stage2.py:5954, 5715 | The spec defines `agree` and `disagree` only for a fixed or rejected row. A row whose Status is `taken — <reason>` and whose `Broke a test` is filled counts as decided in `undecided()`. Such a row is released and listed in the mark request. The spec does not say what either mark means for it. The implementer therefore has to invent wording for that row in the instruction, or leave the reviewer to guess. AC7 makes the queue refuse the row either way, so only the recorded mark changes. | Opus | in spec | — |

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1495 files, 7205 commits, 12 rules.
