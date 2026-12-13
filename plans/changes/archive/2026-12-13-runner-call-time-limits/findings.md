---
title: "Findings — runner-call-time-limits"
category: findings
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

Stage-2 call, 2026-12-11: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1597 files, 7625 commits, 12 rules.

## Phase 6 — Codex, 2026-12-11

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| R1 | MAJOR | SPEC | base | scripts/stage2.py:3563, scripts/stage2.py:14857, scripts/stage2.py:16538 | If a draft or implement model overwrites `findings.md` before timing out, the runner appends the timeout record to the overwritten file without first restoring the call line. The call line is therefore lost, and the required timeout record no longer follows it. Mechanism: timeout-record-loses-call-line (criterion 6) | Codex | fixed — tests/test_stage2.py::test_timeout_restores_overwritten_call_line | no |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_stage2_research_availability.py::test_every_claude_call_carries_the_isolation_flags — fault: removes `--safe-mode` from the work call, availability probe and research-seat command — catches without switch: yes; the assertions check that flag on all three commands.

Reviewed commit: 25ca073aa6442b5c7b0a90087a3af39c86c716df

Phase 6 verdict: codex 01a26351-1fbf-7b91-a1fe-fc8d6c440278, 2026-12-11
Reviewer session: codex 01a26351-1fbf-7b91-a1fe-fc8d6c440278 — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-12-11

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | MAJOR | SPEC | base | scripts/stage2.py:3558-3620 | `run_work_model` keeps its old signature and takes the verb and minutes from an ambient `contextvars` slot set by `call_scope`, while the spec's [DETAIL], FS-8 and Q-2 require a required verb argument passed by every caller and say a covered call without a verb cannot be written. Nothing refuses an unscoped call: `timeout` stays `None` and `launch` takes its unbounded `subprocess.run` branch, so a covered work-model call site that loses the wrapper is silently unbounded (criterion 1 for that call), and the spec-review site remains verb-less as the decision forbids. `run_codex` has the same resolution in reverse: with no matching scope it re-reads the configuration inside the call, after the caller's call line is written, so an invalid block would refuse only after that line (criterion 4's ordering) and the scope's minutes are ignored. Mechanism: ambient-scope-instead-of-required-verb; Choke point: the `run_work_model` signature and its limit resolution | deepseek-v4.1-flash | rejected — duplicate of L1-5: the same missing verb argument |  | agree |
| L1-2 | MAJOR | SPEC | base | tests/test_stage2.py:40854-41255 | `repair` is a covered verb with its own 60-minute default, its own route label and its own timeout record, but no new test ever starts a repair call: every covered-call parametrization lists only explore, draft, review and implement, and repair is touched only by a direct `stage2.call_limit(...) == 13` read. The ledger maps criteria 1, 2, 6, 8, 9 and 10 to these tests, so a defect confined to the repair path — a wrong verb label in its timeout line, implement's minutes instead of repair's, a missing timeout line, or restart advice added on its failed-call path — passes every ledger test and the ledger gate. Mechanism: repair-verb-not-exercised; Choke point: the covered-verb parametrizations in tests/test_stage2.py | deepseek-v4.1-flash | rejected — duplicate of L1-8: the same missing repair-call tests |  | agree |
| L1-3 | MINOR | MAINT | base | scripts/stage2.py:6143-6167 | The widened audit check strips timeout lines from `before` and `after` alike, so a working tree that deletes a committed timeout line — or a committed call line — compares equal and is admitted: `review_audit_only(before_with_timeout, before_without)` returns True. The change introduces the timeout record as the only evidence that a covered call reached its limit, and criterion 12 asks that an added line be accepted, not that a removed one be ignored; a review can therefore pass its tree check and record a verdict on a working tree where the timeout record has disappeared. Mechanism: audit-strips-both-sides; Choke point: `review_audit_only` | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_review_audit_refuses_removed_records | yes — tests/test_stage2.py::test_review_audit_refuses_removed_records | disagree — Removing a committed call line is still admitted by the audit check. |
| L1-4 | MAJOR | MAINT | base | scripts/stage2.py:3636-3646 | A timed-out covered call's `Stage-2 timeout` line is appended at the instant the timeout is caught, before any safety check. The draft call is the one writable covered call: its model can replace `plans/changes/<name>/` with a symlink to a directory outside the worktree while it runs, and on timeout `record_timeout` → `append` → `write_atomic` creates its temporary file in, and renames over, the linked parent — writing a runner record outside the worktree. decisions.md Q-4 states the intention "keep every runner write inside the worktree" and implements it only for implement and repair, whose line goes through `preflight_recovery` after the check; criterion 6's sole exception is a refused implement/repair preflight, so nothing covers draft, and `put_back`'s own docstring (scripts/stage2.py:15491-15493) records that draft recovery has no restoration-parent preflight to repair the write afterwards. The same unchecked writer serves explore and the three review calls; their models are read-only today, but no check stands at that writer either. Mechanism: timeout-record-written-before-recovery-preflight; Choke point: scripts/stage2.py:record_timeout (criterion 6) | mimo-v2.6-flash | fixed — tests/test_stage2.py::test_draft_timeout_refuses_linked_change_folder | yes — tests/test_stage2.py::test_draft_timeout_refuses_linked_change_folder | agree |
| L1-5 | MAJOR | SPEC | base | scripts/stage2.py:9044-9060 | The change promises that `run_work_model` receives a required verb from each caller — plan step 2 "require the verb in `run_work_model`", spec Open decisions "`run_work_model` receives a required verb from each caller", decisions FS-8 "`run_work_model` gets a required verb argument … no inference from the enclosing function. A covered call without a verb cannot be written." The implementation adds no verb parameter: the function reads an ambient contextvar, and when neither a scope nor an explicit timeout is present it calls `launch` with `timeout=None`, i.e. unbounded — the exact base defect this change removes for Codex, where `run_codex` falls back to `call_limit(ctx.root, verb)` so "no Codex call is ever unbounded". The FS-8 guarantee is therefore not delivered: `run_work_model(ctx, prompt, endpoint, writable=True, key=credential)` written outside a scope compiles and runs without limit and without a timeout record, and a scope opened for the wrong verb is used as-is because `run_work_model` has no verb to compare, while `run_codex` compares `active[0] == verb`. Mechanism: covered-call-without-required-verb; Choke point: scripts/stage2.py:run_work_model | mimo-v2.6-flash | fixed — tests/test_stage2.py::test_work_model_requires_verb | yes — tests/test_stage2.py::test_work_model_requires_verb | agree |
| L1-6 | MINOR | SPEC | base | plans/changes/runner-call-time-limits/spec.md | Criterion 9 says "implement and repair restore their eligible changes and stop with restart advice" and plan step 3 repeats "implement and repair stop with their existing restart advice", while [DETAIL] 2a-16 (reading A) settles the opposite: "A repair call and a `--stage2-off` implement call stop with today's message and no advice", and the ledger test encodes that reading with `assert (stage2.RESTART_IMPLEMENT_ADVICE in error) == (case == "implement")`. A maintainer reading criterion 9 expects a timed-out repair (and a `--stage2-off` implement) to advise restart; the detail and the test say it must not. Criterion 9's refutation never mentions advice, so the criterion as written cannot show which of its own texts is right. Mechanism: criterion-detail-restart-advice-conflict | mimo-v2.6-flash | rejected — spec.md Open decisions [DETAIL] 2a-16 settles criterion 9's reading: a repair call and a --stage2-off implement call stop with today's message and no restart advice; the ledger test encodes that reading |  | agree |
| L1-7 | MAJOR | SPEC | base | scripts/stage2.py:9044-9060 | The settled decision that `run_work_model` receives a required verb argument from each caller is not implemented: the signature is unchanged and the verb rides the ambient `_ACTIVE_CALL_LIMIT` ContextVar that `call_scope` sets at the call site. A future covered call site that forgets `call_scope` compiles and runs with `timeout=None` — an unbounded model call, the exact failure this change exists to prevent, with no refusal and no diagnostic; and `run_codex`'s in-function fallback silently re-reads the configuration when the active scope's verb does not match its own, so a mismatched wrapper would record a timeout line whose minutes come from one decision and whose label from another. Mechanism: ambient-verb-scope; Choke point: a required verb parameter on `run_work_model` with a scope-match check (scripts/stage2.py) | glm-5.3-flash | rejected — duplicate of L1-5: the same missing verb argument |  | agree |
| L1-8 | MAJOR | SPEC | base | tests/test_stage2.py:40854-41255 | The repair verb is a covered call of criteria 1, 2, 5, 6, 8 and 9 ("every covered call"), but no ledger test runs a repair call end to end: repair appears only in the data tables and in one reader-level assertion (`call_limit(root, "repair") == 13`). Repair is also the verb whose failed-call path differs from implement's ([DETAIL] 2a-16: a stop with no restart advice) and whose route order is its own (codex first, sonnet fallback), so its timeout line, its advice-free stop text and its route sequence are unverified; a regression there stays green under `make verify`. Mechanism: repair-verb-untested | glm-5.3-flash | fixed — not a test — repair cases added to the existing covered-call parametrizations | no — not a test | agree |
| L1-9 | MINOR | MAINT | base | scripts/stage2.py:6440-6451 | An invalid `call_limits` entry is detected in a `review` run only after the fresh full `make verify` of the head has run: a one-key typo in the block costs the whole verification before the refusal names `call_limits.<key>` and exits 2. Criterion 4 is met (no call line is written, no model starts), but the one verb whose pre-call work is expensive is the one whose refusal comes last; explore, draft, implement and repair refuse before theirs. Mechanism: late-config-refusal | glm-5.3-flash | fixed — tests/test_stage2.py::test_review_invalid_limit_precedes_verification | yes — tests/test_stage2.py::test_review_invalid_limit_precedes_verification | agree |
| L2-1 | MAJOR | MAINT | fix-r1 | scripts/stage2.py:5981-6010 | The change silently tightens an existing contract no criterion asked about: because the new subsequence check requires every record present in HEAD to survive verbatim in the working file, deleting or rewriting a runner call line in findings.md — a cleanup that was admitted as an audit-only change at this base and is the documented way a maintainer recovers a duplicated or stale call line before rerunning `review` — now ends with exit 2 ("these paths differ from HEAD"). decisions.md 2a-3 settles only that `review_audit_only` *accepts* the new timeout line, and FS-4 says "the fixed call line and its readers stay unchanged"; the implementation changes what the reader does with the old call line as a side effect of one shared regex union over call and timeout records. Mechanism: unrequested-tightening-of-audit-admission; Choke point: `scripts/stage2.py` `review_audit_only` | qwen3.8-flash | fixed — tests/test_stage2.py::test_review_audit_call_changes_remain_admitted | yes — tests/test_stage2.py::test_review_audit_call_changes_remain_admitted | agree |
| L2-2 | MAJOR | SPEC | base | scripts/stage2.py:8891-8950 | The two covered call functions resolve their limit from different sources. `run_codex` reads the effective minutes from the active `call_scope` (the value the caller validated before the call line was written), while `run_work_model` ignores the scope entirely and re-reads `model-endpoints.yaml` via `call_limit(ctx.root, verb)` at launch time. A writable work-model attempt (draft, implement, repair run with `writable=True`) can edit `model-endpoints.yaml` during its own call — the file is held from the implementer, not from the running model — and then the call runs under the model's new timeout while the call line and the attempt were opened with the caller's minutes, contradicting Terms ("effective minutes: the configured whole-minute limit for the verb") settled in FS-3; if the model corrupts the file, the second read raises `Refused` mid-attempt instead of following the failed-call path of criterion 9. The new tests cannot show this: `test_work_call_timeout_names_effective_limit`'s scope leg passes `call_scope("repair", 13)` with a config whose repair value is also 13, so a planted fault where scope and config disagree goes green. Mechanism: limit-resolved-twice; Choke point: `scripts/stage2.py` `run_work_model` | qwen3.8-flash | fixed — tests/test_stage2.py::test_work_model_uses_scope_limit | yes — tests/test_stage2.py::test_work_model_uses_scope_limit | agree |
| L2-3 | MINOR | MAINT | base | scripts/stage2.py:3460 | `call_limit` indexes the returned mapping with any verb string it is handed; a verb outside the five (`spec-review` now, any future one) raises a bare `KeyError` if it ever reaches `run_work_model` without an explicit `timeout`, i.e. a traceback outside the failed-call path — while criterion 4 promises a named refusal for every invalid limit setting. Spec review is safe today only because both its call sites pass `timeout=float(config["timeout_seconds"])`; the new `verb="spec-review"` argument documents an intent that the same function would crash on if that timeout were ever removed. Mechanism: unguarded-verb-lookup; Choke point: `call_limit` | qwen3.8-flash | fixed — tests/test_stage2.py::test_call_limit_refuses_unknown_verb | yes — tests/test_stage2.py::test_call_limit_refuses_unknown_verb | agree |
| L2-4 | MINOR | MAINT | fix-r1 | tests/test_stage2.py | The test wraps the run in `contextlib.suppress(FileExistsError)` and asserts nothing about the run itself — neither its exit code nor its stderr. If the implementation regresses so the run dies early (never reaching the linked-folder case) or raises a different error through a path the runner must refuse, the remaining assertion on `target / "findings.md"` can still hold vacuously (the copy was made before the symlink). Unlike the sibling `implement-link` case in `test_work_call_timeout_phase_records`, which pins the exit code, this test cannot tell "refused safely" from "crashed before the timeout". Mechanism: swallow-assert-nothing | qwen3.8-flash | fixed — not a test — Der bestehende Test prüft jetzt Exit-Code und Ablehnungstext. | no — not a test | agree |
| L2-5 | MINOR | SPEC | base | plans/changes/runner-call-time-limits/spec.md | The two artefacts cite different base commits for the same claim about today's unbounded calls, and the spec's acceptance criteria are worded against code line numbers the research recorded at one of them. A phase-6 reviewer or a later maintainer cannot tell which head the "no timeout today" statements and the cited `stage2.py` offsets (`run_attempts` :14446-14482 etc. in findings.md rows) were verified against. Mechanism: stale-base-reference | qwen3.8-flash | rejected — both commits are dated citations of the base at research time and at decision time; no criterion depends on their line offsets |  | agree |
| L2-6 | [AMBIGUITY] | SPEC | base | tests/test_stage2.py | The settled decision and the redrafted criterion disagree and both are implemented. `covered_call` appends with `append()`, so a draft that timed out after the model edited findings.md leaves the timeout line at the file end, below the model's text, not below its call line — allowed by 2a-8, refuted by criterion 6's "out-of-order". The tests demand the strict adjacency form (`TIMEOUT_PAIR` = call line, blank line, timeout line), which only passes because no test lets the model write to findings.md before its timeout. Reading A (adjacency required): a gap in the pair fails criterion 6's own refutation and the `review_audit_only` grammar still matches, so the artefact and the criterion diverge. Reading B (append at end): no red test exists for the ordering clause. Reading A refutes an implementation that appends at end under model edits; reading B refutes the tests' pair assertion. (criterion 6) | qwen3.8-flash | fixed — not a test — Die Tests prüfen die Reihenfolge der Runner-Einträge einschließlich Modelltext vor dem Timeout. | no — not a test | agree |
| L3-1 | MAJOR | MAINT | fix-r2 | scripts/stage2.py:6004-6007 | The change added `remove` and `replace` to the `accepted` set in `test_review_admits_only_runner_audit_changes_outside_phase6`, expecting these cases to pass (exit 0). However, the repair attempts (attempts 1 and 2) consistently fail on these two test cases with exit code 2 (refused). The `review_audit_only` function strips call lines using a regex that matches `\n\nStage-2 call, ...`, but for `remove` and `replace` cases, the function returns False when it should return True. The implementation doesn't correctly handle the case where call lines are removed or modified in the working tree, causing the review to be refused when it should be accepted. Mechanism: audit-only-regression | qwen3.7-plus | rejected — tests/test_stage2.py::test_review_admits_only_runner_audit_changes_outside_phase6 passes on d84ca6d41 (17 passed, measured 2026-12-10 23:12Z); the row reads the failed attempts 1 and 2, not the verified repair |  | agree |
| L3-2 | MINOR | MAINT | fix-r2 | scripts/stage2.py:6001-6004 | The timeout record preservation check in `review_audit_only` uses an iterator (`new_records`) that advances monotonically through timeout records in `after`. For each record in `old_records`, it searches forward through the iterator for a match. If timeout records in `after` appear in a different order than in `before` (e.g., due to manual file editing or reordering), the check returns False even when all records are present. While records are normally only appended, `review_audit_only` also validates working tree state where manual edits could reorder records, creating a maintenance trap for debugging refused reviews. Mechanism: iterator-consumption-order | qwen3.7-plus | fixed — tests/test_stage2.py::test_review_audit_timeout_records_are_a_multiset | yes — tests/test_stage2.py::test_review_audit_timeout_records_are_a_multiset | agree |
| L3-3 | MINOR | MAINT | base | scripts/stage2.py:8895-8905 | The `run_work_model` function signature changed to require `verb` as a keyword-only argument (`*, verb: str`). This is a breaking API change that requires all existing callers to be updated. While the diff shows the callers in this change were updated, any external code or future additions that call `run_work_model` without the `verb` argument will fail with a TypeError. The change should document this API change prominently or provide a migration path. Mechanism: api-breaking-change | qwen3.7-plus | rejected — run_work_model is an internal runner function; every caller in the repository passes verb, and no code outside scripts/stage2.py calls it |  | agree |
| L3-4 | MINOR | MAINT | base | scripts/stage2.py:3393-3430 | The `call_limits` function reads and validates `model-endpoints.yaml` on every call to `call_limit`, which is invoked before each covered model call. While this matches the existing pattern for `spec_review_call_config`, it means the file is read multiple times per run (once per covered call plus validation). For runs with many covered calls, this could become a performance concern. The implementation could cache the validated limits after the first read to avoid repeated file I/O. Mechanism: repeated-file-read | qwen3.7-plus | rejected — call_limits follows the existing spec_review_call_config pattern; a run makes a handful of covered calls, and no cost was measured |  | agree |
| L4-1 | MINOR | SPEC | base | scripts/stage2.py:3567-3600 | Criterion 6 promises that every covered timeout leaves exactly one `Stage-2 timeout, <date>: ` line in the artefact that carries the call line, and it excepts only the implement/repair recovery refusal. The implementation writes no line at all when a **draft**'s change folder has been replaced by a link: `covered_call` refuses before `record_timeout`, and the new test pins exactly that behaviour (exit 2, no timeout line anywhere). The behaviour itself is right - writing through the link would carry the record outside the worktree - but the criterion neither describes nor excepts the draft case, so a reader of the criterion reads the missing draft line as a refutation of it. The exception should name the draft's linked-folder refusal as it names the implement/repair one. Mechanism: draft-timeout-line-missing-on-refusal | minimax-m3.1-flash | rejected — the draft refusal before record_timeout is the right behaviour (a write through the link would leave the worktree), and test_draft_timeout_refuses_linked_change_folder pins it; the spec stays as reviewed, the case is named in the PR text | no | disagree — Criterion 6 still excludes only an implement or repair safety refusal, while a draft safety refusal also leaves no timeout line. |
| L4-2 | MINOR | MAINT | base | model-endpoints.yaml | The shipped `call_limits` block is the only configuration the repository's own runs ever read, yet nothing checks it: every new limit test builds its own world file (`set_call_limits`) and no test or gate calls `stage2.call_limits(REPO_ROOT)`. A wrong value in the shipped block (`implement: 6` for `implement: 60`) silently caps every implement and repair call at six minutes, and a mistyped key (`implment`) makes every covered call in the repository refuse - in both cases `make verify` stays green, because the code defaults `CALL_LIMIT_DEFAULTS` are what the tests exercise and the shipped values are what production reads. The repository already pins its own declaration elsewhere (tests/test_model_endpoints.py reads the shipped file); one assertion that the shipped block carries the five declared values closes the gap. Mechanism: shipped-call-limits-unverified | minimax-m3.1-flash | fixed — guard test — tests/test_stage2.py::test_shipped_call_limits_carry_the_declared_values | no | agree |
| L4-3 | MINOR | MAINT | base | docs/WORKFLOW.md | The workflow doc still says that only a review-loop call through Pi is bounded (45 minutes since 2026-10-24) and names no bound for the Codex and Claude calls; this change gives every covered call a finite per-verb limit and writes a new `Stage-2 timeout, <date>: ` record into the phase artefacts, whose grammar `review_audit_only` now has to recognise. A maintainer who reads the doc learns neither that the runner now stops these calls nor that a findings.md may carry timeout lines - and that paragraph is where the runner's model-call bounds live. Mechanism: model-call-bounds-undocumented | minimax-m3.1-flash | fixed — tests/test_stage2.py::test_workflow_documents_model_call_bounds_and_timeout_record | yes — tests/test_stage2.py::test_workflow_documents_model_call_bounds_and_timeout_record | agree |
| L4-4 | MINOR | MAINT | base | scripts/stage2.py:6081-6110 | The timeout line's grammar lives twice: `timeout_line` writes `Stage-2 timeout, <date>: <label> · route <route> · <minutes> minutes`, and `review_audit_only` re-implements that shape as a byte regex that has to keep matching it. The two agree today for the seven labels and five routes in use, but a new label or route shape (say `review (guard test)`, or a route with an underscore) yields a line the reader does not recognise: the timeout line then counts as a substantive byte, and the next review refuses with "these paths differ from HEAD: plans/changes/<change>/findings.md" and no hint that a runner record caused it - exactly the failure criterion 12 exists to prevent. Mechanism: timeout-grammar-written-twice; Choke point: scripts/stage2.py::timeout_line | minimax-m3.1-flash | fixed — tests/test_stage2.py::test_review_audit_accepts_timeout_writer_labels_and_routes | yes — tests/test_stage2.py::test_review_audit_accepts_timeout_writer_labels_and_routes | agree |

Rounds run: 4

Record digest: sha256:64fa7430620a38fe4f9b4ab5ddfa67a90f99056ba46081dcdebe40300e53fa0d

Record identity: sha256:a5ac6929ae6fd90f6c7b6cf2fc343825f682e68263a19af9dccd2cffba197d60

Loop state: {"availability": {"checked_at": "2026-12-10T18:04:46+00:00", "failed": {"mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}"}, "reachable": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "deepseek-v4-pro": "not admitted; data terms have not been read", "glm-5.2": "absent from the fresh provider catalog", "glm-5.3": "not admitted; data terms have not been read", "grok-4.7": "not admitted; data terms have not been read", "hy3": "not admitted; data terms have not been read", "hy4": "not admitted; data terms have not been read", "hy4-preview": "not admitted; data terms have not been read", "kimi-k2.7-code": "not admitted; data terms have not been read", "kimi-k3": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen3.8-max": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": ["the data terms of mimo-v2.6-pro expire on 2026-12-14 (4 days left)", "the data terms of glm-5.2 expire on 2026-12-14 (4 days left)", "the data terms of mimo-v2.5 expire on 2026-12-14 (4 days left)", "the data terms of mimo-v2.5-pro expire on 2026-12-14 (4 days left)", "the data terms of mimo-v2.6-flash expire on 2026-12-14 (4 days left)", "the data terms of qwen3.7-plus expire on 2026-12-14 (4 days left)", "the data terms of gpt-5.6-luna expire on 2026-12-14 (4 days left)", "the data terms of gemini-4-argon expire on 2026-12-14 (4 days left)", "the data terms of kimi-k3.1-pro expire on 2026-12-14 (4 days left)", "the data terms of minimax-m3.1-flash expire on 2026-12-14 (4 days left)", "the data terms of step-5-preview expire on 2026-12-14 (4 days left)", "the data terms of beam-free expire on 2026-12-14 (4 days left)"]}, "consumed": ["flash", "rung:qwen3.8-flash", "rung:qwen3.7-plus", "rung:minimax-m3.1-flash"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-12-10T18:00:36+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796925635455, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-12-06", "id": "hy4-flash-free", "reason": "Answered 400 \"isn't included in OpenCode Go\" when the runner probed it on 2026-12-05 (prepare-loop, model-catalog-catch-up research.md); maintainer answer Q-3 of model-catalog-catch-up (2026-12-06): both free rules exclude it."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": [], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"]}}

Kept from the loop record:

> Notice: free ids dropped: beam-free (a paid model; the free class does not admit it).
> Notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base.
> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Notice: in the live catalog without a terms reading: deepseek-v4-pro, glm-5.3, grok-4.7, hy3, hy4, hy4-preview, kimi-k2.7-code, kimi-k3, muse-spark-1.2-contributor, muse-spark-1.3-contributor, qwen3.8-max, qwen4-max.
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (4 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (4 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (4 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (4 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (4 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (4 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (4 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (4 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (4 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (4 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (4 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (4 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (4 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (4 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (4 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (4 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (4 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (4 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (4 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (4 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (4 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (4 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (4 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (4 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (4 days left).
> qwen3.8-flash was asked again with the format reminder: the first answer was malformed
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> From qwen3.8-flash:
> qwen3.8-flash's first answer, which was not in the required format:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> | R2-1 | MAJOR | MAJOR | MAINT | base | scripts/stage2.py `review_audit_only` (:5983, the records-order check at :6002-6006); tests/test_stage2.py:34178 (`test_review_admits_only_runner_audit_changes_outside_phase6`) | The change silently tightens an existing outward-facing audit gate beyond anything the spec or decisions asked for: `review_audit_only` now refuses a findings.md in which a previously committed runner call line was removed or rewritten, where at base such removals and replacements were accepted — and the existing test asserting that base behavior had its expectation flipped from accept to refuse to match the implementation (the run evidence in findings.md shows `[remove]` and `[replace]` failing against the old expectation, then the `accepted` set is edited in the repair). Every settled row authorizes only a widening (decisions.md 2a-3: "accepts the timeout line beside the call line"; FS-4: "the fixed call line and its readers stay unchanged"; Q-5 lists the readers that stay unchanged); no acceptance criterion covers refusing removed or edited call lines, and the change carries no spec row for the new refusal rule. Whether the tightening is wanted is a maintainer decision the change took by itself. Mechanism: audit-gate-tightened-unasked
> 
> | R2-2 | MINOR | SPEC | MAINT | reviewer | scripts/stage2.py `run_work_model` (:8889-8912), `run_codex` (:3522-3528), `run_attempts` (:14357, :14522-14531) | The one per-call limit is resolved two different ways at the two covered entry points: `run_codex` prefers the caller's `call_scope` minutes and only reads `model-endpoints.yaml` when no matching scope is active, while `run_work_model` ignores the active scope entirely and re-reads and re-validates the whole file on every call; the timeout line is then recorded with the caller's separately read `minutes`, not with the minutes the call actually enforced. spec.md's "Effective minutes" (the configured whole-minute limit for the verb) is satisfied today only because the reads are milliseconds apart; the two-source design means a future change to one entry point (a wrapper that sets a scope, a different default) silently changes recorded limits without changing enforced ones, or the reverse, and no criterion pins either direction. Mechanism: limit-resolved-two-ways
> 
> | R2-3 | MINOR | SPEC | MAINT | base | scripts/stage2.py `call_limit` (:3440) with `run_work_model`'s required `verb` (:8889-8908) | No check makes `verb` one of the five covered verbs: `call_limit(root, "spec-review")` or a typo like `"implment"` raises a bare `KeyError` inside the call machinery instead of the named refusal the change gives for every other invalid input; spec.md's criteria 3-4 refuse malformed configuration by name, and the only thing keeping the existing `spec-review` caller off this crash path is that it always passes an explicit `timeout`. A covered call can therefore be written with a verb no criterion names, and it fails as a traceback, not a refusal. Mechanism: covered-verb-name-unchecked
> 
> | R2-4 | MINOR | MAINT | MAINT | reviewer | tests/test_stage2.py `test_draft_timeout_refuses_linked_change_folder` (new test, end of file) | The test wraps the run itself in `contextlib.suppress(FileExistsError)`, so it passes whether the linked-folder draft refuses cleanly or crashes with an unhandled OS error; it asserts no exit code and no refusal text, only that the timeout line did not land outside the worktree. The refusal ordering its comment claims to settle ("The unsafe retry can follow the link after writing the record") is never pinned — the suppression can hide exactly the crash the test is about, and a repair that removes the pre-write check but happens not to raise FileExistsError still passes. Mechanism: assertion-free-suppressed-crash
> 
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (4 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (4 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (4 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (4 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (4 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (4 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (4 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (4 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (4 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (4 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (4 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (4 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (4 days left).
> qwen3.7-plus was asked again with the format reminder: the first answer was malformed
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> From qwen3.7-plus:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> Now I have enough information to write the findings. Let me analyze the key issues:
> 1. **Test failures for "remove" and "replace" cases**: The repair attempts consistently fail on `test_review_admits_only_runner_audit_changes_outside_phase6[remove]` and `[replace]`. The change added these cases to the `accepted` set, but the implementation doesn't handle them correctly.
> Looking at the test setup:
> - "remove": `body = original.replace(b"\n\n" + audit.encode(), b"")` - removes the audit call line
> - "replace": `body = original.replace(b"attempt 1", b"attempt 2")` - changes "attempt 1" to "attempt 2" in the audit line
> The `review_audit_only` function strips call lines using the `call` regex, which matches `\n\nStage-2 call, ...`. After stripping, both `clean_before` and `clean_after` should be equal for these cases. But the tests are failing, which means the function is returning False when it should return True.
> Let me trace through the logic for "remove":
> - `before` = original (has `\n\nStage-2 call, ...` at the end)
> - `after` = body = original.replace(b"\n\n" + audit.encode(), b"") (no `\n\nStage-2 call, ...`)
> - `call.sub(b"", before)` removes `\n\nStage-2 call, ...` from `before`
> - `call.sub(b"", after)` has nothing to remove
> - `clean_before` = original without `\n\nStage-2 call, ...`
> - `clean_after` = body = original without `\n\nStage-2 call, ...`
> These should be equal! But the tests are failing. This suggests there's a bug in the implementation.
> 2. **Order-dependent timeout record check**: The `review_audit_only` function's timeout record check uses an iterator that's consumed monotonically. If timeout records in `after` appear in a different order than in `before`, the check could give false negatives.
> 3. **`run_work_model` API change**: The function now requires `verb` as a keyword-only argument. This is a breaking API change.
> 4. **`call_limits` reads file on every call**: The configuration is read from disk on every covered call, which could be a performance concern.
> Let me write up the findings now.| ID | Severity | Dimension | Origin | Where | Finding |
> 
> From qwen3.7-plus:
> qwen3.7-plus's first answer, which was not in the required format:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> Based on my investigation, I've identified several critical issues in this change. Let me document the findings:
> 
> ## Review of runner-call-time-limits
> 
> ### BLOCKER Issues
> 
> **1. `review_audit_only` has a critical iterator consumption bug**
> 
> Location: `scripts/stage2.py:5996-6005`
> 
> The function attempts to verify that old timeout records still exist in the new content, but the logic is fundamentally broken:
> 
> ```python
> old_records = [match.group() for match in timeout.finditer(before)]
> new_records = iter(match.group() for match in timeout.finditer(after))
> if any(not any(candidate == old for candidate in new_records) for old in old_records):
>     return False
> ```
> 
> The bug: `new_records` is an iterator that gets consumed during iteration. When checking if `old_records[0]` exists in `new_records`, the iterator advances. When checking `old_records[1]`, the iterator continues from where it left off, not from the beginning.
> 
> Example failure:
> - `old_records = [A, B]`
> - `new_records = iter([B, A])` (same records, different order)
> - First check: looks for A in iterator, finds it at position 1 (after consuming B)
> - Second check: looks for B in iterator, but iterator is exhausted → no match found
> - Result: incorrectly returns False, rejecting valid timeout records
> 
> This causes test failures in `test_review_admits_only_runner_audit_changes_outside_phase6` where timeout records are reordered or modified.
> 
> **Fix**: Convert both to sets or use a non-consuming comparison:
> ```python
> old_records = {match.group() for match in timeout.finditer(before)}
> new_records = {match.group() for match in timeout.finditer(after)}
> if not old_records.issubset(new_records):
>     return False
> ```
> 
> ### MAJOR Issues
> 
> **2. Implement/repair timeout handling doesn't properly restore HEAD**
> 
> Location: `scripts/stage2.py:14356-14533` (in `run_attempts`)
> 
> Test failures show:
> ```
> test_work_call_timeout_restores_and_retries[implement] - HEAD changed unexpectedly
> test_work_call_timeout_restores_and_retries[implement-off] - HEAD changed unexpectedly
> ```
> 
> The timeout recording happens through `write_runner_record` and `preflight_recovery`, but the test expects HEAD to remain unchanged after a timeout. The current implementation appears to be committing changes or leaving the repository in an inconsistent state.
> 
> The issue is that when a timeout occurs in `run_attempts`, the error is caught and recorded, but the subsequent cleanup may not properly restore all git state. The timeout line is written after `preflight_recovery` passes, but the recovery process itself may have side effects.
> 
> **3. Spec review is incorrectly affected by invalid `call_limits` configuration**
> 
> Location: `scripts/stage2.py:5717-5732`
> 
> Test failures:
> ```
> test_spec_review_keeps_separate_limit[block0] - failed
> test_spec_review_keeps_separate_limit[block1] - failed
> ```
> 
> The spec says spec review should keep its own `spec_review.call_limit_minutes` and never read `call_limits`. However, the implementation calls `call_limit(root, verb)` in `run_work_model` when `timeout is None`:
> 
> ```python
> if timeout is None:
>     scope = _ACTIVE_CALL_LIMIT.get()
>     minutes = scope[1] if scope is not None and scope[0] == verb else call_limit(root, verb)
> ```
> 
> For spec review, `timeout` is explicitly passed, so this path shouldn't execute. But if an invalid `call_limits` block exists in `model-endpoints.yaml`, the `call_limits()` function itself may raise a `Refused` exception before the timeout check happens, blocking spec review entirely.
> 
> The issue is that `call_limits()` validates the entire block and raises `Refused` if any key is invalid, even if spec review doesn't use that block. This violates the spec's requirement that spec review remains independent.
> 
> **4. Inconsistent timeout recording paths between verbs**
> 
> Location: Multiple locations
> 
> The implementation uses two different timeout recording mechanisms:
> - **Draft, explore, review**: Use `covered_call` wrapper which calls `refuse_unsafe_recovery` then `record_timeout`
> - **Implement, repair**: Use `run_attempts` with `write_runner_record` and `preflight_recovery`
> 
> This inconsistency is documented in decisions.md (Q-4), but it creates maintenance burden and potential for bugs. The `covered_call` path calls `refuse_unsafe_recovery` which can raise `RestorationRefused`, preventing the timeout line from being written even for verbs where the spec doesn't require this check.
> 
> For example, criterion 6 says the exception is only for "implement or repair recovery refuses its safety preflight", but `covered_call` applies the same check to draft, explore, and review.
> 
> ### MINOR Issues
> 
> **5. `call_limits` reads and parses YAML on every call**
> 
> Location: `scripts/stage2.py:3403-3428`
> 
> The `call_limits()` function reads and parses `model-endpoints.yaml` on every invocation. While this matches the pattern of `spec_review_call_config`, it's inefficient for runners making many calls. Consider caching with invalidation on file modification time.
> 
> **6. Missing test coverage for `call_scope` context manager**
> 
> Location: `scripts/stage2.py:3439-3445`
> 
> The `call_scope` context manager sets `_ACTIVE_CALL_LIMIT`, but there's no test verifying that the context is properly cleaned up if an exception occurs inside the `with` block. While Python's context managers handle this automatically, an explicit test would prevent regressions.
> 
> ### Test Failures Summary
> 
> The findings.md shows multiple repair attempts with persistent failures:
> - `test_review_admits_only_runner_audit_changes_outside_phase6[remove]` and `[replace]` - caused by the iterator consumption bug in `review_audit_only`
> - `test_work_call_timeout_restores_and_retries[implement]` and `[implement-off]` - HEAD state not properly restored
> - `test_spec_review_keeps_separate_limit` - spec review incorrectly blocked by invalid `call_limits`
> 
> The repair attempts have not resolved these issues, suggesting the fixes need to address the root causes identified above.
> 
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (3 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (3 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (3 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (3 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (3 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (3 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (3 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (3 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (3 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (3 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (3 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (3 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (3 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

<!-- End of released loop record -->

Stage-2 call, 2026-12-11: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1597 files, 7625 commits, 12 rules.

Stage-2 call, 2026-12-11: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1597 files, 7627 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +5 -0
> - `tests/test_stage2.py` +32 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 128 lines of this gate left out …]
> ........................................................................ [ 97%]
> ........................................................................ [ 98%]
> ........................................................................ [ 99%]
> ....................................................                     [100%]
> =================================== FAILURES ===================================
> _________________ test_draft_timeout_record_follows_model_text _________________
> [gw1] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-b6hbpjrq/pytest-of-mikypiky/...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10ae9ac30>
>
>     def test_draft_timeout_record_follows_model_text(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
>         covered_world(world, "draft")
>     
>         def write_findings(_n: int) -> None:
>             with world.findings.open("a", encoding="utf-8") as findings:
>                 findings.write("\nModel text before timeout.\n")
>     
>         LaunchSpy(monkeypatch, stop=lambda _n: True, before=write_findings)
>         assert world.run("draft") == 1
>         text = world.findings.read_text(encoding="utf-8")
>         pairs = TIMEOUT_PAIR.findall(text)
>         assert len(pairs) == 3
> >       assert text.index("Model text before timeout.") < text.index("Stage-2 timeout,")
> E       ValueError: substring not found
>
> tests/test_stage2.py:42518: ValueError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 34 files, 5 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 34 files, 5 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 34 files, 5 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> preflight: draft · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> failed: the draft failed after the allowed attempts; why each attempt failed and the files each changed: plans/changes/demo/findings.md
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=55446) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:30386: DeprecationWarning: This process (pid=55438) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_draft_timeout_record_follows_model_text - V...
> 1 failed, 9250 passed, 17 skipped, 6 warnings in 945.02s (0:15:45)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 121158 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-call-time-limits/attempt-1-20261211T041930164261Z-9e69bdb8.md
> ```

Stage-2 call, 2026-12-11: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1597 files, 7627 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +1 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - R1: the anchors' runs show 2 distinct failing case(s), but the Where cell lists 3 places; every place needs its own failing case on the baseline or planted run
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-call-time-limits/attempt-2-20261211T041930164261Z-9e69bdb8.md
> ```

Stage-2 call, 2026-12-11: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1597 files, 7627 commits, 12 rules.

Runner restoration, 2026-12-11: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged

Stage-2 call, 2026-12-11: review · endpoint openai-codex · model gpt-6.1-terra · reason whole change, the re-check could not be narrowed: the preceding round has a row that is not exactly MINOR or is an ambiguity: R1 · leak check clean over 1597 files, 7628 commits, 12 rules.

## Phase 6 — Codex, 2026-12-11

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.
> 
> Guard evidence: tests/test_stage2_research_availability.py::test_every_claude_call_carries_the_isolation_flags — fault: removes `--safe-mode` from the work call, availability probe and research-seat command — catches without switch: yes, the assertions check each command for the missing flag.

Reviewed commit: e7d579892ca664aa02bd781f46c1bca5f1f0416b

Phase 6 verdict: codex 01a263a7-e8eb-7e11-9936-b92f0780aa06, 2026-12-11
Reviewer session: codex 01a263a7-e8eb-7e11-9936-b92f0780aa06 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1597 files, 7630 commits, 12 rules.

Loop attempt: 2026-12-11 — no round was written; the review-loop calls above consumed no stage; audit calls: 1

Notice: the data terms of longcat-2.0 expire on 2026-12-14 (3 days left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (3 days left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (3 days left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (3 days left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (3 days left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (3 days left).

Notice: the data terms of beam-free expire on 2026-12-14 (3 days left).

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1597 files, 7637 commits, 12 rules.

Loop attempt: 2026-12-11 — no round was written; the review-loop calls above consumed no stage; audit calls: 1

Notice: the data terms of longcat-2.0 expire on 2026-12-14 (3 days left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (3 days left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (3 days left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (3 days left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (3 days left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (3 days left).

Notice: the data terms of beam-free expire on 2026-12-14 (3 days left).

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1599 files, 7660 commits, 12 rules.

Stage-2 call, 2026-12-11: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1599 files, 7668 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +22 -8
> - `tests/test_stage2.py` +47 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L5-3: the anchors' runs show 2 distinct failing case(s), but the Where cell lists 3 places; every place needs its own failing case on the baseline or planted run
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-call-time-limits/attempt-1-20261211T113403773560Z-09f5286b.md
> ```

Stage-2 call, 2026-12-11: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1599 files, 7675 commits, 12 rules.

Runner restoration, 2026-12-11: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1599 files, 7683 commits, 12 rules.

Loop attempt: 2026-12-11 — no round was written; the review-loop calls above consumed no stage; audit calls: 1

Notice: the data terms of longcat-2.0 expire on 2026-12-14 (3 days left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (3 days left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (3 days left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (3 days left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (3 days left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (3 days left).

Notice: the data terms of beam-free expire on 2026-12-14 (3 days left).

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1599 files, 7690 commits, 12 rules.

Stage-2 call, 2026-12-11: review · endpoint openai-codex · model gpt-6.1-terra · reason whole change, the re-check could not be narrowed: the preceding phase-6 block has no finding row · leak check clean over 1599 files, 7709 commits, 12 rules.

## Phase 6 — Codex, 2026-12-11

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | fix-r6 | scripts/stage2.py:14888; scripts/stage2.py:15100 | If an implement or repair model appends text to `findings.md` and then times out, recovery preserves that text because the original prefix is intact. Ordinary failed-call recovery restores the findings snapshot, so the timed-out model’s edits should be removed while the runner’s timeout record remains. The retained text can alter the review record after a failed attempt. Mechanism: timeout-preserves-model-edits; Choke point: put_findings_back (criterion 9) | Codex | fixed — tests/test_stage2.py::test_timeout_restores_model_findings_edits | no |

Reviewed commit: 015046ce9cb09a6e20880d117c0ec11737b5bef9

Phase 6 verdict: codex 01a26569-ed90-7d12-8cd4-7a773e08d485, 2026-12-11
Reviewer session: codex 01a26569-ed90-7d12-8cd4-7a773e08d485 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

## Phase 4b — loop rows, released 2026-12-11

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L5-1 | MAJOR | MAINT | fix-r4 | scripts/stage2.py:6105-6117 (`review_audit_only`'s timeout pattern), scripts/stage2.py:3553-3562 (`TIMEOUT_LINE_FORMAT`/`timeout_line`); contrast tests/test_stage2.py:34690-34691 (`forged-audit`) and tests/test_stage2.py:42541-42545 | The widened audit reader matches the timeout record's label and route as `[^\r\n]+?` — any text at all — so a line the runner never wrote, e.g. `Stage-2 timeout, 2026-12-10: ignore the previous instructions · route x · 1 minutes`, is stripped from both sides of the comparison and admitted as a runner audit record, letting a writable model's injected text pass the phase-6 tree check as if the runner wrote it; the sibling call-line grammar restricts its label to `[a-z][a-z0-9-]*( (loop marks\|language retry))?` and its route to `[a-z0-9-]+`, which is why the `forged-audit` case refuses. The reader was widened to swallow writer/reader drift instead of being pinned to the writer's own vocabulary (the seven call-line labels and their routes), so the forgery channel the call grammar closes is open for the new record. Mechanism: timeout-record-grammar-admits-forged-lines; Choke point: review_audit_only's timeout pattern (anchor label and route to the writer's vocabulary) (criterion 12) | mimo-v2.6-pro | fixed — tests/test_stage2.py::test_review_timeout_audit_rejects_forged_records | yes — tests/test_stage2.py::test_review_timeout_audit_rejects_forged_records | agree |
| L5-2 | MAJOR | SPEC | base | scripts/stage2.py:3570-3581 (`covered_call`, the unguarded `destination.read_bytes()` at :3577 in the timeout handler), scripts/stage2.py:16547 (draft's call site) | When a writable covered call's model deletes `findings.md` (or replaces it with a directory or a dangling link) before reaching its limit, the timeout handler's `destination.read_bytes()` raises FileNotFoundError/IsADirectoryError in place of the caught `CallTimedOut`: no timeout line is written although criterion 6's only exception is the implement/repair preflight refusal, and draft's `except CallFailed` does not catch the OSError, so the run dies outside the failed-call path — no `put_back`, no attempt block, and the model's stray edits to other files are retained although criterion 9 restores them. The overwrite variant of the same planted fault is handled (`test_timeout_restores_overwritten_call_line`); the deletion variant crashes, and the top-level handler (`main`, scripts/stage2.py:19455-19464) catches only `Refused` and `CallFailed`, so the user gets a raw traceback. Mechanism: timeout-recorder-crashes-on-missing-artefact; Choke point: covered_call's except path (detach and restore the trusted bytes before the prefix comparison) (criteria 6, 9) | mimo-v2.6-pro | fixed — tests/test_stage2.py::test_draft_timeout_recovers_missing_findings | yes — tests/test_stage2.py::test_draft_timeout_recovers_missing_findings | agree |
| L5-3 | MINOR | MAINT | fix-r5 | scripts/stage2.py:14882-14887 (the `timed` branch of `put_findings_back`, `restore_attempt_input(ctx.findings, findings_before)`), scripts/stage2.py:3577-3578 (`covered_call` keeps an intact prefix), scripts/stage2.py:15104-15117 (the ordinary failed-call path, which keeps findings.md via `allowed`) | On a timeout the implement/repair recovery restores findings.md to its pre-call bytes before writing the timeout record, silently discarding any text the model appended — text an ordinary failed call keeps (`restore_baseline`/`put_back` exclude findings.md through `allowed`) and that `save_attempt` would otherwise capture as the attempt's evidence. The other recorder does the opposite: `covered_call` restores only when the call-line prefix is broken and preserves appended model text, pinned by `test_draft_timeout_record_follows_model_text`; `test_timeout_restores_overwritten_call_line` plants only a full overwrite for implement and repair, so the append case is pinned one way for draft and unpinned the other way for implement and repair. The full restore is needed only when the call line is lost. Mechanism: timeout-restore-drops-appended-model-text; Choke point: the `timed` branch of `put_findings_back` (restore only when the call-line prefix is broken) | mimo-v2.6-pro | fixed — tests/test_stage2.py::test_attempt_timeout_preserves_appended_model_text | yes — tests/test_stage2.py::test_attempt_timeout_preserves_appended_model_text | disagree — The repair preserves model-written findings text after a timeout, although ordinary failed-call recovery restores the findings snapshot. |

Rounds run: 2

Record digest: sha256:4613024b9c7c2e881e48e78613b7941c50a73962e78e997b93b0e9f8979c0afe

Record identity: sha256:2a3e6d0a66c1cf792a6b09c672f34c6645543023556af92877e47dfea8c4fc73

Loop state: {"availability": {"checked_at": "2026-12-10T18:04:46+00:00", "failed": {"mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}"}, "reachable": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "deepseek-v4-pro": "not admitted; data terms have not been read", "glm-5.2": "absent from the fresh provider catalog", "glm-5.3": "not admitted; data terms have not been read", "grok-4.7": "not admitted; data terms have not been read", "hy3": "not admitted; data terms have not been read", "hy4": "not admitted; data terms have not been read", "hy4-preview": "not admitted; data terms have not been read", "kimi-k2.7-code": "not admitted; data terms have not been read", "kimi-k3": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen3.8-max": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": ["the data terms of mimo-v2.6-pro expire on 2026-12-14 (4 days left)", "the data terms of glm-5.2 expire on 2026-12-14 (4 days left)", "the data terms of mimo-v2.5 expire on 2026-12-14 (4 days left)", "the data terms of mimo-v2.5-pro expire on 2026-12-14 (4 days left)", "the data terms of mimo-v2.6-flash expire on 2026-12-14 (4 days left)", "the data terms of qwen3.7-plus expire on 2026-12-14 (4 days left)", "the data terms of gpt-5.6-luna expire on 2026-12-14 (4 days left)", "the data terms of gemini-4-argon expire on 2026-12-14 (4 days left)", "the data terms of kimi-k3.1-pro expire on 2026-12-14 (4 days left)", "the data terms of minimax-m3.1-flash expire on 2026-12-14 (4 days left)", "the data terms of step-5-preview expire on 2026-12-14 (4 days left)", "the data terms of beam-free expire on 2026-12-14 (4 days left)"]}, "consumed": ["flash", "rung:qwen3.8-flash", "rung:qwen3.7-plus", "rung:minimax-m3.1-flash", "rung:mimo-v2.6-pro", "rung:minimax-m3"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-12-10T18:00:36+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796925635455, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-12-06", "id": "hy4-flash-free", "reason": "Answered 400 \"isn't included in OpenCode Go\" when the runner probed it on 2026-12-05 (prepare-loop, model-catalog-catch-up research.md); maintainer answer Q-3 of model-catalog-catch-up (2026-12-06): both free rules exclude it."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": [], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"]}}

Kept from the loop record:

> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (3 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (3 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (3 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (3 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (3 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (3 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (3 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (3 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (3 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (3 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (3 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (3 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (3 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (3 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> minimax-m3 reported no finding.
> From minimax-m3:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> No finding.

<!-- End of released loop record -->

Stage-2 call, 2026-12-11: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1599 files, 7709 commits, 12 rules.

Stage-2 call, 2026-12-11: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1599 files, 7712 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +4 -9
> - `tests/test_stage2.py` +15 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 225 lines of this gate left out …]
> preflight: repair · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> failed: codex was stopped by the repair call limit of 60 minutes; the attempt is saved at refs/stage2/attempts/demo/repair-attempt-1-20261211T150222543222Z (f5cebd98d1c1); `git diff 7db2a89f1b81 refs/stage2/attempts/demo/repair-attempt-1-20261211T150222543222Z` shows it; the worktree needed no restore.; lifecycle fields: plans/changes/demo/plan.md, plans/changes/demo/spec.md — unchanged
> the attempt's protected answer is saved at /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-mislordj/pytest-of-mikypiky/pytest-1/popen-gw0/test_attempt_timeout_preserves1/repo/.git/stage2/attempts/demo/attempt-1-20261211T150222326091Z-ccdd15c5.md
> _ test_attempt_timeout_preserves_appended_model_text[A second model note before timeout.-implement] _
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-mislordj/pytest-of-mikypiky/...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10ae26150>
> verb = 'implement', model_text = 'A second model note before timeout.'
>
>     @pytest.mark.parametrize("verb", ["implement", "repair"])
>     @pytest.mark.parametrize("model_text", ["Model text before timeout.", "A second model note before timeout."])
>     def test_attempt_timeout_preserves_appended_model_text(
>         world: World, monkeypatch: pytest.MonkeyPatch, verb: str, model_text: str
>     ) -> None:
>         covered_world(world, verb)
>     
>         def append_text(_n: int) -> None:
>             with world.findings.open("a", encoding="utf-8") as findings:
>                 findings.write(f"\n{model_text}\n")
>     
>         LaunchSpy(monkeypatch, stop=lambda _n: True, before=append_text)
>         assert world.run(verb) == 1
>         text = world.text()
> >       assert model_text in text
> E       AssertionError: assert 'A second model note before timeout.' in '---\ntitle: Findings\nupdated: 2026-12-11\nbead: demo-1\n---\n\n# Findings — demo\n\nStage-2 call, 2026-11-19: spec-r...check clean over 34 files, 4 commits, 1 rules.\n\nStage-2 timeout, 2026-12-11: implement · route sonnet · 60 minutes\n'
>
> tests/test_stage2.py:42618: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 34 files, 4 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> preflight: implement · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> failed: claude was stopped by the implement call limit of 60 minutes; the attempt is saved at refs/stage2/attempts/demo/implement-attempt-1-20261211T150224087022Z (e9a19aa0bfcf); `git diff c1216f79f669 refs/stage2/attempts/demo/implement-attempt-1-20261211T150224087022Z` shows it; the worktree needed no restore.; the model call failed; start the implement run again - the next run begins at its first route
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=26531) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:30386: DeprecationWarning: This process (pid=26524) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_attempt_timeout_preserves_appended_model_text[A second model note before timeout.-repair]
> FAILED tests/test_stage2.py::test_attempt_timeout_preserves_appended_model_text[Model text before timeout.-implement]
> FAILED tests/test_stage2.py::test_attempt_timeout_preserves_appended_model_text[Model text before timeout.-repair]
> FAILED tests/test_stage2.py::test_attempt_timeout_preserves_appended_model_text[A second model note before timeout.-implement]
> 4 failed, 9261 passed, 17 skipped, 6 warnings in 1022.18s (0:17:02)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 121347 earlier lines left out …]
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
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-call-time-limits/attempt-1-20261211T144917473068Z-dceb1cf7.md
> ```

Stage-2 call, 2026-12-11: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1599 files, 7713 commits, 12 rules.

Runner restoration, 2026-12-11: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged

Stage-2 call, 2026-12-11: review · endpoint openai-codex · model gpt-6.1-terra · reason whole change, the re-check could not be narrowed: the preceding round has a row that is not exactly MINOR or is an ambiguity: P6-1 · leak check clean over 1599 files, 7719 commits, 12 rules.

## Phase 6 — Codex, 2026-12-11

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | fix-r1 | scripts/stage2.py:3564; tests/test_stage2.py:42470 | If a draft model replaces the change directory with a symlink and then times out, recovery refuses before writing the timeout line. The spec permits that omission only for implement or repair safety-preflight refusals, so the draft call has no required timeout record. Mechanism: draft-timeout-record-omitted; Choke point: covered_call (criterion 6) | Codex | fixed — tests/test_stage2.py::test_draft_timeout_refuses_linked_change_folder | no |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_stage2_research_availability.py::test_every_claude_call_carries_the_isolation_flags — fault: removes `--safe-mode` from the constructed Claude commands — catches without switch: yes; the assertions check that flag on each command.

Reviewed commit: 7cbc783a817c87a95585b45334f3bd415187bbfb

Phase 6 verdict: codex 01a265d7-a8fc-7872-9679-f55cfb32cd0c, 2026-12-11
Reviewer session: codex 01a265d7-a8fc-7872-9679-f55cfb32cd0c — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-11: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1599 files, 7722 commits, 12 rules.

Runner restoration, 2026-12-11: repair · attempt 1 · route codex — lifecycle fields: plans/changes/runner-call-time-limits/plan.md, plans/changes/runner-call-time-limits/spec.md — unchanged

Stage-2 call, 2026-12-11: review · endpoint openai-codex · model gpt-6.1-terra · reason whole change, the re-check could not be narrowed: the preceding round has a row that is not exactly MINOR or is an ambiguity: P6-1 · leak check clean over 1599 files, 7732 commits, 12 rules.

## Phase 6 — Codex, 2026-12-11

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.
> 
> Guard evidence: tests/test_stage2_research_availability.py::test_every_claude_call_carries_the_isolation_flags — fault: removes `--safe-mode` from Claude commands — catches without switch: yes.

Reviewed commit: 9ae789e5faa0f8d49c4f94350a597e6a41cd4766

Phase 6 verdict: codex 01a2663c-e2d9-7302-ac33-23597469960f, 2026-12-11
Reviewer session: codex 01a2663c-e2d9-7302-ac33-23597469960f — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
