---
title: "Findings — research-seat-substitute"
category: findings
status: draft
implementation_status: none
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-11-28
updated: 2026-12-02
supersedes: null
superseded_by: null
bead: coding-harness-0ysc
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — research-seat-substitute

Stage-2 call, 2026-11-28: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1320 files, 6148 commits, 12 rules.

Stage-2 call, 2026-11-28: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1323 files, 6150 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-28

Spec fingerprint: sha256:aaa50b7f224e2e57ba4e29553bbfedab574a4c8e246e964bcb1c3745f43ff65c

Spec review commit: 4c33bba133a6e91d9a726942f4ba28d8cd12efa4

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | Acceptance criteria 1, 4, 5 ("logical seat"); Open decisions [DETAIL] | "Logical seat" can be read two ways. (a) It is one topic slot (topic × seat). Repository seat 2 timing out on topics 1, 2 and 4 (the pi-work-route case in `research.md`) then gets three substitute attempts, one per slot, and every other topic keeps the original model. (b) It is the seat across the whole run (finder plus topics 1–8, or topics 9–11). It then gets one substitute in total. Topics 2 and 4 stay failed and the run is incomplete, or the substitute takes over all of the seat's remaining slots. The readings differ in call count and in whether the measured failure pattern is caught at all. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | Acceptance criteria 2, 3 ("reachable") | Preparation probes lazily (`scripts/stage2_availability.py` `_Selection.fill`, `reachable`): a pool model is probed only until a seat takes it. At run time every pool model that no seat holds is therefore `not-probed` or `unreachable`. (a) "Reachable" means probed reachable at preparation. Almost no candidate then qualifies, so criterion 2 rarely applies unless preparation probes extra candidates, a preparation change the spec does not name. (b) "Reachable" means not known to be unreachable, or it is checked during the run. The run then sends a prompt to an unprobed model, or probes mid-run, which ADR 0020 point 11 forbids ("no swap, re-probe or retry"). The spec only says the swap ban must be reconciled. Either way the receipt's `max_age_seconds: 900` bounds the probe evidence, and a substitute at minute 100 relies on older evidence. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | Acceptance criteria 1–3; `model-endpoints.yaml` `research_swarm.repository_seats` | Repository seat 3 is pinned to `claude-code-plan`/`claude-haiku-5-5`, and a `--seats` choice "is never silently replaced" (ADR 0020 point 11; `fill`). (a) Every required seat, pinned and maintainer-chosen seats included, gets a substitute from the Go pool. A Haiku finder failure then launches a Go model, and the maintainer's choice is replaced mid-run. (b) Only open or pool-filled seats get a substitute. A failure of the pinned or chosen seat then still stops the run. For a model outside the pool, "next" has no position. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | base | Acceptance criterion 3 | The spec leaves four things open. Whether the substitute may be a model another seat of the same trio already holds (preparation excludes held models). Whether two seats failing at the same time may receive the same pool model. Whether a model that already failed in this run may be chosen again. Where "next" counts from: the head of the pool (cheapest unheld) or the position after the failed model. Seat identity is `research_seat_id(endpoint, model)` and drives claim namespacing and judge scores, so a duplicate model collides with another seat. Until order and eligibility are defined, the refutation "a later eligible candidate" has nothing to test against. | Opus | in spec | — |
| S-5 | [AMBIGUITY] | SPEC | base | Acceptance criteria 2, 8 ("available call time") | Today a correction gets only the seat's remaining topic allowance (`remaining_topic_allowance`), and a timed-out seat has none left. (a) The substitute also gets only the remaining allowance. A timeout, the main measured failure, then never gets a substitute. (b) The substitute gets a fresh role allowance (`topics: 15`, `finders: 60` minutes), bounded only by the run deadline minus the judge reserve. The run then grows longer and the substitute competes with free slots for time. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | Acceptance criteria 2, 8 ("the run permits another call"); ADR 0020 point 9 | The invocation ceiling is not addressed. Point 9 caps the run at `39 + 3N`, or `72 + 6N` with corrections, and says "No other retry is allowed". The run publishes `invocation_ceiling: 72 + 6N`. The spec does not say whether substitute calls fit inside that ceiling or raise it, or by how much: up to 3 finder and 33 topic substitutes, plus any corrections of them. Without that number, "permits another call" cannot be checked. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | Acceptance criteria 1–2 (scheduling) | The spec does not say when the substitute launches. It could join the same dispatch batch as soon as the slot ends, or run in a later non-overlapping batch like corrections: after all initial calls, or under option A after the correction batch. It also does not set the substitute's priority against queued required and free slots under the four-per-provider queue. Both choices decide whether any call time is left, and whether a finder substitute holds back the finder stage barrier. | Opus | in spec | — |
| S-8 | MAJOR | SPEC | base | Acceptance criteria 1, 5 (topics) | The spec does not say whether a substitute's invalid topic report gets the same-model correction that every topic slot gets today. Neither option of the open [DECISION] answers this. Under option A the chain is either three calls (original, correction, substitute) or four (plus a correction of the substitute). Criterion 5's "two failed attempts" assumes the substitute is never corrected. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | base | Acceptance criteria 1–2 vs Open decisions [DECISION] | Criteria 1–2 already make an invalid topic report a qualifying failure that earns a substitute attempt. Under the recommended option A, an invalid report that the correction repairs launches no substitute, so the literal reading of criterion 2 is refuted. The criteria thus settle the open decision toward B, while their "required" scope follows A. They follow from neither answer. | Opus | in spec | — |
| S-10 | MAJOR | SPEC | base | Acceptance criterion 7; ADR 0020 point 12 | A resumed run has a new receipt, and reuse requires the same "seat, endpoint, model and prompt hash" (`stored_correction_final` compares `model`). A stored substitute result carries the substitute's model, but the new selection gives the seat the original or another model. The "existing identity check" therefore either never accepts a substitute result, which makes the criterion vacuous, or must change in a way the spec does not describe. The spec also does not say whether "at most one substitute" counts per run or across resumed runs. A resumed run whose stored original failed could relaunch the original and then a second substitute. | Opus | in spec | — |
| S-11 | MAJOR | SPEC | base | Acceptance criterion 9 | The admission part of this criterion cannot go red. `research.md` records that only free online seats run an admission check at dispatch (`free_admission`); repository and paid online seats have none. If the implementation runs no admission check for a substitute, no check ever rejects it, so the refutation "receives a prompt after one of those checks rejects it" cannot occur. The criterion does not name the checks that must run at a substitute's dispatch, so a call nobody checked passes it. | Opus | in spec | — |
| S-12 | [AMBIGUITY] | SPEC | base | Open decisions [DETAIL] ("associated with the original logical seat") | Claim namespacing and per-model judge scores use the report's seat id (`seat_id` = endpoint/model). (a) The substitute's report is validated and namespaced under the original seat id. The failed model is then credited with the substitute's claims and scores. (b) It is namespaced under the substitute's own endpoint/model and linked to the original slot. Per-model scores and the planned-report count in `warn_judge_allowance` then show a seat the selection never named. | Opus | in spec | — |
| S-13 | MINOR | SPEC | base | Definition of Done; front matter `adr_files`; `decisions.md` SKIP | The spec claims `docs/adr/0020-phase-1-research-swarm.md`, which raises the interview debt to five answered questions in any class (`docs/WORKFLOW.md:445`). `decisions.md` holds only a SKIP, reasoned as "No product or architectural choice is open", while the spec itself lists an open [DECISION]. The Definition of Done says the gate's requirements "are met" but not how this debt is paid. | Opus | in spec | — |

Stage-2 call, 2026-12-02: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6463 commits, 12 rules.

Stage-2 call, 2026-12-02: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1382 files, 6464 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-02

Spec fingerprint: sha256:693928083d41840d0165e427547cf0e63687ec09950ae3ae270a3dc16eb72324

Spec review commit: b0d00e23c30de6f372a9164d45002cb02b590acb

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-14 | [AMBIGUITY] | SPEC | base | Acceptance criteria 4, 11 | A seat can be swapped while another of its slots is waiting for a correction. Example: in the initial topic batch, repository seat 2 times out on topic 1 and returns an invalid report on topic 3; both end before the correction batch. (a) Criterion 4 governs: topic 3 gets the same-model correction from the original model in the correction batch. Criterion 11 is then refuted ("a remaining slot is assigned to the original model after the swap"), and if that correction fails, topic 3 needs a second substitute call. (b) Criterion 11 governs: topic 3 goes straight to the substitute with no correction. Criterion 4 is then refuted for topic 3, and criterion 5 denies it any correction. The readings differ in which model answers topic 3 and in how many calls it gets. | Opus | in spec | — |
| S-15 | [AMBIGUITY] | SPEC | base | Terms ("remaining slots"); acceptance criteria 3, 11, 15 | `stage_topics` dispatches all 33 + 3N topic slots in one initial batch, and criterion 14 puts topic substitutes in the later correction batch. By then every slot of a failed seat has already ended, so "remaining slots" has two readings. (a) The substitute re-answers every slot of the seat that ended unsuccessful. The pi-work-route case (one seat timing out on topics 1, 2 and 4) then gets three substitute calls. If all 33 required slots fail as invalid, then invalid after correction, the run makes 105 + 6N calls, above criterion 15's ceiling of 78 + 6N. (b) Only the slot that qualified first gets the substitute call, one call per seat, which matches `+ S`. Topics 2 and 4 then stay failed and the run is incomplete, which refutes criterion 3 for them, and criterion 11 cannot go red for a topic-stage swap. A third reading moves the seat's still-queued slots to the substitute mid-batch, which criterion 14 rules out. "First" is also undefined when several slots of one seat end in the same batch. | Opus | in spec | — |
| S-16 | [AMBIGUITY] | SPEC | base | Acceptance criteria 4, 14 | Criterion 4 runs a topic substitute only after the same-model correction has failed. That correction itself runs in the correction batch, and criterion 14 puts every topic substitute in the same batch. `dispatch` takes a fixed slot list (`run_stage`). (a) A third non-overlapping batch follows the correction batch for substitutes that follow a failed correction. Criterion 14 is then refuted for them, and they start only after the slowest correction ends, with less time left. (b) The substitute joins the correction batch while it is still running, as soon as its correction fails. The dispatcher then has to accept new slots mid-batch, a change the spec does not name. | Opus | in spec | — |
| S-17 | [AMBIGUITY] | SPEC | base | Acceptance criteria 5, 11 | A seat swapped at the finder stage has its eight topic slots answered by the substitute as first attempts. (a) Criterion 5 applies to every topic report the substitute model returns. None of the swapped seat's topics then gets a correction, and one format slip leaves the run incomplete where the original model would have been corrected. (b) Criterion 5 applies only to the substitute call that replaces a failed slot. The swapped seat's ordinary topic slots keep today's one correction, which adds up to eight calls to that seat. | Opus | in spec | — |
| S-18 | [AMBIGUITY] | SPEC | base | Acceptance criterion 7 | The criterion probes one spare per trio, but its refutation ("an available spare is left unprobed after selection") is met whenever the pool holds more than one unheld model. (a) Exactly one spare is probed. If it is unreachable the trio has no candidate, and because criterion 9 forbids reusing a model already assigned to a swap, at most one seat per trio can ever be swapped. (b) Probes continue until one reachable spare is found, which gives the same single-swap limit with more probes. (c) Every available spare is probed, as the refutation reads. Then several seats per trio can be swapped, at the cost of a probe per pool model. The spec also does not say which pool model is the spare. | Opus | in spec | — |
| S-19 | [AMBIGUITY] | SPEC | base | Acceptance criteria 8, 9 ("trio pool", "crosses trios", "assigned to a swap") | `stage2_availability.py` has one substitute pool for both trios, and each probe result is shared across seats and trios (`_Selection.reachable`). No trio pool exists. (a) "Trio pool" means the shared pool filtered by the trio's data class. A model the other trio holds, or the other trio's spare, is then probed reachable and unheld in this trio, so it is eligible: "crosses trios" never goes red, and both trios may count the same spare. (b) Each trio owns a distinct designated spare, and taking a model probed only for the other trio crosses trios. Criterion 9's "already assigned to a swap" also has no stated scope, run-wide or per trio. Run-wide, one shared spare serves only the first trio that fails. | Opus | in spec | — |
| S-20 | [AMBIGUITY] | SPEC | base | Acceptance criterion 8 ("after the failed model") | The spec does not say whether "next after the failed model" wraps to the pool head. Example: a trio's seats are maintainer-chosen pool models at positions 4, 5 and 6, and the probed spare is the cheapest unheld model, at position 1. (a) No wrap: when seat 6 fails, no probed candidate stands after it, and the slot stays failed. (b) Wrap: the search continues at the pool head and takes position 1. Only the second reading gives a failed late-pool seat a substitute. | Opus | in spec | — |
| S-21 | [AMBIGUITY] | SPEC | base | Acceptance criteria 1, 11, 20 (resume) | A resumed run takes a fresh receipt whose selection may name the original, failed model again for the swapped seat. Example: a run swaps finder seat 2 from mimo to glm, stores glm's results for topics 1 to 3, and aborts. (a) The recorded swap overrides the fresh selection, and glm answers seat 2's unfinished topics 4 to 8, even if it is not in the new receipt. (b) The fresh selection's mimo answers them. Criterion 11 is then refuted, seat 2 mixes reused glm and new mimo results, and the substitute budget is already spent across resumes (criterion 1), so another mimo failure has no recourse. The spec also does not say whether a model that failed in an earlier run of the chain counts as "previously failed in the run" under criterion 9. | Opus | in spec | — |
| S-22 | MAJOR | SPEC | base | Acceptance criteria 19, 1, 20 ("run history") | "Run history" has no referent in the research run. `stage2_research_history.py`, which `research.md` names for it, collects Git commit history. The run writes durable slot records to the state store as each slot ends, and buffers its audit lines for `research.md` until the end or an abort. Criteria 1 and 20 need the swap readable by a later resume, so the store, not a buffered audit line, must hold it, written when the swap is assigned. The spec names neither the store nor the time of the write. A swap recorded only in the final audit passes criterion 19, and a crash after the swap then lets the resume assign a second substitute. | Opus | in spec | — |
| S-23 | [AMBIGUITY] | SPEC | base | Acceptance criterion 22 ("framework data class") | Paid-online seats answer topics 9 to 11 under the `public-web` data class (`_Selection.fill`: `framework` only for the repository trio). (a) Every substitute is checked for `framework`. An online substitute admitted for `public-web` but excluded for `framework` is then rejected, and one denied `public-web` passes. (b) Each substitute is checked for its trio's own class. The criterion as written then goes red on every online substitute. | Opus | in spec | — |
| S-24 | [AMBIGUITY] | SPEC | base | Acceptance criteria 17, 22; decisions S-11 [DETAIL] | The spec does not say what a rejection at the substitute's dispatch check does to the run. (a) The existing path applies: a refused call ends in outcome `refused`, and `run_stage` stops the whole run with exit 2 and cancels every queued call. One inadmissible substitute then ends every other seat's work as a security stop. (b) The candidate is treated as ineligible and the reason is recorded under criterion 17. Either the slot stays unsuccessful and the run continues to an incomplete end, or the next pool candidate is tried. The spec also does not say whether a refused candidate counts as criterion 1's one assigned substitute. | Opus | in spec | — |

Stage-2 call, 2026-12-02: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6465 commits, 12 rules.

Stage-2 call, 2026-12-02: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1382 files, 6466 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-02

Spec fingerprint: sha256:b595ea3e90755d58a48c62e00722f4cea7e19b5881e5b9d30f774be1bf7989e9

Spec review commit: bf44788242116f27e7eadf54412f937cbe101f4c

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-25 | [AMBIGUITY] | SPEC | base | Acceptance criteria 4, 11, 14, 15; decisions S-15, S-16 [DETAIL] | Criterion 15's `72 + 6N + S` assumes no seat spends more than one call above today's bound. That fails on the path where a failed same-model correction triggers the swap. `stage_topics` puts every rejected slot into one correction batch, and S-16's pass 1 corrects all invalid slots of a seat that has not yet been swapped. Example: all eight of repository seat 1's topic reports are invalid, and all eight corrections fail. The seat is swapped only after that pass, and pass 2 sends eight substitute calls. That is 24 topic calls where the formula allows the seat 17. If every required seat does this, the run makes 105 + 6N calls against a ceiling of 78 + 6N. So S-15's claim that only one slot per seat can spend three calls does not hold. (a) Every unsuccessful slot of the swapped seat gets its substitute call, and criterion 15 goes red. (b) The ceiling is a hard cap: substitute calls beyond it never start and those slots stay unsuccessful, so criteria 4 and 11 go red for them. Neither the spec nor S-16 describes a third option that would keep the bound: running one same-model correction per seat at a time. | Opus | in spec | — |
| S-26 | MAJOR | SPEC | base | Acceptance criteria 4, 7, 8, 9, 14, 17, 22; decisions S-14, S-16, S-18, S-20, S-21, S-23, S-24 | The redraft after round 2 applied only S-22. As written, several criteria go red on the behavior the round-2 decisions settled. Criterion 22 checks every substitute against `framework`, while S-23 checks a paid-online substitute against `public-web`. Criterion 7's refutation ("an available spare is left unprobed") goes red under S-18, which stops probing at the first reachable spare. Criterion 4 requires a same-model correction that S-14 skips once the seat is swapped. Criterion 14 puts every topic substitute in the correction batch, while S-16 adds a later pass. Criterion 9 counts failures "in the run", while S-21 also counts failures from earlier runs of the change. Criterion 8 does not say whether the search wraps (S-20). Criterion 17 lets the run continue, while S-24 stops it with exit 2 on a leak-check BLOCK. A test written from the spec text checks the opposite of the decided behavior. | Opus | in spec | — |
| S-27 | [AMBIGUITY] | SPEC | base | Acceptance criteria 1, 19, 22; decisions S-21, S-24 | The spec does not order three steps: criterion 19 makes the swap durable when it is assigned, criterion 22 checks admission before each substitute call, and S-24 says a rejected candidate does not use up the seat's swap and the next candidate is tried. (a) Assign, persist, then check. A rejected candidate is then already a durable swap, the next candidate becomes a second swap record for the seat (criterion 1 red), and a resume in between keeps the rejected model, whose slots then fail under S-21. (b) Check, then assign and persist. The store then never names a rejected candidate. Separately, because the check runs before every call, a substitute that passed for topic 1 can be rejected before topic 4, for example when its data-terms record expires during the run. S-24 then moves the seat to a second substitute, while S-21's rule for an inadmissible persisted substitute leaves the slot failed. | Opus | in spec | — |
| S-28 | [AMBIGUITY] | SPEC | base | Acceptance criteria 1, 9, 20; decisions Q-5, S-21; `scripts/stage2_research_store.py` `resume_source` | `resume_source` reads only the latest stored run, and a run whose binding changed reuses nothing (`usable` False). The spec does not say which stored runs' swap records bind a later run. Example: run A swaps repository seat 2 from mimo to glm and aborts. Run B resumes from A and aborts before seat 2's unfinished topics. Run C reads only B. Unless B records A's swap again in its own run, C sees no swap, mimo answers again, and its next failure assigns a second substitute (criterion 1 red). The spec also does not say whether a later run with an unusable source (the worktree changed) is a resume. (a) It is: the seat stays on glm, with no further substitute, until a complete publication clears the store. (b) It is not: the seat goes back to mimo with a fresh budget, and mimo's earlier failure no longer excludes it under criterion 9. | Opus | in spec | — |
| S-29 | MAJOR | SPEC | base | Acceptance criteria 9, 21; decisions S-21; `scripts/stage2_availability.py` (preparation reads no state store) | S-21 lets a persisted swap override the fresh receipt for the swapped seat. But `prepare-explore` does not read the state store, so the fresh selection can give the substitute's model to another seat of the same trio. Example: run A swaps repository seat 2 to glm at the finder stage. Before the resume, open repository seat 1's model becomes unreachable, and preparation fills seat 1 with glm, the cheapest reachable unheld model. Both seats then carry the same endpoint:model seat id. `finder_reports` is keyed by that id, so one finder report overwrites the other before the merge. Topic claims are namespaced by run, topic and seat id (`validate_topic`), so seats 1 and 2 collide on topics 1–8. Criterion 9 applies only when a substitute is selected, so it never sees this collision. The spec does not say whether preparation excludes persisted substitutes or whether the run refuses the collision. | Opus | in spec | — |
| S-30 | [AMBIGUITY] | SPEC | base | Acceptance criteria 8, 9; decisions S-18, S-19 [DETAIL] | S-19 says the trio pool is the shared pool filtered by data class, and also that each trio has its own designated spare. These give two different candidate sets. (a) Any probed-reachable, admitted model in the filtered pool is eligible. That includes models preparation probed while filling seats that only the other trio holds, and the other trio's designated spare. The walk order of criterion 8 then decides the pick. Because "assigned to a swap" is run-wide, a repository failure can use up the online trio's spare, and the online trio's later failure then has no candidate. (b) Only the trio's own designated spare is eligible. Each trio then has exactly one candidate, and criterion 8's "next after the failed model" and S-20's wrap can never go red. | Opus | in spec | — |

Stage-2 call, 2026-12-02: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6477 commits, 12 rules.

Stage-2 call, 2026-12-02: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1382 files, 6479 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/research-seat-substitute/plan.md` +28 -28
> - `scripts/stage2_availability.py` +38 -0
> - `scripts/stage2_research_judge.py` +4 -0
> - `scripts/stage2_research_report.py` +6 -1
> - `scripts/stage2_research_run.py` +562 -64
> - `scripts/stage2_research_store.py` +97 -1
> - `tests/test_stage2_research_availability.py` +15 -5
> - `tests/test_stage2_research_judge.py` +30 -0
> - `tests/test_stage2_research_report.py` +21 -0
> - `tests/test_stage2_research_store.py` +115 -0
> - `tests/test_stage2_research_substitute.py` +813 -0
> - `tests/test_stage2_swarm.py` +2 -2
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/stage2_research_run.py`, `tests/test_stage2_research_substitute.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/stage2_research_run.py:1699:23: ARG005 Unused lambda argument: `entry`
>      |
> 1697 |     def substitute_allowance(self, stage: str):
> 1698 |         """The fresh role allowance of a substitute (Q-3); the dispatcher caps it at the judge reserve."""
> 1699 |         return lambda entry: self.limits.role_seconds(stage)
>      |                       ^^^^^ ARG005
> 1700 |
> 1701 |     def original_seat_of(self, entry: dict) -> str | None:
>      |
>
> scripts/stage2_research_run.py:1798:20: B007 Loop control variable `record` not used within loop body
>      |
> 1796 |         self.require_ok(records, "a finder")
> 1797 |         self.finder_reports = {}
> 1798 |         for entry, record in zip(entries, records, strict=True):
>      |                    ^^^^^^ B007
> 1799 |             answer_id = self.final_of.get(entry["slot_id"], entry["slot_id"])
> 1800 |             answer = self.records[answer_id]
>      |
>      = help: Rename unused `record` to `_record`
>
> tests/test_stage2_research_store.py:1026:5: F841 Local variable `m` is assigned to but never used
>      |
> 1024 | def test_an_unreadable_swap_or_failure_record_makes_the_source_unusable(store, repo):
> 1025 |     # Criterion 27. Planted fault: a corrupt swap record is ignored and the resume starts swapped.
> 1026 |     m = module()
>      |     ^ F841
> 1027 |     k = key("s1")
> 1028 |     run = make_source(store, repo, results=[(k, terminal(k))])
>      |
>      = help: Remove assignment to unused variable `m`
>
> tests/test_stage2_research_store.py:1045:5: F841 Local variable `run` is assigned to but never used
>      |
> 1043 |     # Planted fault: an absent record is read as malformed and a clean run loses its resume.
> 1044 |     k = key("s1")
> 1045 |     run = make_source(store, repo, results=[(k, terminal(k))])
>      |     ^^^ F841
> 1046 |     source, plan = resume(store, repo, [k])
> 1047 |     assert source.usable and source.swaps == [] and source.failures == []
>      |
>      = help: Remove assignment to unused variable `run`
>
> tests/test_stage2_research_substitute.py:273:44: F811 Redefinition of unused `fx` from line 33
>     |
> 273 | def test_preparation_probes_spare_per_trio(fx, capsys) -> None:
>     |                                            ^^ F811
> 274 |     # Criterion 7, S-18. Planted fault: preparation stops before finding a reachable spare,
> 275 |     # fails to record it, or probes past the first reachable candidate per trio.
>     |
>     = help: Remove definition: `fx`
>
> Found 5 errors.
> No fixes available (2 hidden fixes can be enabled with the `--unsafe-fixes` option).
> ```

Stage-2 call, 2026-12-02: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1383 files, 6485 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/research-seat-substitute/plan.md` +28 -28
> - `scripts/stage2_research_run.py` +8 -2
> - `tests/test_stage2_research_store.py` +1 -2
> - `tests/test_stage2_research_substitute.py` +2 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_stage2_research_substitute.py:276:5: F811 Redefinition of unused `fx` from line 33
>     |
> 274 |     # Criterion 7, S-18. Planted fault: preparation stops before finding a reachable spare,
> 275 |     # fails to record it, or probes past the first reachable candidate per trio.
> 276 |     fx = request.getfixturevalue("fx")
>     |     ^^ F811
> 277 |     assert fx.prepare() == 0
> 278 |     out = capsys.readouterr().out
>     |
>     = help: Remove definition: `fx`
>
> Found 1 error.
> ```

Stage-2 call, 2026-12-02: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1383 files, 6485 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_stage2_research_substitute.py` +4 -4
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>   - leak check clean: 36 files, 5 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 36 files, 5 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 36 files, 5 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 36 files, 5 commits, 1 rules, 1 prompt texts
> Availability checked: 2026-10-18T12:00:00+00:00
> Address notice: opencode-go/anthropic-model: wire api "anthropic-messages" has no recorded base; the record declares openai-completions; running on with the definition's own base
> Address notice: opencode-go/qwen3.8-flash: wire api "anthropic-messages" has no recorded base; the record declares openai-completions; running on with the definition's own base
> repository seat 1: opencode-go/deepseek-v4.1-flash (preferred)
> repository seat 2: opencode-go/mimo-v2.6-flash (preferred)
> repository seat 3: claude-code-plan/claude-haiku-5-5 (preferred)
> online seat 1: opencode-go/deepseek-v4.1-flash (preferred)
> online seat 2: opencode-go/mimo-v2.6-flash (preferred)
> online seat 3: opencode-go/longcat-2.0 (substitute for 3)
> Pool, cheapest first: deepseek-v4.1-flash (34670), mimo-v2.6-flash (30100), longcat-2.0 (11400), glm-5.3-flash (6320), zz-tie-model (6320), mimo-v2.6-pro (3250)
> Designated spare (repository): opencode-go/longcat-2.0
> Designated spare (online): opencode-go/longcat-2.0
> Intelligence: Artificial Analysis Intelligence Index, https://artificialanalysis.ai/ - not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
> Candidates (reachable; requests per 5 hours, more is cheaper; intelligence index):
>   opencode-go/deepseek-v4.1-flash: requests 34670, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   opencode-go/longcat-2.0: requests 11400, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   opencode-go/mimo-v2.6-flash: requests 30100, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
>   claude-code-plan/claude-haiku-5-5: requests subscription, intelligence not read: ARTIFICIAL_ANALYSIS_API_KEY is not set
> Recommendation: the seats above - per trio the cheapest reachable admitted models; intelligence was not read, so cost alone decides.
> Recommendation caveat: intelligence was not weighed for deepseek-v4.1-flash, longcat-2.0, mimo-v2.6-flash, claude-haiku-5-5; cost alone decides for these candidates.
> Free selection: alpha-free, beta-free
> Models:
>   opencode-go/absent-model: skipped - not-in-fresh-pi; raw {"api": {"present": false}, "baseUrl": {"present": false}, "input": {"present": false}, "provider": {"present": false}, "type": {"present": false}}
>   opencode-go/anthropic-model: skipped - wire-api-not-measured; raw {"api": {"present": true, "value": "anthropic-messages"}, "baseUrl": {"present": true, "value": "https://opencode.ai/zen/go/v1"}, "input": {"present": true, "value": ["text"]}, "provider": {"present": true, "value": "opencode-go"}, "type": {"present": false}}
>   opencode-go/baseline-only-model: skipped - baseline-only; raw {"api": {"present": false}, "baseUrl": {"present": false}, "input": {"present": false}, "provider": {"present": false}, "type": {"present": false}}
>   opencode-go/deepseek-v4.1-flash: selected - reachable
>   opencode-go/embed-model: skipped - not-chat; raw {"api": {"present": true, "value": "openai-completions"}, "baseUrl": {"present": true, "value": "https://opencode.ai/zen/go/v1"}, "input": {"present": true, "value": ["text"]}, "provider": {"present": true, "value": "opencode-go"}, "type": {"present": true, "value": "classifier"}}
>   opencode-go/glm-5.3-flash: not probed
>   opencode-go/longcat-2.0: selected - reachable
>   opencode-go/mimo-v2.6-flash: selected - reachable
>   opencode-go/mimo-v2.6-pro: not probed
>   opencode-go/nocost-model: skipped - no admitted cost value (anfragen_5h missing or not positive)
>   opencode-go/noterms-model: skipped - the model noterms-model has no dated reading of its data terms (gelesen is not an ISO date YYYY-MM-DD)
>   opencode-go/notool-model: not probed - no-tool-support: not in the substitute pool
>   opencode-go/qwen3.8-flash: skipped - wire-api-not-measured; raw {"api": {"present": true, "value": "anthropic-messages"}, "baseUrl": {"present": true, "value": "https://opencode.ai/zen/go/v1"}, "input": {"present": true, "value": ["text"]}, "provider": {"present": true, "value": "opencode-go"}, "type": {"present": false}}
>   opencode-go/skipped-model: skipped - the model skipped-model was skipped on 2026-10-17: wire API not measured
>   opencode-go/zz-tie-model: not probed
>   claude-code-plan/claude-haiku-5-5: selected - reachable
> Unread (no data-terms record, never used): noterms-model
> Reachability is a point-in-time result, not a billing or research-quality measurement.
> Ask the maintainer in the main conversation which models to use, with this recommendation and its reason (intelligence against cost). To use a different choice, run prepare-explore demo --seats repository=<go models> --seats online=<go models>; to use this one, run explore demo --availability-reported ee4efd564d648163a212f40aee795215ed01fe82285f336a0196a03cd1d04331
> =========================== short test summary info ============================
> FAILED tests/test_stage2_research_substitute.py::test_preparation_probes_spare_per_trio
> FAILED tests/test_stage2_research_availability.py::test_probes_are_lazy_unique_and_outside_the_run_budget
> FAILED tests/test_stage2_research_availability.py::test_probes_send_only_the_fixed_text_without_tools
> ERROR tests/test_stage2_research_substitute.py::test_one_swap_across_resume
> ERROR tests/test_stage2_research_substitute.py::test_topic_failure_triggers_swap
> ERROR tests/test_stage2_research_substitute.py::test_free_seat_is_not_substituted
> ERROR tests/test_stage2_research_substitute.py::test_selects_next_reachable_pool_candidate
> ERROR tests/test_stage2_research_substitute.py::test_selection_excludes_held_assigned_and_failed
> ERROR tests/test_stage2_research_substitute.py::test_pinned_and_chosen_seats_can_swap
> ERROR tests/test_stage2_research_substitute.py::test_swap_applies_to_remaining_slots
> ERROR tests/test_stage2_research_substitute.py::test_substitute_receives_fresh_bounded_allowance
> ERROR tests/test_stage2_research_substitute.py::test_finder_swap_precedes_barrier
> ERROR tests/test_stage2_research_substitute.py::test_topic_swap_precedes_free_within_cap
> ERROR tests/test_stage2_research_substitute.py::test_invocation_ceiling_includes_seats
> ERROR tests/test_stage2_research_substitute.py::test_valid_substitute_supplies_slot
> ERROR tests/test_stage2_research_substitute.py::test_failure_and_exhaustion_record_reason
> ERROR tests/test_stage2_research_substitute.py::test_failed_required_slot_keeps_run_incomplete
> ERROR tests/test_stage2_research_substitute.py::test_history_records_original_replacement_and_reason
> ERROR tests/test_stage2_research_substitute.py::test_resume_reuses_only_matching_valid_swap
> ERROR tests/test_stage2_research_substitute.py::test_claims_and_scores_credit_substitute
> ERROR tests/test_stage2_research_substitute.py::test_chained_resume_carries_swaps_and_failures
> ERROR tests/test_stage2_research_substitute.py::test_unusable_resume_resets_history
> ERROR tests/test_stage2_research_substitute.py::test_resume_collision_refused_before_dispatch
> ERROR tests/test_stage2_research_substitute.py::test_dispatch_checks_admission_terms_and_leaks
> ERROR tests/test_stage2_research_substitute.py::test_rejected_candidate_does_not_consume_swap
> ERROR tests/test_stage2_research_substitute.py::test_leak_block_stops_run
> ERROR tests/test_stage2_research_substitute.py::test_expired_persisted_substitute_fails_without_reswap
> ERROR tests/test_stage2_research_substitute.py::test_substitute_has_no_correction
> ERROR tests/test_stage2_research_substitute.py::test_finder_failure_triggers_swap
> ERROR tests/test_stage2_research_substitute.py::test_invalid_topic_corrected_before_swap
> 3 failed, 23 passed, 27 errors in 15.86s
> ```

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1394 files, 6492 commits, 12 rules.

Stage-2 call, 2026-12-02: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1394 files, 6494 commits, 12 rules.

Stage-2 call, 2026-12-02: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1394 files, 6497 commits, 12 rules.

Runner restoration, 2026-12-02: repair · attempt 1 · route codex — lifecycle fields: plans/changes/research-seat-substitute/plan.md, plans/changes/research-seat-substitute/spec.md — unchanged

Stage-2 call, 2026-12-02: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1395 files, 6502 commits, 12 rules.

Stage-2 call, 2026-12-02: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1395 files, 6505 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2_availability.py` +3 -3
> - `scripts/stage2_research_run.py` +12 -4
> - `tests/test_stage2_research_substitute.py` +101 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/research-seat-substitute/plan.md, plans/changes/research-seat-substitute/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_pi_contract.py`, `tests/test_research_capture.py`, `tests/test_stage2_availability.py`, `tests/test_stage2_declaration.py`, `tests/test_stage2_free.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_repository_pathlock.py`, `tests/test_stage2_research_availability.py`, `tests/test_stage2_research_catalog.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_research_substitute.py`, `tests/test_stage2_swarm.py`, `tests/test_stage2_terms_expiry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L2-7: tests/test_stage2_research_substitute.py::test_topic_swap_precedes_free_within_cap: pytest ended 0 on the baseline's code; red first needs exit 1 with an assertion failure or pytest's own failed outcome; the recorded outcome: the named test passed; no selected call failed
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/research-seat-substitute/stage2/attempts/research-seat-substitute/attempt-1-20261202T193211332331Z-0889feff.md
> ```

Stage-2 call, 2026-12-02: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1395 files, 6506 commits, 12 rules.

Runner restoration, 2026-12-02: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/research-seat-substitute/plan.md, plans/changes/research-seat-substitute/spec.md — unchanged
