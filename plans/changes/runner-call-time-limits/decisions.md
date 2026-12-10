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

## Flash spec round — settled by the orchestrator (2026-12-10)

Twenty-nine rows of the cheap first round (deepseek-v4.1-flash, five passes), all taken; they fall into nine groups. Each settlement stays inside the bead's text (D7, D9) and the details above; where it replaces a detail above, it says so. The Opus round reviews the result.

- **FS-1 · the covered calls (F1-1):** covered are the `run_codex` calls with verb draft, implement, repair and review — for review the phase-6 review, its language retry and the loop-mark call — and the `run_work_model` calls for explore, draft, implement and repair. The review loop's reviewers through Pi (`run_reviewer`, `REVIEWER_MINUTES`, one shared round deadline) are not covered and keep their limit; "review" in this change is the Codex verb.
- **FS-2 · no criterion on route limits (F1-2, F2-2, F3-4, F4-3, F5-5):** the criterion on a route's own limit goes: no input in this tree can refute it. The sentence in the overlap detail above stays as a note for the merge — when model-registry-routes lands, its declared route limit takes precedence and that lane's merge of `main` settles the order — and this change builds no reader for a route-level key.
- **FS-3 · "effective minutes" (F1-3):** the limit that applied to the call, in whole minutes — the configured value or the default. Covered calls take no round deadline, so nothing clamps it. Elapsed time is not part of the record.
- **FS-4 · one timeout record per call, and the attempt block says so too (F1-4, F2-4, F3-1, F4-1, F5-2):** every covered call that reaches its limit gets one line of its own in the artefact that carries its call line, directly below that line, in a grammar of its own (date, verb, route, limit in minutes); the fixed call line and its readers stay unchanged. This holds for the verbs without an attempt chain as well: the review calls write it into `findings.md`, explore into the artefact its call line went to. Where an attempt chain exists (draft, implement, repair), the attempt block additionally names the outcome as timed out with the same three facts instead of an ordinary failure. So the criterion on the phase artefact applies to every covered call and the criterion on the attempt record only to the chained verbs; each can fail alone. `## Time used` and `scripts/time_records.py` stay as they are: accepted or rejected, no entry for a failed call.
- **FS-5 · "route" (F3-2, F4-2):** the record carries what the call line carries: the route label where the call line has one (`codex`, `codex-repair`, `glm`, `sonnet`, `haiku`, `stage-1`), and the endpoint name for the review calls, whose line has no route label.
- **FS-6 · the configuration (F1-5, F1-6, F1-7, F1-8, F1-9, F2-6, F3-3, F3-5, F4-4, F5-1, F5-3, F5-4):** one top-level block `call_limits` in `model-endpoints.yaml` with exactly the keys `explore`, `draft`, `review`, `implement`, `repair`, each a positive whole number of minutes, read as `spec_review.call_limit_minutes` is read (a boolean, a fraction, a string, zero or a negative number is refused). This replaces "positive finite number" in the detail above: whole minutes only. An absent block, or an absent key, gives the default. A block that is not a mapping, a key that is none of the five, or an invalid value refuses; the refusal names the setting as `call_limits.<key>` (or `call_limits` for the block). The whole block is read and checked at each covered call before its model starts, so one invalid entry refuses every covered call, not only that verb's — a broken configuration is not half-used. The file is a held path: the orchestrator adds the block with the five defaults before the implementation attempt, as its own commit, and the implementer's tests work on planted declarations; the Definition of Done's line on the file is met by that commit.
- **FS-7 · the stop criterion (F2-1):** the testable form: a child process that stays in the call's process group is gone once the stopped call returns, and the return comes within the existing drain bound. A descendant that left the group is abandoned as today and is outside the criterion.
- **FS-8 · how a work-model call knows its verb (F2-3):** `run_work_model` gets a required verb argument, passed by each of its call sites, as `run_codex` has; no inference from the enclosing function. A covered call without a verb cannot be written.
- **FS-9 · "the diagnostic" (F2-5):** the text of the timeout error names the verb and the limit in minutes. That one text is what the attempt block quotes and what reaches standard error when the timeout leaves the verb; both channels are judged by it.

## Not measured

- How long today's calls take per verb; the defaults are the maintainer's, not derived from run times.
- What the 126 existing test references assert about timeouts (the exploration did not read the tests).
