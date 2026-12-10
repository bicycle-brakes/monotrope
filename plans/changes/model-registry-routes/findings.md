---
title: "Findings — model-registry-routes"
category: findings
status: draft
implementation_status: none
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-psfl
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — model-registry-routes

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1502 files, 7064 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1506 files, 7069 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:9a3f0b4b32ccdd728341995228390bd58ae3cd0c64a0cbe4d03670fd124e28d8

Spec review commit: 26bbb46746de47442627646a6af321764618f6ff

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-routes/spec.md criteria 1 and 2; model-registry.yaml `steps.*.routes[].when` and `attempts` | The registry's `when` is free prose ("the first draft attempt failed", "the first implement post-run check failed", "both Opus attempts failed") and `attempts` is a bare count. The spec does not say which event the runner tests. Reading A: the triggers stay in code, per verb. Draft advances on any failed call or check. Implement and repair advance only on a failed post-run check. Spec review retries on a failed, timed-out or unreadable call. Here `when` is only notice and audit text: editing a `when` in the registry changes nothing, and a planted `attempts: 2` on implement has no defined retry trigger. Reading B: the runner evaluates `when`, and the retry within `attempts`, as a condition. That needs a closed vocabulary of triggers, which neither the spec nor the held registry or its first-slice validator defines. A keeps the triggers in code beside the registry; B needs a held schema change before the attempt. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-routes/spec.md criteria 2, 6 and 7 | Criterion 2 lets a later route run "only when its declared `when` reason holds". Criteria 6 and 7 move on after a refusal or a recognized limit, at a point where that reason does not hold. Implement: Sonnet is refused or limited, and the next route, Codex, has `when: the first implement post-run check failed`. Draft: Codex is limited on attempt 1, route 2 is skipped, and Sonnet has `when: two Codex draft attempts failed`. Spec review: Opus is limited on attempt 1, and the fallback has `when: both Opus attempts failed`. Reading A (Q-18, Q-37 "direkt zu Sonnet"): after a refusal or skip, the next route on another endpoint runs whatever its `when` says. Reading B (criterion 2 read literally, plus today's "a failed model call stops" in implement and repair): the step stops with the notice. A runs Codex, Sonnet or the Go fallback; B ends the run. Criterion 6's "eligible next route" does not say what decides eligibility. | Opus | in spec | — |
| S-3 | MAJOR | SPEC | spec-review-1 | plans/changes/model-registry-routes/spec.md criterion 7 (Refuted by) | The refutation names only "retries that route or dispatches a later route on the same endpoint". Take an implementation that, after a matched limit, skips the endpoint and then ends the step without trying the next endpoint's route. It passes criterion 7, and criterion 8 covers only unmatched failures. The former criterion 16 also had "or stops despite an available next endpoint". Without that clause, no criterion can go red on the move to the next endpoint that Q-37 decided. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | spec-review-1 | plans/changes/model-registry-routes/spec.md acceptance criteria and Definition of Done; decisions.md Q-45; prompts/02-spec.md:5, prompts/02b-design.md:5, prompts/03-plan.md:5 | Criterion 11 makes Sonnet the last draft fallback, but the three draft prompts still say "GLM 5.3 after two failed attempts". Under Q-45 (answered by the maintainer), the orchestrator corrects these held lines in the same pull request. The first slice's non-goals hand "editing the three draft prompts" to this slice. This spec has no criterion for it (former 29), no Definition-of-Done item and no held-edit step, and its slice list (former 1, 6, 7, 8, 15–19, 22) leaves out 29. As written, the change can merge with prompts naming a fallback the runner no longer has. | Opus | in spec | — |
| S-5 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-routes/spec.md criteria 1, 13 and 14; model-registry.yaml `research_swarm.seats`; model-endpoints.yaml `research_swarm.repository_seats` and `online_seats` | Per trio, the registry declares only policy, endpoint and an optional `preferred` list (Haiku for repository). The seat count and which seat is pinned stand only in model-endpoints.yaml: three each, Haiku as the third repository seat. `prepare_research` reads that file today. Reading A: the layout is still read from model-endpoints.yaml and the registry adds only the policy. The Haiku seat is then declared twice, and a planted change of `preferred` has no effect, which refutes criterion 1. Reading B: the layout comes from the registry. `preferred` entries are pinned and the other seats open, up to a count the registry does not hold, so it ends up a code constant. The two readings give different seat lists and a different number of Go seats, which `--seats repository=` must match. | Opus | in spec | — |
| S-6 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-routes/spec.md criterion 16; decisions.md round 4 S-20 | Criterion 16 says the call is refused with a message naming the constraint, but not what happens next. Reading A: it is handled like an admission refusal (criterion 6), with a notice and the next declared route. For example, a spec-review fallback declared on a forbidden endpoint is passed over. Reading B: a breach is a declaration fault, and the step stops before any further route. Also open: is the constraint checked when its route is reached, or for every route of the step at the start? In the second case, a bad fallback stops a run whose primary would have succeeded. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-routes/spec.md criterion 13 ("recorded in its run record") | "Run record" is not defined. Reading A: it is the preparation receipt in the runner's state directory. The receipt already marks a chosen seat as "maintainer's choice", and it is deleted when explore consumes it. Nothing is built, and no record of the override is left once research starts. Reading B: it is a durable record of the explore run, either the research store's run record or the research.md call line. The override must then be carried into it, which nothing does today. For the same code, "absent from the record" passes under A and fails under B. | Opus | in spec | — |
| S-8 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-routes/spec.md criterion 1 (call limits); model-registry.yaml `steps.review_loop.reviewer_timeout_seconds`; scripts/stage2.py:3409-3415 and 16129 | Today `REVIEWER_MINUTES` bounds a single reviewer call and also sets the shared round deadline that a member and its replacements must fit inside. The registry describes `reviewer_timeout_seconds` as "one reviewer call of a round". Reading A: both the call limit and the round deadline read the registry value. Reading B: only the per-call limit reads it. The round deadline stays a runner constant, because S-12 keeps limits that do not bound one model call in code. With a planted value of 600 s, A ends the round after 600 s and B after 45 minutes. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-routes/spec.md criterion 3 (Refuted by: "an unconfined OpenCode Go write route is dispatched") | No existing role constraint forbids an opencode-go route on implement or repair. S-20 lists only Opus-only roles, online seats on opencode-go, the spec-review fallback endpoint and judge capacity, and neither declaration file marks a route as confined. Reading A: the runner must refuse an opencode-go route declared for implement or repair, a new check this spec does not list. Reading B: the clause speaks only of the shipped held registry, which has no such route; a registry that declared one would be followed under criterion 1. Under B, this clause cannot go red against the implementation. | Opus | in spec | — |
| S-10 | [AMBIGUITY] | SPEC | spec-review-1 | plans/changes/model-registry-routes/spec.md criterion 9 ("recognized usage limit or unreachable failure"); scripts/stage2.py:15759 `_RATE_LIMITED` | Cost-filled stages recognize a limit today with the code constant `_RATE_LIMITED`, matched against the `pi call failed: exit` message. Route lists will use the registry's `failure_patterns`, matched against standard output and standard error together (S-21). Reading A: cost-filled stages keep the constant. There are then two copies of one pattern, and a registry edit changes only the route lists. Reading B: they also read `failure_patterns.opencode-go`, with S-21's matching. The two readings behave the same today and diverge after the first edit of the pattern. | Opus | in spec | — |
| S-11 | MINOR | SPEC | spec-review-1 | scripts/stage2.py:4111-4112 (qualifying spec-review block) and the heading literal "## Phase 2a — Opus 5.5" | The qualifying-review check compares a block's audit model with the constant `OPUS[1]` and its heading with the literal "Opus 5.5". Once the spec-review model comes from the registry, the spec does not say what this check compares against. If it keeps the constant, a registry change of the model makes every new review non-qualifying, and implement refuses. If it follows the registry, reviews written under the earlier model stop qualifying. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1506 files, 7084 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1506 files, 7088 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:6437289df3ba38cf73d809ffa2bbfbba37aacdef9ce31717af09a054d5d8389c

Spec review commit: e36dd9c3fa0a8eeb3e4158131b5d96bfb5a79143

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-12 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-routes/spec.md criteria 1, 3-5 and 10-12; tests/test_model_registry_admission.py:700-769 (`parity_problems` reads `stage2.CODEX_EFFORTS`, `OPUS`, `HAIKU`, `SONNET`, `GLM`, `REVIEWER_MINUTES`, `_RATE_LIMITED`, `availability.PROBE_*`) | Criterion 1 takes the runner's route constants out of the code. The first slice's blocking parity test compares the registry with exactly those constants. Criteria 3-5 and 10-12 name fixed models and efforts. Reading A: these criteria are proved against the shipped held registry, so the parity test becomes a list of literal expected values (Sonnet then Codex, high/medium, Haiku, Sonnet medium). That is a second list that turns CI red whenever the maintainer changes the registry, and it is a code-to-registry drift gate, which the Non-goals put in part 2. Reading B: they are proved with planted registries (the runner dispatches whatever is declared), and the parity test is deleted along with the constants. Then nothing in this slice notices if the held file declares another model. The spec says neither what happens to the parity test nor which reading these criteria use. | Opus | in spec | — |
| S-13 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-routes/spec.md criterion 17 and Non-goals bullet 1; scripts/model_registry.py:37-38 and 108-109 | The first slice's reader validates `when` as free text and does not know `on`. Criterion 17 needs a reader that refuses unknown events and treats `on` as the authority. The Non-goals give the registry reader to the first slice. Reading A: this slice changes `scripts/model_registry.py` and its tests even though the non-goal assigns the reader elsewhere. Reading B: the reader change goes into the first slice's branch (`feat/model-registry-admission`, which merges first), criterion 17 is proved there, and this pull request's file list must not touch the reader. The Definition of Done check "the pull request file list confirms ... non-goals" gives opposite verdicts under the two readings. | Opus | in spec | — |
| S-14 | MAJOR | SPEC | spec-review-2 | plans/changes/model-registry-routes/spec.md criteria 2, 8, 17 and 19; Protected areas bullet 2; model-registry.yaml `steps.*.routes[].when` and `research_swarm.seats` (no `count`); decisions.md slice round 1 S-5 | Criteria 2, 17 and 19 need registry content the held file does not have: `on` lists on fallback routes and a seat `count`. The implement attempt may not edit that file. The spec gives none of the following: (1) the machine identifiers of the closed event set (Q-46 names the events only in prose: call failed, post-run check failed, timed out, unreadable answer, recognized limit or unreachable, route refused); (2) the key names and shape of `on` and `count`; (3) which events each current `when` sentence becomes, for example draft's "the first draft attempt failed", which criterion 8 says must keep today's behaviour; (4) whether the orchestrator's held edit comes before the attempt. S-5 can be read as placing it "after the accepted attempt". Without these, the implementer invents names that the later held edit may not match, or writes code that refuses the shipped registry and turns `make verify` red. That is the same stop that ended job f624c4. | Opus | in spec | — |
| S-15 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-routes/spec.md criteria 2, 7 and 8; model-registry.yaml `steps.spec_review.routes[0]` (`attempts: 2`, `retry_pause_seconds: 30`) | Criterion 2 lets only the shared function choose "the next route". Criterion 7 speaks of "remaining attempts on that route". Criterion 8 keeps "existing retry ... rules". Reading A: a repeat attempt inside one route entry (the spec review's second Opus call after 30 s) is also chosen by the shared function from the events. No declared field says which events use up a repeat attempt, so the implementer fixes that list in code. Reading B: repeats inside a route stay in each verb's existing code, and the function only moves between route entries. Then the spec-review verb decides its own retry, which matches the refutation of criterion 2 ("a verb decides independently"), and the verb must apply criterion 7's attempt skip itself. The two readings put the retry rule in different modules and give different planted-fault coverage. | Opus | in spec | — |
| S-16 | [AMBIGUITY] | SPEC | plans/changes/model-registry-routes/spec.md criterion 16; decisions.md round 4 S-20 and slice round 1 S-6 | spec-review-2 | "When the registry is read and a declared model violates an existing role constraint, the step stops before any route." Reading A: only the step whose own declaration breaks its constraint stops. A bad judge or spec-review-fallback entry stops explore or spec-review, and implement still runs. Reading B: every registry read checks every role constraint, so implement, repair and review all stop until an unrelated entry is fixed. The refutation ("any route dispatches for the step") holds under both readings, so the tests cannot tell them apart. In practice, B halts every lane on one bad entry and A halts one step. | Opus | in spec | — |
| S-17 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-routes/spec.md criteria 21 and 22; scripts/stage2.py:4103-4117 (`audit_matches`) and 5125-5127 (heading literal "Opus 5.5") | "The model declared for that review at call time" has two readings. Reading A: the step's primary declared model (`spec_review.routes[0].model`). A block written by the declared fallback then records the primary, and it qualifies only if the check also accepts a fallback. Taking that fallback from today's registry contradicts Q-47. Reading B: the declared model of the route that actually ran. The record then equals the audit line's model from the same call, so qualification can only fail on a self-inconsistent block. A separate gap: the check also reads the heading literal "Opus 5.5", and the registry declares no display name. The spec does not say whether a new block's heading follows the registry model or stays fixed. A and B write different records and qualify different fallback blocks. | Opus | in spec | — |
| S-18 | [AMBIGUITY] | SPEC | spec-review-2 | plans/changes/model-registry-routes/spec.md criterion 13 ("the call line of `research.md`"); scripts/stage2_research_run.py:1277-1281 and 1342-1344 | A research run writes many `Stage-2 call` lines into research.md, one per seat, role and attempt, and each already names its endpoint and model. Reading A: the per-seat call lines that name the chosen model are the record. The criterion is then green today without any change, and an override cannot be told apart from a cost-filled pick. Reading B: a specific line (the explore line, or a new run-level line) states the `--seats` argument as an override. That needs a format and a choice of line that the spec does not give. The refutation "absent from that call line" does not say which line. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1506 files, 7095 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1506 files, 7104 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-12-08

Spec fingerprint: sha256:42b7f4b156caa27e5a0f584a1b9f2214e1aae8776c32582bae8c9ba30610f1b4

Spec review commit: 557378607a5d4ed0f6362dec75715d8f2c682e7d

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| R-1 | MAJOR | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criteria 3, 4, 5, 10, 11, 12; Open decisions S-12; Non-goals bullet 1; plan.md criterion ledger | None of criteria 3, 4, 5, 10, 11 and 12 can go red in this slice. Each names a value of the held registry (implement Sonnet then Codex, repair Codex twice then Sonnet, Codex draft and review high, Codex repair and implement medium, Haiku explore, Sonnet at medium as the last draft fallback), and its refutation is a dispatch at another model or effort — which a planted registry that declares another value produces in a correct implementation, so a planted test proves the opposite of the criterion. Detail S-12 settles that the only test reading the shipped registry states only that every step resolves to at least one route and names no model, and the Non-goals put the code-to-registry drift gate in part 2. The plan's ledger, by contrast, promises test_work_route_order, test_codex_draft_and_review_effort, test_codex_repair_effort, test_bounded_and_spike_explore_use_haiku, test_draft_final_fallback and test_codex_implement_effort, each of which can only refute its criterion by asserting a fixed model or effort in the shipped file. A refuting case exists and is not caught: a shipped registry whose implement routes are Codex then Sonnet, or whose Codex draft effort is medium, passes every test the spec permits and every other criterion. | deepseek-v4.1-flash | in spec | — |
| R-2 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criterion 19; Open decisions S-14; model-registry.yaml `research_swarm.seats` (no `count`); model-endpoints.yaml `research_swarm.repository_seats` and `online_seats` | The held registry declares no trio `count`; the trio layout still stands in model-endpoints.yaml, and the plan adds `count: 3` only after the accepted attempt, while the reader this slice extends is to validate `on` and trio `count`. The spec gives a compatibility rule for a route with `when` and no `on` (S-14) but none for a trio without `count`, and no validation rule for `count` at all (absent, zero, or `preferred` longer than the count). Reading A: an absent count falls back to the endpoint layout, so the attempt runs and `make verify` stays green against the shipped file, but then a planted `count` and criterion 19's refutation ("Endpoint layout or a code constant overrides either registry value") give opposite verdicts for the same missing key in the shipped state, and the fallback survives as a second source after the held edit. Reading B: `count` is required, so reading the shipped registry refuses before any verb runs, prepare_research cannot run at the attempt head, and `make verify` is red until the orchestrator's post-attempt held edit lands, which the attempt may not anticipate. The two readings put different code in `scripts/model_registry.py` and different tests in the ledger for criterion 19. | deepseek-v4.1-flash | in spec | — |
| R-3 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criteria 13 and 14; Open decisions S-18; model-registry.yaml `research_swarm.seats.repository.preferred` | Criterion 13 lets `--seats` override "research seats" and criterion 14 admits a named model "for research by its endpoint", but the seats of one trio do not share an endpoint: the repository trio's pinned seat is claude-haiku-5-5 on claude-code-plan while its open seats are opencode-go, and no rule resolves a bare model id to an endpoint. Reading A: only the Go seats can be overridden, as today's `--seats repository=a,b` does, every name is checked against opencode-go's research admission, the pinned seat is not overridable, and the accepted number of names is the trio's count minus its pinned entries. Reading B: any seat may be overridden, the pinned one included, and the admission check runs against whichever endpoint admits the named model, so `repository=claude-haiku-5-5` is accepted against claude-code-plan. The two readings accept different arguments, refuse different ones, and write different `seats override: <role>=<model>` lines (criterion 13), and neither the spec, Q-33, Q-38 nor Q-39 picks one. | deepseek-v4.1-flash | in spec | — |

Stage-2 call, 2026-12-09: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1506 files, 7112 commits, 12 rules.
## Phase 2a — Opus 5.5 (Opus re-check of the fallback review, same round), 2026-12-09

Spec fingerprint: sha256:42b7f4b156caa27e5a0f584a1b9f2214e1aae8776c32582bae8c9ba30610f1b4

Spec review commit: 557378607a5d4ed0f6362dec75715d8f2c682e7d

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-19 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criterion 2; Open decisions S-14 and S-15; decisions.md Q-46 ("the events so far") | Two things are open: which later route an ordinary event selects once the current route has no attempts left, and which event is tested. Reading A: the function looks only at the next route in order. If that route's `on` lacks the latest event, the step ends. Reading B: the function scans forward and runs the first later route whose `on` lists the event, passing over routes that do not. Under B the test may also be against any event so far, as Q-46's "the events so far" suggests. In the shipped registry every fallback of a step has the same `on` list, so it cannot tell A from B. A planted draft `[Codex, Codex on: [check_failed], Sonnet on: [call_failed, check_failed, timed_out, unreadable]]` can. When the first Codex call fails, A ends the draft and B runs Sonnet. Whether B's skip counts as criterion 2's "runs out of order" depends on which reading is applied, so the refutation decides nothing. | Opus | in spec | — |
| S-20 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criterion 7; Open decisions first [DETAIL] (round 4 S-21), S-14 and S-15; decisions.md round 4 S-21 ("the failed call's standard output and standard error") | The spec does not say which outcomes are tested against `limit_or_unreachable`, or which event wins when one matches. Reading A: only a call that exited non-zero is matched, and a match turns `call_failed` into `limit`. `timed_out`, `check_failed` and `unreadable` stay as they are. Reading B: the call output behind every failure outcome is matched, and a match always yields `limit`. The two readings act differently. Take a repair Codex transcript that quotes this repository's own rate-limit tests ("429", "rate limit") and then fails its post-run check. Under A it is `check_failed` and the second Codex route runs. Under B it is `limit` and Sonnet runs, once openai-codex has patterns. Take a spec-review Opus call with an attempt left that times out with a matching stderr. Under A it repeats (S-15). Under B it skips to the fallback, once claude-code-plan has patterns. Under B, an unreadable opencode-go answer that contains the word "unavailable" is also a `limit`. | Opus | in spec | — |
| S-21 | MAJOR | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criteria 2 and 8; Open decisions S-14; scripts/stage2.py:15268, 15276, 15306 (draft) | S-14's closed event set has no outcome that simply ends a step. Criterion 8's refutation only catches an unmatched failure that skips a retry or fallback, not one that now advances where it used to stop. Today draft ends the step with no fallback in three cases: a call that moved HEAD (`CallFailed`, "the decision is a person's", :15276), changed journal paths (`CheckpointRolledBack`, :15306) and an exposed credential (`Refused`, :15268). The obvious mappings are `call_failed` and `refused`. Draft routes two and three list `call_failed`, and `refused` always advances to another endpoint. So a moved HEAD would start a second writable Codex call on the moved tree, and an exposed credential would move on to Sonnet. Neither refutes criterion 2, because the event is declared, nor criterion 8, because nothing was skipped. The spec does not say which runner outcomes stay outside the decision function as plain stops, so the implementer has to decide. | Opus | in spec | — |
| S-22 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criterion 13; Open decisions S-18; scripts/stage2_research_run.py:3072-3089 and 3152-3174; scripts/stage2_availability.py:1184; scripts/stage2.py:1810; scripts/research_census.py:81 | `--seats` exists only for the swarm classes (stage2_availability.py:1184). On that path research.md gets no explore call line. `publish` writes the audit lines (`Stage-2 call … swarm <role> · run …`) to the evidence sidecar's `### Audit`. research.md gets only the slim envelope: heading, the identity line `run <id> · class … · baseline HEAD … · input digest …`, the reference, the synthesis and the status. The only column-0 `Stage-2 call, …: explore ·` line belongs to the Haiku path, which has no seats. Reading A: the slim envelope's identity line is the run-level line and gains `seats override: …`. Reading B: a new column-0 `Stage-2 call, <date>: explore · run <id> …` line goes into research.md. stage2.py:1810 and research_census.py:81 read such lines as producer and endpoint evidence, so B must also decide whether the new line names an endpoint. The two readings write the record in different places, and "absent from that call line" checks a different line under each. | Opus | in spec | — |
| S-23 | [AMBIGUITY] | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criteria 21 and 22; Open decisions S-17; scripts/stage2.py:4111-4121 (`audit_matches`, `is_fallback`), 4224-4238 (`review_rounds`), 4526 (`detail_outcome`), 4740 and 5055 (re-check), 5204 (`recorded_2a_session`) | Today the heading decides more than qualification. `fallback <id>` marks a block that the Opus re-check replaces within its round, that the inventory lists for re-check, and that the detail-answer exception never applies to. `Opus 5.5` marks the primary. Criterion 21 puts the model id in every new heading and does not say what still marks the route. Reading A: the heading keeps a route marker ("fallback" for any later route) whatever the model, so a primary block of any declared model gets the detail exception and owes no re-check. Reading B: primary or fallback is derived from the model id, either an Opus id or equal to the registry's current primary. A later change of the primary model then turns older primary blocks into fallbacks: a re-check is owed, the detail exception is lost and the round count changes. Q-47 rules that out for qualification. | Opus | in spec | — |
| S-24 | MINOR | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criterion 22 (Refuted by) | The refutation lists only wrong refusals: a recorded review voided by a later registry change, and an older qualifying block refused. Take a check that qualifies a new block whose recorded model, heading id and audit-line model disagree. It passes every stated case, so the accepting side of "checked against its recorded model" cannot go red. | Opus | in spec | — |
| S-25 | MINOR | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criteria 1 and 6; model-registry.yaml `steps.*.routes` (no name field); scripts/stage2.py:2273, 3994, 13513-13517, 15225-15229, 15660-15664; scripts/time_records.py:40 | Registry routes have no name, but the runner's route labels do work. They appear as `route <label>` in audit lines, which `SPEC_AUDIT_LINE` (`[a-z0-9-]+`), time_records.py and run_report.py parse. The label `stage-1` also writes the `## Runner route` block into plan.md, and repair's Sonnet fallback carries that label today. The spec does not say how a declared route gets its label, or what criterion 6's notice uses to identify the refused route. Draft's two Codex routes differ only in position and `on`. A label built from endpoint and model makes them indistinguishable. A position label changes the labels in existing records, and it leaves open whether repair's Sonnet fallback keeps its plan block. | Opus | in spec | — |
| S-26 | MINOR | SPEC | spec-review-3 | plans/changes/model-registry-routes/spec.md criterion 17; Open decisions S-13 and S-14; decisions.md slice round 2 S-14 ("`limit` and `refused` are never declared") | Criterion 17 requires rejecting unknown events, but the spec gives no rule for odd declarations of known ones. Open cases: (1) a route after the first with neither `on` nor `when`, such as a route added after the conversion; (2) `on` on the first route; (3) `on: []`; (4) `on` that lists `limit` or `refused`. For case 1 there are three choices. Refusing it stops that step at read time. Reading it as the four ordinary events runs it on any failure. Reading it as empty runs it only after a limit or a refusal. The validator this slice owns has to pick one, and no criterion goes red whichever it picks. | Opus | in spec | — |

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1519 files, 7146 commits, 12 rules.

Stage-2 call, 2026-12-09: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1519 files, 7153 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/model-registry-routes/plan.md` +1 -1
> - `scripts/ci_gates.py` +4 -0
> - `scripts/model_registry.py` +32 -3
> - `scripts/stage2_routes.py` +92 -0
> - `tests/test_model_registry_routes.py` +109 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_model_registry_routes.py::test_all_call_paths_use_declared_settings` (not yet written)
> `tests/test_model_registry_routes.py::test_bounded_and_spike_explore_use_haiku` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_draft_and_review_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_implement_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_repair_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_cost_filled_member_failure_replacement` (not yet written)
> `tests/test_model_registry_routes.py::test_draft_final_fallback` (not yet written)
> `tests/test_model_registry_routes.py::test_each_dispatch_checks_admission_and_leaks` (not yet written)
> `tests/test_model_registry_routes.py::test_fallback_notice_uses_event_description` (not yet written)
> `tests/test_model_registry_routes.py::test_fallback_order_and_trigger` (not yet written)
> `tests/test_model_registry_routes.py::test_matching_failure_skips_endpoint` (not yet written)
> `tests/test_model_registry_routes.py::test_refused_route_notice_and_fallback` (not yet written)
> `tests/test_model_registry_routes.py::test_research_trio_layout_uses_registry` (not yet written)
> `tests/test_model_registry_routes.py::test_reviewer_timeout_bounds_call_and_round` (not yet written)
> `tests/test_model_registry_routes.py::test_role_constraint_refusal_names_check` (not yet written)
> `tests/test_model_registry_routes.py::test_seat_override_admission` (not yet written)
> `tests/test_model_registry_routes.py::test_seat_override_is_recorded_and_run_scoped` (not yet written)
> `tests/test_model_registry_routes.py::test_spec_review_qualification_preserves_historical_models` (not yet written)
> `tests/test_model_registry_routes.py::test_spec_review_records_declared_model` (not yet written)
> `tests/test_model_registry_routes.py::test_unmatched_failure_retains_retry` (not yet written)
> `tests/test_model_registry_routes.py::test_work_route_order` (not yet written)
> ```

Stage-2 call, 2026-12-09: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1521 files, 7153 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_model_registry_routes.py::test_all_call_paths_use_declared_settings` (not yet written)
> `tests/test_model_registry_routes.py::test_bounded_and_spike_explore_use_haiku` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_draft_and_review_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_implement_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_repair_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_cost_filled_member_failure_replacement` (not yet written)
> `tests/test_model_registry_routes.py::test_draft_final_fallback` (not yet written)
> `tests/test_model_registry_routes.py::test_each_dispatch_checks_admission_and_leaks` (not yet written)
> `tests/test_model_registry_routes.py::test_fallback_notice_uses_event_description` (not yet written)
> `tests/test_model_registry_routes.py::test_fallback_order_and_trigger` (not yet written)
> `tests/test_model_registry_routes.py::test_matching_failure_skips_endpoint` (not yet written)
> `tests/test_model_registry_routes.py::test_refused_route_notice_and_fallback` (not yet written)
> `tests/test_model_registry_routes.py::test_research_trio_layout_uses_registry` (not yet written)
> `tests/test_model_registry_routes.py::test_reviewer_timeout_bounds_call_and_round` (not yet written)
> `tests/test_model_registry_routes.py::test_role_constraint_refusal_names_check` (not yet written)
> `tests/test_model_registry_routes.py::test_seat_override_admission` (not yet written)
> `tests/test_model_registry_routes.py::test_seat_override_is_recorded_and_run_scoped` (not yet written)
> `tests/test_model_registry_routes.py::test_spec_review_qualification_preserves_historical_models` (not yet written)
> `tests/test_model_registry_routes.py::test_spec_review_records_declared_model` (not yet written)
> `tests/test_model_registry_routes.py::test_unmatched_failure_retains_retry` (not yet written)
> `tests/test_model_registry_routes.py::test_work_route_order` (not yet written)
> ```

Stage-2 call, 2026-12-09: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1519 files, 7156 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/model-registry-routes/plan.md` +1 -1
> - `scripts/ci_gates.py` +4 -0
> - `scripts/model_registry.py` +32 -6
> - `scripts/stage2_routes.py` +82 -0
> - `tests/test_model_registry_routes.py` +114 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_model_registry_routes.py::test_all_call_paths_use_declared_settings` (not yet written)
> `tests/test_model_registry_routes.py::test_bounded_and_spike_explore_use_haiku` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_draft_and_review_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_implement_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_repair_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_cost_filled_member_failure_replacement` (not yet written)
> `tests/test_model_registry_routes.py::test_draft_final_fallback` (not yet written)
> `tests/test_model_registry_routes.py::test_each_dispatch_checks_admission_and_leaks` (not yet written)
> `tests/test_model_registry_routes.py::test_fallback_notice_uses_event_description` (not yet written)
> `tests/test_model_registry_routes.py::test_fallback_order_and_trigger` (not yet written)
> `tests/test_model_registry_routes.py::test_matching_failure_skips_endpoint` (not yet written)
> `tests/test_model_registry_routes.py::test_refused_route_notice_and_fallback` (not yet written)
> `tests/test_model_registry_routes.py::test_research_trio_layout_uses_registry` (not yet written)
> `tests/test_model_registry_routes.py::test_reviewer_timeout_bounds_call_and_round` (not yet written)
> `tests/test_model_registry_routes.py::test_role_constraint_refusal_names_check` (not yet written)
> `tests/test_model_registry_routes.py::test_seat_override_admission` (not yet written)
> `tests/test_model_registry_routes.py::test_seat_override_is_recorded_and_run_scoped` (not yet written)
> `tests/test_model_registry_routes.py::test_spec_review_qualification_preserves_historical_models` (not yet written)
> `tests/test_model_registry_routes.py::test_spec_review_records_declared_model` (not yet written)
> `tests/test_model_registry_routes.py::test_unmatched_failure_retains_retry` (not yet written)
> `tests/test_model_registry_routes.py::test_work_route_order` (not yet written)
> ```

Stage-2 call, 2026-12-09: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1521 files, 7156 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_model_registry_routes.py::test_all_call_paths_use_declared_settings` (not yet written)
> `tests/test_model_registry_routes.py::test_bounded_and_spike_explore_use_haiku` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_draft_and_review_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_implement_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_codex_repair_effort` (not yet written)
> `tests/test_model_registry_routes.py::test_cost_filled_member_failure_replacement` (not yet written)
> `tests/test_model_registry_routes.py::test_draft_final_fallback` (not yet written)
> `tests/test_model_registry_routes.py::test_each_dispatch_checks_admission_and_leaks` (not yet written)
> `tests/test_model_registry_routes.py::test_fallback_notice_uses_event_description` (not yet written)
> `tests/test_model_registry_routes.py::test_fallback_order_and_trigger` (not yet written)
> `tests/test_model_registry_routes.py::test_matching_failure_skips_endpoint` (not yet written)
> `tests/test_model_registry_routes.py::test_refused_route_notice_and_fallback` (not yet written)
> `tests/test_model_registry_routes.py::test_research_trio_layout_uses_registry` (not yet written)
> `tests/test_model_registry_routes.py::test_reviewer_timeout_bounds_call_and_round` (not yet written)
> `tests/test_model_registry_routes.py::test_role_constraint_refusal_names_check` (not yet written)
> `tests/test_model_registry_routes.py::test_seat_override_admission` (not yet written)
> `tests/test_model_registry_routes.py::test_seat_override_is_recorded_and_run_scoped` (not yet written)
> `tests/test_model_registry_routes.py::test_spec_review_qualification_preserves_historical_models` (not yet written)
> `tests/test_model_registry_routes.py::test_spec_review_records_declared_model` (not yet written)
> `tests/test_model_registry_routes.py::test_unmatched_failure_retains_retry` (not yet written)
> `tests/test_model_registry_routes.py::test_work_route_order` (not yet written)
> ```

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1519 files, 7181 commits, 12 rules.

Stage-2 call, 2026-12-09: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1519 files, 7187 commits, 12 rules.

Stage-2 call, 2026-12-09: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1519 files, 7191 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-09

Spec fingerprint: sha256:714ffeeb2938f31dfb15839156a88da80c2840b71d9f09e44bc9bbeafcace1ea

Spec review commit: 9520382e331378e9b9d5ffde9026b30b9bef232e

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-27 | [AMBIGUITY] | SPEC | spec-review-4 | plans/changes/model-registry-routes/spec.md criteria 7 and 8; closing paragraph of Open decisions ("`stop` ends the step"); scripts/stage2.py `draft` (moved-HEAD raise after the call error is captured) | Criterion 8 makes moved HEAD, a rolled-back checkpoint and an exposed credential `stop` only inside its branch "a route-list failure matches no declared usage-limit or unreachable pattern". Criterion 7 says that a non-zero exit matching a pattern sends the step to the next route on another endpoint. The spec does not say which rule wins when one call does both. Reading A: the pattern match decides first. A Codex draft call that commits and exits 1 with matching stderr becomes `limit`, and Sonnet runs on the moved HEAD. The same holds for a matching call whose output carried the credential. Reading B: stop outcomes are checked first, and the step ends as it does today. Planted case: openai-codex has a pattern, and a draft call moves HEAD and exits 1 with matching stderr. Under A the same run refutes criterion 8 ("a terminal stop dispatches a later route"). Under B it refutes criterion 7 ("stops despite a next route on another endpoint"). Whichever reading is built, one criterion goes red. | Opus | in spec | — |
| S-28 | [AMBIGUITY] | SPEC | spec-review-4 | plans/changes/model-registry-routes/spec.md paragraph after criterion 23 (`label`); Non-goals first bullet; Open decisions [DETAIL] S-13; scripts/model_registry.py `ROUTE_OPTIONAL`, `_keys` | The reader refuses any route key outside `ROUTE_REQUIRED` and `ROUTE_OPTIONAL` ("has an unknown key"), and `ROUTE_OPTIONAL` holds only `when` and `retry_pause_seconds`. The spec also lets a route carry a step-unique lower-case `label`. Yet the first non-goal and the [DETAIL] S-13 line allow reader changes only for `on` and trio `count`. The reader's refusal list in the same paragraph names no label rule. Reading A: the reader gains `label` and refuses duplicates and bad characters. That is a reader change the non-goal and S-13 exclude. Reading B: the reader is not extended for `label`. A held edit that gives the shipped routes their labels (`codex`, `codex-repair`, `stage-1`) then makes the registry unreadable for every verb. If the key is merely let through, a duplicate or upper-case label is accepted, and criterion 6's "route label is ambiguous" can occur in the shipped file without any reader refusal. | Opus | in spec | — |
| S-29 | [AMBIGUITY] | SPEC | spec-review-4 | plans/changes/model-registry-routes/spec.md criteria 13 and 19; scripts/stage2_availability.py `chosen_seats`; model-endpoints.yaml `research_swarm.repository_seats` | Today `--seats repository=a,b` must name exactly as many models as the trio has Go seats, and fills them in order; the pinned `claude-code-plan` Haiku seat cannot be named. Criterion 13 makes the pinned seat replaceable, but the spec does not say how one `--seats` value reaches it. Reading A: a trio's list always names all `count` seats and replaces the whole trio. Today's two-model form is then refused, and nobody can override only the open seats while keeping Haiku. Reading B: a list as long as the open seats keeps its present meaning and the pinned seat stays. Only a full-length list replaces the pinned seat too, and which model lands on it depends on a seat order (preferred first, or last as in today's layout) that the spec does not give. Planted case: `--seats repository=x,y` with `count: 3` and one preferred seat. A refuses it; B runs Haiku, x and y. The record form `seats override: <role>=<model>` does not say either whether `<role>` is the trio or a numbered seat. Three `repository=…` entries cannot show which seat was the pinned one, so criterion 13's identity-line check cannot tell a replaced pinned seat from a replaced open one. | Opus | in spec | — |
| S-30 | MAJOR | SPEC | spec-review-4 | plans/changes/model-registry-routes/spec.md criterion 14; scripts/stage2_availability.py `chosen_seats` (every chosen model written as `endpoint: GO`) | Criterion 14 accepts a model declared on several endpoints only when "an endpoint [is] named", and lets a seat be replaced by a model on its "declaring endpoint", which need not be opencode-go. The spec gives no command-line form for naming an endpoint in a `--seats` value. Today's form `TRIO=model,model` has no endpoint part, and every chosen model is taken as an opencode-go model. The implementer has to invent the syntax and how it is parsed. Until then the refutation case "declared on multiple endpoints without an endpoint named, is accepted" has no defined input. Nor does replacing the pinned Haiku seat with a model on `claude-code-plan`. | Opus | in spec | — |
| S-31 | [AMBIGUITY] | SPEC | spec-review-4 | plans/changes/model-registry-routes/spec.md criteria 21 and 22; Open decisions [DETAIL] S-17; scripts/stage2.py `SpecReviewBlock.audit_matches` | Criterion 22's refutation names three things that must agree: "its recorded model, heading id and audit-line model". Criterion 21 says only that a new block "records the model" and that its heading shows the id; it does not name a line, key or position for the record. Reading A: the heading id is the record, and no new field is written. New blocks are told from legacy ones only by heading form (a model id against `Opus 5.5`). The case "recorded model disagrees with heading id" then cannot occur, so that part of the refutation is empty. A legacy `fallback <id>` heading also already looks like a recorded block. Reading B: a separate record line is written, in a form the implementer invents. A block with a model-id heading, a matching audit line and no such line is then either checked as legacy or refused, and the spec does not say which. Planted case: `## Phase 2a — claude-opus-5-5, <day>` with a matching audit line and no extra record. A admits it; B with refusal does not. | Opus | in spec | — |

Stage-2 call, 2026-12-09: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1519 files, 7194 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/model-registry-routes/plan.md` +23 -23
> - `scripts/model_registry.py` +83 -6
> - `scripts/stage2.py` +376 -174
> - `scripts/stage2_availability.py` +180 -30
> - `scripts/stage2_research_run.py` +19 -6
> - `scripts/stage2_routes.py` +228 -0
> - `tests/conftest.py` +59 -0
> - `tests/test_model_registry_admission.py` +7 -113
> - `tests/test_model_registry_routes.py` +678 -0
> - `tests/test_stage2.py` +14 -11
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/model_registry.py`, `scripts/stage2.py`, `scripts/stage2_availability.py`, `tests/test_model_registry_routes.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/stage2.py:5203:9: B007 Loop control variable `attempt` not used within loop body
>      |
> 5201 |     failure: CallFailed | None = None
> 5202 |     refusal: Refused | None = None
> 5203 |     for attempt, declared in walk:
>      |         ^^^^^^^ B007
> 5204 |         endpoint = declared.triple
> 5205 |         first_route = walk.index == 0
>      |
>      = help: Rename unused `attempt` to `_attempt`
>
> scripts/stage2_availability.py:62:18: ARG001 Unused function argument: `runner`
>    |
> 62 | def probe_limits(runner, root: Path, free: bool = False) -> tuple[int, int]:
>    |                  ^^^^^^ ARG001
> 63 |     """A probe's first limit, and the one longer retry a timed-out probe gets (R-7 of the review-swarm review).
>    |
>
> tests/test_model_registry_routes.py:82:25: ARG001 Unused function argument: `root`
>    |
> 80 |     seen: list[list[str]] = []
> 81 |
> 82 |     def launch(command, root, env, secret=None, **_more):
>    |                         ^^^^ ARG001
> 83 |         seen.append(list(command))
> 84 |         Path(command[command.index("-o") + 1]).write_text("answer", encoding="utf-8")
>    |
>
> tests/test_model_registry_routes.py:82:31: ARG001 Unused function argument: `env`
>    |
> 80 |     seen: list[list[str]] = []
> 81 |
> 82 |     def launch(command, root, env, secret=None, **_more):
>    |                               ^^^ ARG001
> 83 |         seen.append(list(command))
> 84 |         Path(command[command.index("-o") + 1]).write_text("answer", encoding="utf-8")
>    |
>
> tests/test_model_registry_routes.py:82:36: ARG001 Unused function argument: `secret`
>    |
> 80 |     seen: list[list[str]] = []
> 81 |
> 82 |     def launch(command, root, env, secret=None, **_more):
>    |                                    ^^^^^^ ARG001
> 83 |         seen.append(list(command))
> 84 |         Path(command[command.index("-o") + 1]).write_text("answer", encoding="utf-8")
>    |
>
> tests/test_model_registry_routes.py:216:99: ARG005 Unused lambda argument: `d`
>     |
> 214 |     second(data).update(on=["check_failed"])
> 215 |     del second(data)["label"]
> 216 |     root = plant(tmp_path / "valid" if (tmp_path / "valid").mkdir() is None else tmp_path, lambda d: None)
>     |                                                                                                   ^ ARG005
> 217 |     (root / "model-registry.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
> 218 |     loaded = model_registry.load(root).routes("draft")
>     |
>
> tests/test_model_registry_routes.py:266:99: ARG005 Unused lambda argument: `d`
>     |
> 264 |     assert [effort_of(argv) for argv in seen] == ["high", "high"]
> 265 |     # Planted: another effort declared for each verb is the effort dispatched.
> 266 |     root = plant(tmp_path / "planted" if not (tmp_path / "planted").mkdir() else tmp_path, lambda d: None)
>     |                                                                                                   ^ ARG005
> 267 |
> 268 |     def change(data: dict) -> None:
>     |
>
> tests/test_model_registry_routes.py:321:99: ARG005 Unused lambda argument: `d`
>     |
> 321 | def failing_draft(world: World, monkeypatch: pytest.MonkeyPatch, codex: list[dict], change=lambda d: None) -> None:
>     |                                                                                                   ^ ARG005
> 322 |     """A draft whose Codex calls follow `codex`, then a Sonnet attempt; every document check stays red."""
> 323 |     plant(world.root, change)
>     |
>
> Found 8 errors.
> No fixes available (1 hidden fix can be enabled with the `--unsafe-fixes` option).
> ```

Stage-2 call, 2026-12-09: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1521 files, 7195 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/stage2.py:5203:9: B007 Loop control variable `attempt` not used within loop body
>      |
> 5201 |     failure: CallFailed | None = None
> 5202 |     refusal: Refused | None = None
> 5203 |     for attempt, declared in walk:
>      |         ^^^^^^^ B007
> 5204 |         endpoint = declared.triple
> 5205 |         first_route = walk.index == 0
>      |
>      = help: Rename unused `attempt` to `_attempt`
>
> scripts/stage2_availability.py:62:18: ARG001 Unused function argument: `runner`
>    |
> 62 | def probe_limits(runner, root: Path, free: bool = False) -> tuple[int, int]:
>    |                  ^^^^^^ ARG001
> 63 |     """A probe's first limit, and the one longer retry a timed-out probe gets (R-7 of the review-swarm review).
>    |
>
> tests/test_model_registry_routes.py:82:25: ARG001 Unused function argument: `root`
>    |
> 80 |     seen: list[list[str]] = []
> 81 |
> 82 |     def launch(command, root, env, secret=None, **_more):
>    |                         ^^^^ ARG001
> 83 |         seen.append(list(command))
> 84 |         Path(command[command.index("-o") + 1]).write_text("answer", encoding="utf-8")
>    |
>
> tests/test_model_registry_routes.py:82:31: ARG001 Unused function argument: `env`
>    |
> 80 |     seen: list[list[str]] = []
> 81 |
> 82 |     def launch(command, root, env, secret=None, **_more):
>    |                               ^^^ ARG001
> 83 |         seen.append(list(command))
> 84 |         Path(command[command.index("-o") + 1]).write_text("answer", encoding="utf-8")
>    |
>
> tests/test_model_registry_routes.py:82:36: ARG001 Unused function argument: `secret`
>    |
> 80 |     seen: list[list[str]] = []
> 81 |
> 82 |     def launch(command, root, env, secret=None, **_more):
>    |                                    ^^^^^^ ARG001
> 83 |         seen.append(list(command))
> 84 |         Path(command[command.index("-o") + 1]).write_text("answer", encoding="utf-8")
>    |
>
> tests/test_model_registry_routes.py:216:99: ARG005 Unused lambda argument: `d`
>     |
> 214 |     second(data).update(on=["check_failed"])
> 215 |     del second(data)["label"]
> 216 |     root = plant(tmp_path / "valid" if (tmp_path / "valid").mkdir() is None else tmp_path, lambda d: None)
>     |                                                                                                   ^ ARG005
> 217 |     (root / "model-registry.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
> 218 |     loaded = model_registry.load(root).routes("draft")
>     |
>
> tests/test_model_registry_routes.py:266:99: ARG005 Unused lambda argument: `d`
>     |
> 264 |     assert [effort_of(argv) for argv in seen] == ["high", "high"]
> 265 |     # Planted: another effort declared for each verb is the effort dispatched.
> 266 |     root = plant(tmp_path / "planted" if not (tmp_path / "planted").mkdir() else tmp_path, lambda d: None)
>     |                                                                                                   ^ ARG005
> 267 |
> 268 |     def change(data: dict) -> None:
>     |
>
> tests/test_model_registry_routes.py:321:99: ARG005 Unused lambda argument: `d`
>     |
> 321 | def failing_draft(world: World, monkeypatch: pytest.MonkeyPatch, codex: list[dict], change=lambda d: None) -> None:
>     |                                                                                                   ^ ARG005
> 322 |     """A draft whose Codex calls follow `codex`, then a Sonnet attempt; every document check stays red."""
> 323 |     plant(world.root, change)
>     |
>
> Found 8 errors.
> No fixes available (1 hidden fix can be enabled with the `--unsafe-fixes` option).
> ```

Stage-2 call, 2026-12-09: implement · attempt 1 · route route-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1521 files, 7205 commits, 12 rules.

> Attempt 1 (route-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/model-registry-routes/plan.md` +23 -23
> - `tests/test_model_registry_routes.py` +18 -7
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .............F........                                                   [100%]
> =================================== FAILURES ===================================
> ____________________________ test_work_route_order _____________________________
> [gw5] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_work_route_order() -> None:
>         implement = stage2.declared_routes(REPO_ROOT, "implement")
>         assert [item.endpoint for item in implement] == [CLAUDE, CODEX]
>         repair = stage2.declared_routes(REPO_ROOT, "repair")
>         assert [item.endpoint for item in repair] == [CODEX, CODEX, CLAUDE]
>         quiet = [lambda _text: None]
>         walk = stage2_routes.RouteWalk(implement, announce=quiet[0])
>         assert labels(walk, ["check_failed", "check_failed"]) == [item.label for item in implement]
>         walk = stage2_routes.RouteWalk(repair, announce=quiet[0])
>         assert labels(walk, ["check_failed"] * 3) == [item.label for item in repair]
>         # A failed call is no post-run check: implement stops instead of falling to Codex.
>         walk = stage2_routes.RouteWalk(implement, announce=quiet[0])
> >       assert labels(walk, ["call_failed"]) == [implement[0].label]
> E       AssertionError: assert ['route-1', 'route-2'] == ['route-1']
> E         
> E         Left contains one more item: 'route-2'
> E         Use -v to get more diff
>
> tests/test_model_registry_routes.py:267: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_model_registry_routes.py::test_work_route_order - Assertion...
> 1 failed, 21 passed in 22.41s
> ```

Stage-2 call, 2026-12-09: implement · attempt 2 · route route-2 · endpoint openai-codex · model gpt-6.1-terra · reason the previous attempt's post-run check failed · leak check clean over 1521 files, 7206 commits, 12 rules.

> Attempt 2 (route-2) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/model-registry-routes/plan.md` +23 -23
> - `tests/test_model_registry_routes.py` +5 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_model_registry_routes.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1; a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: gate `criterion-ledger` (block) exited 1
> plans/changes/model-registry-admission/plan.md:75: criterion 20: "test_registry_values_match_active_runner_with_declared_exceptions" is not defined in tests/test_model_registry_admission.py — write the test or change the entry
>
> Standard error, last lines:
> criterion-ledger: 1 findings in 1 plan
> ```

Stage-2 call, 2026-12-09: implement · attempt 1 · route route-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1521 files, 7208 commits, 12 rules.

> Attempt 1 (route-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> ```

Stage-2 call, 2026-12-09: implement · attempt 2 · route route-2 · endpoint openai-codex · model gpt-6.1-terra · reason the previous attempt's post-run check failed · leak check clean over 1521 files, 7209 commits, 12 rules.

> Attempt 2 (route-2) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> ```

Stage-2 call, 2026-12-09: implement · attempt 1 · route route-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1521 files, 7218 commits, 12 rules.

> Attempt 1 (route-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> ```

Stage-2 call, 2026-12-09: implement · attempt 2 · route route-2 · endpoint openai-codex · model gpt-6.1-terra · reason the previous attempt's post-run check failed · leak check clean over 1521 files, 7218 commits, 12 rules.

> Attempt 2 (route-2) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> ```

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1521 files, 7221 commits, 12 rules.

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1521 files, 7222 commits, 12 rules.

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1521 files, 7223 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-09

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L1-7 — `prompts/02-spec.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L1-7 in the loop record `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/model-registry-routes@f8ca8311/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-09: repair · attempt 1 · route route-1 · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7234 commits, 12 rules.

> Attempt 1 (route-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/ci_gates.py` +4 -0
> - `scripts/stage2.py` +1 -3
> - `scripts/stage2_routes.py` +0 -5
> - `tests/test_model_registry_routes.py` +20 -1
> - `tests/test_stage2.py` +7 -7
> - `tests/test_stage2_fail_fast.py` +3 -3
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/ci_gates.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 2102 lines of this gate left out …]
> INFO  (1):
>   - leak check clean: 36 files, 5 commits, 1 rules, 1 prompt texts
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
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=57628) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29288: DeprecationWarning: This process (pid=57583) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_atomic_test_log.py::test_runtime_check_fails_a_test_that_swallows_the_refusal
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[0-False]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[0-True]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[2-False]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[2-True]
> FAILED tests/test_kit.py::test_every_tracked_file_has_a_role - AssertionError...
> FAILED tests/test_kit.py::test_the_role_check_goes_red_when_a_rule_is_removed
> FAILED tests/test_stage2.py::test_two_failed_codex_repairs_fall_back_to_sonnet
> FAILED tests/test_pi_contract.py::test_both_preparation_contracts_detect_planted_faults[research bypasses the shared selection-the research preparation refused the shipped Go catalog-refused: beam-free is a paid model; the free class does not admit it]
> FAILED tests/test_stage2.py::test_each_repair_attempt_leaves_an_audit_line_the_count_reads
> FAILED tests/test_stage2.py::test_a_review_whose_bytes_change_mid_call_writes_no_block
> FAILED tests/test_stage2.py::test_work_verbs_skip_escaped_scan_parent[draft-True]
> FAILED tests/test_stage2.py::test_a_draft_call_that_moves_head_stops_the_run
> FAILED tests/test_stage2.py::test_an_excluded_paid_model_leaves_the_ladder_and_is_named
> FAILED tests/test_stage2.py::test_repair_retry_uses_fresh_codex_with_diagnostics
> FAILED tests/test_stage2.py::test_two_failed_codex_attempts_fall_back_to_glm_5_3
> FAILED tests/test_stage2.py::test_three_failed_draft_attempts_exit_1_without_a_commit
> FAILED tests/test_stage2.py::test_a_missing_glm_key_refuses_the_glm_draft_attempt
> FAILED tests/test_stage2.py::test_a_glm_draft_that_writes_the_key_is_refused_without_a_commit
> FAILED tests/test_stage2.py::test_a_failed_glm_draft_call_that_writes_the_key_is_refused
> FAILED tests/test_stage2.py::test_a_glm_draft_that_writes_the_key_and_moves_head_still_refuses
> FAILED tests/test_stage2.py::test_a_glm_draft_that_commits_the_key_is_refused
> FAILED tests/test_stage2_fail_fast.py::test_draft_keeps_existing_scan_recording
> FAILED tests/test_stage2_free.py::test_paid_admission_reason_wins_over_declaration_exclusion[research]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[draft-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[draft-medium-high-xhigh]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[repair-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[repair-medium-high-xhigh]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[review-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[review-medium-high-xhigh]
> FAILED tests/test_stage2_runs.py::test_a_declaration_of_the_wrong_shape_is_reported_not_raised[- a\n- b\n]
> FAILED tests/test_stage2_zai_terms.py::test_draft_over_zai_warns_within_seven_days
> FAILED tests/test_stage2_zai_terms.py::test_expired_zai_terms_refuse_the_draft_fallback_before_its_call
> 33 failed, 8609 passed, 17 skipped, 6 warnings in 1299.50s (0:21:39)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 97560 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-1-20261209T144737023758Z-5321dc16.md
> ````

Stage-2 call, 2026-12-09: repair · attempt 2 · route route-2 · endpoint openai-codex · model gpt-6.1-terra · reason the previous attempt's post-run check failed · leak check clean over 1521 files, 7237 commits, 12 rules.

> Attempt 2 (route-2) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>
> tests/test_stage2.py:15683: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 35 files, 4 commits, 1 rules, 1 prompt texts
> stage2: route codex-repair runs because the previous attempt's post-run check failed.
> INFO  (1):
>   - leak check clean: 37 files, 4 commits, 1 rules, 1 prompt texts
> stage2: route stage-1 runs because the previous attempt's post-run check failed.
> INFO  (1):
>   - leak check clean: 37 files, 4 commits, 1 rules, 1 prompt texts
> repair: the attempt's protected answer is saved at /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6162/popen-gw0/test_two_failed_codex_repairs_0/repo/.git/stage2/attempts/demo/attempt-3-20261209T151815436585Z-415020cb.md
> repair: verified and committed · route stage-1 · attempt 3
> ----------------------------- Captured stderr call -----------------------------
> preflight: repair · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> ___ test_a_declaration_of_the_wrong_shape_is_reported_not_raised[- a\n- b\n] ___
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6162/popen-gw0/test_a_declaration_of_the_wron0')
> capsys = <_pytest.capture.CaptureFixture object at 0x10a8bd370>
> declaration = '- a\n- b\n'
>
>     @pytest.mark.parametrize("declaration", ["endpunkte: 42\n", "- a\n- b\n"])
>     def test_a_declaration_of_the_wrong_shape_is_reported_not_raised(tmp_path: Path, capsys, declaration: str) -> None:
>         """Fault: `declaration_problem` raising TypeError or AttributeError out of the counter (phase 6, F-4)."""
>         make_repo(tmp_path, {"plans/changes/run": {"findings.md": SIMPLE}}, endpoints=declaration)
>         code, out, _ = run(tmp_path, "run", capsys=capsys)
>         assert code == 0
>         assert "0 of 3 foreign routes cleared" in out
> >       assert "has a shape the declaration check cannot read" in out
> E       AssertionError: assert 'has a shape the declaration check cannot read' in '| Change | Measured at | Loop rows: taken / rejected / undecided | Rows marked Broke a test: yes | Phase-6 rounds | P...-plan glm-5.3-flash — model-endpoints.yaml cannot be read\n- Tokens and cost per vendor: not recorded by the runner.\n'
>
> tests/test_stage2_runs.py:406: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_kit.py::test_the_role_check_goes_red_when_a_rule_is_removed
> FAILED tests/test_atomic_test_log.py::test_runtime_check_fails_a_test_that_swallows_the_refusal
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[0-False]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[0-True]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[2-False]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[2-True]
> FAILED tests/test_kit.py::test_every_tracked_file_has_a_role - AssertionError...
> FAILED tests/test_stage2.py::test_a_draft_call_that_moves_head_stops_the_run
> FAILED tests/test_stage2.py::test_a_failed_glm_draft_call_that_writes_the_key_is_refused
> FAILED tests/test_stage2.py::test_a_glm_draft_that_writes_the_key_is_refused_without_a_commit
> FAILED tests/test_stage2.py::test_a_glm_draft_that_commits_the_key_is_refused
> FAILED tests/test_stage2.py::test_a_missing_glm_key_refuses_the_glm_draft_attempt
> FAILED tests/test_stage2.py::test_a_glm_draft_that_writes_the_key_and_moves_head_still_refuses
> FAILED tests/test_stage2.py::test_each_repair_attempt_leaves_an_audit_line_the_count_reads
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[draft-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_repair_retry_uses_fresh_codex_with_diagnostics
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[draft-medium-high-xhigh]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[review-low-xhigh-medium]
> FAILED tests/test_pi_contract.py::test_both_preparation_contracts_detect_planted_faults[research bypasses the shared selection-the research preparation refused the shipped Go catalog-refused: beam-free is a paid model; the free class does not admit it]
> FAILED tests/test_stage2.py::test_two_failed_codex_attempts_fall_back_to_glm_5_3
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[repair-medium-high-xhigh]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[repair-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_work_verbs_skip_escaped_scan_parent[draft-True]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[review-medium-high-xhigh]
> FAILED tests/test_stage2.py::test_three_failed_draft_attempts_exit_1_without_a_commit
> FAILED tests/test_stage2_free.py::test_paid_admission_reason_wins_over_declaration_exclusion[research]
> FAILED tests/test_stage2_zai_terms.py::test_expired_zai_terms_refuse_the_draft_fallback_before_its_call
> FAILED tests/test_stage2.py::test_a_review_whose_bytes_change_mid_call_writes_no_block
> FAILED tests/test_stage2_zai_terms.py::test_draft_over_zai_warns_within_seven_days
> FAILED tests/test_stage2_fail_fast.py::test_draft_keeps_existing_scan_recording
> FAILED tests/test_stage2.py::test_an_excluded_paid_model_leaves_the_ladder_and_is_named
> FAILED tests/test_stage2.py::test_two_failed_codex_repairs_fall_back_to_sonnet
> FAILED tests/test_stage2_runs.py::test_a_declaration_of_the_wrong_shape_is_reported_not_raised[- a\n- b\n]
> 33 failed, 47 passed in 44.07s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-2-20261209T144737023758Z-5321dc16.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 3 · route route-3 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason the previous attempt's post-run check failed · leak check clean over 1521 files, 7237 commits, 12 rules.

> Attempt 3 (route-3) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/model_registry.py` +25 -1
> - `scripts/stage2.py` +252 -102
> - `scripts/stage2_availability.py` +26 -11
> - `scripts/stage2_research_run.py` +26 -9
> - `scripts/stage2_swarm.py` +7 -1
> - `tests/test_model_endpoints.py` +3 -2
> - `tests/test_model_registry_routes.py` +224 -0
> - `tests/test_stage2.py` +5 -37
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `scripts/stage2.py`, `scripts/stage2_availability.py`, `tests/test_model_registry_routes.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>
> tests/test_stage2_zai_terms.py:176: AssertionError
> _______ test_expired_zai_terms_refuse_the_draft_fallback_before_its_call _______
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6171/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x108ad6510>
> capsys = <_pytest.capture.CaptureFixture object at 0x10872eea0>
>
>     def test_expired_zai_terms_refuse_the_draft_fallback_before_its_call(
>         world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
>     ) -> None:
>         """Phase 6, F6-1: `draft` preflights Codex only; the glm-5.4 attempt is refused at its own call check."""
>         draft_world(world)
>         set_zai_terms(world, "glm-5.4", valid_until="2026-12-08")
>         git(world.root, "commit", "--quiet", "-am", "the subscription's end")  # a draft refuses a dirty tree
>         on(monkeypatch, "2026-12-09")
>         red = red_verify(OTHER_RED)["stdout"]
>         world.script(
>             codex=[codex_ok("T1", "drafted", plant={"plans/changes/demo/plan.md": PLAN_CARD}), codex_ok("T2", "again")],
>             claude=[{"stdout": "must not run"}],
>         )
>         gate_red_then_green(LocalCommands(monkeypatch), red, reds=2)
>         assert world.run("draft") != 0
>         assert len(world.calls("codex")) == 2, "the refusal must come at the GLM attempt, after both Codex attempts"
> >       assert world.calls("claude") == [], "a Z.ai draft call started on an expired subscription"
> E       AssertionError: a Z.ai draft call started on an expired subscription
> E       assert [{'agent_list...': None, ...}] == []
> E         
> E         Left contains one more item: {'agent_listing': None, 'agent_settings': None, 'argv': ['-p', 'Run the phase for demo exactly as the appended instruc...yzwyfjptgm40000gn/T/stage2-aqsmsvqc/work-prompt.md', '--model', 'claude-sonnet-5-5', ...], 'config_listing': None, ...}
> E         Use -v to get more diff
>
> tests/test_stage2_zai_terms.py:223: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 34 files, 5 commits, 1 rules, 1 prompt texts
> stage2: route codex-repair runs because the previous attempt's post-run check failed.
> INFO  (1):
>   - leak check clean: 36 files, 5 commits, 1 rules, 1 prompt texts
> stage2: route sonnet runs because the previous attempt's post-run check failed.
> INFO  (1):
>   - leak check clean: 36 files, 5 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> preflight: draft · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> failed: the draft failed after the allowed attempts; why each attempt failed and the files each changed: plans/changes/demo/findings.md
> =========================== short test summary info ============================
> FAILED tests/test_atomic_test_log.py::test_runtime_check_fails_a_test_that_swallows_the_refusal
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[2-True]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[0-False]
> FAILED tests/test_kit.py::test_every_tracked_file_has_a_role - AssertionError...
> FAILED tests/test_kit.py::test_the_role_check_goes_red_when_a_rule_is_removed
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[0-True]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[2-False]
> FAILED tests/test_stage2.py::test_a_failed_glm_draft_call_that_writes_the_key_is_refused
> FAILED tests/test_stage2.py::test_a_glm_draft_that_writes_the_key_and_moves_head_still_refuses
> FAILED tests/test_stage2.py::test_a_missing_glm_key_refuses_the_glm_draft_attempt
> FAILED tests/test_stage2.py::test_an_excluded_paid_model_leaves_the_ladder_and_is_named
> FAILED tests/test_stage2.py::test_a_glm_draft_that_commits_the_key_is_refused
> FAILED tests/test_stage2.py::test_a_glm_draft_that_writes_the_key_is_refused_without_a_commit
> FAILED tests/test_stage2.py::test_repair_retry_uses_fresh_codex_with_diagnostics
> FAILED tests/test_stage2.py::test_each_repair_attempt_leaves_an_audit_line_the_count_reads
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[draft-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[draft-medium-high-xhigh]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[review-medium-high-xhigh]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[repair-medium-high-xhigh]
> FAILED tests/test_pi_contract.py::test_both_preparation_contracts_detect_planted_faults[research bypasses the shared selection-the research preparation refused the shipped Go catalog-refused: beam-free is a paid model; the free class does not admit it]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[review-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[repair-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_a_draft_call_that_moves_head_stops_the_run
> FAILED tests/test_stage2.py::test_three_failed_draft_attempts_exit_1_without_a_commit
> FAILED tests/test_stage2.py::test_two_failed_codex_attempts_fall_back_to_glm_5_3
> FAILED tests/test_stage2.py::test_work_verbs_skip_escaped_scan_parent[draft-True]
> FAILED tests/test_stage2.py::test_two_failed_codex_repairs_fall_back_to_sonnet
> FAILED tests/test_stage2.py::test_a_review_whose_bytes_change_mid_call_writes_no_block
> FAILED tests/test_stage2_free.py::test_paid_admission_reason_wins_over_declaration_exclusion[research]
> FAILED tests/test_stage2_runs.py::test_a_declaration_of_the_wrong_shape_is_reported_not_raised[- a\n- b\n]
> FAILED tests/test_stage2_fail_fast.py::test_draft_keeps_existing_scan_recording
> FAILED tests/test_stage2_zai_terms.py::test_draft_over_zai_warns_within_seven_days
> FAILED tests/test_stage2_zai_terms.py::test_expired_zai_terms_refuse_the_draft_fallback_before_its_call
> 33 failed, 63 passed in 55.48s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-3-20261209T144737023758Z-5321dc16.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 1 · route route-1 · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7243 commits, 12 rules.

> Attempt 1 (route-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-1-20261209T153534949079Z-1954349d.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 2 · route route-2 · endpoint openai-codex · model gpt-6.1-terra · reason the previous attempt's post-run check failed · leak check clean over 1521 files, 7244 commits, 12 rules.

> Attempt 2 (route-2) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-2-20261209T153534949079Z-1954349d.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 3 · route route-3 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason the previous attempt's post-run check failed · leak check clean over 1521 files, 7245 commits, 12 rules.

> Attempt 3 (route-3) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_model_endpoints.py` +1 -9
> - `tests/test_stage2.py` +11 -10
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 2384 lines of this gate left out …]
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
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=99736) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29267: DeprecationWarning: This process (pid=99841) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_atomic_test_log.py::test_runtime_check_fails_a_test_that_swallows_the_refusal
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[0-False]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[0-True]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[2-False]
> FAILED tests/test_atomic_test_log.py::test_runtime_check_keeps_every_access_until_session_finish[2-True]
> FAILED tests/test_kit.py::test_every_tracked_file_has_a_role - AssertionError...
> FAILED tests/test_kit.py::test_the_role_check_goes_red_when_a_rule_is_removed
> FAILED tests/test_model_registry_admission.py::test_registry_resolution_returns_declared_records_without_dispatch
> FAILED tests/test_pi_contract.py::test_both_preparation_contracts_detect_planted_faults[research bypasses the shared selection-the research preparation refused the shipped Go catalog-refused: beam-free is a paid model; the free class does not admit it]
> FAILED tests/test_stage2.py::test_a_review_whose_bytes_change_mid_call_writes_no_block
> FAILED tests/test_stage2.py::test_work_verbs_skip_escaped_scan_parent[draft-True]
> FAILED tests/test_stage2.py::test_a_draft_call_that_moves_head_stops_the_run
> FAILED tests/test_stage2.py::test_an_excluded_paid_model_leaves_the_ladder_and_is_named
> FAILED tests/test_stage2.py::test_two_failed_codex_attempts_fall_back_to_glm_5_3
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[draft-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[draft-medium-high-xhigh]
> FAILED tests/test_stage2.py::test_three_failed_draft_attempts_exit_1_without_a_commit
> FAILED tests/test_stage2.py::test_repair_retry_uses_fresh_codex_with_diagnostics
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[repair-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_a_missing_glm_key_refuses_the_glm_draft_attempt
> FAILED tests/test_stage2.py::test_a_glm_draft_that_writes_the_key_is_refused_without_a_commit
> FAILED tests/test_stage2.py::test_a_failed_glm_draft_call_that_writes_the_key_is_refused
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[repair-medium-high-xhigh]
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[review-low-xhigh-medium]
> FAILED tests/test_stage2.py::test_a_glm_draft_that_writes_the_key_and_moves_head_still_refuses
> FAILED tests/test_stage2.py::test_sol_effort_changes_propagate_without_other_edits[review-medium-high-xhigh]
> FAILED tests/test_stage2.py::test_a_glm_draft_that_commits_the_key_is_refused
> FAILED tests/test_stage2_fail_fast.py::test_draft_keeps_existing_scan_recording
> FAILED tests/test_stage2_free.py::test_paid_admission_reason_wins_over_declaration_exclusion[research]
> FAILED tests/test_stage2.py::test_two_failed_codex_repairs_fall_back_to_sonnet
> FAILED tests/test_stage2.py::test_each_repair_attempt_leaves_an_audit_line_the_count_reads
> FAILED tests/test_stage2_runs.py::test_a_declaration_of_the_wrong_shape_is_reported_not_raised[- a\n- b\n]
> FAILED tests/test_stage2_research_substitute.py::test_preparation_probes_spare_per_trio
> FAILED tests/test_stage2_zai_terms.py::test_draft_over_zai_warns_within_seven_days
> FAILED tests/test_stage2_zai_terms.py::test_expired_zai_terms_refuse_the_draft_fallback_before_its_call
> 35 failed, 8614 passed, 17 skipped, 6 warnings in 1457.41s (0:24:17)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 97657 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-3-20261209T153534949079Z-1954349d.md
> ````

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1521 files, 7303 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-1-20261209T215406548777Z-0c9bfcc6.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the previous attempt's post-run check failed · leak check clean over 1521 files, 7306 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-2-20261209T215406548777Z-0c9bfcc6.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason the previous attempt's post-run check failed · leak check clean over 1521 files, 7308 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-3-20261209T215406548777Z-0c9bfcc6.md
> ```

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1522 files, 7314 commits, 12 rules.

Stage-2 call, 2026-12-09: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1522 files, 7318 commits, 12 rules.

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7329 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +11 -4
> - `scripts/stage2_availability.py` +10 -4
> - `scripts/stage2_swarm.py` +3 -0
> - `tests/test_model_registry_routes.py` +55 -4
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [ruff-format] $ python3 -m ruff format --check scripts/ tests/
> Would reformat: tests/test_stage2.py
> 1 file would be reformatted, 189 files already formatted
> ── [ruff-format] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 98186 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-1-20261210T001811390679Z-8c2d3e5b.md
> ````

Stage-2 call, 2026-12-10: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the previous attempt's post-run check failed · leak check clean over 1522 files, 7329 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [ruff-format] $ python3 -m ruff format --check scripts/ tests/
> Would reformat: tests/test_stage2.py
> 1 file would be reformatted, 189 files already formatted
> ── [ruff-format] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 98232 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-2-20261210T001811390679Z-8c2d3e5b.md
> ````

Stage-2 call, 2026-12-10: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason the previous attempt's post-run check failed · leak check clean over 1522 files, 7329 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +3 -3
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [ruff-format] $ python3 -m ruff format --check scripts/ tests/
> Would reformat: tests/test_stage2.py
> 1 file would be reformatted, 189 files already formatted
> ── [ruff-format] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 98278 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-3-20261210T001811390679Z-8c2d3e5b.md
> ````

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1522 files, 7333 commits, 12 rules.

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1522 files, 7333 commits, 12 rules.

Loop attempt: 2026-12-10 — no round was written; the review-loop calls above consumed no stage; audit calls: 2

Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (4 days left).

Notice: the data terms of longcat-2.0 expire on 2026-12-14 (4 days left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (4 days left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (4 days left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (4 days left).

Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (4 days left).

Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (4 days left).

Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (4 days left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (4 days left).

Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (4 days left).

Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (4 days left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (4 days left).

Notice: the data terms of beam-free expire on 2026-12-14 (4 days left).

qwen3.7-plus was asked again with the format reminder: the first answer was malformed

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

From qwen3.7-plus:

qwen3.7-plus's first answer, which was not in the required format:

The answer was not only six-cell rows; what is not one is kept below as it came.



From qwen3.7-plus:

qwen3.7-plus's second answer, which was not in the required format:

The answer was not only six-cell rows; what is not one is kept below as it came.

> After thorough analysis of the diff, I have one finding to report:
> 
> | R1 | MAJOR | MAINT | review-loop-3 | `AGENTS.md` Stage 2 paragraph (line 29) | The diff updates the Stage 2 paragraph in `AGENTS.md` to replace the draft-fallback reference ("GLM 5.3 after two failed attempts" → "Sonnet 5.5 at effort `medium` after two failed attempts"), but the same paragraph still reads "GLM 5.3 Flash explores a `bounded` change or a `spike` … and implements". Both clauses now contradict the delivered registry and the unchanged `docs/WORKFLOW.md` table: `model-registry.yaml` `steps.bounded_explore` routes to `claude-haiku-5-5`, and `steps.implement` routes to `claude-sonnet-5-5` then `gpt-6.1-terra`; `docs/WORKFLOW.md` Phase 1 row already names **Haiku 5.5** and Phase 4 already names **Sonnet 5.5**. A maintainer reading the touched paragraph receives the wrong model for two of the four live verbs (`explore`, `implement`). Mechananism: partial-document-update

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1522 files, 7336 commits, 12 rules.

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1522 files, 7338 commits, 12 rules.

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7343 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2_availability.py` +9 -24
> - `tests/test_model_registry_routes.py` +8 -9
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_model_registry_admission.py`, `tests/test_model_registry_routes.py`, `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> FAILED tests/test_stage2_research_availability.py::test_substitute_is_the_cheapest_reachable_unused_pool_model
> FAILED tests/test_stage2_research_availability.py::test_frozen_inputs_give_the_same_selection_twice
> FAILED tests/test_stage2_research_availability.py::test_pool_requires_tool_support_and_a_measured_wire_api
> FAILED tests/test_stage2_research_availability.py::test_newly_measured_native_apis_admit_only_eligible_seat_models
> FAILED tests/test_stage2_research_availability.py::test_a_model_without_admitted_terms_or_cost_is_never_used
> FAILED tests/test_stage2_research_availability.py::test_unadmitted_or_excluded_models_are_never_probed_or_selected
> FAILED tests/test_stage2_research_availability.py::test_one_terms_record_admits_a_new_substitute_without_other_edits
> FAILED tests/test_stage2_research_availability.py::test_a_seat_without_candidate_stops_before_research_with_exit_one
> FAILED tests/test_stage2_research_availability.py::test_a_seat_whose_candidates_all_miss_the_fresh_catalog_stops
> FAILED tests/test_stage2_research_availability.py::test_a_catalog_failure_stops_before_any_probe_and_leaves_no_receipt
> FAILED tests/test_stage2_research_availability.py::test_report_names_every_seat_candidate_and_check_time
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[wrong-id]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[expired]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[configuration]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[class]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[neighbours]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[other-root]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[corrupt]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[second-use]
> FAILED tests/test_stage2_research_availability.py::test_fresh_receipt_is_consumed_once_and_returns_the_frozen_selection
> FAILED tests/test_stage2_research_availability.py::test_slot_plan_is_built_from_the_consumed_selection_and_probes_add_no_slots
> FAILED tests/test_stage2_research_availability.py::test_probes_send_only_the_fixed_text_without_tools
> FAILED tests/test_stage2_research_availability.py::test_claude_code_candidate_is_probed_through_official_claude
> FAILED tests/test_stage2_research_availability.py::test_probes_are_lazy_unique_and_outside_the_run_budget
> FAILED tests/test_stage2_research_availability.py::test_probe_budget_walks_the_pool_in_order_and_skips_known_unreachable_models
> FAILED tests/test_stage2_research_availability.py::test_research_preparation_uses_the_shared_availability_helpers
> FAILED tests/test_stage2_research_availability.py::test_concurrent_consumers_cannot_share_a_single_use_receipt
> FAILED tests/test_stage2_research_availability.py::test_consumed_receipt_cannot_delete_a_new_preparation
> FAILED tests/test_stage2_research_availability.py::test_same_second_preparations_have_distinct_single_use_ids
> FAILED tests/test_stage2_research_availability.py::test_open_seats_take_the_cheapest_reachable_models_of_their_trio
> FAILED tests/test_stage2_research_availability.py::test_the_report_weighs_intelligence_against_cost_and_names_the_source
> FAILED tests/test_stage2_research_availability.py::test_intelligence_not_read_never_stops_the_preparation
> FAILED tests/test_stage2_research_availability.py::test_the_maintainers_choice_fills_the_go_seats_and_is_never_replaced
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args1]
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args2]
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_pinned_model_is_never_probed_and_its_seat_takes_a_substitute
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args3]
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_prefix_keeps_a_model_out_of_open_seats_whatever_its_case
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args4]
> FAILED tests/test_stage2_free.py::test_research_reports_destination_and_capability_refusals[no-tool-support]
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_claude_seat_is_never_probed_and_takes_a_go_substitute
> FAILED tests/test_stage2_free.py::test_research_reports_destination_and_capability_refusals[capability-unavailable]
> FAILED tests/test_stage2_research_availability.py::test_the_maintainer_cannot_choose_an_excluded_model
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_free_model_leaves_the_free_selection
> FAILED tests/test_stage2_research_availability.py::test_exclusion_only_binds_its_declared_research_class[framework]
> FAILED tests/test_stage2_research_availability.py::test_exclusion_only_binds_its_declared_research_class[public-web]
> FAILED tests/test_stage2_research_availability.py::test_exclusion_only_binds_its_declared_research_class[kundencode]
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[entry0]
> FAILED tests/test_stage2_research_availability.py::test_public_exclusion_removes_free_researcher_but_customer_exclusion_does_not
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[entry1]
> FAILED tests/test_stage2_research_availability.py::test_reachable_chosen_go_model_outside_pool_keeps_declared_cost
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[None]
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[entry3]
> FAILED tests/test_stage2_research_availability.py::test_probe_audits_survive_unsuccessful_preparation[False]
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args0]
> FAILED tests/test_stage2_research_availability.py::test_probe_audits_survive_unsuccessful_preparation[True]
> FAILED tests/test_stage2_research_availability.py::test_a_free_member_is_probed_with_the_real_online_free_request
> FAILED tests/test_stage2_research_availability.py::test_a_free_member_that_fails_its_probe_is_unavailable_and_leaves_the_selection
> FAILED tests/test_stage2_research_availability.py::test_a_free_model_is_not_probed_when_it_is_excluded_for_the_public_web
> FAILED tests/test_stage2_research_availability.py::test_paid_free_candidate_is_dropped_before_research_probes
> FAILED tests/test_stage2_research_availability.py::test_research_report_names_paid_free_drop
> FAILED tests/test_stage2_research_availability.py::test_shared_selection_preserves_optional_research_eligibility
> FAILED tests/test_stage2_research_substitute.py::test_preparation_probes_spare_per_trio
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-http-error]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-malformed]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-duplicate]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[no-node]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[stale-only]
> FAILED tests/test_stage2_swarm.py::test_missing_explicit_include_stops_before_models
> FAILED tests/test_stage2_swarm.py::test_go_free_policy_filters_and_freezes_each_run
> FAILED tests/test_stage2_swarm.py::test_capability_unavailable_keeps_required_slots_unless_include_is_required
> FAILED tests/test_stage2_swarm.py::test_the_receipt_keeps_each_candidates_evidence_and_exclusion
> FAILED tests/test_stage2_swarm.py::test_the_measured_catalog_reaches_pis_agent_directory_for_probes_and_launches
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-timeout]
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-11-04-research]
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-10-31-research]
> FAILED tests/test_stage2_terms_expiry.py::test_preparation_receipt_keeps_warnings_emitted_during_probes[2026-11-04-research]
> FAILED tests/test_stage2_terms_expiry.py::test_preparation_receipt_keeps_warnings_emitted_during_probes[2026-10-31-research]
> FAILED tests/test_stage2_terms_expiry.py::test_every_paid_dispatch_rechecks_terms_at_one_point[preparation]
> 87 failed, 1132 passed in 484.02s (0:08:04)
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-1-20261210T021735238203Z-7f3d4229.md
> ```

Stage-2 call, 2026-12-10: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the previous attempt's post-run check failed · leak check clean over 1522 files, 7343 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> FAILED tests/test_stage2_free.py::test_research_reports_destination_and_capability_refusals[no-tool-support]
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_pinned_model_is_never_probed_and_its_seat_takes_a_substitute
> FAILED tests/test_stage2_free.py::test_research_reports_destination_and_capability_refusals[capability-unavailable]
> FAILED tests/test_stage2_research_availability.py::test_a_seat_whose_candidates_all_miss_the_fresh_catalog_stops
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_prefix_keeps_a_model_out_of_open_seats_whatever_its_case
> FAILED tests/test_stage2_research_availability.py::test_frozen_inputs_give_the_same_selection_twice
> FAILED tests/test_stage2_research_availability.py::test_a_catalog_failure_stops_before_any_probe_and_leaves_no_receipt
> FAILED tests/test_stage2_research_availability.py::test_exclusion_only_binds_its_declared_research_class[framework]
> FAILED tests/test_stage2_research_availability.py::test_claude_code_candidate_is_probed_through_official_claude
> FAILED tests/test_stage2_research_availability.py::test_a_seat_without_candidate_stops_before_research_with_exit_one
> FAILED tests/test_stage2_research_availability.py::test_intelligence_not_read_never_stops_the_preparation
> FAILED tests/test_stage2_research_availability.py::test_a_free_member_is_probed_with_the_real_online_free_request
> FAILED tests/test_stage2_research_availability.py::test_concurrent_consumers_cannot_share_a_single_use_receipt
> FAILED tests/test_stage2_research_availability.py::test_exclusion_only_binds_its_declared_research_class[public-web]
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[entry0]
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_claude_seat_is_never_probed_and_takes_a_go_substitute
> FAILED tests/test_stage2_research_availability.py::test_a_free_member_that_fails_its_probe_is_unavailable_and_leaves_the_selection
> FAILED tests/test_stage2_research_availability.py::test_consumed_receipt_cannot_delete_a_new_preparation
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[entry1]
> FAILED tests/test_stage2_research_availability.py::test_exclusion_only_binds_its_declared_research_class[kundencode]
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_free_model_leaves_the_free_selection
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[None]
> FAILED tests/test_stage2_research_availability.py::test_a_free_model_is_not_probed_when_it_is_excluded_for_the_public_web
> FAILED tests/test_stage2_research_availability.py::test_open_seats_take_the_cheapest_reachable_models_of_their_trio
> FAILED tests/test_stage2_research_availability.py::test_probe_audits_survive_unsuccessful_preparation[True]
> FAILED tests/test_stage2_research_availability.py::test_fresh_receipt_is_consumed_once_and_returns_the_frozen_selection
> FAILED tests/test_stage2_research_availability.py::test_probes_send_only_the_fixed_text_without_tools
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[entry3]
> FAILED tests/test_stage2_research_availability.py::test_a_model_without_admitted_terms_or_cost_is_never_used
> FAILED tests/test_stage2_research_availability.py::test_probe_budget_walks_the_pool_in_order_and_skips_known_unreachable_models
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[wrong-id]
> FAILED tests/test_stage2_research_availability.py::test_paid_free_candidate_is_dropped_before_research_probes
> FAILED tests/test_stage2_research_availability.py::test_public_exclusion_removes_free_researcher_but_customer_exclusion_does_not
> FAILED tests/test_stage2_research_availability.py::test_newly_measured_native_apis_admit_only_eligible_seat_models
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[class]
> FAILED tests/test_stage2_research_availability.py::test_probes_are_lazy_unique_and_outside_the_run_budget
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[expired]
> FAILED tests/test_stage2_research_availability.py::test_pool_requires_tool_support_and_a_measured_wire_api
> FAILED tests/test_stage2_research_availability.py::test_reachable_chosen_go_model_outside_pool_keeps_declared_cost
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[other-root]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[neighbours]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[configuration]
> FAILED tests/test_stage2_research_availability.py::test_probe_audits_survive_unsuccessful_preparation[False]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[second-use]
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args3]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[corrupt]
> FAILED tests/test_stage2_research_availability.py::test_one_terms_record_admits_a_new_substitute_without_other_edits
> FAILED tests/test_stage2_research_availability.py::test_report_names_every_seat_candidate_and_check_time
> FAILED tests/test_stage2_research_availability.py::test_research_report_names_paid_free_drop
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args0]
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args4]
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args1]
> FAILED tests/test_stage2_research_availability.py::test_same_second_preparations_have_distinct_single_use_ids
> FAILED tests/test_stage2_research_availability.py::test_research_preparation_uses_the_shared_availability_helpers
> FAILED tests/test_stage2_research_availability.py::test_shared_selection_preserves_optional_research_eligibility
> FAILED tests/test_stage2_research_availability.py::test_slot_plan_is_built_from_the_consumed_selection_and_probes_add_no_slots
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args2]
> FAILED tests/test_stage2_research_availability.py::test_substitute_is_the_cheapest_reachable_unused_pool_model
> FAILED tests/test_stage2_research_availability.py::test_the_maintainer_cannot_choose_an_excluded_model
> FAILED tests/test_stage2_research_availability.py::test_the_maintainers_choice_fills_the_go_seats_and_is_never_replaced
> FAILED tests/test_stage2_research_availability.py::test_the_report_weighs_intelligence_against_cost_and_names_the_source
> FAILED tests/test_stage2_research_availability.py::test_unadmitted_or_excluded_models_are_never_probed_or_selected
> FAILED tests/test_stage2_research_substitute.py::test_preparation_probes_spare_per_trio
> FAILED tests/test_stage2_swarm.py::test_capability_unavailable_keeps_required_slots_unless_include_is_required
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-timeout]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-http-error]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-duplicate]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-malformed]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[stale-only]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[no-node]
> FAILED tests/test_stage2_swarm.py::test_go_free_policy_filters_and_freezes_each_run
> FAILED tests/test_stage2_swarm.py::test_missing_explicit_include_stops_before_models
> FAILED tests/test_stage2_swarm.py::test_the_receipt_keeps_each_candidates_evidence_and_exclusion
> FAILED tests/test_stage2_swarm.py::test_the_measured_catalog_reaches_pis_agent_directory_for_probes_and_launches
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-11-04-research]
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-10-31-research]
> FAILED tests/test_stage2_terms_expiry.py::test_preparation_receipt_keeps_warnings_emitted_during_probes[2026-11-04-research]
> FAILED tests/test_stage2_terms_expiry.py::test_preparation_receipt_keeps_warnings_emitted_during_probes[2026-10-31-research]
> FAILED tests/test_stage2_terms_expiry.py::test_every_paid_dispatch_rechecks_terms_at_one_point[preparation]
> 79 failed, 31 passed in 33.86s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-2-20261210T021735238203Z-7f3d4229.md
> ```

Stage-2 call, 2026-12-10: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason the previous attempt's post-run check failed · leak check clean over 1522 files, 7343 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2_swarm.py` +8 -61
> - `tests/test_model_registry_routes.py` +12 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> FAILED tests/test_stage2_free.py::test_research_reports_destination_and_capability_refusals[capability-unavailable]
> FAILED tests/test_stage2_research_availability.py::test_a_catalog_failure_stops_before_any_probe_and_leaves_no_receipt
> FAILED tests/test_stage2_research_availability.py::test_a_model_without_admitted_terms_or_cost_is_never_used
> FAILED tests/test_stage2_research_availability.py::test_a_free_member_is_probed_with_the_real_online_free_request
> FAILED tests/test_stage2_research_availability.py::test_a_seat_whose_candidates_all_miss_the_fresh_catalog_stops
> FAILED tests/test_stage2_research_availability.py::test_a_free_member_that_fails_its_probe_is_unavailable_and_leaves_the_selection
> FAILED tests/test_stage2_research_availability.py::test_a_seat_without_candidate_stops_before_research_with_exit_one
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_pinned_model_is_never_probed_and_its_seat_takes_a_substitute
> FAILED tests/test_stage2_free.py::test_research_reports_destination_and_capability_refusals[no-tool-support]
> FAILED tests/test_stage2_research_availability.py::test_a_free_model_is_not_probed_when_it_is_excluded_for_the_public_web
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_claude_seat_is_never_probed_and_takes_a_go_substitute
> FAILED tests/test_stage2_research_availability.py::test_exclusion_only_binds_its_declared_research_class[framework]
> FAILED tests/test_stage2_research_availability.py::test_intelligence_not_read_never_stops_the_preparation
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_prefix_keeps_a_model_out_of_open_seats_whatever_its_case
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[entry0]
> FAILED tests/test_stage2_research_availability.py::test_paid_free_candidate_is_dropped_before_research_probes
> FAILED tests/test_stage2_research_availability.py::test_an_excluded_free_model_leaves_the_free_selection
> FAILED tests/test_stage2_research_availability.py::test_exclusion_only_binds_its_declared_research_class[public-web]
> FAILED tests/test_stage2_research_availability.py::test_claude_code_candidate_is_probed_through_official_claude
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[entry1]
> FAILED tests/test_stage2_research_availability.py::test_pool_requires_tool_support_and_a_measured_wire_api
> FAILED tests/test_stage2_research_availability.py::test_probe_audits_survive_unsuccessful_preparation[True]
> FAILED tests/test_stage2_research_availability.py::test_exclusion_only_binds_its_declared_research_class[kundencode]
> FAILED tests/test_stage2_research_availability.py::test_concurrent_consumers_cannot_share_a_single_use_receipt
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[None]
> FAILED tests/test_stage2_research_availability.py::test_malformed_intelligence_never_blocks_a_receipt[entry3]
> FAILED tests/test_stage2_research_availability.py::test_probe_audits_survive_unsuccessful_preparation[False]
> FAILED tests/test_stage2_research_availability.py::test_probe_budget_walks_the_pool_in_order_and_skips_known_unreachable_models
> FAILED tests/test_stage2_research_availability.py::test_consumed_receipt_cannot_delete_a_new_preparation
> FAILED tests/test_stage2_research_availability.py::test_fresh_receipt_is_consumed_once_and_returns_the_frozen_selection
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[wrong-id]
> FAILED tests/test_stage2_research_availability.py::test_probes_send_only_the_fixed_text_without_tools
> FAILED tests/test_stage2_research_availability.py::test_probes_are_lazy_unique_and_outside_the_run_budget
> FAILED tests/test_stage2_research_availability.py::test_newly_measured_native_apis_admit_only_eligible_seat_models
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[class]
> FAILED tests/test_stage2_research_availability.py::test_frozen_inputs_give_the_same_selection_twice
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[expired]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[other-root]
> FAILED tests/test_stage2_research_availability.py::test_public_exclusion_removes_free_researcher_but_customer_exclusion_does_not
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[second-use]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[neighbours]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[configuration]
> FAILED tests/test_stage2_research_availability.py::test_receipt_is_bound_single_use_and_fresh[corrupt]
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args0]
> FAILED tests/test_stage2_research_availability.py::test_reachable_chosen_go_model_outside_pool_keeps_declared_cost
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args1]
> FAILED tests/test_stage2_research_availability.py::test_one_terms_record_admits_a_new_substitute_without_other_edits
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args3]
> FAILED tests/test_stage2_research_availability.py::test_report_names_every_seat_candidate_and_check_time
> FAILED tests/test_stage2_research_availability.py::test_same_second_preparations_have_distinct_single_use_ids
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args2]
> FAILED tests/test_stage2_research_availability.py::test_research_report_names_paid_free_drop
> FAILED tests/test_stage2_research_availability.py::test_research_preparation_uses_the_shared_availability_helpers
> FAILED tests/test_stage2_research_availability.py::test_refused_seat_answer_invalidates_the_previous_receipt[args4]
> FAILED tests/test_stage2_research_availability.py::test_shared_selection_preserves_optional_research_eligibility
> FAILED tests/test_stage2_research_availability.py::test_substitute_is_the_cheapest_reachable_unused_pool_model
> FAILED tests/test_stage2_research_availability.py::test_open_seats_take_the_cheapest_reachable_models_of_their_trio
> FAILED tests/test_stage2_research_availability.py::test_slot_plan_is_built_from_the_consumed_selection_and_probes_add_no_slots
> FAILED tests/test_stage2_research_availability.py::test_the_maintainers_choice_fills_the_go_seats_and_is_never_replaced
> FAILED tests/test_stage2_research_availability.py::test_the_report_weighs_intelligence_against_cost_and_names_the_source
> FAILED tests/test_stage2_research_substitute.py::test_preparation_probes_spare_per_trio
> FAILED tests/test_stage2_research_availability.py::test_unadmitted_or_excluded_models_are_never_probed_or_selected
> FAILED tests/test_stage2_research_availability.py::test_the_maintainer_cannot_choose_an_excluded_model
> FAILED tests/test_stage2_swarm.py::test_capability_unavailable_keeps_required_slots_unless_include_is_required
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-http-error]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-timeout]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-duplicate]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[pi-malformed]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[no-node]
> FAILED tests/test_stage2_swarm.py::test_catalog_failure_stops_before_all_model_calls[stale-only]
> FAILED tests/test_stage2_swarm.py::test_go_free_policy_filters_and_freezes_each_run
> FAILED tests/test_stage2_swarm.py::test_the_measured_catalog_reaches_pis_agent_directory_for_probes_and_launches
> FAILED tests/test_stage2_swarm.py::test_missing_explicit_include_stops_before_models
> FAILED tests/test_stage2_swarm.py::test_the_receipt_keeps_each_candidates_evidence_and_exclusion
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-11-04-research]
> FAILED tests/test_stage2_terms_expiry.py::test_dispatch_time_warnings_reach_every_callers_evidence[2026-10-31-research]
> FAILED tests/test_stage2_terms_expiry.py::test_preparation_receipt_keeps_warnings_emitted_during_probes[2026-11-04-research]
> FAILED tests/test_stage2_terms_expiry.py::test_preparation_receipt_keeps_warnings_emitted_during_probes[2026-10-31-research]
> FAILED tests/test_stage2_terms_expiry.py::test_every_paid_dispatch_rechecks_terms_at_one_point[preparation]
> 79 failed, 32 passed in 40.84s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-3-20261210T021735238203Z-7f3d4229.md
> ```

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1522 files, 7345 commits, 12 rules.

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7347 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1522 files, 7352 commits, 12 rules.

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7355 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1522 files, 7359 commits, 12 rules.

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7361 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged

Stage-2 call, 2026-12-10: review-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1522 files, 7362 commits, 12 rules.

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7363 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +14 -0
> - `scripts/stage2_availability.py` +1 -1
> - `scripts/stage2_research_run.py` +2 -0
> - `scripts/stage2_swarm.py` +8 -4
> - `tests/test_model_registry_routes.py` +58 -0
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 112 lines of this gate left out …]
> ........................................................................ [ 91%]
> ........................................................................ [ 91%]
> ........................................................................ [ 92%]
> ........................................................................ [ 93%]
> ........................................................................ [ 94%]
> ........................................................................ [ 95%]
> ........................................................................ [ 96%]
> ........................................................................ [ 96%]
> ........................................................................ [ 97%]
> ........................................................................ [ 98%]
> ........................................................................ [ 99%]
> ............................................................             [100%]
> =================================== FAILURES ===================================
> ___________ test_role_permissions_do_not_follow_endpoint_privileges ____________
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_role_permissions_do_not_follow_endpoint_privileges() -> None:
>         # Criterion 11. Planted fault: the endpoint's framework permission lets a role carry data it was not given.
>         data = _declaration()
>         go = next(entry for entry in data["endpunkte"] if entry["name"] == "opencode-go")
>         assert "framework" in go["darf_sehen"], "the premise: the Go endpoint itself may see framework content"
>         problem = stage2_swarm.invocation_problem
>         assert problem(data, "repository", "opencode-go", "deepseek-v4.1-flash") is None
>         assert problem(data, "online", "opencode-go", "deepseek-v4.1-flash") is None
>         # An online seat never carries the framework packet, however much its endpoint may see.
>         assert problem(data, "online", "opencode-go", "deepseek-v4.1-flash", data_class="framework")
>         assert problem(
>             data, "online_free", "opencode-go", "alpha-free", data_class="framework", selected_free=["alpha-free"]
>         )
>         # A private role never carries public-only data under a mislabelled class either.
>         assert problem(data, "repository", "opencode-go", "deepseek-v4.1-flash", data_class="public-web")
>         # A model outside its role's endpoint kind is refused: online seats ride Go, Opus rides Claude Code.
> >       assert problem(data, "online", "claude-code-plan", "claude-haiku-5-5")
> E       AssertionError: assert None
> E        +  where None = <function invocation_problem at 0x10ae7ae80>({'ausgeschlossen': [{'grund': 'Kundencode traegt Struktur und Bezeichner des Kunden. Ohne erklaerte Residenz ist nicht...nai-responses']}, 'intelligence_slugs': {}, 'judge': 'claude-opus-5-5', 'paid_endpoint': 'claude-code-plan', ...}, ...}, 'online', 'claude-code-plan', 'claude-haiku-5-5')
>
> tests/test_stage2_swarm.py:3479: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=62593) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29307: DeprecationWarning: This process (pid=62596) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2_swarm.py::test_role_permissions_do_not_follow_endpoint_privileges
> 1 failed, 8682 passed, 17 skipped, 6 warnings in 1030.62s (0:17:10)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 98366 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-1-20261210T060222367921Z-3f3655d7.md
> ````

Stage-2 call, 2026-12-10: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the previous attempt's post-run check failed · leak check clean over 1522 files, 7363 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7366 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/stage2.py | If an explore or review route declares two attempts and a retry pause, a failed first call is retried immediately. Both verbs ignore the pause supplied by the shared route walker, so they do not follow the registry’s declared call settings. Mechanism: ignored-retry-pause (criterion 1) | Codex | fixed — tests/test_model_registry_routes.py::test_explore_and_review_wait_before_retry | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: sets the runner’s Flash swarm size to two instead of three — catches without switch: yes; the test asserts the captured runner value and selected members against the expected size.

Reviewed commit: 28f2b728f2b79ebd951de10add963dc6a345efed

Phase 6 verdict: codex 01a25edb-1ae2-71c1-95ed-f7de32dab317, 2026-12-10
Reviewer session: codex 01a25edb-1ae2-71c1-95ed-f7de32dab317 — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | MAJOR | SPEC | base | scripts/model_registry.py:93 | The reader validates three declared authorities no consumer reads: every route, research role and seat declares `data_class`, yet `Registry.routes` drops it and admission keeps the hardcoded `framework`/`public-web` classes; `steps.explore.by_class` is validated, but `explore` still routes on the hardcoded `SWARM_CLASSES` and the fixed `bounded_explore`/swarm split; `steps.review_loop.endpoint` is validated, but the loop resolves members through `endpoint_entry` and `OPENCODE`. A maintainer editing any of these fields gets today's behaviour, so criterion 1's data class, route policy and endpoint are not resolved from the registry. Mechanism: declared-policy-not-consumed (criterion 1) | deepseek-v4.1-flash | fixed — tests/test_model_registry_routes.py::test_declared_policy_is_consumed | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | agree |
| L1-2 | MAJOR | SPEC | base | scripts/stage2.py:3422 | Every route carries `timeout_seconds` and the reader validates it, but no work verb applies it: `run_attempts`, `draft`, `explore` and `review` call `run_work_model` without `timeout`/`limit` and `run_codex` cannot take one; only the spec review's two routes pass their declared limit. A maintainer who declares a non-null limit on draft, implement, repair, bounded or spike explore, or the phase-6 review sees no effect, so criterion 1's call limit is not taken from the registry. Mechanism: declared-work-timeout-unused; Choke point: scripts/stage2.py run_work_model and run_codex call sites (criterion 1) | deepseek-v4.1-flash | fixed — tests/test_model_registry_routes.py::test_declared_route_limits_reach_every_work_verb | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | agree |
| L1-3 | MAJOR | SPEC | base | scripts/stage2.py:12974 | `bounded_explore` and `review` are route lists in the registry (a later route must declare `on`), but both verbs take only `routes[0]` and never enter `RouteWalk`. A second route declared for either step is validated and then never dispatched, so an eligible fallback is skipped and criteria 1, 2, 6 and 7's route-list rules do not hold for those verbs. Mechanism: route-list-bypassed-for-explore-review; Choke point: drive bounded/spike explore and review through the shared RouteWalk (criteria 1, 2, 6, 7) | deepseek-v4.1-flash | fixed — tests/test_model_registry_routes.py::test_explore_and_review_walk_their_route_list | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | agree |
| L1-4 | MAJOR | SPEC | base | scripts/stage2_research_run.py:1315 | Criterion 9 covers cost-filled research members, but the research run never classifies a member's failure against the registry's `failure_patterns`: it records every failure as `failed`/`timed-out` and swaps on any of them, and only the review loop's `rate_limited` consults the patterns. A maintainer editing the research endpoint's pattern changes no research behaviour, and the research half of criterion 9 is unproven. Mechanism: research-member-patterns-unused; Choke point: classify research member failures through the same matches_failure path (criterion 9) | deepseek-v4.1-flash | fixed — tests/test_model_registry_routes.py::test_research_member_failure_is_classified_by_declared_patterns | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | agree |
| L1-5 | MAJOR | MAINT | base | scripts/stage2_routes.py:180 | A call that fails on an endpoint missing from `failure_patterns` raises an uncaught `RegistryError` out of `RouteWalk.fail` instead of falling to the ordinary `call_failed` retry/advance path. The reader validates that each declared pattern endpoint exists but never requires every endpoint a route names to have a record, so e.g. a GLM draft route with renewed terms crashes the verb on its first failed call. Mechanism: missing-endpoint-patterns-crash; Choke point: scripts/model_registry.py failure_patterns returning an empty list (or the reader requiring a record per route endpoint) | deepseek-v4.1-flash | fixed — tests/test_model_registry_routes.py::test_endpoint_without_pattern_record_is_an_ordinary_failure | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | agree |
| L1-6 | MAJOR | MAINT | base | scripts/stage2_availability.py:709 | The plan's post-acceptance held edit removes the endpoint trio layout from `model-endpoints.yaml`, but the code cannot survive it: `research_settings` refuses with "repository_seats must list exactly three seats" and `prepare_research` raises a KeyError before `registry_layout` can let a declared `count` win. The registry's declared count and pinned seats therefore cannot replace the endpoint layout, contrary to criterion 19's "a declared count always wins". Mechanism: endpoint-trio-layout-still-required; Choke point: read and validate the endpoint layout only while the registry declares no count (criterion 19) | deepseek-v4.1-flash | fixed — tests/test_model_registry_routes.py::test_research_preparation_runs_when_the_endpoint_layout_is_gone | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | agree |
| L1-7 | BLOCKER | SPEC | base | prompts/02-spec.md:5 | Criterion 23 is refuted at the reviewed head: all three draft prompts still say "GLM 5.3 after two failed attempts" and none names Sonnet at medium effort. The plan's post-acceptance held edit is absent, so the shipped registry is still the transition state; every legacy `when` reads as all four ordinary events, so implement and repair advance to Codex after a failed model call rather than only after the failed post-run check their sentence names, and the tests that pin the end state do not exist. Mechanism: post-acceptance-held-edits-missing; Choke point: the orchestrator's held edit of the three prompts and model-registry.yaml (criterion 23) | deepseek-v4.1-flash | fixed — not a test — the plan's held edits are done by the orchestrator: labels, on and count in model-registry.yaml and the three draft prompts (commit 562604210), the tests moved to the registry end state (2b30437f0, 800e90337); tests/test_stage2.py, test_model_registry_routes.py and test_stage2_fail_fast.py green (2827 passed) | no — not a test (held registry and prompt text) | agree |
| L1-8 | MAJOR | MAINT | base | scripts/stage2.py:4151 | The spec review now takes its limit, attempts, pause and fallback model from the registry, but the old `spec_review:` block, its reader `spec_review_call_config`, and the duplicate research model and seat fields remain live declarations and code. A maintainer editing `spec_review.call_limit_minutes` or `fallback_model`, or the research role/seat fields, changes nothing, while the stage-2 tests keep the dead reader green; the change's own plan says these entries go, and two sources contradict the one-source goal the change exists for. Mechanism: obsolete-spec-review-source-remains; Choke point: remove spec_review_call_config and the dead fallback branches, then the entries in the held edit (criterion 1) | deepseek-v4.1-flash | fixed — tests/test_model_registry_routes.py::test_obsolete_spec_review_source_is_gone | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | disagree — The spec defers removal of the spec-review block to part 2; retaining it is not itself a routing failure. |
| L1-9 | MINOR | SPEC | base | scripts/stage2.py:5140 | A timed-out fallback review is re-raised as a plain `CallFailed`, so `spec_review` records `call_failed` instead of `timed_out`. The registry's event vocabulary then misclassifies the outcome and a later route declaring only `timed_out` would not run; the notice also names the wrong event. Mechanism: fallback-timeout-misclassified; Choke point: preserve StepTimedOut when wrapping the fallback error (criterion 8) | deepseek-v4.1-flash | fixed — tests/test_model_registry_routes.py::test_timed_out_fallback_review_keeps_its_event | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | agree |
| L1-10 | MAJOR | SPEC | base | docs/adr/0027-one-model-registry.md | This change ships ADR 0027 although every record inside the same diff assigns it to part 2 (bead coding-harness-1nuy): Q-35 lists "ADR 0027 and the routing-ADR amendments" as part-2 work, the spec's Non-goals repeat it, and plan step 7 says "Moved to part 2". The same diff defers flash_swarm and the spec_review block to part 2, so the ADR is the one part-2 deliverable carried early. The ADR also states it "Amends ADRs 0007, 0011, 0016, 0017, 0020 and 0021" while no amendment to any of the six is in the diff, so a maintainer following the merge reaches six unchanged files that never point back. Mechanism: out-of-slice-decision-landing | mimo-v2.6-flash | rejected — ADR 0027 belongs to the first slice (model-registry-admission, maintainer decision Q-50 there: the ADR travels with the first slice); it is in this diff only because this branch stands on that unmerged slice |  | disagree — ADR 0027 arrived with the preceding admission slice; this change’s non-goal defers routing-ADR amendments, not removal of that existing file. |
| L1-11 | MAJOR | SPEC | base | model-endpoints.yaml | The registry now declares the research-swarm role models (topic_author, finder_merge and judge, claude-opus-5-5) and the seats, while model-endpoints.yaml still carries the duplicate research_swarm model fields the spec names (topic_author, judge, seats). The settled detail S-13 says duplicate research model fields are removed when their readers migrate, and migrating those readers is this change's stated job; the deferral comment added here names only flash_swarm and the spec_review block as staying, so these duplicates are neither removed nor marked. Either a reader still selects a role model from model-endpoints, which is criterion 1's refuting case ("selects one of those values from an independent declaration", Q-11: the registry becomes their only owner), or nothing reads them and the file keeps a second, unchecked copy of a maintainer-held model choice that drifts silently. Mechanism: unmigrated-duplicate-declaration; Choke point: model-endpoints.yaml research_swarm model fields (criterion 1) | mimo-v2.6-flash | rejected — duplicate of L1-8: the duplicate research fields in model-endpoints.yaml |  | disagree — An unused duplicate does not establish that a call selects a model from it, and the spec defers broader drift gates. |
| L1-12 | MINOR | SPEC | base | model-endpoints.yaml | Two different rules for research admission stand in one diff: the endpoint comment says any modelle_terms record alone is admitted for research, while the ADR and the new purposes tags say a record's purposes declare what it is admitted for. Under the comment a record whose purposes omit research is still admitted for research; under the ADR it is refused. Every current record carries the research tag, so today's declaration passes both readings and the first model added without that tag decides which rule the code follows, by accident. Mechanism: research-admission-rule-conflict | mimo-v2.6-flash | rejected — the comment and the purposes rule are text of the first slice (model-registry-admission), reviewed in its own loop; in this diff only because this branch stands on that unmerged slice |  | agree |
| L1-13 | MINOR | MAINT | base | model-endpoints.yaml | The comment block deleted with the modelle list carried the only in-file reason longcat-2.0 stands in modelle_terms with purposes [research] — it left the ladder on 2026-11-13 as too slow on the maintainer's word — and the deleted online_free comment carried the reasons for the free exclusions and the keep-both-lists-in-step rule. The new comment for the research free seats says only that they read free_stage, and no added line restores the longcat rationale next to the record that now encodes it, so a maintainer re-adding longcat-2.0 to the ladder or dropping an exclusion finds no warning where the decision used to stand. Mechanism: rationale-dropped-with-list-removal | mimo-v2.6-flash | rejected — the deleted comments are an edit of the first slice (model-registry-admission), reviewed in its own loop; in this diff only because this branch stands on that unmerged slice |  | disagree — The missing rationale does not establish a correctness fault or a gap against this spec. |
| L1-14 | MAJOR | MAINT | base | scripts/ci_gates.py | The new module `scripts/stage2_routes.py` stands neither in a `run:` step of `.github/workflows/ci.yml`, nor in `verify_all.sh`, nor with a declared reason in `ci_gates.OHNE_AUFRUFER`, so the ratchet `tests/test_ci.py::test_every_script_has_a_caller_or_a_declared_reason` fails and `make verify` is red on this head. The first slice added such entries for its new modules (`model_registry.py`, `model_admission.py` carry "Library — … tests/test_model_registry_admission.py runs it"); this slice's new module was missed. Choke point: `scripts/ci_gates.py` — add the `stage2_routes.py` entry (or a gate step) there. Mechanism: orphan-script-ratchet | glm-5.3-flash | fixed — tests/test_ci.py::test_every_script_has_a_caller_or_a_declared_reason | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | agree |
| L1-15 | MAJOR | SPEC | base | scripts/stage2.py:4151 | The spec-review call settings' second reader survives: `spec_review_call_config` still reads the top-level `spec_review:` block of `model-endpoints.yaml` and still carries hardcoded 30-minute/30-second defaults, although the carried decision Q-42 (with round-1 detail S-3 and round-2 detail S-12) says the runner reads these values from the registry only and "the spec_review block and the constants in code go". No production call reads the function any more (the verb takes limit, attempts and pause from its declared route), so the same limit now stands declared in three places — registry route, endpoint block, code defaults — with only the registry governing; a maintainer editing the still-present endpoint block changes nothing and nothing tells them. Delete the function with the tests that exercise it. Choke point: `scripts/stage2.py::spec_review_call_config`. Mechanism: dead-spec-review-config-reader | glm-5.3-flash | rejected — duplicate of L1-8: spec_review_call_config, the second reader |  | disagree — The obsolete reader was not a production authority, and removal of the spec-review block is deferred. |
| L1-16 | MINOR | SPEC | base | scripts/stage2.py:5140 | A fallback review's failure is rewrapped into a `CallFailed` whose message begins "the earlier review produced no readable review", so the loop's prefix test never classifies it `unreadable`, and the rewrap also flattens `StepTimedOut` into `call_failed`; a later declared route whose `on` lists `unreadable` or `timed_out` is then asked the wrong event and passed over, and the generated notice names "the previous attempt's model call failed" instead of the true outcome. Today the fallback is the last route, so only planted declarations (which this change's own tests build) expose it. Mechanism: wrapped-failure-event-loss | glm-5.3-flash | rejected — duplicate of L1-9: the fallback review loses its event |  | agree |
| L1-17 | MINOR | SPEC | base | scripts/stage2.py:15964 | The cost-filled stages' failure classifier matches the registry's declared patterns only against the exception's message (`str(outcome)`), not against the call's combined standard output and standard error as the spec's settled detail declares, while the route-list matching in `stage2_routes.RouteWalk.fail` does use the captured output; a member whose limit text stands in the captured output but not in the exception message is not classified `limit`, so an all-limited free round is not closed as `FreeStageUnavailable` and its members keep their ordinary per-member treatment. Mechanism: pattern-match-surface | glm-5.3-flash | fixed — tests/test_model_registry_routes.py::test_review_member_matches_captured_output | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | agree |
| L1-18 | MINOR | MAINT | base | scripts/stage2.py:237 | The plan says the runner keeps no route-selection constants, yet the `HAIKU` and `SONNET` route tuples remain defined in `scripts/stage2.py` with no remaining reader (every verb now resolves its route from the registry), and `describe_on` in the new module is defined and tested but called by nothing; both are dead second sources a later reader can resurrect as an independent route declaration. Mechanism: dead-route-constants | glm-5.3-flash | fixed — tests/test_model_registry_routes.py::test_no_dead_route_sources | no — red first not measured: the fix stood in the repair baseline 800e90337 already; the named test is green, measured by the orchestrator on 2026-12-09 | disagree — Unused constants and a helper do not establish an incorrect dispatch or a failed gate. |
| L1-19 | MINOR | SPEC | base | scripts/stage2_availability.py:1479 | The `else` branch of `research_roles` still reads `topic_author`, `judge` and `finder_merge` from `model-endpoints.yaml`, so the duplicate role fields the registry replaced remain a live second model source; production always passes a registry, so the branch serves only tests, but the fields it reads stay in the held declaration and a test caller that names no registry silently dispatches from the old source. Choke point: the `else` branch of `scripts/stage2_availability.py::research_roles`. Mechanism: legacy-role-source | glm-5.3-flash | rejected — duplicate of L1-8: the no-registry branch of research_roles reads the duplicate role fields |  | disagree — The described branch serves tests; the row does not establish that a production call selects the old source. |
| L1-20 | MINOR | SPEC | base | prompts/02-spec.md:5 | All three draft prompts still name "GLM 5.3 after two failed attempts" as the final draft fallback, which is exactly what criterion 23's refutation names, and the Definition-of-Done item that the orchestrator updates these three files is not yet done; until that held edit lands in this pull request the change cannot satisfy the criterion, and the prompts promise a fallback whose route the runner no longer has. Mechanism: pending-held-prompt-edit | glm-5.3-flash | rejected — duplicate of L1-7: the three draft prompts |  | agree |
| L2-1 | MAJOR | SPEC | base | prompts/04b-review-loop.md:8-13 | The phase-4b reviewer prompt and the loop's own docstrings still name the three configuration sources this change removed or replaced: "`flash_swarm`" as the legacy round-2 membership (the same change writes at docs/WORKFLOW.md:1146 that the list is "legacy configuration no code reads" and derives the unprepared round from the first three by cost at scripts/stage2.py:6236), "`REVIEWER_MINUTES`" as the round deadline (the constant is gone; scripts/stage2.py:3569 now reads `steps.review_loop.reviewer_timeout_seconds` from model-registry.yaml), and "the `modelle` ladder" (the `opencode-go.modelle` list is deleted by this diff, its members moved to `purposes` in `modelle_terms`). Every paid round's prompt therefore instructs the reviewer to verify membership against a list that no longer exists — this review round ran on that text. The identical sentences were corrected in WORKFLOW.md §4 but not in the prompt the loop injects. Mechanism: obsolete-config-source-named-in-live-prompt; Choke point: prompts/04b-review-loop.md (criterion 1, criterion 20) | qwen3.8-flash | fixed — not a test — prompts/04b-review-loop.md, two docstrings of scripts/stage2.py and docs/WORKFLOW.md name the flash subgroup, the review_ladder and steps.review_loop.reviewer_timeout_seconds (held paths, by the orchestrator; commit 217c26107); 393 text-pinning tests green | no — not a test (prompt and doctrine text) | agree |
| L2-2 | MAJOR | MAINT | base | AGENTS.md:29 | The change switches every verb's routes to model-registry.yaml — draft is Codex, Codex, Sonnet (model-registry.yaml `steps.draft`, read at scripts/stage2.py:15527) and no declared route names GLM — yet the runner's own outward text still promises "GLM 5.3 after two failed attempts" (module docstring scripts/stage2.py:10 and the `--help` verb list :24), the comment at :228 still says "the draft's fallback routes here" for the GLM tuple, :110 still lists "the draft's GLM attempt" among the confined Claude Code calls, and scripts/stage2_runs.py:62 still says the GLM tuple "routes the draft's fallback". WORKFLOW.md:1413/:1697 and AGENTS.md:29 say the same. Criterion 23 corrected only the three draft prompts; the Z.ai condition these lines depend on expired 2026-12-08 (model-endpoints.yaml glm-coding-plan `valid_until`), so the help text an operator reads while running this very verb became false at merge, and the deferred part-2 drift check names prompts and routing tables, not the runner's usage block. Mechanism: route-text-not-following-registry-switch | qwen3.8-flash | fixed — not a test — AGENTS.md:29, docs/WORKFLOW.md (routing table, verb list, the draft section) and the usage text, docstrings and comments of scripts/stage2.py and scripts/stage2_runs.py name Sonnet 5.5 at medium effort as the last draft route (held paths, by the orchestrator; commit 217c26107); the pin in tests/test_stage2.py follows; 393 text-pinning tests green. Not changed: docs/WORKFLOW.md "Codex or GLM 5.3" where it argues the spec reviewer's other vendor, left for the maintainer | no — not a test (doctrine text and comments) | agree |
| L2-3 | MINOR | SPEC | base | scripts/stage2_availability.py:1591 | The review loop's endpoint is now registry-declared (`steps.review_loop.endpoint`, read through scripts/stage2.py:2469 and used by `endpoint_entry`/`ladder`), but `prepare-loop` checks and probes candidates on `runner.OPENCODE` (a constant) and the `probe` verb launches every member on `(OPENCODE, model, "max")`; `role_problem` guards draft/implement/repair/spec_review/review endpoints but not `review_loop`. An edit of the declared endpoint — a value criterion 1 requires every such call to resolve from the registry — yields a split run: stage snapshots derive from the declared endpoint while preparation probes and dispatch pin opencode-go (calls then die at admission rather than at a check that names the constraint). Mechanism: declared-endpoint-partly-consumed; Choke point: loop_endpoint in scripts/stage2.py (criterion 1) | qwen3.8-flash | fixed — tests/test_model_registry_routes.py::test_review_loop_rejects_unsupported_declared_endpoint | no — red first not measured: the code is repair attempt 1 of job eac8eb, rejected only by the ruff-format gate on the orchestrator's own edit of tests/test_stage2.py, accepted by hand | agree |
| L2-4 | MINOR | MAINT | base | scripts/stage2_availability.py:84 | Importing the availability module loads the shipped model-registry.yaml at import time (`model_registry.load(...)` with no handler), so a missing, malformed or not-yet-filled registry raises `RegistryError` as an uncaught traceback from every tool that imports `stage2_availability` — including `stage2.py prepare-loop`/`prepare-explore`. Every other path converts the same failure into a named exit-2 refusal (`declared_registry`, scripts/stage2.py:277-282; even `_codex_efforts` at :245 guards the load). The fail-closed promise holds, but with an error that names no remedy; a receiving repository with the part-2 registry skeleton (decisions.md Q-30) trips exactly this. Mechanism: import-time-registry-load-uncrashed-refusal; Choke point: _shipped_probe_limits in scripts/stage2_availability.py | qwen3.8-flash | fixed — tests/test_model_registry_routes.py::test_availability_registry_import_refuses_without_traceback | no — red first not measured: the code is repair attempt 1 of job eac8eb, accepted by hand | agree |
| L2-5 | MAJOR | SPEC | base | docs/adr/0027-one-model-registry.md | ADR 0027 ships in this pull request although the re-slice record assigns "ADR 0027 and the routing-ADR amendments" to part 2 (bead coding-harness-1nuy), and its own text is wrong about the state it accompanies: it says "Decisions 1 to 3 take effect with the first slice ... which carries this file" (the first slice merged without it — this slice adds the file) and "until those merge the runner's own constants stay active", while the same pull request moves the routes, limits and fallbacks to the registry (scripts/stage2.py:15527, :3569; the `spec_review` keys are no longer read). Between this merge and part 2, ADRs 0007/0011/0016/0017/0020/0021 remain unamended and still state routing the runner no longer follows, with only this unnumbered-at-decision ADR pointing at them. A maintainer or agent reading the permanent records gets the wrong model for phases 2a, 4 and 6 — the exact drift the registry change exists to end. Mechanism: adr-lands-ahead-of-its-amendments (criterion: Definition of Done, routing-ADR amendments belong to part 2) | qwen3.8-flash | rejected — the premise does not hold: ADR 0027 comes with the first slice (it is in feat/model-registry-admission, which this branch merges and which is not merged to main yet), not with this one; its status line names this slice as the point where routes, limits and attempt counts are read from the registry, and its decision 4 and consequences assign the six routing-ADR amendments to part 2 (bead coding-harness-1nuy) by decision of the re-slice |  | disagree — The ADR was introduced by the preceding admission slice, and the spec explicitly defers routing-ADR amendments. |
| L2-6 | MINOR | MAINT | base | model-endpoints.yaml:679-695 | The `spec_review` block's header comment still describes live runner behaviour — "the runner waits `pause_seconds` and retries Opus once; a second failure runs the fallback model" and "Switching the fallback model is one value" — but since scripts/stage2.py:5157 the retry count, pause, limit and fallback route all come from model-registry.yaml `steps.spec_review` and nothing reads these keys; the comment was partially updated (the fallback's `modelle_terms` eligibility sentence) around the sentences left false. The file's central-list header marks `flash_swarm` and the `spec_review` block as going "with part 2", but this block does not say so in place: an operator who follows the comment and edits `pause_seconds` or `fallback_model` changes behaviour for nothing, silently. Mechanism: dead-declaration-comment-reads-as-live | qwen3.8-flash | fixed — not a test — the spec_review block of model-endpoints.yaml says in place that no code reads its keys and that it goes with part 2 (held path, by the orchestrator; commit 217c26107); no reader found by grep in scripts/stage2.py, stage2_availability.py, model_registry.py, model_admission.py | no — not a test (comment in a declaration file) | agree |
| L2-7 | MINOR | MAINT | base | scripts/stage2_research_judge.py:24 | The judge's packet is sized from a code constant naming `claude-opus-5-5` and its context window (1,000,000 tokens), while the registry now declares the judge's model (model-registry.yaml `research_swarm.roles.judge`) and the guard those sizes rely on — `OPUS_ROLES` — accepts any id starting `claude-opus` on claude-code-plan. A registry edit to `claude-opus-5` (declared in `model-endpoints.yaml`) passes admission, the role constraint and `role_launches`, and the run sizes its judge packet for a different model than the one it dispatches — exactly the run-time refusal detail S-20 promises for a value "outside" a limiting check. Mechanism: prefix-constraint-behind-exact-model-sizing | qwen3.8-flash | fixed — tests/test_model_registry_routes.py::test_judge_model_without_capacity_is_refused | no — red first not measured: the code is repair attempt 1 of job eac8eb, accepted by hand | agree |
| L3-1 | MINOR | SPEC | base | scripts/stage2_availability.py:837 | The plan specifies the orchestrator should remove the obsolete endpoint trio layout after the accepted attempt. The registry now declares `count: 3` for both the `repository` and `online` trios, ending the transition period. However, `repository_seats` and `online_seats` remain in `model-endpoints.yaml` and are still read by the code as a fallback in `_Selection.__init__` and `prepare_research`. Mechanism: incomplete-orchestration. | qwen3.7-plus | fixed — not a test — the orchestrator removed the obsolete `repository_seats` and `online_seats` lists from model-endpoints.yaml by hand, as the plan says; the reader for a registry without a count stays, because criterion 19 requires it (repair job c3ec1d removed it and 26 research-availability tests went red, its edits were undone); four tests that read the removed lists now pass the registry's declared trios or plant the layout | no — not a test (declaration edit on a held path; 565 tests of the four affected files green, full verify not measured) | agree |
| L4-1 | MAJOR | MAINT | base | AGENTS.md:29-30 | The house rules this change edited still name the pre-registry routes. The same paragraph now says "one id of the `opencode-go` entry's `modelle` set per round" — but the `modelle` list is removed from the endpoint declaration by this change, and the paid ladder is now the `review_ladder` purpose of `modelle_terms`; the same paragraph also says "GLM 5.3 Flash explores a `bounded` change or a `spike` … and implements" and the next paragraph repeats "a `bounded` change or a `spike` through GLM 5.3 Flash", while the shipped registry routes bounded and spike exploration to Haiku 5.5 (`steps.bounded_explore`) and implementation to Sonnet 5.5 then Codex (`steps.implement`) — as `docs/WORKFLOW.md`, edited in the same change, states. A session that reads `AGENTS.md` as the house rules looks for a list that no longer exists and routes to a model that no route names; the file is `human-written` in `provenance.yaml`, so no implement or repair attempt may correct it and only the maintainer can. Mechanism: live-text-names-the-old-routes; Choke point: AGENTS.md | minimax-m3.1-flash | fixed — not a test — the two AGENTS.md paragraphs name the registry's routes: the paid ladder is the review_ladder purpose of modelle_terms, Haiku 5.5 explores a bounded change or a spike, Sonnet 5.5 implements with one Codex session after a failed post-run check; AGENTS.md is a held path, corrected by the orchestrator by hand | no — not a test (text on a held path) | agree |
| L4-2 | MINOR | MAINT | base | scripts/stage2.py:6246 | The Flash swarm's size has two declarations. The endpoint declaration carries `availability_preflight.flash_size` (validated to 1..3), read only by the prepared path in `scripts/stage2_availability.py`; the unprepared path — which this change rewired from the fixed legacy list to the first rungs of the ladder — takes its size from the constant `FLASH_SIZE = 3` in `scripts/model_admission.py`. A maintainer who sets `flash_size: 2` gets a Flash round of two in a prepared run and of three in an unprepared one, and the value is reachable from the same endpoint entry the unprepared path already reads. Mechanism: flash-size-declared-twice; Choke point: scripts/model_admission.py:FLASH_SIZE | minimax-m3.1-flash | fixed — tests/test_model_registry_routes.py::test_unprepared_flash_size_uses_endpoint_declaration | yes — tests/test_model_registry_routes.py::test_unprepared_flash_size_uses_endpoint_declaration | agree |
| L4-3 | MINOR | MAINT | base | model-endpoints.yaml | The research swarm's role models are declared twice. The endpoint declaration still carries `topic_author: claude-opus-5-5` and `judge: claude-opus-5-5` under `research_swarm` and still states in prose that the swarm run reads this block for the roles' endpoint and model, while the registry now declares the three roles with their efforts under `research_swarm.roles` and the reader prefers the registry. The reader keeps a branch that takes the models from the declaration when it is called without a registry, so an edit of the declaration's `judge` value silently changes nothing — and the prose's note that a missing `finder_merge` falls back to the judge's model describes a branch no live path takes. These are the duplicate role fields the design named for removal as the readers migrate; unlike the `spec_review` block, nothing in the file says they no longer govern. Mechanism: duplicate-role-model-declaration; Choke point: scripts/stage2_availability.py:research_roles | minimax-m3.1-flash | fixed — not a test — model-endpoints.yaml now says above the research_swarm block that the registry declares the role models and that topic_author and judge no longer govern; the two fields stay until the reader without a registry goes (design: removed as the readers migrate); held path, corrected by the orchestrator by hand | no — not a test (comment on a held path) | agree |
| L5-1 | MAJOR | SPEC | base | plans/changes/model-registry-routes/spec.md:89 | Criterion 19 promises that a missing trio `count` "uses the existing endpoint layout with a notice", but the change deletes that endpoint layout (`repository_seats`, `online_seats`) from the endpoint declaration in the same pull request. A registry whose `count` is missing now gets an empty list from `registry_layout` (`block.get(f"{label}_seats", [])`) and `seat_problems` reports "repository_seats must list exactly three seats", refusing the preparation instead of seating the declared layout — the criterion's own refuting case is satisfied by the shipped state. The ledger test hides the gap by passing the layout as a function argument, so the shipped declaration is never exercised. Mechanism: transition-fallback-data-removed | mimo-v2.6-pro | rejected — settled as a detail (spec, DETAIL L5-1): the transition of criterion 19 ends inside this change; the shipped registry declares both counts and the plan removes the endpoint layout, so a registry without a count is refused by name against the shipped declaration and never seated from an empty layout |  | agree |
| L5-2 | MINOR | MAINT | base | scripts/stage2_routes.py | Route labels are reused across route sets: `codex-repair` names both the draft's retry route and the repair's second route, and `stage-1` names both the repair's Sonnet fallback and every `--stage2-off` route, while the advance notice prints only "stage2: route <label> runs because …" with no step named. A notice or attempt line therefore cannot be attributed to the route set that ran, the ambiguity criterion 6's refutation names. Mechanism: route-label-reuse; Choke point: scripts/stage2_routes.py | mimo-v2.6-pro | fixed — tests/test_model_registry_routes.py::test_advance_notice_identifies_step_with_reused_route_label | yes — tests/test_model_registry_routes.py::test_advance_notice_identifies_step_with_reused_route_label | agree |
| L5-3 | MINOR | MAINT | base | AGENTS.md:29 | AGENTS.md describes the Flash round as "up to three cheapest reachable admitted paid models" with no `flash` purpose subgroup, while WORKFLOW, the endpoint declaration and the registry semantics give Flash membership only to the `flash` subgroup of the central list. Read against the central list, "admitted paid" also covers a record admitted for research only, so the two guides state different Flash membership for the same run. Mechanism: flash-membership-doc-drift | mimo-v2.6-pro | fixed — not a test — AGENTS.md names the flash purpose subgroup for the Flash round; held path, corrected by the orchestrator by hand | no — not a test (text on a held path) | agree |
| L5-4 | MINOR | MAINT | base | model-endpoints.yaml | The plan and the recorded decision both say the orchestrator removes the obsolete declaration entries after the accepted attempt — everything except the legacy Flash list — yet the change keeps the spec-review block and its comment schedules it for a later bead instead. Dead keys whose edits change nothing stand beside the registry values that now govern, and the two records disagree on when the keys go, so a maintainer can edit the block expecting effect. Mechanism: obsolete-declaration-block-kept | mimo-v2.6-pro | rejected — the spec_review block says in its own comment that it is not read any more (loop row L2-6), so no edit of it can be taken for effective; its removal is a held-path edit the maintainer has not asked for in this change, and the plan sentence is followed for the trio layout only |  | disagree — The spec defers removal of the spec-review block to part 2. |
| L6-1 | MINOR | MAINT | base | model-registry.yaml:34 | The human-decided registry's own comments point at two sources this change removed. The `steps` header says "a later route runs only for the reason named in `when`", but no shipped route carries `when` any more (the trigger key is `on`; `when` survives only as the temporary compatibility rule that the reader maps to all four ordinary events with a notice), and the `failure_patterns` header plus the pattern's source comment call the pattern "the runner's `_RATE_LIMITED`", a constant that no longer exists in `scripts/stage2.py` (the pattern moved into this file). A maintainer who edits the registry follows the file's own instructions into a dead key and a dead constant, and a `when:` written there is still accepted with different meaning than the header promises. Mechanism: stale-pointer-in-declaration; Choke point: model-registry.yaml | minimax-m3 | fixed — not a test — the registry's comments name the trigger key on and say the runner reads the failure patterns from the registry; held path, corrected by the orchestrator by hand | no — not a test (comment on a held path) | agree |
| L6-2 | MINOR | MAINT | base | scripts/stage2.py:5270-5274 | The route walk gives every verb the same refusal event, but only the spec review converts it: its terminal block raises `CallFailed(str(refusal))`, so an admission refusal that ends the run exits 1 ("failed"), while the draft, implement, repair, review and explore verbs raise the `Refused` and exit 2 ("refused") for the same fault. When both declared spec-review routes are refused — the fallback's data terms expire, for instance — the run ends as a failure an orchestrator may retry, where every other verb's refusal ends as a refusal only the maintainer can answer. Mechanism: refusal-exit-code-split; Choke point: scripts/stage2.py | minimax-m3 | fixed — tests/test_model_registry_routes.py::test_spec_review_all_routes_refused_exits_refused | yes — tests/test_model_registry_routes.py::test_spec_review_all_routes_refused_exits_refused | agree |
| L6-3 | MINOR | MAINT | base | scripts/stage2_availability.py | A duplicated seat model is refused with a message that names a count instead of the fault: `--seats repository=deepseek-v4.1-flash,deepseek-v4.1-flash` is refused with "names 2 models; the trio has 2 distinct Go seats", a count that is correct and says nothing about the repeated id. The maintainer who named one model twice is sent to look for a wrong seat count. Mechanism: misleading-refusal-text | minimax-m3 | fixed — tests/test_model_registry_routes.py::test_duplicate_seat_override_names_repeated_model | yes — tests/test_model_registry_routes.py::test_duplicate_seat_override_names_repeated_model | agree |
| L6-4 | MINOR | SPEC | base | plans/changes/model-registry-routes/plan.md:35 | The Definition of Done and plan step 5 promise that the implementation diff under `scripts/` is measured and that any excess over 800 added plus deleted lines is named; no artifact of this change holds the count, and the accepted attempt's own record in `findings.md` already lists about 1100 added plus deleted lines under `scripts/` (`stage2.py` +376 -174, `stage2_availability.py` +180 -30, `model_registry.py` +83 -6, `stage2_routes.py` +228 -0, `stage2_research_run.py` +19 -6), so the slice stands over the border that decisions.md slice detail S-1 names. A maintainer who merges without the count cannot apply the rule the slice detail states, and the only place the number exists today is an attempt log. Mechanism: unmeasured-diff-size | minimax-m3 | fixed — not a test — plan step 5 now holds the count: 2948 added plus deleted lines under scripts/ against the local origin/main at d42490b54, 2148 over the border; it is measured again and named in the pull request | no — not a test (a measured count in the plan) | agree |
| L7-1 | MAJOR | MAINT | base | scripts/stage2.py:14097-14143 | When a failed implement or repair call has exposed the scanned credential, the runner removes it and appends the diagnostic, but then calls `walk.fail(...)` and may retry or advance instead of reporting `stop`. A planted route with attempts left, or a later route declaring `call_failed`, therefore dispatches after the terminal credential outcome, contrary to criterion 8. The draft path checks the same condition before route advancement. Mechanism: credential-stop-bypassed; Choke point: `scripts/stage2.py` failed-call recovery | step-5-preview | fixed — tests/test_model_registry_routes.py::test_failed_work_call_with_credential_stops_route_walk | yes — tests/test_model_registry_routes.py::test_failed_work_call_with_credential_stops_route_walk | agree |
| L7-2 | MAJOR | SPEC | base | scripts/stage2.py:5644-5688 | The phase-6 route walk reports only `CallFailed` from `run_codex`. A successful call whose answer is malformed is rejected by `phase6_rows` after the walk has ended, so a later review route declaring `unreadable` never runs. Criterion 2 requires the shared decision to advance on that declared ordinary event. Mechanism: unreadable-outside-route-walk; Choke point: `scripts/stage2.py` phase-6 answer validation | step-5-preview | fixed — tests/test_model_registry_routes.py::test_review_unreadable_answer_advances_declared_route | yes — tests/test_model_registry_routes.py::test_review_unreadable_answer_advances_declared_route | agree |
| L7-3 | MAJOR | SPEC | base | scripts/stage2_availability.py:1503-1525 | Research-role resolution copies only endpoint, model and effort, discarding the registry’s declared `data_class`. Both the opening role validation and the per-call gate consequently use the hard-coded role class, so a planted registry change to a research role’s data class neither governs admission nor triggers the role-constraint refusal required by criteria 1 and 16. Mechanism: research-role-data-class-discarded | step-5-preview | fixed — tests/test_model_registry_routes.py::test_research_role_declared_data_class_reaches_launch | yes — tests/test_model_registry_routes.py::test_research_role_declared_data_class_reaches_launch | agree |
| L7-4 | MAJOR | SPEC | base | scripts/stage2_swarm.py:465-469 | Seat override resolution and preparation accept and probe a named model on a non-Go endpoint, including for an online seat, as detail S-30 permits. When the consumed run opens, `role_launches` rejects every online seat whose endpoint is not `opencode-go`, so an override that passed preparation cannot execute and the whole research run stops before dispatch. Mechanism: prepared-override-endpoint-refused; Choke point: `scripts/stage2_swarm.py` online-seat endpoint constraint | step-5-preview | fixed — tests/test_model_registry_routes.py::test_online_seat_accepts_admitted_non_go_endpoint | yes — tests/test_model_registry_routes.py::test_online_seat_accepts_admitted_non_go_endpoint | agree |

Rounds run: 7

Record digest: sha256:eeb24233d8ff1776044fccaaa514f4cc24ce619017bfbac454d48c6813391cff

Record identity: sha256:74cebfb23bf4248771238b0a1474921947537d396c011f116cb7984728afead1

Cut rounds: 1, 2, 3, 4, 5, 6, 7

Loop state: {"availability": {"checked_at": "2026-12-09T13:44:28+00:00", "failed": {"mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}"}, "reachable": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "deepseek-v4-pro": "not admitted; data terms have not been read", "glm-5.2": "absent from the fresh provider catalog", "glm-5.3": "not admitted; data terms have not been read", "grok-4.7": "not admitted; data terms have not been read", "hy3": "not admitted; data terms have not been read", "hy4": "not admitted; data terms have not been read", "hy4-preview": "not admitted; data terms have not been read", "kimi-k2.7-code": "not admitted; data terms have not been read", "kimi-k3": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen3.8-max": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": ["the data terms of mimo-v2.6-pro expire on 2026-12-14 (5 days left)", "the data terms of longcat-2.0 expire on 2026-12-14 (5 days left)", "the data terms of glm-5.2 expire on 2026-12-14 (5 days left)", "the data terms of mimo-v2.5 expire on 2026-12-14 (5 days left)", "the data terms of mimo-v2.5-pro expire on 2026-12-14 (5 days left)", "the data terms of mimo-v2.6-flash expire on 2026-12-14 (5 days left)", "the data terms of qwen3.7-plus expire on 2026-12-14 (5 days left)", "the data terms of gpt-5.6-luna expire on 2026-12-14 (5 days left)", "the data terms of gemini-4-argon expire on 2026-12-14 (5 days left)", "the data terms of kimi-k3.1-pro expire on 2026-12-14 (5 days left)", "the data terms of minimax-m3.1-flash expire on 2026-12-14 (5 days left)", "the data terms of step-5-preview expire on 2026-12-14 (5 days left)", "the data terms of beam-free expire on 2026-12-14 (5 days left)"]}, "consumed": ["flash", "rung:qwen3.8-flash", "rung:qwen3.7-plus", "rung:minimax-m3.1-flash", "rung:mimo-v2.6-pro", "rung:minimax-m3", "rung:step-5-preview"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-12-09T13:37:48+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796823467315, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-12-06", "id": "hy4-flash-free", "reason": "Answered 400 \"isn't included in OpenCode Go\" when the runner probed it on 2026-12-05 (prepare-loop, model-catalog-catch-up research.md); maintainer answer Q-3 of model-catalog-catch-up (2026-12-06): both free rules exclude it."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": [], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"]}}

Kept from the loop record:

> Notice: free ids dropped: beam-free (a paid model; the free class does not admit it).
> Notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base.
> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Notice: in the live catalog without a terms reading: deepseek-v4-pro, glm-5.3, grok-4.7, hy3, hy4, hy4-preview, kimi-k2.7-code, kimi-k3, muse-spark-1.2-contributor, muse-spark-1.3-contributor, qwen3.8-max, qwen4-max.
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (5 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (5 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (5 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (5 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (5 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (5 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 133517 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> From glm-5.3-flash:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> I have completed my review pass over the change's implementation in the worktree (the diff was truncated in the prompt, so I read the code directly): `scripts/stage2_routes.py`, `scripts/model_registry.py`, `scripts/stage2.py` (walk integration, spec review, seats, review loop), `scripts/stage2_availability.py`, `scripts/stage2_research_run.py`, `model-registry.yaml`, the tests, and the change folder. Here are my rows.
> 
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of longcat-2.0 expire on 2026-12-14 (5 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (5 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (5 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (5 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (5 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (5 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (5 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (5 days left).
> qwen3.8-flash was asked again with the format reminder: the first answer was malformed
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 136632 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> From qwen3.8-flash:
> qwen3.8-flash's first answer, which was not in the required format:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> | L2-1 | MAJOR | SPEC | review-loop-2 | scripts/stage2.py:13069-13099 (explore loop), scripts/stage2.py:5638-5671 (review loop); the shared walk lives outside these places in scripts/stage2_routes.py | Criterion 1 makes every declared value — including the retry pause — come from the registry, and `scripts/model_registry.py` accepts `attempts` plus `retry_pause_seconds` on any route of any step. Only three verbs read `walk.pause` before repeating: `draft` (stage2.py:15559), `run_attempts` for implement and repair (stage2.py:13764) and `spec_review` (stage2.py:5199). The `explore` and `review` loops never look at `walk.pause`, so a registry edit that gives `steps.bounded_explore` or `steps.review` `attempts: 2, retry_pause_seconds: 60` repeats the call with no pause at all, silently dropping a declared value; the route order and the repeat itself do come from the registry, so nothing announces the omission. Mechanism: declared-retry-pause-ignored-by-two-verbs; Choke point: scripts/stage2_routes.py (RouteWalk could apply the pause it already carries); refutes criterion 1's "uses a different value from the registry" (criterion 1) |
> | L2-2 | MAJOR | SPEC | review-loop-2 | scripts/stage2.py:3665 (`--model f"{loop_endpoint(ctx.root)}/{model}"` in run_reviewer), scripts/stage2.py:5121-5128 (run_fallback_review calls it with its own route), scripts/stage2_go.py:39 (`PROVIDER = "opencode-go"`) | `run_reviewer` is shared by the review loop, the compatibility probe and the spec review's fallback, and it always prefixes the Pi model id with `loop_endpoint(ctx.root)` — the registry's `steps.review_loop.endpoint` — never with the endpoint of the route it is running. So `steps.spec_review.routes[1].endpoint` decides admission and the audit line while a change to the unrelated `steps.review_loop.endpoint` decides which provider the fallback call actually names; the same function then looks the model's definition up under the constant `stage2_go.PROVIDER` instead of either value. The two endpoints coincide today only because `opencode-go` is the only Pi endpoint. Testable by planting a registry whose `steps.review_loop.endpoint` differs from `steps.spec_review.routes[1].endpoint` and reading the launched argv. Mechanism: cross-step-endpoint-coupling-in-shared-call-helper; Choke point: scripts/stage2.py::run_reviewer (take the endpoint from the route) (criterion 1, criterion 6) |
> | L2-3 | MAJOR | MAINT | review-loop-2 | model-endpoints.yaml:679-690 (the `spec_review` block and the comment lines this change rewrote), model-endpoints.yaml:627-641 (the `research_swarm` comment and `topic_author`, `judge`, `paid_endpoint`) | No code reads these entries any more — `call_limit_minutes`, `pause_seconds`, `fallback_endpoint`, `fallback_model`, `topic_author`, `judge` and the finder_merge fallback named in the comments have no reader in `scripts/` — because this change moved the spec review's limit, attempts, pause and fallback model, and the research roles, into `model-registry.yaml`. The change nonetheless edited the prose above the `spec_review` block to speak of the new `spec_review_fallback` purpose and left both blocks untouched, so the file still presents itself as authoritative: the comment says "Switching the fallback model is one value" and "Die Rollen sind hier DEKLARIERT, nicht in einem Skript hardkodiert", and the registry's own header says "What does not live here" excludes model choices from the endpoint file. A maintainer who follows that comment and edits `spec_review.fallback_model` or `research_swarm.judge` changes nothing and gets no notice; unlike the `flash_swarm` block, which WORKFLOW.md now names as "legacy configuration no code reads", these carry no such mark and no part-2 bead is named for them. Mechanism: dead-declaration-still-described-as-authoritative |
> | L2-4 | MAJOR | SPEC | review-loop-2 | scripts/stage2_availability.py:1496-1520 (`research_roles`, the `registry=None` branch), exercised without a registry at tests/test_stage2_swarm.py:3438, :3555, :3567, :3908 and tests/test_stage2_research_availability.py:628 | `research_roles(state, data, registry=None)` keeps a second source for the three research roles: without a registry it takes the endpoint from `research_swarm.paid_endpoint`, the models from `research_swarm.judge` and `research_swarm.topic_author` and the efforts from the literals `"xhigh"` and `"high"` written into the function. The production caller passes a registry (stage2_research_run.py:757-761), so the branch is only ever taken by tests, yet it stays a live path: a planted registry fault cannot be caught there and a test that names no registry silently checks the endpoints file instead of the registry. `paid = block["paid_endpoint"]` on line 1503 is also read before the registry branch, so a configuration that holds its roles only in the registry — which is what criterion 1 and Q-11 aim at — raises KeyError in a run whose route values all came from the registry. Mechanism: second-role-source-behind-optional-argument; Choke point: scripts/stage2_availability.py::research_roles (criterion 1, criterion 15) |
> | L2-5 | MAJOR | MAINT | review-loop-2 | docs/WORKFLOW.md:1586, docs/WORKFLOW.md:1949, docs/how-it-works.md:147-149 | The current documents still route a maintainer to sources this change removed. WORKFLOW.md:1586 says a review-loop call "is not ended `REVIEWER_MINUTES` (45 minutes since 2026-10-24) after it started", and :1949 says "One deadline of `REVIEWER_MINUTES` covers the round's members and every replacement" — that constant no longer exists in `scripts/stage2.py`, where the value now reads from `model-registry.yaml`'s `steps.review_loop.reviewer_timeout_seconds` (`reviewer_seconds`, stage2.py:3569), the very change WORKFLOW.md's 4b table row this pull request edited. how-it-works.md:148 says "A legacy declaration without the availability preflight uses its hand-kept `flash_swarm` list", while no code reads `flash_swarm` (no reader in `scripts/`) and WORKFLOW.md:1945 now states the opposite ("the `flash_swarm` list is legacy configuration no code reads", the unprepared run taking the first three of the `flash` subgroup by cost). Both files carry `status: current`. Mechanism: current-doc-names-removed-source |
> | L2-6 | MAJOR | MAINT | review-loop-2 | scripts/stage2.py:9-11 and scripts/stage2.py:24 (module header and the verb list `--help` prints), scripts/stage2.py:3608, scripts/stage2.py:3730 | The runner's own header still states the routing the registry now decides and contradicts the shipped `model-registry.yaml`: "Codex drafts the spec, the design and the plan (2, 2b and 3; GLM 5.3 after two failed Codex attempts)" and `draft <change> # Codex, phases 2, 2b and 3; GLM 5.3 after two failed attempts`, while `steps.draft` ends in `claude-sonnet-5-5` at `medium` and this change corrected exactly those lines in prompts/02-spec.md:5, prompts/02b-design.md:5 and prompts/03-plan.md:5 (criterion 23). The same file's docstrings still bound calls by `REVIEWER_MINUTES` (:3608 "A call that has not ended after `REVIEWER_MINUTES` is stopped", :3730 "a round cannot outlast `REVIEWER_MINUTES`"), a constant the change deleted. A reader of the usage text takes Z.ai as a live draft route after its terms expired, and cannot find the place the limit lives. Mechanism: runner-prose-names-replaced-route |
> | L2-7 | MINOR | SPEC | review-loop-2 | scripts/stage2_routes.py:176-186 (`RouteWalk.refuse`), scripts/stage2.py:5199-5203 (the spec-review retry notice) | Criterion 18 requires fallback notices to take their trigger prose from the shared vocabulary (`stage2_routes.describe`), and the audit reason does; the two notices on stdout do not. `refuse()` ends with its own fixed sentence, "the next declared route on another endpoint runs", printed before the walk decides — so the last route refused, or a refusal after every other endpoint was already skipped by an earlier limit, announces a fallback that never runs and is followed by the refusal. The spec-review notice at stage2.py:5201 is separately worded prose, "produced no readable review ... one retry follows after N seconds", printed for every paused repeat whatever the event was (`call_failed` and `timed_out` included), so it misstates the failure it describes. Mechanism: notice-prose-outside-shared-vocabulary |
> | L2-8 | MINOR | MAINT | review-loop-2 | scripts/stage2.py:241-258 (`_codex_efforts`, `CODEX_EFFORTS`) | `CODEX_EFFORTS` is now derived from the shipped registry and swallows `model_registry.RegistryError` into `{}`. The value is a documentation anchor that WORKFLOW.md:1148, prompts/02-spec.md:3, prompts/02b-design.md:3 and prompts/03-plan.md:3 link as `CODEX_EFFORTS["draft"]`/`["repair"]`, and tests read it; on a registry the reader refuses — the fail-closed file the whole change rests on — those reads raise a bare KeyError naming no fault, instead of the message that names the bad section or record. Mechanism: silent-empty-registry-view-hides-named-fault |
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
> The diff was cut: the change diff was cut at 4000 of 137249 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> From qwen3.7-plus:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> Based on my thorough investigation of the worktree, I can now provide my review finding.
> 
> From qwen3.7-plus:
> qwen3.7-plus's first answer, which was not in the required format:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> Now I have enough to assess the visible diff. Let me compile findings.
> 
> | ID | Severity | Dimension | Origin | Where | Finding |
> |---|---|---|---|---|---|
> | R-1 | MAJOR | SPEC | diff | `AGENTS.md:29-30` (lines 29–30 of the file, unchanged by this diff) | The change updates the draft-fallback sentence in `AGENTS.md` ("Sonnet 5.5 at effort medium after two failed attempts") and updates the `WORKFLOW.md` routing table (Explore row now reads "Haiku 5.5", Implement/Repair rows reference the registry), but the same `AGENTS.md` paragraph still says "GLM 5.3 Flash explores a `bounded` change or a `spike` ... and implements". The registry (`model-registry.yaml` `steps.bounded_explore` and `steps.implement`) routes explore to `claude-haiku-5-5` on `claude-code-plan` and implement to `claude-sonnet-5-5` then `gpt-6.1-terra`. A maintainer reading `AGENTS.md` will believe explore still runs on GLM 5.3 Flash and implement still runs on GLM, contradicting both the new registry and the same change's `WORKFLOW.md` updates. Mechanism: partial-doc-sync |
> | R-2 | MAJOR | MAINT | diff | `model-endpoints.yaml:677-694` (the `spec_review` block, lines 677–694 after the edit) | The `spec_review` block in `model-endpoints.yaml` is kept with a header comment reading "NOT READ ANY MORE: since the registry switch ... an edit of a key below changes nothing. The block goes with part 2 (bead coding-harness-1nuy)." A maintainer who opens `model-endpoints.yaml` to change the spec-review timeout, retry pause or fallback model will edit this block, see no error, and ship a pull request whose edit has no effect — the values the runner reads now live in `model-registry.yaml` `steps.spec_review`. The comment says the block "goes with part 2" for deletion, but until that merge the block is a silent trap that looks like live configuration. Mechanism: dead-config-trap |
> | R-3 | MINOR | MAINT | diff | `model-endpoints.yaml:430-433` (`flash_swarm` block), `model-endpoints.yaml:210-211` (comment) | The `modelle` list is removed and its replacement comment (line 210) says "`flash_swarm` ... go\[es\] with part 2 (bead coding-harness-1nuy)". The `flash_swarm` block at lines 430–433 remains with its three models. The same comment pattern as R-2 applies: no "NOT READ ANY MORE" marker is placed on the `flash_swarm` block itself (only on `spec_review`), so a maintainer cannot tell at a glance that editing this list is inert. The runner's new path reads the `flash` purpose subgroup from `modelle_terms`; editing `flash_swarm` changes nothing, but the block lacks the explicit warning the `spec_review` block received. Mechananism: dead-config-trap |
> | R-4 | MINOR | SPEC | diff | `docs/WORKFLOW.md:1054-1058` | The prose section "Since 2026-10-06 (maintainer) GLM 5.3 Flash (`glm-5.3-flash`, the Z.ai endpoint) also explored (phase 1) and implemented" and "Since 2026-10-12 (ADR 0015) GLM 5.3 (`glm-5.3`...) ..." read as current routing, not closed history. This change removes GLM from both explore and implement (the registry routes them to Haiku and Sonnet/Codex), and the tabular routing section of the same file is updated to match, but the narrative section retains no end-date. A future maintainer reading linearly will encounter the table (Haiku explores, Sonnet implements) and then the prose (GLM Flash explores and implements) with no way to tell which is current. Mechanism: partial-doc-sync |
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
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 137602 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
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
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 137636 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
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
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 137660 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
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
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 137692 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.

<!-- End of released loop record -->

Stage-2 call, 2026-12-10: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7366 commits, 12 rules.

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7367 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 1 · route codex — lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7370 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/stage2.py:2254 | If admission refuses the first declared route, `preflight` raises before the route walk starts. For example, a refused Sonnet implementation route stops instead of trying the declared Codex route on another endpoint, and the notice does not identify the refused route label. The same early check affects spec review, draft and repair. Mechanism: preflight-blocks-fallback; Choke point: preflight (criterion 6) | Codex | fixed — tests/test_model_registry_routes.py::test_first_refused_route_advances_for_each_verb | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: changes the runner’s Flash swarm size from three to two — catches without switch: yes; a production size of two is captured before the fixture and fails the assertion.

Reviewed commit: e4e8660e5056be04afc423f5025d914914b7973c

Phase 6 verdict: codex 01a25f14-d27c-72e3-985e-484c7325ba6a, 2026-12-10
Reviewer session: codex 01a25f14-d27c-72e3-985e-484c7325ba6a — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-10: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7371 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +17 -6
> - `tests/test_model_registry_routes.py` +73 -0
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 312 lines of this gate left out …]
>             ("claude-sonnet-5-5", (), 2),
>         ],
>     )
>     def test_an_undeclared_repair_endpoint_refuses_before_call(
>         world: World, missing: str, options: tuple[str, ...], calls_before: int
>     ) -> None:
>         """Criterion 9. Planted fault: no declaration check before a Codex or a Sonnet attempt."""
>         repair_world(world)
>         script_repair(world, [{"stdout": "first"}, {"stdout": "second"}, repair_step()], make=[{"stdout": "green\n"}] * 3)
>         drop_declared_model(world, "claude-code-plan" if missing.startswith("claude") else "openai-codex", missing)
>         git(world.root, "add", "-A")
>         git(world.root, "commit", "--quiet", "-m", "drop a declared model")
> >       assert world.run("repair", "demo", *options) == 2
> E       AssertionError: assert 0 == 2
> E        +  where 0 = run('repair', 'demo', *())
> E        +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-afupsrxl/pytest-of-mikypiky/...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:15850: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> stage2: route codex (openai-codex · gpt-6.1-terra) was refused by admission (the endpoint openai-codex does not list the model gpt-6.1-terra); the next declared route on another endpoint runs.
> stage2: route stage-1 for step repair runs because admission refused the previous route.
> INFO  (1):
>   - leak check clean: 35 files, 5 commits, 1 rules, 1 prompt texts
> repair: the attempt's protected answer is saved at /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-afupsrxl/pytest-of-mikypiky/pytest-1/popen-gw4/test_an_undeclared_repair_endp0/repo/.git/stage2/attempts/demo/attempt-2-20261210T084921175928Z-fd6b677c.md
> repair: verified and committed · route stage-1 · attempt 2
> ----------------------------- Captured stderr call -----------------------------
> preflight: repair · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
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
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=69818) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29307: DeprecationWarning: This process (pid=69840) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_an_endpoint_the_declaration_does_not_clear_refuses[no-framework-spec-review-claude-code-plan]
> FAILED tests/test_stage2.py::test_an_endpoint_the_declaration_does_not_clear_refuses[no-residency-spec-review-claude-code-plan]
> FAILED tests/test_stage2.py::test_an_endpoint_the_declaration_does_not_clear_refuses[missing-spec-review-claude-code-plan]
> FAILED tests/test_stage2.py::test_an_endpoint_the_declaration_does_not_clear_refuses[no-model-spec-review-claude-code-plan]
> FAILED tests/test_stage2.py::test_an_undeclared_repair_endpoint_refuses_before_call[gpt-6.1-terra-options0-0]
> 5 failed, 8686 passed, 17 skipped, 6 warnings in 1116.97s (0:18:36)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 98614 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/model-registry-routes/attempt-1-20261210T083736639567Z-f4a0a528.md
> ````

Stage-2 call, 2026-12-10: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the previous attempt's post-run check failed · leak check clean over 1522 files, 7372 commits, 12 rules.

Runner restoration, 2026-12-10: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/model-registry-routes/design.md, plans/changes/model-registry-routes/plan.md, plans/changes/model-registry-routes/spec.md — unchanged

Stage-2 call, 2026-12-10: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1522 files, 7375 commits, 12 rules.

## Phase 6 — Codex, 2026-12-10

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.
> 
> Guard evidence: tests/test_model_registry_admission.py::test_flash_selection_uses_reachability_and_cost_order — fault: the runner’s Flash swarm size is changed from three to two — catches without switch: yes, the assertion checks the runner’s captured value against three.

Reviewed commit: 2f3c6a145c79e9bbba34b2d63f513d0f26216c49

Phase 6 verdict: codex 01a25f69-516e-7022-a12d-ef7a2be6286e, 2026-12-10
Reviewer session: codex 01a25f69-516e-7022-a12d-ef7a2be6286e — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
