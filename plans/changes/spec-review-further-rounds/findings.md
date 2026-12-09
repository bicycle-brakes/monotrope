---
title: "Findings — spec-review-further-rounds"
category: findings
status: draft
implementation_status: none
date: 2026-12-09
created: 2026-12-09
last_reviewed: 2026-12-09
updated: 2026-12-09
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-09"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — spec-review-further-rounds

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1487 files, 7114 commits, 12 rules.

Stage-2 call, 2026-12-09: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1490 files, 7116 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-09

Spec fingerprint: sha256:5adf5dd40fce722877e6871fde2c5a96db869c62336bdf5cc38da63f3df8273d

Spec review commit: 1ba25734d02e38d3d5bc5e0823f266b760f67cf3

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC2, AC3, AC4, AC5 | It is unclear whether a `Q-<n> · Further spec-review round 4` record can release round four. AC3 covers the Further heading only "when at least four rounds have run", and AC4 only excludes records that name a round other than the next one, so after three rounds the spec says nothing about it. Reading A: round four is released only by the `Fourth spec-review round` heading. A `Further spec-review round 4` record releases nothing, and the refusal after three rounds names `Q-<n> · Fourth spec-review round`. Reading B: the Further heading works for any next round from four on. A `Further spec-review round 4` record releases round four, and AC5's "exact required heading" after three rounds could be either heading. The two readings give different verb outcomes for the same decisions.md, and a different refusal text. | Opus | in spec | — |
| S-2 | MAJOR | SPEC | base | spec.md, AC5 and Definition of Done | AC5 only covers the refusal of the round itself. No criterion or DoD item says what `implement`'s admission refusals say once four or more rounds stand. Today `_review_part` gives the remedy "the maintainer authorizes a fourth round in decisions.md or the change is re-sliced" for three cases: a stale final draft with more than one body edit, a detail answer next to another edit, and an open BLOCKER after three rounds. For an open ambiguity it says "no further review round can run". The motivating case is four rounds and two redrafts, refused as stale. There, `implement` would tell the maintainer to add a fourth-round record, which has already been used and releases nothing, and would not name `Further spec-review round 5`. The implementer has to decide whether these texts change and what they name, and every criterion passes either way. | Opus | in spec | — |
| S-3 | MAJOR | SPEC | base | spec.md, AC8 | AC8 cannot go red for a document the change leaves untouched. Its refutation only covers "a changed instruction", and it does not name the files it governs. Three examples: `prompts/02a-spec-review.md` keeps its Gate line "at most three spec-review rounds" and never names the further-round record; the `docs/WORKFLOW.md` phase-table row 2a keeps "a fourth only by the maintainer's recorded answer"; `AGENTS.md` keeps its row unchanged. None of these is a changed instruction, so AC8 cannot refute any of them. The DoD's "agree with the admission behavior" names no check. Unlike the existing doctrine test for the Fourth form, which pins it against `FOURTH_ROUND_TITLE`, no criterion requires that the documented Further heading is the one the runner actually reads. | Opus | in spec | — |
| S-4 | MINOR | SPEC | base | spec.md, AC3, AC4, AC5 | The spec does not say how a `Further spec-review round <N>` heading is matched. Open points: prefix or whole heading, case, whether trailing text is allowed, and how <N> is written (`5`, `05`, `five`). The existing Fourth rule is a case-insensitive prefix match. If that rule is copied without a boundary after <N>, a `Further spec-review round 50` record would release round five. AC4's refuting cases (five against six) would not catch this, and AC5's "otherwise unqualified" is not defined beyond the cases it lists. | Opus | in spec | — |

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1490 files, 7121 commits, 12 rules.
