---
title: "Decisions — runner-call-time-limits"
class: bounded
status: accepted
implementation_status: done
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-13
updated: 2026-12-13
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

## Q-1 · Ambiguity 2a-1 — a timeout continues as a failed call does today, per verb

asked: 2026-12-10
answer: "lass das durchgehen"
answered_by: maintainer
status: answered
context: |
  Topic: what the attempt chain does after a covered call reaches its limit.
  Intention: the change adds a limit and a record, and no new behaviour of the chain.
  Today: in `run_attempts` (`scripts/stage2.py`), which implement and repair use, a failed model call is restored and then raises, so the run stops with the restart advice; only a failed post-run check moves on to the next route. Draft is the only verb that goes to the next route after a failed call. The spec's criterion 9 says "continues as for a failed call" and its refutation names a "skipped available retry"; an earlier detail in this file says the chain "moves on as today (a second Codex attempt, then the fallback route)", which holds for draft only. Spec-review row 2a-1. Offered: A — a timeout behaves per verb exactly as a failed call does today (the orchestrator's recommendation); B — a timeout moves on to the next route for implement and repair too. The orchestrator put all eight rows of the round to the maintainer with one recommendation each (chat, 2026-12-10 11:57 UTC) and asked whether he agrees with all eight; the maintainer answered "lass das durchgehen" for them. That the answer accepts each recommendation is the orchestrator's reading.
  Repository change: a timeout is a failed call: draft moves on to its next route, implement and repair stop with the restart advice, explore and the review calls fail as today. The criterion's refutation is worded per verb, and the earlier detail's "moves on as today" is read as "behaves as today".
  Architecture change: none.

In the context of per-verb call limits, facing a chain that treats failed calls differently per verb, we decided that a timeout follows today's failed-call path of its verb, to keep the change to a limit and a record, accepting that a Sonnet timeout in implement does not fall through to Codex. — 2026-12-10

## Q-2 · Ambiguity 2a-4 — spec review stays outside

asked: 2026-12-10
answer: "lass das durchgehen"
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec-review calls, which also go through `run_work_model`, are covered calls.
  Intention: an invalid `call_limits` block cannot stop the spec-review gate, and spec review keeps the limit it has.
  Today: spec review calls `run_work_model` and has its own setting `spec_review.call_limit_minutes` (30 minutes). FS-8 above gives `run_work_model` a required verb. Spec-review row 2a-4. Offered: A — the block is checked wherever `run_work_model` resolves a verb's limit, so spec review refuses on an invalid block; B — spec review never reads `call_limits` (the orchestrator's recommendation). Asked and answered together with Q-1; the reading of the answer is the orchestrator's, as there.
  Repository change: spec review passes its own verb, is not a covered call, keeps `spec_review.call_limit_minutes` and never reads or checks `call_limits`.
  Architecture change: none.

In the context of a shared call function, facing a new block that could refuse an uncovered verb, we decided that spec review never reads `call_limits`, to keep its gate independent, accepting two places where a limit in minutes is configured. — 2026-12-10

## Q-3 · Ambiguity 2a-5 — a YAML null counts as not set

asked: 2026-12-10
answer: "lass das durchgehen"
answered_by: maintainer
status: answered
context: |
  Topic: what an empty `call_limits:` line or a key without a value (`explore:`) means.
  Intention: the new block is read the way the existing limit setting is read.
  Today: `spec_review_call_config` treats a null block and a null value as absent. The spec's criterion 3 (absent gives the default) and criterion 4 (not a mapping, or not a positive whole number, refuses) disagree on a null; FS-6 above says the block is read as `spec_review.call_limit_minutes` is read. Spec-review row 2a-5. Offered: A — a null refuses; B — a null counts as absent and gives the default (the orchestrator's recommendation). Asked and answered together with Q-1; the reading of the answer is the orchestrator's, as there.
  Repository change: a null block and a null value count as absent and give the default; criterion 4 refuses only a present value that is not a positive whole number, a present block that is not a mapping, and an unknown key.
  Architecture change: none.

In the context of the `call_limits` reader, facing two criteria that disagree on a null, we decided that a null is absent, to match the existing reader, accepting that a key left without a value silently gets the default. — 2026-12-10

## Spec review round 1 — the five other rows (maintainer, 2026-12-10)

Put to the maintainer in the same message as Q-1 to Q-3, each with the orchestrator's recommendation, and answered by the same "lass das durchgehen"; the same reading applies.

- **2a-2 (MAJOR), taken:** no attempt block is built for implement and repair. The criterion on the attempt record applies to draft only, where a failed call writes such a block today; for implement and repair the timeout line under FS-4 and the text of the raised error carry the verb, the route and the limit.
- **2a-3 (MAJOR), taken:** `review_audit_only` accepts the timeout line beside the call line, so a timed-out review call does not block the next `review` run. This is the one existing reader the change touches; FS-4's "readers stay unchanged" holds for the readers of the call line's own grammar.
- **2a-6 (MINOR), taken:** the criterion that a timeout is not taken for a rate limit goes: no covered call reaches the rate-limit handling, so it cannot go red.
- **2a-7 (MINOR), taken:** an invalid `call_limits` refuses before the call line is written, so no call line stands for a call that never ran.
- **2a-8 (MINOR), taken:** the timeout line is appended as the runner's next record in the artefact, after the call line; "directly below" is dropped, since a model may have written to the file in between.

## Q-4 · Row 2a-9 — the timeout line is written after the recovery's safety check

asked: 2026-12-10
answer: "B"
answered_by: maintainer
status: answered
context: |
  Topic: when the timeout line of an implement or repair call is written relative to the failed call's recovery check.
  Intention: no record of the runner is written through a link the attempt planted outside the worktree.
  Today: in `run_attempts` (`scripts/stage2.py`) a failed call's recovery first checks every destination, findings.md included (`preflight_recovery`); a `RestorationRefused` then stops with nothing written and nothing restored. Spec-review round 2, row 2a-9 (MAJOR): criterion 6 requires a timeout line for every covered timeout and names neither order. Input: a Codex implement or repair attempt replaces `plans/changes/<name>/` with a link to a directory outside the worktree, then reaches its limit. Offered: A — the line is appended as soon as the timeout is caught, before the check, and so writes through the link; B — the line is written after the check, through the attempt's record writer, so a refusal leaves no line (the orchestrator's recommendation). The maintainer answered "B".
  Repository change: for implement and repair the timeout line is written after the recovery's safety check, through the attempt's record writer. When the check refuses, the run stops with the refusal as today and no timeout line is written; criterion 6 excepts that refusal in its refutation, as criterion 9 does.
  Architecture change: none.

In the context of a timed-out implement or repair call, facing a record that could be written through a planted link, we decided to write the timeout line only after the safety check, to keep every runner write inside the worktree, accepting that a refused recovery leaves no timeout line. — 2026-12-10

## Q-5 · Row 2a-10 — the timeout line begins with its own words

asked: 2026-12-10
answer: "A"
answered_by: maintainer
status: answered
context: |
  Topic: the first words of the new timeout line.
  Intention: no existing count or report changes because of the new line.
  Today: `stage2_runs.measure` (`scripts/stage2_runs.py`) counts every line that begins `Stage-2 call, ` as one Stage-2 call, and the run report prints that count as `Stage-2 calls: clean / total`; `findings_reader.scan` (`scripts/findings_reader.py`) reads a line in the `Stage-2 call, <date>: ` shape as a call line and turns any other line beginning `Stage-2 call,` or `Stage-2 call:` into a gap that leaves the per-model report incomplete. Spec-review round 2, row 2a-10 (MAJOR). Offered: A — the line begins with other words, such as `Stage-2 timeout, <date>: …`, so no reader sees it (the orchestrator's recommendation); B — it begins `Stage-2 call,` and both readers are changed to skip it. The maintainer answered "A".
  Repository change: the timeout line begins `Stage-2 timeout, <date>: ` and carries the label, the route and the limit in minutes; it never begins `Stage-2 call`. `stage2_runs.measure` and `findings_reader.scan` stay unchanged; the widened `review_audit_only` acceptance (2a-3) names this form.
  Architecture change: none.

In the context of a new runner record in the phase artefacts, facing readers that classify lines by their first words, we decided the timeout line begins with words of its own, to leave every existing count and report unchanged, accepting one more line form in the artefacts. — 2026-12-10

## Not measured

- How long today's calls take per verb; the defaults are the maintainer's, not derived from run times.
- What the 126 existing test references assert about timeouts (the exploration did not read the tests).
