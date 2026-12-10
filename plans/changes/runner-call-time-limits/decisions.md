---
title: "Decisions — runner-call-time-limits"
class: bounded
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-10", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# runner call time limits — Decisions

## SKIP · interview

status: skipped
reason: "Bounded change whose content the maintainer set in the bead (decisions D7 and D9 of 2026-12-09, coding-harness-yv9i.7): every run_codex and run_work_model call of the runner gets a finite, configurable limit, 30 minutes for explore, draft and review and 60 minutes for implement and repair, and a call stopped by its limit is recorded as timed out; run under the standing grant for bounded changes of 2026-11-25."

## Details decided by the orchestrator (2026-12-10)

- **[DETAIL] Where the values live.** One block in `model-endpoints.yaml`, read at call time in the way `spec_review_call_config` reads `spec_review.call_limit_minutes`: a limit in minutes per verb (explore, draft, review, implement, repair). A missing block or key gives the bead's default (30, 30, 30, 60, 60). A value that is not a positive finite number refuses the call by name before any model starts; there is no way to configure "no limit". Bead coding-harness-phop (every runner time limit in one checked configuration) takes the block over later; this change does not build that configuration.
- **[DETAIL] Which calls.** Every `run_codex` call (draft, implement, repair, the review calls including the resumed ones and the loop-mark call) and every `run_work_model` call (explore, draft, implement, repair). The spec-review call keeps its own configured limit. The research swarm's seats and `scripts/research_capture.py` are out of scope: they have their own limits (archived change swarm-time-limits). The outer job cap of 90 minutes and the 20-minute agent turn belong to the supervisor core.
- **[DETAIL] The message names the real figure.** Each call passes its own limit text, so a stopped call says which verb's limit stopped it and after how many minutes; the fallback text "the reviewer time limit after 45 minutes" no longer appears for these calls.
- **[DETAIL] Timed out is its own record.** A call stopped by its limit is written into the phase's artefact and the attempt record as timed out, with the verb, the route and the minutes — not as an ordinary failed call. For the attempt chain it counts as a failed call: it is put back and the chain moves on as today (a second Codex attempt, then the fallback route). `StepTimedOut` stays a kind of `CallFailed`; a timed-out call is still never read as rate-limited. Whether `scripts/time_records.py` needs a third result besides accepted and rejected is for the spec to settle from the code; the exploration did not trace it.
- **[DETAIL] One limit per call, not per attempt chain.** The limit bounds one model call. Three attempts of 60 minutes may therefore take three hours; bounding the whole job is the supervisor's cap.
- **[DETAIL] The stopped process group is killed as today.** The existing mechanism of `launch()` (own session, group kill, bounded drain) is used; no second kill path.
- **[DETAIL] Overlap with model-registry-routes.** The bead's note says that lane (coding-harness-psfl, not merged) applies a declared route limit (`timeout_seconds`) in every work verb. This change is built on `origin/main` (4391cf392), where no such limit exists. It is written so that a route's own declared limit, once that lane is merged, takes precedence and the per-verb value here is the fallback; the conflict is resolved by merging `main`, not by restating that lane's work. Not read for this record: the routes lane's code.

## Not measured

- How long today's calls take per verb; the defaults are the maintainer's, not derived from run times.
- What the 126 existing test references assert about timeouts (the exploration did not read the tests).
