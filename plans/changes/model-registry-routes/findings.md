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
