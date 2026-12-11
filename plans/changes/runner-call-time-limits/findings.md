---
title: "Findings — runner-call-time-limits"
category: findings
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — runner-call-time-limits

Stage-2 call, 2026-12-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7397 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1525 files, 7400 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1525 files, 7400 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1525 files, 7401 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1525 files, 7401 commits, 12 rules.
Stage-2 call, 2026-12-10: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1525 files, 7401 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-10

Flash round record: {"fingerprint": "sha256:24e139ef24822d865a3a7a29666e768560479e7238acc54edb2043804f3d5501", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F1-5", "F1-6", "F1-7", "F1-8", "F1-9", "F2-1", "F2-2", "F2-3", "F2-4", "F2-5", "F2-6", "F3-1", "F3-2", "F3-3", "F3-4", "F3-5", "F4-1", "F4-2", "F4-3", "F4-4", "F5-1", "F5-2", "F5-3", "F5-4", "F5-5"]}

- pass 1 (ambiguity): 9 rows
- pass 2 (testability): 6 rows
- pass 3 (contradiction): 5 rows
- pass 4 (gap): 4 rows
- pass 5 (role-free): 5 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 1, 7, 10, 12 | The covered call set is never defined; "review" names two families. Reading A: the verb "review" is the three `run_codex(…, verb="review")` calls (main review, language retry, loop marks), and the runner's reviewer calls (`run_reviewer` through Pi, `REVIEWER_MINUTES = 45` with one shared round deadline) stay out of scope, as criterion 7's "unrelated 45-minute reviewer default" suggests. Reading B: every reviewer call of the review phase is the covered "review" verb. Input: a review round with `review: 60` configured. Under A a second reviewer in the round gets only the round's leftovers (45 minus elapsed, as `remaining(deadline)` returns), which refutes criterion 10; under B each reviewer gets 60 minutes. Criteria 7 and 10 pass under one reading and go red under the other. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-2 | MAJOR | SPEC | reviewer | spec.md, criterion 11 | Criterion 11 cannot go red. "once route limits are available" names a state no input in this tree constructs: origin/main (4391cf392) declares no `timeout_seconds`, building route-limit support is a non-goal, and the routes lane (coding-harness-psfl) is unmerged. No test can supply a route-declared limit, so "Refuted by: the per-verb value overrides the route's limit" has no refuting input; the criterion states intent, not a testable criterion. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-3 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 5, 6 | "effective minutes" is undefined: (a) the configured value for the verb, (b) the seconds the call actually received, or (c) the elapsed minutes measured when the group was killed. They differ in this tree because `launch()` clamps a timeout by `remaining(deadline)` and `remaining()` returns the round's leftovers. Input: a 60-minute verb's call stopped after 12m08s under a round deadline — the record reads "60", "12.13", or "12". (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-4 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 5, 6 | Two records or one? The phase artefact already carries the fixed call line (`Stage-2 call, DATE: verb · attempt N · route R · endpoint · model · leak check …`, matched by a regex) and the `## Time used` attempt entry, whose result vocabulary is exactly `accepted` or `rejected`. Criteria 5 and 6 both demand verb, route and effective minutes, so one timeout could satisfy both. Reading A: one new timeout record is enough. Reading B: the phase artefact and the attempt record must each carry it independently. Input: a timed-out draft whose artefact gains one new line — A passes, B fails for the second record. The spec also never says whether the note may extend the fixed call line, which its regex readers would reject. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-5 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 2, 3 and Definition of Done | Where the value is configured and what its keys are called appears nowhere in the body; "a configured limit for its verb" leaves file, block and per-verb key unnamed, and DoD names `model-endpoints.yaml` only as something that "moves with the code". Reading A: one top-level block with per-verb keys, written as part of this change. Reading B: no configuration is added; only the code default is merged. Input: a maintainer writing `call_limits: {review: 45}` while the code reads `call_limit_minutes` — one spelling gives 45, the other silently falls back to 30 and criterion 2 goes red. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-6 | MAJOR | SPEC | reviewer | spec.md, criteria 2, 3, Protected areas, Definition of Done | Contradiction about who writes `model-endpoints.yaml`. The file is a protected area "held for the orchestrator's edit", and the runner's own held-path list (`RUNNER_HELD`) makes it a file a model attempt may not change; DoD simultaneously requires it in the pull request's file list. Reading A: the orchestrator adds the limit block after implementation, so the DoD item is not the implementer's to satisfy and criteria 2 and 3 are tested only against fixtures. Reading B: the implementer adds the block, and the held-path rule refuses the attempt. Input: an implement attempt that edits `model-endpoints.yaml` — the file list shows it (criterion of DoD) and the attempt is refused (protected area). (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-7 | [AMBIGUITY] | SPEC | reviewer | spec.md, criterion 3 | "refuses it by name" admits two names: the offending key or field, and the verb whose limit it is. Input: `explore: 0`. A refusal "call limits must be a positive finite number of minutes" passes under the key reading and fails under the verb reading, and criterion 3's own refutation ("is not named in the refusal") cannot be judged until one is fixed. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-8 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 2, 3 | "positive finite number" against the existing pattern. `spec_review_call_config` refuses anything but a positive whole `int`, so `2.5` and the string `"30"` are refused there. Reading A: follow that pattern, refusing `2.5` — which contradicts criterion 2, whose refutation is "a call uses the default or another verb's value", since the call would use the default instead. Reading B: accept `2.5` and run the call at 150 seconds. Input: `review: 2.5`. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F1-9 | [AMBIGUITY] | SPEC | reviewer | spec.md, criterion 3 | Scope of the refusal. Reading A: an invalid entry refuses only calls of that verb, so `draft: -1` still lets explore and implement run. Reading B: the configuration is read once before the run and any invalid entry refuses every call. Input: `draft: -1` with an explore call first — A runs explore, B refuses the run before the first model. The criterion's "before starting the model" does not say which model. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F2-1 | MAJOR | SPEC | base | `spec.md` criterion 4; `scripts/stage2.py:1133-1135` (`KILL_DRAIN_SECONDS = 5`), `:1208` ("a descendant that left the group is abandoned, not waited for"), `:1263-1265` (`os.killpg` then `process.communicate(timeout=KILL_DRAIN_SECONDS)`) | Criterion 4 cannot go red as written, and its stated refutation already holds at this base. The existing bounded cleanup SIGKILLs the group and then waits at most five seconds; a descendant that left the group survives and is abandoned by design, documented in the same function the criterion tells the change to reuse. So "a surviving child process" is produced today by a child calling `setsid`, and the second half ("a cleanup that does not return within the existing drain bound") cannot be produced at all, because `communicate(timeout=...)` returns by construction. Any implementation passes, and the only input that could refute it would refute the mechanism the criterion protects. A testable form has to name a child that stays in the killed group. (pass: testability) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F2-2 | MAJOR | SPEC | base | `spec.md` criterion 11; `model-endpoints.yaml:677-678` (only `spec_review.call_limit_minutes`; no `timeout_seconds` on any work route); `decisions.md`, "Overlap with model-registry-routes" | Criterion 11 cannot go red in this change: its antecedent ("once route limits are available") belongs to coding-harness-psfl, which is unmerged, and no route key declares a limit at this base, so a call can never meet a route limit here. Every implementation, including one that hard-codes the per-verb value, passes. The criterion is a statement of intent about another lane, not a criterion of this change; the failing input does not exist until that lane merges. (pass: testability) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F2-3 | MAJOR | SPEC | base | `spec.md` criteria 1, 2, 3, 5, 6, 7; `scripts/stage2.py:8719` (`run_work_model(ctx, prompt, endpoint, writable, key=None, timeout=None, limit=None)` - no verb), `:3526` (`run_codex(..., *, verb)` requires one), call sites `:15912` and `:14329` (work-model draft and implement/repair, no verb passed) | A hole: every criterion is per-verb, but only `run_codex` carries a verb. `run_work_model` takes none and none of its call sites (explore, draft, implement, repair) passes one, so the builder must invent how a covered call learns its verb - a new parameter, a caller-supplied value, or inference from the enclosing function - and also what happens when a work-model call reaches the limit with no verb known, since criteria 3, 5, 6 and 7 all require the verb to be named. The spec is silent; decisions.md is silent too. Whatever is chosen here also decides the shape of the record and the refusal, so it is not a local detail. (pass: testability) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F2-4 | [AMBIGUITY] | SPEC | base | `spec.md` criteria 5 and 6 and "Open decisions" [DETAIL]; `scripts/time_records.py:28-30` (`RESULTS = (ACCEPTED, REJECTED)`); `scripts/stage2.py:14105-14111` ("a `CallFailed` result gets no entry"), `:15936-15943` (the attempt block written into findings.md) | Two readings, and they differ in what a test can check. Reading A: one record - the attempt block in the phase's findings.md - satisfies both criteria, so neither can fail alone and criterion 5's "the phase artefact records it as timed out with the verb, route and effective minutes" adds nothing to criterion 6. Reading B: two records, the per-call artefact line and the per-attempt block, and criterion 5 governs the former. The Open decision points at one ("the attempt record is the runner-owned attempt diagnostic in the phase artefact") while criterion 5's words point at the other, and it also says the elapsed-time grammar stays unchanged with no entry for a failed call, which leaves open whether the effective minutes may enter `## Time used` under a third result or must stay in prose. Under A a single block passes both; under B a solution passes 5 and fails 6. (pass: testability) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F2-5 | [AMBIGUITY] | SPEC | base | `spec.md` criterion 7; `scripts/stage2.py:1276` (`StepTimedOut(f"{command[0]} was stopped by {what}")`), `:15913` and `:14330` (the attempt loop catches `CallFailed`, writes the attempt block, prints nothing), `:17377` (the `failed: ...` line on stderr, reached only by a call that escapes to the top) | "The diagnostic" admits two readings whose satisfactions differ. Reading A: the exception text, which for draft, implement, repair and explore is caught by the attempt loop and written into findings.md with nothing on stderr. Reading B: the message a reader sees, i.e. the printed stderr line, which for those verbs exists only when the timeout escapes to the top level. An implementation that fixes only the exception text passes A and leaves B unchanged (only the 45-minute reviewer text is still printed elsewhere); one that prints a line passes B with the artefact unchanged. The criterion does not say which channel is judged, so its failing input is not stated. (pass: testability) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F2-6 | [AMBIGUITY] | SPEC | base | `spec.md` criterion 3 ("refuses it by name"); `scripts/stage2.py:4265-4272` (the existing refusal names block and key: `spec_review's call_limit_minutes must be a positive whole number of minutes`); `model-endpoints.yaml` | "Refuses it by name" has two readings. Reading A: the refusal names the offending setting - block, key and verb - the way the spec-review reader names `spec_review.call_limit_minutes`; Reading B: it names the offending value. The spec names neither the block nor any per-verb key anywhere, so under A there is nothing fixed to name and the builder invents both the names and the refusal text, while under B a bare "must be a positive finite number" passes. Criterion 3's own "Refuted by" only requires that the value "is not named in the refusal", which fits B and leaves A untested, so the two readings give different pass conditions for the same input. (pass: testability) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-1 | [AMBIGUITY] | SPEC | base | spec.md, AC5 ("the phase artefact records it") and AC6; Open decisions ([DETAIL] "The attempt record is the runner-owned attempt diagnostic in the phase artefact") | AC5 speaks of a call and AC6 of an attempt, but only draft and implement leave an attempt record (`scripts/stage2.py:15940`, `:14763`). The review call (`:6133`) and the explore call (`:13501`) let `StepTimedOut` leave the function with nothing appended, and explore abandons `research.md` before `publish_research`. Reading A: only calls inside an attempt chain get the record; the review and explore timeouts stay visible only on standard error, and AC5's refutation "a missing timeout record" cannot be applied to them. Reading B: every covered call gets its own artefact entry, so the runner must invent a record in `findings.md` for the three review calls and in `research.md` for the aborted explore. Different code, different artefact text for later phases, different tests. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-2 | [AMBIGUITY] | SPEC | base | spec.md, AC5 and AC6 ("with the verb, route and effective minutes"); AC7; `scripts/stage2.py:3526` (`run_codex` takes no route), `:15882-15885` (route labels `codex`, `codex-repair`, `glm`), `:2311` (the call line writes endpoint and model) | "Route" is used in two senses in this repository. Reading A: the route label `begin_work_call` already writes (`codex`, `codex-repair`, `glm`, `stage-1`, `haiku`), which means `run_codex` and `run_work_model` gain a route argument threaded from every covered call site. Reading B: the endpoint name the call line already records (`endpoint openai-codex · model gpt-6.1-terra`), which needs no plumbing. The two readings produce different record text, so the refutation "omits any of those details" cannot be judged until one is fixed. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-3 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("a positive finite number of minutes") and AC3; `scripts/stage2.py:4270-4272` (the existing pattern refuses a non-integer) | Reading A: any positive real is a limit, so `0.5`, `45.5` and `30.0` in the block are accepted, giving the verb a limit the model cannot finish in, which also strains AC10's "own full limit". Reading B: whole minutes only, following `spec_review.call_limit_minutes`, so `0.5` and `45.5` are refused by name under AC3. A test written for one reading fails the other, and AC3's refutation ("a non-number ... is not named in the refusal") does not distinguish them. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-4 | [AMBIGUITY] | SPEC | base | spec.md, AC11; decisions.md 2026-12-10 DETAIL "Overlap with model-registry-routes" ("the conflict is resolved by merging main, not by restating that lane's work. Not read for this record: the routes lane's code"); model-endpoints.yaml (no `timeout_seconds` key anywhere); research.md (the lane is unmerged) | Reading A: the precedence is built now, so the configuration reader looks for a route-level limit key that this worktree does not have — the routes lane's shape invented by the implementation. Reading B: nothing is built now and AC11 is a promise for the day that lane merges. Either way its refutation, "the per-verb value overrides the route's limit", has no constructible input in this worktree, so AC11 states an intent rather than a criterion, and the plan phase has no way to show it red. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F3-5 | [AMBIGUITY] | SPEC | base | spec.md, Protected areas ("The model endpoint configuration is held for the orchestrator's edit") and Definition of Done ("`model-endpoints.yaml` moves with the code"); decisions.md DETAIL "Where the values live" | Reading A: "held" means the model must not edit the file — the precedent is archive `2026-12-07-repair-scope-guard`, where the orchestrator made the held edit before implementation — so the block arrives from the orchestrator and the implementer's change and tests must not touch the file. Reading B: the block is part of this change and the implementer writes it, as "moves with the code" says. The DoD judges Protected areas by the pull request's file list, so the two readings decide whether the same pull request passes or fails that line. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F4-1 | [AMBIGUITY] MAJOR | SPEC | ambiguity | spec.md acceptance criteria 5 and 6; Open decisions [DETAIL] | Criterion 5 (phase artefact records verb, route, effective minutes) and criterion 6 (attempt record identifies the timeout with verb, route, effective minutes) name the same three fields, and the [DETAIL] row says the attempt record *is* the runner-owned attempt diagnostic in the phase artefact. Reading A: a single record satisfies both criteria, so the ledger's two tests test_work_call_timeout_phase_records and test_work_call_timeout_attempt_records cannot fail independently and criterion 6 has no refuting input of its own. Reading B: two records — a timeout marker on the existing pre-call `Stage-2 call, ...` line plus a separate attempt-outcome entry — which the [DETAIL] sentence contradicts. The number of lines a timed-out attempt writes into findings.md/research.md is decided only by which reading is taken. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F4-2 | [AMBIGUITY] MAJOR | SPEC | ambiguity | spec.md acceptance criteria 1, 5, 6 | Criteria 5 and 6 require a route in the timeout record of every covered call, and criterion 1 makes review a covered verb, but the review calls have no route: the phase-6 review and the loop-mark call go through `begin_call(ctx, "review", CODEX, prompt)` (stage2.py:6133, 6205), whose line carries endpoint and model only, while `route` is a draft/implement/explore attempt-chain concept passed to `begin_work_call` (stage2.py:2311, 2347). Reading A: route means the route/endpoint label (`codex`), so a review timeout record reads `route codex`. Reading B: a review call has no route, so its record omits the field and criteria 5 and 6 cannot hold for one of the verbs they cover — visible only if a test exercises a review timeout, which the ledger (only `test_work_call_timeout_*` names) does not demand. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F4-3 | MAJOR | SPEC | testability | spec.md acceptance criterion 11 and plan.md criterion ledger row 11 | No input can refute criterion 11 in this worktree: no code reads a route-level limit (only `spec_review.call_limit_minutes` exists; every other `timeout_seconds` belongs to the spec-review config or the availability probe, stage2.py:4252, stage2_availability.py:504), and decisions.md forbids implementing route limits here, so the "once route limits are available" precondition is never met by this change. The refutation "the per-verb value overrides the route's limit" names a state that cannot be constructed, and the ledger's test_route_limit_precedes_verb_fallback can at best assert a stub, which passes whatever the precedence code does. Criterion 11 is a statement of intent, not a criterion. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F4-4 | MAJOR | SPEC | gap | spec.md acceptance criterion 3; decisions.md [DETAIL] "Where the values live" | Criterion 3 rules only a value of a covered verb that is not a positive finite number. Two inputs it does not rule, and no [DETAIL] answer settles: the configured block exists but is not a mapping, and the block holds a key that is not one of the five verb names (a typo such as `implment: 90`, or an unknown `timeout_minutes:`). Reading A: unknown keys and non-mapping blocks are ignored, so a mistyped key means "no configured limit" and the verb silently runs on its 60-minute default — exactly the silent fallback criterion 3 exists to prevent. Reading B: both are refused as a malformed block, the way `spec_review_call_config` refuses a non-mapping `spec_review:` block and an invalid `call_limit_minutes` (stage2.py:4265-4275). An implementer must pick one while building, and the pick decides whether a mistyped key stops a run or quietly changes a limit; plan step 1 ("reject malformed blocks") decides it outside the spec. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F5-1 | [AMBIGUITY] | SPEC | base | `spec.md`, Protected areas, second bullet; Definition of Done, second bullet; `decisions.md`, "[DETAIL] Where the values live" | Two readings of "The model endpoint configuration is held for the orchestrator's edit". Reading A: nobody but the orchestrator touches `model-endpoints.yaml`, so the implementer adds no block and must make the code work with the block absent (defaults only), leaving configurability untested by this change; the DoD line "`model-endpoints.yaml` moves with the code" then has nothing to move. Reading B: the implementer adds the per-verb block and the orchestrator only reviews it, so the diff contains the block, its key names, and tests that write those keys. The two readings produce different file lists, different tests for AC1–AC3, and a different answer to whether "configured" is reachable at all in this change. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F5-2 | [AMBIGUITY] | SPEC | base | `spec.md`, AC5, AC6, Open decisions; `scripts/stage2.py:2336-2347` (`call_line`), `:13501` (explore has no attempt record) | AC5 requires the phase artefact to record a timeout "with the verb, route and effective minutes"; AC6 requires the attempt record to identify it with the same three; the Open decisions say the attempt record is the runner-owned attempt diagnostic in the phase artefact. Reading A: these are one record — the attempt diagnostic — and AC5 speaks of it because it lives in the artefact; nothing else is written. Reading B: AC5 asks for a second, call-level record beside the existing `Stage-2 call, <date>: <verb> · attempt <n> · route <route>` line, plus the attempt diagnostic. Reading B is forced for the verbs that have no attempt record at all (explore, and the three resumed `verb="review"` calls), where AC6 never applies and AC5 must mean a separate line; reading A leaves AC5 unsatisfiable for those verbs. The spec also never says how the record's fixed grammar takes three new fields without breaking the readers that match it. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F5-3 | [AMBIGUITY] | SPEC | base | `spec.md`, AC3 ("refuses it by name before starting the model"); `decisions.md`, "[DETAIL] Where the values live" | Two readings. Reading A: the configuration is validated once, up front, and the whole invocation is refused before any model starts, naming the offending key or verb like the starting-tree refusal — one bad key stops a run whose other verbs are fine. Reading B: validation happens at each call, so only calls of the bad verb fail (naming the verb) and the run continues with every other covered verb; "by name" then means the verb, not the key. The readings differ in when the check runs, which name appears in the refusal, whether the attempt chain sees it as a failed attempt that moves to a fallback route, and what AC3's test asserts. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F5-4 | MINOR | SPEC | base | `spec.md`, AC3, AC2; `decisions.md`, "[DETAIL] Where the values live" | AC3 covers values that are not positive finite numbers, but the spec is silent about the block's shape, so the implementer must invent it: an absent block, malformed YAML, a repeated key, and a key that names no covered verb (a misspelled verb, or a sixth verb such as `spec-review`). Silently ignoring an unknown key applies the default and keeps AC1 green while configured intent is lost; refusing it extends AC3 beyond what the criterion states. Both are plausible and the spec chooses neither, so the plan phase will pick one without a criterion to check it. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |
| F5-5 | MAJOR | SPEC | base | `spec.md`, AC11; Non-goals, last clause; `decisions.md`, "[DETAIL] Overlap with model-registry-routes" | AC11 cannot go red in this change. Its input is a route with its own declared limit, and no route limit exists at this head (`scripts/stage2.py` `launch()` takes `timeout`/`deadline` from its caller only), while "implementing route-limit support" is an explicit non-goal and the routes lane is unmerged. Every call therefore uses the per-verb value, so the refutation "the per-verb value overrides the route's limit" has no reachable case; a criterion that cannot fail states an intent ("once route limits are available") rather than a check the build can run. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft works the settlement into the spec | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

From pass 5 (role-free):

> </｜DSML｜ parameter>
> </｜DSML｜ invoke>
> </｜DSML｜ calls>

Stage-2 call, 2026-12-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1525 files, 7404 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1525 files, 7406 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-10

Spec fingerprint: sha256:01b274dd2b1d3ed2506c97d189d5746d92d3a909f35885449a4dfbae809ce39a

Spec review commit: a19e38d4e414a938f3d21229b5958e2d67505549

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| 2a-1 | [AMBIGUITY] | SPEC | reviewer | spec.md, criterion 9 | For implement and repair, "continues as for a failed call" contradicts the refutation's "skipped available retry". In `run_attempts` (`scripts/stage2.py:14446-14482`), which implement and repair both use, a failed model call is restored and then raises, so the run stops. Only a failed post-run check moves on to the next route (implement docstring at `scripts/stage2.py:15037`, `RESTART_IMPLEMENT_ADVICE`). Draft is the only verb that goes to the next route after a failed call (`scripts/stage2.py:15935-15944`). decisions.md says the chain "moves on as today (a second Codex attempt, then the fallback route)", which is true for draft only. Input: implement with routes Sonnet then Codex, and the Sonnet call reaches its limit. Reading A (as for a failed call today): the run stops with the restart advice and Codex never starts, so the criterion's own "skipped available retry" clause refutes it. Reading B (as decisions.md says): the timeout moves on to the Codex route, so timeouts no longer follow today's call-failure stop. | Opus | in spec — answered by the maintainer on 2026-12-10, recorded in decisions.md (Q-1 to Q-3 and "Spec review round 1 — the five other rows") | — |
| 2a-2 | MAJOR | SPEC | reviewer | spec.md, criterion 7 (implement, repair) | For implement and repair there is no attempt block to name the timeout. A failed call in `run_attempts` writes no attempt block to findings.md. The failure leaves only as the text of the raised `CallFailed` (`scripts/stage2.py:14474-14482`). `attempt_block` is written only for failed post-run checks (`scripts/stage2.py:14761`) and for a moved HEAD. The spec does not say three things the builder needs: (a) that such a block is new for implement and repair; (b) what it carries besides verb, route and minutes (the saved attempt, the restore result, the restart advice); (c) how it survives the findings restore, which only re-applies records written through the attempt's own writer (`scripts/stage2.py:14196-14231`). The builder would have to invent all three. | Opus | in spec — answered by the maintainer on 2026-12-10, recorded in decisions.md (Q-1 to Q-3 and "Spec review round 1 — the five other rows") | — |
| 2a-3 | MAJOR | SPEC | reviewer | spec.md, criterion 6 (review calls); Open decisions, second [DETAIL] | A timeout line under a review call line blocks the next `review` run, and the spec does not say whether that is intended. Before any reviewer starts, `require_fresh_full_verification` accepts an uncommitted findings.md only when `review_audit_only` (`scripts/stage2.py:5994-6042`) finds that the only difference from HEAD is call lines in the exact call-line grammar. Any other byte makes the path dirty, and phase 6 refuses ("these paths differ from HEAD"). Today a timed-out phase-6 review, language retry or loop-mark call leaves only its call line, so `review` can run again. Criterion 6 adds a line in a grammar of its own below that call line. Input: a phase-6 review call times out, then `review` runs again. Reading A (readers stay unchanged, as the [DETAIL] says): the rerun refuses until someone commits or deletes the timeout line. Reading B: `review_audit_only` is extended to accept timeout lines, which changes an existing reader. | Opus | in spec — answered by the maintainer on 2026-12-10, recorded in decisions.md (Q-1 to Q-3 and "Spec review round 1 — the five other rows") | — |
| 2a-4 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 4 and 12; Open decisions, first [DETAIL] | Spec review also calls `run_work_model` (`scripts/stage2.py:5734`, `5749`), so the new required verb reaches it too. The spec does not say which verb it passes or whether the `call_limits` check runs for that call. Input: `call_limits: {draft: 0}`, then spec-review. Reading A (the block is checked wherever `run_work_model` resolves a verb's limit): spec review refuses, and so does the spec-review gate that implement's admission needs. Reading B (spec review never reads `call_limits`): spec review runs with its own 30 minutes. Criterion 12's refutation looks only at the limit value, so both readings pass it. | Opus | in spec — answered by the maintainer on 2026-12-10, recorded in decisions.md (Q-1 to Q-3 and "Spec review round 1 — the five other rows") | — |
| 2a-5 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 3 and 4 | Criteria 3 and 4 disagree on a YAML null: an empty `call_limits:` line, or a key with no value such as `explore:`. Reading A (criterion 4 as written: not a mapping, or not a positive integer): the call refuses and names `call_limits` or `call_limits.explore`. Reading B (FS-6: read the way `spec_review.call_limit_minutes` is read): `spec_review_call_config` treats a null block and a null value as absent (`scripts/stage2.py:4266-4273`), so explore gets the 30-minute default. Reading A refutes criterion 3, and reading B refutes criterion 4. | Opus | in spec — answered by the maintainer on 2026-12-10, recorded in decisions.md (Q-1 to Q-3 and "Spec review round 1 — the five other rows") | — |
| 2a-6 | MINOR | SPEC | reviewer | spec.md, criterion 10 | Criterion 10 cannot go red. `rate_limited` (`scripts/stage2.py:16422-16431`) is called only for members of a free Pi review round (`scripts/stage2.py:16889`). It also accepts only errors whose text begins `pi call failed: exit `. Every covered call's error text begins `codex` or `claude`, and no covered path asks the rate-limit handling at all. No input to a covered call, before or after the change, makes the rate-limit handling accept the timeout. | Opus | in spec — answered by the maintainer on 2026-12-10, recorded in decisions.md (Q-1 to Q-3 and "Spec review round 1 — the five other rows") | — |
| 2a-7 | MINOR | SPEC | reviewer | spec.md, criterion 4 | "Refuses before its model starts" does not say whether the refusal comes before or after the call line. `begin_call` and `begin_work_call` write the call line before the model starts (`scripts/stage2.py:2327`, `2345`). Input: an invalid `call_limits` at draft attempt 1. Reading A: the refusal comes before admission, so no call line is written. Reading B: the refusal comes after it, so a call line stands for a call that never ran and has no timeout line under it. Readers such as the run report's "Stage-2 calls" count would count that line as a call. Both readings pass the refutation ("a model starts"). | Opus | in spec — answered by the maintainer on 2026-12-10, recorded in decisions.md (Q-1 to Q-3 and "Spec review round 1 — the five other rows") | — |
| 2a-8 | MINOR | SPEC | reviewer | spec.md, criteria 6 and 9 (draft) | For draft, criteria 6 and 9 cannot both hold if the model edited findings.md. A failed draft call puts back every path except findings.md (`put_back(root, baseline, allowed)`, `scripts/stage2.py:15937`), and the runner appends its records at the end of the file. Input: a Codex draft call adds a line to findings.md and then reaches its limit. Reading A: the timeout line is appended, so it lands below the model's line, not directly below the call line, and criterion 6 is refuted. Reading B: findings.md is restored for draft, or the line is inserted at the call line, so the code behaves differently from a failed draft call today. The spec does not say which is meant. | Opus | in spec — answered by the maintainer on 2026-12-10, recorded in decisions.md (Q-1 to Q-3 and "Spec review round 1 — the five other rows") | — |

Stage-2 call, 2026-12-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1525 files, 7415 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1525 files, 7417 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-10

Spec fingerprint: sha256:6cc26ade5e8e1ab3c72de1d938f5012159ce8638c1d5c12a2e3ca9c9048991f1

Spec review commit: e501e69c6e7adf8852fa0f8435be3c4a744e7d89

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| 2a-9 | MAJOR | SPEC | reviewer | spec.md, criterion 6 (implement, repair); scripts/stage2.py:14110-14113, 14446-14453, 13666-13672, 13715-13718 | Criterion 6 requires a timeout line for every covered timeout. The spec does not say whether that line is written before or after the recovery's safety check. In `run_attempts`, a failed call's recovery checks every destination, findings.md included, before its first write (`preflight_recovery`, :14451). A `RestorationRefused` then propagates with nothing written (docstring :14110-14113): no record, no restore. Input: a Codex implement or repair attempt replaces `plans/changes/<name>/` with a link to a directory outside the worktree, then reaches its limit. Option A: the line is appended as soon as the timeout is caught, before the check. Criterion 6 holds, but `append` writes through the link outside the worktree, which is exactly what the check exists to prevent. Option B: the line is written after the check, through the attempt's record writer. That is safe, but the refusal leaves no timeout line, so criterion 6's "missing timeout line" refutes it. The builder has to choose one, and the spec names neither. | Opus | taken — answered by the maintainer on 2026-12-10 (option B), recorded in decisions.md Q-4 | — |
| 2a-10 | MAJOR | SPEC | reviewer | spec.md, criterion 6; Open decisions, second [DETAIL]; scripts/stage2_runs.py:55-57, 166-173; scripts/findings_reader.py:151-153, 496-500, 782 | The spec fixes what the timeout line carries but not its form, and existing readers decide by the line's first words. (1) `stage2_runs.measure` counts every line that begins `Stage-2 call, ` as one Stage-2 call, whatever follows it, and the run report prints that count as `Stage-2 calls: clean / total`. (2) `findings_reader.scan` reads a line in the `Stage-2 call, <date>: ` shape as a call line. Any other line beginning `Stage-2 call,` or `Stage-2 call:` becomes a gap, and a gap leaves the per-model report incomplete and exiting non-zero. Input: a review call times out and the runner writes `Stage-2 call, 2026-12-10: review · timed out · route openai-codex · limit 30 minutes`. Criteria 6 and 12 hold, yet the run report shows two review calls for one, one of them unclean. A line that begins differently changes no count. FS-4 keeps the call line's readers unchanged, but no criterion says whether those readers may read the new line, so the builder settles it unseen. | Opus | taken — answered by the maintainer on 2026-12-10 (option A), recorded in decisions.md Q-5 | — |
| 2a-11 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 7, 8 and 9 (draft); scripts/stage2.py:15915-15934, 15935-15943 | Criterion 7 requires that every timed-out draft attempt's block names the timeout. Today, two draft exits after a failed call write no attempt block. (1) A GLM attempt whose key scan finds the credential raises `Refused` (:15915-15924). (2) A call that moved HEAD raises `CallFailed` with "nothing was put back or committed", and that text drops the call's own error (:15929-15934). Input: a Codex draft call commits, then reaches its limit. Reading A (criterion 7 governs): the moved-HEAD stop now writes an attempt block naming the timeout, and under criterion 8 its escaping text names the verb and minutes. Reading B (criterion 9's existing failed-call path, safety stops included): no block is written and the escaping text names no limit, which criterion 7's "missing outcome" refutes. Criterion 9's refutation makes an exception for a safety refusal; criterion 7 does not. | Opus | taken — answered by the orchestrator as [DETAIL] 2a-11 in spec.md, Open decisions | — |
| 2a-12 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 9 and 12 (language retry); scripts/stage2.py:5964-5973, 6161-6168, 6020-6042 | Criterion 9 says review "fail[s] as before". But the language retry is a covered review call whose failed-call path does not fail the review: it keeps the first verdict and adds a notice (:5964-5973). That path now also has to pass the same run's tree check after the reviewer call (`review_tree_standing`, :6161-6168). That check admits a changed findings.md only through `review_audit_only`, and criterion 12 requires the timeout line to be accepted only by "a subsequent review". Input: a valid verdict detected as German, and the language retry reaches its limit. Reading A (the review fails): ending with "the head or working tree changed during phase 6 review; no verdict was recorded" satisfies criteria 9 and 12. Reading B (today's path for that call): the first verdict must be recorded with its notice, and the same ending refutes criterion 9. | Opus | taken — answered by the orchestrator as [DETAIL] 2a-12 in spec.md, Open decisions | — |
| 2a-13 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 6 and 12; scripts/stage2.py:5964, 6204, 6002-6007 | The timeout line's "verb" has two readings for the language-retry and loop-mark calls. Their call lines carry `review (language retry)` and `review (loop marks)`. The limit, the effective minutes and criterion 8's verb are review's. Reading A: the timeout line repeats the call line's label. Reading B: it names the covered verb `review`. Input: a language-retry call reaches its limit. A criterion-6 test written for one label fails the other. The widened `review_audit_only` pattern must also accept whichever form is chosen. | Opus | taken — answered by the orchestrator as [DETAIL] 2a-13 in spec.md, Open decisions | — |
| 2a-14 | MINOR | SPEC | reviewer | spec.md, criteria 2 and 4; scripts/stage2.py:1254, 1258-1266, 1275-1279 | No upper bound is set for a positive whole-minute value. Input: `call_limits: {implement: 40000}`. Under criteria 2 and 4 this is a valid 40000-minute limit. But `launch` passes 2,400,000 seconds to `process.communicate` (:1254), and its poll selector raises `OverflowError: timeout is too large` for any wait above the C int range of milliseconds (about 35,791 minutes). That error is neither `TimeoutExpired` nor `OSError` (:1275-1279). So once the call line is written and the model has started, the group is killed (:1258-1266) and the run ends in a traceback outside the failed-call path. The builder has to decide whether such a value is refused, capped or left as it is. | Opus | taken — answered by the orchestrator as [DETAIL] 2a-14 in spec.md, Open decisions | — |
| 2a-15 | MINOR | SPEC | reviewer | spec.md, criterion 8 | Criterion 8 cannot go red for a text that names nothing. Its refutation lists only a text that "names a different verb or limit". Input: a covered call times out and the raised text reads "codex was stopped by its time limit". That text names neither a different verb nor a different limit, so the stated refutation does not fire, although the criterion's own sentence (it names the verb and effective minutes) is not met. | Opus | taken — answered by the orchestrator as [DETAIL] 2a-15 in spec.md, Open decisions | — |

Stage-2 call, 2026-12-10: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1525 files, 7431 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1530 files, 7448 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-10

Spec fingerprint: sha256:2565c1fb93b186c87ca222e1600994242576fdc98c8fa53abed141b2121d4845

Spec review commit: 239ba4397b09dd558ca8a7016871971e8c3ab300

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| 2a-16 | [AMBIGUITY] | SPEC | reviewer | spec.md, criterion 9 (implement, repair); scripts/stage2.py:15038-15040, 15117-15119, 16386-16414, 14487-14495 | Criterion 9 calls its per-verb list "the existing failed-call path for that verb" and says "implement and repair restore their eligible changes and stop with restart advice". Today's code does not match that for every route. Only implement on a normal route passes `call_failure_advice=RESTART_IMPLEMENT_ADVICE` (:15119). The explicit Stage-1 override passes None and "keeps its bare failure message". Repair passes no advice at all (:16386-16414). So a failed repair call raises `{error}; {saved}; {restored}` with no advice (:14487-14495). Input: a Codex repair call, or a `--stage2-off` implement call, reaches its limit. Reading A (the existing path governs): the run stops with today's message and no advice, and a test written to the criterion's sentence ("restart advice") goes red. Reading B (the sentence governs): a timeout adds restart advice to repair and to the Stage-1 implement, which none of their other failed calls carry, so the timeout no longer follows the existing path. The refutation never mentions missing advice, so it cannot tell the two readings apart. | Opus | taken — answered by the orchestrator as [DETAIL] 2a-16 in spec.md, Open decisions | — |
| 2a-17 | [AMBIGUITY] | SPEC | reviewer | spec.md, criteria 8 and 9 (implement, repair); Open decisions, second [DETAIL] and [DETAIL] 2a-11; scripts/stage2.py:14399-14458, 9278-9281, 14403, 15939-15941 | In `run_attempts` a Codex route's HEAD check runs before the failed-call path (:14399 comes before :14459). Input: a Codex implement or repair call commits and then reaches its limit. Today this takes the moved-HEAD stop. findings.md goes back, and for repair the lifecycle fields too. Nothing else is restored and no restart advice is added. An attempt block headed "stopped because the call moved HEAD" quotes the call's error. The raised text is only "the implement call moved HEAD from … to …; history was not rewritten …", which names the verb but no limit. Criterion 8 excepts "the existing draft credential or moved-HEAD safety stop". [DETAIL] 2a-11 settles only draft's two stops, and the second [DETAIL] says only draft has an attempt block for a failed call. Reading A (as 2a-11 did for draft): this stop keeps today's path and text. Then criterion 8 is refuted because the escaping text names no limit, and criterion 9 is refuted because no eligible change is restored and no advice is given. Reading B (criteria 8 and 9 govern): the moved-HEAD stop's raised text must gain the limit, and the stop must restore and advise, which changes a safety stop that never resets the model's commit. The HEAD-unreadable stops raise the same question. They also drop the call's error (:14403, :15941). The draft one also skips the remaining routes, and criterion 9 does not name it as a safety refusal. | Opus | taken — answered by the orchestrator as [DETAIL] 2a-17 in spec.md, Open decisions | — |
| 2a-18 | [AMBIGUITY] | SPEC | reviewer | spec.md, criterion 4; scripts/stage2.py:4281-4283 | Criterion 4 does not say whether the refusal names one offending setting or every one. Input: `call_limits: {draft: 0, review: 1441}`. Reading A: the refusal names the first offending entry found, as `spec_review_call_config` stops at its first bad field. For example, it names `call_limits.draft` alone. Reading B: the refusal names every offending entry, so a refusal naming only `call_limits.draft` "omits the offending setting" `call_limits.review` and meets the refutation. A criterion-4 test with two bad entries passes an implementation under one reading and fails it under the other. | Opus | taken — answered by the orchestrator as [DETAIL] 2a-18 in spec.md, Open decisions | — |

Stage-2 call, 2026-12-10: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1537 files, 7462 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/runner-call-time-limits/plan.md` +12 -12
> - `scripts/stage2.py` +209 -21
> - `tests/test_stage2.py` +424 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> tests/test_stage2.py:41151: AssertionError
> ____________ test_work_call_timeout_restores_and_retries[implement] ____________
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6671/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10b488e90>
> capsys = <_pytest.capture.CaptureFixture object at 0x10b4769f0>
> case = 'implement'
>
>     @pytest.mark.parametrize(
>         "case", ["implement", "implement-off", "draft", "explore", "review", "language-retry", "loop-marks"]
>     )
>     def test_work_call_timeout_restores_and_retries(
>         world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], case: str
>     ) -> None:
>         """Criterion 9. Planted fault: edits stay, draft skips a route, implement continues, or a retry loses the verdict."""
>         head = git(world.root, "rev-parse", "HEAD")
>         if case in ("implement", "implement-off"):
>             covered_world(world, "implement")
>             spy = LaunchSpy(monkeypatch, stop=lambda _n: True, before=plant_stray_edits(world))
>             options = ("--stage2-off", "maintainer decided") if case == "implement-off" else ()
>             assert world.run("implement", "demo", *options) == 1
>             error = capsys.readouterr().err
>             # Restart advice only where today's failed-call path gives it: a normal route.
>             assert (stage2.RESTART_IMPLEMENT_ADVICE in error) == (case == "implement")
>             assert (world.root / "src" / "app.py").read_text(encoding="utf-8") == "value = 1\n"
>             assert not (world.root / "src" / "stray.py").exists()
> >           assert git(world.root, "rev-parse", "HEAD") == head
> E           AssertionError: assert 'eef6b9c15605...d1efa9865a458' == 'cae1c509b46b...34cce043f05fd'
> E             
> E             - cae1c509b46ba23c475fdcb68a734cce043f05fd
> E             + eef6b9c1560525d93c11bc40c1ed1efa9865a458
>
> tests/test_stage2.py:41151: AssertionError
> _____________ test_work_call_timeout_phase_records[implement-link] _____________
> [gw1] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6671/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x1095a9d00>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6671/popen-gw1/test_work_call_timeout_phase_r0')
> case = 'implement-link'
>
>     @pytest.mark.parametrize("case", ["explore", "draft", "review", "implement", "implement-link"])
>     def test_work_call_timeout_phase_records(
>         world: World, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, case: str
>     ) -> None:
>         """Criterion 6. Planted fault: no, a doubled, a misplaced or an incomplete timeout line; or one written through a link."""
>         verb = case.split("-")[0]
>         covered_world(world, verb)
>         artefact = world.research if verb == "explore" else world.findings
>         before = artefact.read_text(encoding="utf-8")
>         target = tmp_path / "external-change"
>     
>         def plant_link(_n: int) -> None:
>             shutil.copytree(world.plan.parent, target)
>             shutil.rmtree(world.plan.parent)
>             world.plan.parent.symlink_to(target, target_is_directory=True)
>     
>         spy = LaunchSpy(monkeypatch, stop=lambda _n: True, before=plant_link if case == "implement-link" else None)
>         if case == "implement-link":
>             # The recovery preflight refuses the aliased parent: nothing is written through the link.
> >           assert world.run("implement") == 2
> E           AssertionError: assert 1 == 2
> E            +  where 1 = run('implement')
> E            +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6671/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:41051: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 34 files, 4 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> preflight: implement · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> failed: restoration of plans/changes/demo/spec.md is refused: its parent plans/changes/demo escapes the worktree; the attempt's own failure stands: claude was stopped by the implement call limit of 60 minutes
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_spec_review_keeps_separate_limit[block1] - ...
> FAILED tests/test_stage2.py::test_spec_review_keeps_separate_limit[block0] - ...
> FAILED tests/test_stage2.py::test_work_call_timeout_restores_and_retries[implement-off]
> FAILED tests/test_stage2.py::test_work_call_timeout_restores_and_retries[implement]
> FAILED tests/test_stage2.py::test_work_call_timeout_phase_records[implement-link]
> 5 failed, 46 passed in 21.17s
> ```

Stage-2 call, 2026-12-10: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1537 files, 7466 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> tests/test_stage2.py:41151: AssertionError
> _____________ test_work_call_timeout_phase_records[implement-link] _____________
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6673/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x107ddf770>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6673/popen-gw3/test_work_call_timeout_phase_r0')
> case = 'implement-link'
>
>     @pytest.mark.parametrize("case", ["explore", "draft", "review", "implement", "implement-link"])
>     def test_work_call_timeout_phase_records(
>         world: World, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, case: str
>     ) -> None:
>         """Criterion 6. Planted fault: no, a doubled, a misplaced or an incomplete timeout line; or one written through a link."""
>         verb = case.split("-")[0]
>         covered_world(world, verb)
>         artefact = world.research if verb == "explore" else world.findings
>         before = artefact.read_text(encoding="utf-8")
>         target = tmp_path / "external-change"
>     
>         def plant_link(_n: int) -> None:
>             shutil.copytree(world.plan.parent, target)
>             shutil.rmtree(world.plan.parent)
>             world.plan.parent.symlink_to(target, target_is_directory=True)
>     
>         spy = LaunchSpy(monkeypatch, stop=lambda _n: True, before=plant_link if case == "implement-link" else None)
>         if case == "implement-link":
>             # The recovery preflight refuses the aliased parent: nothing is written through the link.
> >           assert world.run("implement") == 2
> E           AssertionError: assert 1 == 2
> E            +  where 1 = run('implement')
> E            +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6673/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:41051: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 34 files, 4 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> preflight: implement · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> failed: restoration of plans/changes/demo/spec.md is refused: its parent plans/changes/demo escapes the worktree; the attempt's own failure stands: claude was stopped by the implement call limit of 60 minutes
> ____________ test_work_call_timeout_restores_and_retries[implement] ____________
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6673/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10b77c470>
> capsys = <_pytest.capture.CaptureFixture object at 0x10a6982c0>
> case = 'implement'
>
>     @pytest.mark.parametrize(
>         "case", ["implement", "implement-off", "draft", "explore", "review", "language-retry", "loop-marks"]
>     )
>     def test_work_call_timeout_restores_and_retries(
>         world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], case: str
>     ) -> None:
>         """Criterion 9. Planted fault: edits stay, draft skips a route, implement continues, or a retry loses the verdict."""
>         head = git(world.root, "rev-parse", "HEAD")
>         if case in ("implement", "implement-off"):
>             covered_world(world, "implement")
>             spy = LaunchSpy(monkeypatch, stop=lambda _n: True, before=plant_stray_edits(world))
>             options = ("--stage2-off", "maintainer decided") if case == "implement-off" else ()
>             assert world.run("implement", "demo", *options) == 1
>             error = capsys.readouterr().err
>             # Restart advice only where today's failed-call path gives it: a normal route.
>             assert (stage2.RESTART_IMPLEMENT_ADVICE in error) == (case == "implement")
>             assert (world.root / "src" / "app.py").read_text(encoding="utf-8") == "value = 1\n"
>             assert not (world.root / "src" / "stray.py").exists()
> >           assert git(world.root, "rev-parse", "HEAD") == head
> E           AssertionError: assert 'f6109f520c78...56bc52423f4da' == 'e84b9bc978de...27111f03b080a'
> E             
> E             - e84b9bc978de92f2fa4906a798227111f03b080a
> E             + f6109f520c78392a15a13d20caa56bc52423f4da
>
> tests/test_stage2.py:41151: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_spec_review_keeps_separate_limit[block1] - ...
> FAILED tests/test_stage2.py::test_spec_review_keeps_separate_limit[block0] - ...
> FAILED tests/test_stage2.py::test_work_call_timeout_restores_and_retries[implement-off]
> FAILED tests/test_stage2.py::test_work_call_timeout_phase_records[implement-link]
> FAILED tests/test_stage2.py::test_work_call_timeout_restores_and_retries[implement]
> 5 failed, 46 passed in 8.38s
> ```

Stage-2 call, 2026-12-10: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1537 files, 7468 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1539 files, 7491 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1539 files, 7493 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1539 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1539 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1539 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1539 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1539 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1539 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1539 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1539 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1539 files, 7495 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1544 files, 7506 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1544 files, 7506 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1544 files, 7506 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1544 files, 7507 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1544 files, 7507 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1544 files, 7507 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1544 files, 7507 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1544 files, 7507 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1544 files, 7507 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1544 files, 7508 commits, 12 rules.

Stage-2 call, 2026-12-10: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1544 files, 7508 commits, 12 rules.

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1544 files, 7508 commits, 12 rules.

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1544 files, 7508 commits, 12 rules.

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1544 files, 7508 commits, 12 rules.

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1568 files, 7520 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +34 -19
> - `tests/test_stage2.py` +65 -13
> - `tests/test_stage2_research_availability.py` +3 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 300 lines of this gate left out …]
>         elif case == "session":
>             body = body.replace(b"Reviewer session: codex T2", b"Reviewer session: codex T99")
>         elif case == "manual":
>             body += b"Manual audit edit\n"
>         elif case == "forged-audit":
>             body += b"\nStage-2 call, arbitrary review instructions\n"
>         elif case == "other-findings":
>             other.write_bytes(other.read_bytes() + b"\n" + audit.encode() + b"\n")
>         world.findings.write_bytes(body if case != "new-audit-during-check" else original)
>         if case in ("staged", "staged-substantive"):
>             if case == "staged-substantive":
>                 world.findings.write_bytes(body.replace(b"No finding.", b"Hidden staged verdict."))
>             git(world.root, "add", "--", str(world.findings))
>             world.findings.write_bytes(body)
>         world.script(make=[{"stdout": "green\n"}], codex=[codex_ok("T1", "No finding.")])
>         real = stage2.launch
>     
>         def launch(command, cwd, env, *args, **kwargs):
>             if list(command) == FULL_CHECK_ARGV:
>                 if case in ("audit-moved", "new-audit-during-check"):
>                     world.findings.write_bytes(body + b"\n" + audit.encode() + b"\n")
>                 elif case == "index-moved":
>                     git(world.root, "add", "--", str(world.findings))
>             return real(command, cwd, env, *args, **kwargs)
>     
>         monkeypatch.setattr(stage2, "launch", launch)
>         accepted = case in ("append", "staged", "remove", "replace", "multiple", "phase6-audit")
>         moved = case in ("audit-moved", "index-moved", "new-audit-during-check")
> >       assert world.run("review") == (0 if accepted else 1 if moved else 2)
> E       AssertionError: assert 2 == 0
> E        +  where 2 = run('review')
> E        +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-9xh9elq2/pytest-of-mikypiky/...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:34180: AssertionError
> ----------------------------- Captured stderr call -----------------------------
> refused: phase 6 reviews a committed tree for `demo`, and these paths differ from HEAD: `plans/changes/demo/findings.md`; commit or put them back, then run review again. No reviewer was called.
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=12952) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29852: DeprecationWarning: This process (pid=13055) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_review_admits_only_runner_audit_changes_outside_phase6[remove]
> FAILED tests/test_stage2.py::test_review_admits_only_runner_audit_changes_outside_phase6[replace]
> 2 failed, 9003 passed, 17 skipped, 6 warnings in 1150.25s (0:19:10)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 112001 earlier lines left out …]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-call-time-limits/attempt-1-20261210T192346064943Z-9bdcc153.md
> ```

Stage-2 call, 2026-12-10: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1568 files, 7521 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1568 files, 7522 commits, 12 rules.

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1568 files, 7523 commits, 12 rules.

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1568 files, 7524 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +6 -4
> - `tests/test_stage2.py` +52 -5
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 314 lines of this gate left out …]
>             other.write_bytes(other.read_bytes() + b"\n" + audit.encode() + b"\n")
>         world.findings.write_bytes(body if case != "new-audit-during-check" else original)
>         if case in ("staged", "staged-substantive"):
>             if case == "staged-substantive":
>                 world.findings.write_bytes(body.replace(b"No finding.", b"Hidden staged verdict."))
>             git(world.root, "add", "--", str(world.findings))
>             world.findings.write_bytes(body)
>         world.script(make=[{"stdout": "green\n"}], codex=[codex_ok("T1", "No finding.")])
>         real = stage2.launch
>     
>         def launch(command, cwd, env, *args, **kwargs):
>             if list(command) == FULL_CHECK_ARGV:
>                 if case in ("audit-moved", "new-audit-during-check"):
>                     world.findings.write_bytes(body + b"\n" + audit.encode() + b"\n")
>                 elif case == "index-moved":
>                     git(world.root, "add", "--", str(world.findings))
>             return real(command, cwd, env, *args, **kwargs)
>     
>         monkeypatch.setattr(stage2, "launch", launch)
>         accepted = case in ("append", "staged", "multiple", "phase6-audit")
>         moved = case in ("audit-moved", "index-moved", "new-audit-during-check")
> >       assert world.run("review") == (0 if accepted else 1 if moved else 2)
> E       AssertionError: assert 0 == 2
> E        +  where 0 = run('review')
> E        +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-855qpiey/pytest-of-mikypiky/...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:34180: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> review: full `make verify` green on 0df881253fcc before the reviewer starts
> review: whole change, the re-check could not be narrowed: the newest `## Phase 6` line is not a heading of the form `## Phase 6 — <who>, <date>`
> INFO  (1):
>   - leak check clean: 35 files, 4 commits, 1 rules, 1 prompt texts
> review: verdict appended to plans/changes/demo/findings.md; session codex T1
> ----------------------------- Captured stderr call -----------------------------
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=6445) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29852: DeprecationWarning: This process (pid=6437) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_review_admits_only_runner_audit_changes_outside_phase6[remove]
> FAILED tests/test_stage2.py::test_review_admits_only_runner_audit_changes_outside_phase6[replace]
> 2 failed, 9007 passed, 17 skipped, 6 warnings in 926.93s (0:15:26)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 112062 earlier lines left out …]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-call-time-limits/attempt-1-20261210T211225993580Z-dba3a161.md
> ```

Stage-2 call, 2026-12-10: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1568 files, 7525 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1568 files, 7526 commits, 12 rules.

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1568 files, 7533 commits, 12 rules.

Stage-2 call, 2026-12-11: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1584 files, 7561 commits, 12 rules.

Runner restoration, 2026-12-11: repair · attempt 1 · route codex — lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1584 files, 7593 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-11

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L4-2 — `model-endpoints.yaml` — runner-held path

Each row's Status and `Broke a test` cells live in: L4-2 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/runner-call-time-limits@b31f26e7/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-11: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1586 files, 7601 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +7 -1
> - `scripts/stage2.py` +14 -6
> - `tests/test_stage2.py` +20 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L4-3: the anchors' runs show 1 distinct failing case(s), but the Where cell lists 2 places; every place needs its own failing case on the baseline or planted run
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-call-time-limits/attempt-1-20261211T005731984684Z-0a1bf4be.md
> ```

Stage-2 call, 2026-12-11: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1586 files, 7614 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-call-time-limits/attempt-2-20261211T005731984684Z-0a1bf4be.md
> ```

Stage-2 call, 2026-12-11: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1586 files, 7617 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-call-time-limits/attempt-3-20261211T005731984684Z-0a1bf4be.md
> ```

Stage-2 call, 2026-12-11: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1586 files, 7619 commits, 12 rules.

Runner restoration, 2026-12-11: repair · attempt 1 · route codex — lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged
