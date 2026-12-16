---
title: "Decisions — review-loop-where-form"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-76os
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-16", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — review-loop-where-form

## SKIP · interview

status: skipped
reason: The maintainer was not asked about this change. The orchestrating session of the night of 2026-12-15/16 started it under the maintainer's standing night rule of 2026-12-10 (a question that concerns only one lane and can be undone is decided by the session's recommendation and named as decided without him). The change only adds one sentence to the review loop's prompt and a test; it is undone by reverting one commit. The maintainer's earlier answer on the bead (2026-12-11, relayed by the watch session: a row without file and line goes back once to the review model for correction) is not built here and is not contradicted; it stays the follow-up (`research.md`, "The maintainer's earlier answer on the bead").

## Q-1 · Origin of loop row L2-2 set by hand

asked: 2026-12-16
answer: "Ja" (relayed by the orchestrating session, about 04:00 UTC)
answered_by: maintainer
status: answered
context: |
  Topic: the Origin cell of loop row L2-2 in this change's loop record (the provenance the repair brake reads).
  Intention: L2-2 was taken in review-loop round 2, and its reviewer wrote the Origin `impl`, which is not one of the allowed values `base` or `fix-r<N>`; review-loop and repair refuse while a taken row carries an invalid Origin, so lenses 3 to 5 and the repair could not run. The sub-agent's own edit of the record was denied by the permission check.
  Today: docs/WORKFLOW.md §4 has the orchestrator set each accepted row's Origin in the loop record by hand; no runner verb writes it.
  Repository change: none; one cell of the local loop record outside the repository changes from `impl` to `base`.
  Architecture change: none.

In the context of loop row L2-2 of change review-loop-where-form, taken in review-loop round 2 with the invalid Origin `impl` written by its reviewer, facing review-loop and repair refusing while a taken row carries an invalid Origin, we decided that the orchestrating session sets that one Origin cell to `base` by hand, to achieve that lenses 3 to 5 and the repair can run, accepting a hand edit of the loop record outside the runner. — 2026-12-16

Hand correction: the orchestrating session changed the Origin of L2-2 from `impl` to `base` (line 44 of `~/.local/state/coding-harness/stage2/review-loop-where-form@33f6a036/loop.md`) and touched nothing else, on 2026-12-16. The rejected rows L2-1, L2-3, L2-5 and L2-6 keep their reviewers' Origins; a rejected row needs no provenance.

## Q-2 · Phase 6 through the Opus reviewer agent

asked: 2026-12-16
answer: "Ja, reviewer-Agent (Empfohlen)" (dialog answer, verbatim label; relayed by the orchestrating session)
answered_by: maintainer
status: answered
context: |
  Topic: who reviews this change in phase 6.
  Intention: the change had passed its review loop and its full `make verify`, and phase 6 was next; the runner's `review` verb on origin/main can only start Codex, whose subscription ended on 2026-12-15.
  Today: phase 6 of a bounded change runs through `scripts/stage2.py review` with Codex; for slice 1 of change routes-without-codex the maintainer had already let the read-only Opus `reviewer` agent of Claude Code review, recorded by hand.
  Repository change: none beyond this change's `findings.md`, where the orchestrating session records the agent's verdict by hand in the phase-6 form of `prompts/06-review.md`.
  Architecture change: none; the runner's phase-6 route is unchanged, and change routes-without-codex rebuilds it separately.

In the context of phase 6 of change review-loop-where-form, facing a runner `review` verb that can only start Codex after the Codex subscription ended, we decided that phase 6 runs through Claude Code's read-only Opus `reviewer` agent in a fresh context, with the verdict recorded by hand in `findings.md`, to achieve a phase-6 review before the pull request, accepting a review outside the runner that has no session id, runs no tests and leaves no runner call record. — 2026-12-16

## Decided by the agent

[DETAIL] Scope: only the prompt states the form the admission requires; the admission rule, the asked-again path the maintainer chose on 2026-12-11 and the round line's count of refused rows stay for follow-ups. Reason: the smallest change that removes the measured cause (no prompt asks for `path:line`, `research.md`), with a diff that does not collide with change routes-without-codex in `scripts/stage2.py`.

[DETAIL] The sentence lives as a constant beside `LOCATION` in `scripts/stage2_review_lenses.py`, and `focused_review_requirements` in `scripts/stage2.py` includes it, as it already includes `SELF_CHECK_SENTENCE` from the same module. Reason: rule and wording then sit side by side, and one test reads the examples out of the sentence and runs them through the rule.

[DETAIL] Phases 2 and 3 are written by hand (Opus 5.5, Claude Code), and phase 4 runs as `stage2.py implement review-loop-where-form --stage2-off "<reason>"`, Sonnet 5.5 only. Reason: the runner's `draft` verb has no working route since the Codex and GLM subscriptions ended (2026-12-15 and 2026-12-08), and without the switch a failed first implement attempt falls back to Codex.

[DETAIL] `prompts/04b-review-loop.md` also states the answer form and is not changed here: `prompts/` is `human-written` in `provenance.yaml`. The proposed sentence for its answer-format paragraph goes to the maintainer through the orchestrating session's report.
