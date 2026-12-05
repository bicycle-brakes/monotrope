---
title: "Findings — minor-rows-do-not-hold"
category: findings
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-fyf8
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — minor-rows-do-not-hold

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1411 files, 6701 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6702 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:6c3790c05d1b4740b8eb6fc0bbd7b78f3f8e5526deb0ec06a73645f02c10fe93

Spec review commit: 793aa86e21c8f0587e390e0edfe2c9332d6b05ca

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md AC2, Non-goals; decisions.md Q-1 | It is unclear whether a detail answer releases the open-ambiguity hold or only stops the review going stale. Reading A: Q-1's answer says only that answered [AMBIGUITY] and MINOR rows "do not stale the newest review". The Non-goals keep "maintainer authority over substantive decisions", and WORKFLOW §4 step 4 and the phase-2a prompt have the human settle every [AMBIGUITY]. Under this reading the row keeps refusing implement until a maintainer answers `Q-<n> · Ambiguity <row id>`, and AC2 is out of scope. Reading B (AC2 as written): the orchestrator's [DETAIL] alone releases the row. Take a round-two spec whose only open row is an [AMBIGUITY] answered by a detail: A refuses implement and B admits it. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md AC2, AC3, AC8 | It is unclear whether AC2's release of an [AMBIGUITY] row needs the exception itself to apply. Reading A: the row is released only when the only body changes since the review are eligible detail answers (AC1's condition). Reading B: any detail answer that names the row releases it, however the review is otherwise admitted. Input: after round three, one final-draft edit that changes a criterion and adds a [DETAIL] for an open [AMBIGUITY] row. A refuses and names the row. B admits it through the final-draft rule, so the orchestrator settles the ambiguity in the same edit as a substantive change. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md AC3, AC8, Open decisions second [DETAIL] | It is unclear whether body versions that only add detail answers count against the one body edit the final draft may make after round three. Today `body_edits_after_review` counts every changed body version. Input: after round three, commit 1 adds a detail answer and commit 2 edits a criterion (or the other order). Reading A: they count, so there are two edits and the review is refused as stale. Reading B: they do not count, so the criterion edit is the one final draft and is admitted. "Separate admission routes" names both routes but not how they combine across versions. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md AC8; research.md Topic (Acceptance) | The bead's acceptance asks for "a test where round 3 leaves one MINOR row ... and a test where the same answer edits a criterion and implement refuses as stale"; Q-1 accepted this recommendation for building. AC8 and the second Open-decisions [DETAIL] admit exactly that input, because one body edit after round three passes as the final draft. Reading A (bead): a round-three answer that also edits a criterion is refused. Reading B (spec): it is admitted. Under the spec, the bead's second test cannot pass. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md AC1 Refuted by | AC1's refuting case cannot go red against today's code. After round three, a single body edit is already admitted as the final draft (`_review_part`: with `rounds >= 3`, only `edits > 1` refuses). So a third-round MINOR row answered by one detail-only edit is admitted with or without this change. The spec does not name the inputs that today's code refuses and the change must admit: the newest review at round two plus a detail-only edit, or round three plus two separate detail-only commits. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md Terms (Detail answer), AC4 | The spec does not define the form a detail answer takes, so the implementer would have to invent it. Undecided: what one entry is (a single line beginning [DETAIL], or a paragraph up to the next [DETAIL]). How an entry "identifies a row": a bare ID, an ID qualified by block or round, or an ID anywhere in the text. What happens when an entry names two rows, or a row ID that occurs twice in the newest block or also in older blocks (WORKFLOW §4 lets IDs repeat across tables). Whether "states the answer and its reason" is checked at all or is only a convention. Until this is fixed, no test input can be built for AC4's "unrelated, missing or major-row reference". | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | spec.md AC5, AC9, Open decisions first [DETAIL] | AC9 requires the documents to describe the section boundary, but the spec defines neither the boundary nor an "unreadable section". Undecided: whether Open decisions ends at the next `## ` heading or at end of file. What holds when the heading is missing, duplicated, renamed, inside a fenced block, or followed by another section. Whether blank lines or a changed trailing newline around an appended entry still "preserve the reviewed section's existing text". So no input refutes AC5's "unreadable section". AC5's other case, a reviewed fingerprint in no commit, is already refused by the existing early return in `_review_part` before the exception runs, so that case cannot tell a built exception from none. | Opus | in spec | — |
| S-8 | [AMBIGUITY] | SPEC | base | spec.md Open decisions first [DETAIL]; templates/spec.md Open decisions | The template has an empty Open decisions section say "None open." Reading A (only additions; existing text must stay): the first detail answer must leave "None open." standing above it, because replacing the line voids the exception and makes the review stale. Reading B: removing the placeholder is allowed. Take a round-two spec whose Open decisions read "None open.": A refuses a clean answer that replaces the line, and B admits it. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | base | spec.md Terms, AC1, AC2, AC4 | A row may have Severity MAJOR or BLOCKER and still start its Finding with [AMBIGUITY]; `open_ambiguity_rows` reads both cells. Reading A: such a row counts as an [AMBIGUITY] row and is eligible, so at round two the orchestrator can answer a MAJOR- or BLOCKER-weight ambiguity with a detail. Reading B: its MAJOR or BLOCKER severity excludes it (AC4's "major-row reference"), so it holds as today. | Opus | in spec | — |
| S-10 | MINOR | SPEC | base | spec.md AC1; WORKFLOW §4 "The Opus re-check" | The spec does not say what happens when the newest review is a fallback block. The Opus re-check is defined as "the next spec-review call on the unchanged spec", and the admission sets `recheck` only when `stale is None`. Undecided: whether a fallback review kept current only by detail answers qualifies for the exception. Whether the inventory still lists it for an Opus re-check. Whether the next Opus call on the detail-edited spec is a re-check (no new round) or a new round. At round three a new round is refused without fourth-round authorization. | Opus | in spec | — |
| S-11 | MINOR | SPEC | base | spec.md AC9, Definition of Done | AC9 goes red only if a document says that all spec edits or all ambiguity rows pass. WORKFLOW line 2434 tells the night-run orchestrator to write non-BLOCKER answers "as [DETAIL] in decisions.md", and §4 step 4 has the maintainer answer every [AMBIGUITY]. Documents that keep either sentence next to a new exception paragraph still pass AC9, yet an orchestrator following line 2434 never triggers the exception. The Definition of Done also does not list `prompts/02a-spec-review.md` among the documents that change, although AC2 contradicts its rule "the human settles it, never you". | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6703 commits, 12 rules.
