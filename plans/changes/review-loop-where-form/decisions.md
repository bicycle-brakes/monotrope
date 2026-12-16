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

## Decided by the agent

[DETAIL] Scope: only the prompt states the form the admission requires; the admission rule, the asked-again path the maintainer chose on 2026-12-11 and the round line's count of refused rows stay for follow-ups. Reason: the smallest change that removes the measured cause (no prompt asks for `path:line`, `research.md`), with a diff that does not collide with change routes-without-codex in `scripts/stage2.py`.

[DETAIL] The sentence lives as a constant beside `LOCATION` in `scripts/stage2_review_lenses.py`, and `focused_review_requirements` in `scripts/stage2.py` includes it, as it already includes `SELF_CHECK_SENTENCE` from the same module. Reason: rule and wording then sit side by side, and one test reads the examples out of the sentence and runs them through the rule.

[DETAIL] Phases 2 and 3 are written by hand (Opus 5.5, Claude Code), and phase 4 runs as `stage2.py implement review-loop-where-form --stage2-off "<reason>"`, Sonnet 5.5 only. Reason: the runner's `draft` verb has no working route since the Codex and GLM subscriptions ended (2026-12-15 and 2026-12-08), and without the switch a failed first implement attempt falls back to Codex.

[DETAIL] `prompts/04b-review-loop.md` also states the answer form and is not changed here: `prompts/` is `human-written` in `provenance.yaml`. The proposed sentence for its answer-format paragraph goes to the maintainer through the orchestrating session's report.
