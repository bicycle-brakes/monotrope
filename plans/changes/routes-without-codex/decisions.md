---
title: "Decisions — routes-without-codex"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-363r.7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions]
---

# Decisions — routes-without-codex

## Q-1 · The change runs as a smaller class

asked: 2026-12-15
answer: "mache eine kleinere klasse daraus"
answered_by: maintainer
status: answered
context: |
  Topic: the class of the change that takes Codex out of the runner's routes.
  Intention: the class decides phase 1. As a `feature` the change explores through the research swarm (ADR 0020): 45 model calls with two free models, at most 120, before any line of the runner changes.
  Today (read on origin/main 28bcc4735, 2026-12-15): the bead (coding-harness-363r.7) named the class "feature with an ADR amendment", because ADR 0007, ADR 0016 and ADR 0017 state that Codex drafts, repairs and reviews phase 6. The places in `scripts/stage2.py` that start Codex were already found by hand: the route lists of `draft`, `repair` and `implement`, and `review` with its verdict, loop-marks and language-retry calls.
  Repository change: the change is `bounded`. Phase 1 runs through the single Haiku 5.5 explorer, and the interview owes one counted record instead of five.
  Architecture change: none by this answer. The change edits no file under `docs/adr/`; the wording of ADR 0007, ADR 0016 and ADR 0017 is amended by a decision pull request of its own (bead coding-harness-363r.8), because an ADR edit owes five interview records whatever the class (`scripts/check_interview_minimums.py`).

In the context of an ended Codex subscription that leaves `draft` and `review` without a route that can run, facing a research swarm whose answer was largely known, we decided to run the change as `bounded` and to move the ADR wording into a decision pull request of its own, to achieve a working runner quickly, accepting that the three ADRs name Codex until that pull request merges. — 2026-12-15

## Q-2 · Where each step goes

asked: 2026-12-15
answer: "Jetzt: Sonnet setzt um. Phase 4b läuft mit Ember und DeepSeek 1214, Phase 6 mit Opus."
answered_by: maintainer
status: answered
context: |
  Topic: which model takes each step that Codex held.
  Intention: without Codex and without the Z.ai subscription (ended 2026-12-08), `draft` has no route that can run and `review` has none at all.
  Today (read on origin/main 28bcc4735, 2026-12-15): `draft` tries Codex, Codex, GLM; `repair` tries Codex, Codex, Sonnet 5.5; `implement` starts with Sonnet 5.5 and falls back to Codex; `review` starts only Codex. `model-registry.yaml` already declares Sonnet 5.5 as the last draft route.
  Repository change: Sonnet 5.5 implements, drafts and repairs; Opus 5.5 reviews phase 6. The maintainer accepted the proposal in which Sonnet 5.5 also drafts and repairs ("okay, lass das sofort in dieser session umsetzen", 2026-12-15, on the proposal table of this session).
  Architecture change: the phase routing of ADR 0007, ADR 0016 and ADR 0017 no longer matches the runner until bead coding-harness-363r.8 amends them.
  Out of scope: the Ember seat of the review loop (bead coding-harness-gvgw) and the spike on a writing Pi route for deepseek-v4.1-flash, which a later switch needs ("Umschalten erst, wenn das Claude-Kontingent in einem Nachtlauf wirklich ausgeht", maintainer, 2026-12-15).

In the context of two ended subscriptions, facing a runner whose routes are written in code, we decided that Sonnet 5.5 drafts and repairs and Opus 5.5 reviews phase 6, to achieve a workflow that runs on the Claude subscription and OpenCode Go alone, accepting that implementer, drafter and phase-6 reviewer now come from one vendor while the review loop (phase 4b) on OpenCode Go stays the foreign view. — 2026-12-15

## Q-3 · Four slices, four pull requests

asked: 2026-12-15
answer: "Vier PRs (Empfohlen)"
answered_by: maintainer
status: answered
context: |
  Topic: how the four slices of `plan.md` reach the maintainer.
  Intention: every slice edits `model-registry.yaml`, a human-decided file, so the maintainer enqueues each pull request himself.
  Today (measured on 6cf866d18, 2026-12-15, by the drafter): changing only the route lists of `draft`, `implement` and `repair` turns 556 test cases red, and 71 review tests depend on Codex; one implement attempt cannot carry the change.
  Repository change: four pull requests in the plan's order: phase 6 on Opus 5.5, draft, repair, implement retry. After the first one the runner's `review` verb works again.
  Architecture change: none.
  Options shown: four pull requests; two (phase 6, then the three Sonnet slices together); one.

In the context of a change too large for one implement attempt, facing four merges instead of one, we decided for one pull request per slice, to achieve a working phase-6 verb after the first merge and pull requests within the 800-line rule, accepting that the maintainer enqueues four times. — 2026-12-15

## Q-4 · Phase 6 of the first slice

asked: 2026-12-15
answer: "reviewer-Agent (Empfohlen)"
answered_by: maintainer
status: answered
context: |
  Topic: who reviews slice 1 in phase 6.
  Intention: slice 1 rebuilds the runner's `review` verb, which today can only start Codex; the verb cannot review its own rebuild before it merges.
  Today (read 2026-12-15): `.claude/agents/reviewer.md` is the read-only Opus 5.5 agent the repository names as the phase-6 fallback when Codex is not available.
  Repository change: for slice 1 the `reviewer` agent gives the phase-6 verdict in a fresh context; the orchestrator records it by hand and names the route. From slice 2 on the runner's own `review` verb reviews.
  Architecture change: none.
  Options shown: the reviewer agent; the rebuilt verb reviews itself; both.

In the context of a verb that cannot judge its own rebuild, facing one pull request without a runner-made verdict, we decided that the Opus `reviewer` agent reviews slice 1, to achieve a verdict that does not depend on the code under review, accepting hand work for that one pull request. — 2026-12-15

## Q-5 · A spent Claude budget parks the lane

asked: 2026-12-15
answer: "Warten und fortsetzen (Empfohlen)"
answered_by: maintainer
status: answered
context: |
  Topic: what a lane does when the Claude five-hour budget is spent.
  Intention: after this change draft, implement, repair and phase 6 all run on the Claude subscription; no second writing route exists until the Pi route for deepseek-v4.1-flash is built.
  Today (read on origin/main 28bcc4735, 2026-12-15): `docs/WORKFLOW.md` gives a night-run rule for "Codex at capacity" (wait four minutes, retry once, then Sonnet 5.5 takes the step).
  Repository change: the rule becomes: the lane parks with the reason and goes on when the budget window renews; no substitute model, no question to the maintainer. This change words the rule in `docs/WORKFLOW.md`; a runner mechanism that parks and resumes by itself is not in its scope.
  Architecture change: one vendor carries every writing step until the spike on the writing Pi route lands, which the maintainer starts in parallel in a session of its own (same day).
  Options shown: wait and go on; stop and report; build the Pi route first.

In the context of every writing step on one subscription, facing a budget that can run out during a night run, we decided that the lane waits and goes on, to achieve a night that loses at most one window and keeps its quality, accepting that nothing replaces Claude until the Pi route exists. — 2026-12-15

## Q-6 · The loop restarts before each further slice

asked: 2026-12-15
answer: "Neustart je Teil (Empfohlen)"
answered_by: maintainer
status: answered
context: |
  Topic: how phase 6 starts for slices 2 to 4, which all write into the same `findings.md` (spec-review row OP-1, MAJOR).
  Intention: after Q-3 (four pull requests) each slice shall get a full first review and a re-check of its own.
  Today (read by the drafter on a15f16529, 2026-12-15, not run): `review` treats any line starting `## Phase 6` as making the run a re-check, so slice 2's first runner review would be a re-check of slice 1 and would spend the one ordinary re-check (`phase6_rechecks: 1`); `review-loop` continues a completed run across a release, so slices 2 to 4 would get no review loop of their own.
  Repository change: before slices 2, 3 and 4 the orchestrator runs `release-loop --restart`; this answer is the maintainer's request that command requires. Slice 1 also changes one runner rule: `review` and `_preceding_phase6_block` count phase-6 blocks only after the last `Loop restarted:` line. One criterion more in the spec.
  Architecture change: a loop restart becomes the boundary of the phase-6 history, for every change: after a restart the next phase 6 is a whole-change first review and books no re-check.
  Options shown: restart per slice with phase 6 counting from the restart; one change folder per slice; only slices 1 and 2 in this change.

In the context of four slices in one change folder, facing a runner that would take a later slice's first review for a re-check of the slice before, we decided to restart the loop before each further slice and to let phase 6 count from the restart, to achieve a full first review and an own re-check per slice without three more change folders, accepting a runner rule that from now on holds for every change. — 2026-12-15

## Q-7 · Slice 1 in three pull requests

asked: 2026-12-16
answer: "In drei PRs schneiden"
answered_by: maintainer
status: answered
context: |
  Topic: how slice 1 (phase 6 on Opus 5.5) reaches review and merge after its three implement runs A, B and C (`plan.md`, "The cut").
  Intention: the review loop (phase 4b) could not read slice 1 as one change, so slice 1 had no loop round and could not reach phase 6.
  Today (measured on 1d57b17f2, 2026-12-16): the loop read slice 1 as 4661 lines in two parts (2367 and 2293 lines). Its fixed seat 1, deepseek-v4.1-flash, lost its stream on part 1 in the first round and on part 2 in the second (jobs 20261216T001230Z-3697a4 and 20261216T010652Z-1f7a68; 95 minutes, no row). Run A alone (through 2825a4605) is 3932 lines, one part.
  Repository change: six pull requests instead of four (`#Q-3`): 1a (run A with slice 1's held inputs, a decision pull request), 1b (run B) and 1c (run C), then slices 2 to 4. Each has its own loop and its own phase 6 by the `reviewer` agent (`#Q-4`); 1b and 1c are cut from origin/main in fresh worktrees after the one before has merged and start with a loop restart, as the later slices do (`#Q-6`); 1a starts by archiving the loop record of the whole slice (`release-loop --restart --supersedes`). The maintainer was asked about the cut (options shown: "In drei PRs schneiden (Empfohlen)", "Ein PR, später erneut versuchen", "Ersten Sitz für diese Änderung anders besetzen"), not about the two commands; the orchestrating session runs them as the consequence of his answer and of `#Q-6`, and names them to him. Where `spec.md` counts slice 1 as one pull request (Terms, "Slice"; S-10; O4-4), slice 1 has merged when 1c has merged.
  Architecture change: none.

In the context of a slice whose diff the review loop could not read in two failed rounds, facing 95 minutes without a row, we decided to cut slice 1 into three pull requests, one per implement run, to achieve a loop input per pull request that is a third of the slice, accepting six pull requests instead of four and three phase-6 reviews by hand. — 2026-12-16

## Q-8 · Taken loop rows get Origin `base` by hand until reviewers write it

asked: 2026-12-16
answer: "Ja"
answered_by: maintainer
status: answered
context: |
  Topic: who corrects the Origin cell of a taken loop row when a reviewer wrote a value the runner does not accept (bead coding-harness-mwzv.14, reviewers write an invalid Origin).
  Intention: the loop and the repair go on without one question per cell while reviewers still write an invalid Origin.
  Today (read on 1736bef24, 2026-12-16): `review-loop`, `repair` and `release-loop` refuse while a taken row carries an Origin other than `base` or `fix-r<N>` (`origin_refusal` in `scripts/stage2.py`), and the refusal says the orchestrator sets the cell. In 1a's round 2, deepseek-v4.1-flash wrote `diff` on L2-1, L2-2 and L2-3, which were taken. The night before, the permission check had refused an agent's edit of a loop record, and the maintainer granted one cell by hand.
  Repository change: none. Until bead coding-harness-mwzv.14 has merged, the orchestrating session may set the Origin of a taken loop row to `base` by hand in the local loop record, and only while no repair round has run in that loop. `fix-r<N>`, Status cells and rows not taken are still asked one by one. The orchestrating session set these cells this way on 2026-12-16, in routes-without-codex@ce04225b: L2-1, L2-2 and L2-3 (`diff` to `base`), then L4-2, L4-3 and L4-5 (`reviewer` to `base`). It set three more cells on 2026-12-17, in routes-without-codex@00fe5277, before any repair had run in that record: L6-1 and L6-2 (`diff` to `base`), then L9-1 (`reviewer` to `base`). It set one more cell on 2026-12-18, in routes-without-codex@2c39ebe7, before any repair had run in that record (round 11 only): L11-1 (`criterion 20` to `base`), and later that day, still before any repair in that record, L14-1, L14-2 and L14-3 (each `criterion 20` to `base`).
  Architecture change: none.

In the context of reviewers that write an Origin the runner refuses, facing a loop that stops at every such row until someone sets the cell by hand, we decided that the orchestrating session sets a taken row's Origin to `base` by hand while no repair round has run in that loop, until bead coding-harness-mwzv.14 has merged, to achieve a loop that goes on without one question per cell, accepting a hand edit of the local loop record that no runner check records. — 2026-12-16

## Q-9 · Loop row L1-2 is repaired by hand

asked: 2026-12-16
answer: "Ja"
answered_by: maintainer
status: answered
context: |
  Topic: loop row L1-2 (MINOR) of 1a's round 1: `prompts/06-review.md` line 111 still sets the runner against "the Claude path", although the runner's phase-6 call is now a Claude Code call (criterion 17).
  Intention: close the row before phase 6, although the repair may not write the file.
  Today (read on 1736bef24, 2026-12-16): `prompts/` is a path the runner holds (`RUNNER_HELD` in `scripts/stage2.py`), so `repair` hands the row to the orchestrator; the hand step owes the sentence and the row's Status in the loop record (`docs/WORKFLOW.md`, "Hand repairs by the orchestrator").
  Repository change: the sentence reads "By hand you write the table of the change's `findings.md` yourself, in the columns that file has.", like the sister sentence this change already renamed. The orchestrating session sets the row's Status to fixed in the loop record.
  Architecture change: none.

In the context of a stale route sentence in a prompt the runner may not write, facing a taken row that the repair hands back, we decided to change the sentence by hand and to book the row by hand, to achieve a phase-6 prompt with one name for the by-hand path, accepting one hand edit of a held prompt and of the loop record. — 2026-12-16

## Q-10 · Piece 1a goes as one pull request above the ~800-line rule

asked: 2026-12-16
answer: "Ja, mit Begründung im PR"
answered_by: maintainer
status: answered
context: |
  Topic: the size of piece 1a's pull request (`#Q-7`) against the rule that a pull request of more than about 800 changed lines is cut into slices (`docs/WORKFLOW.md`, "Small enough to review").
  Intention: piece 1a reaches phase 6 and merge as one pull request, without a fourth cut of slice 1.
  Today (measured on 01b7d200e, 2026-12-16, against the merge base 76f2f3f42): 1a changes +722/−576 lines in 15 files outside `plans/`, 1298 lines; `tests/test_stage2.py` alone is 845 of them. The route switch turns 42 verdict-call tests red at once, so the switch and their rewrite cannot be split (`plan.md`, "Slice 1 is three runs").
  Repository change: none. The pull request of 1a names the rule, its size and this reason.
  Architecture change: none.

In the context of a piece whose route switch and test rewrite cannot be split, facing a rule that cuts pull requests above about 800 changed lines, we decided that piece 1a goes as one pull request above that rule, with the reason in its body, to achieve one green, reviewable step for the phase-6 route, accepting one larger review for the reviewer and the maintainer. — 2026-12-16

## Q-11 · Loop rows L3-1 and L3-3 are rejected after the failed repair

asked: 2026-12-16
answer: 'reject L3-1 and L3-3 as decided by plan.md, and run the repair again through the runner with the remaining 13 taken rows'
answered_by: orchestrator
status: answered
context: |
  Topic: loop rows L3-1 and L3-3 (MAJOR) of 1a's round 3: a phase-6 re-check booked before its verdict call stays spent when no verdict follows, although the `review` docstring and `docs/WORKFLOW.md` say the booking is released.
  Intention: the repair of 1a changes nothing that this change decided to keep.
  Today (measured 2026-12-16): the subagent had taken both rows. The repair (job 20261216T204038Z-6e2227, Sonnet 5.5 under `--stage2-off`, 1584 s) released the booking, and its full `make verify` ran 1 failed, 9767 passed, 17 skipped. The red test was `tests/test_stage2.py::test_lost_phase6_verdict_spends_recheck` from origin/main, which pins that a re-check without a verdict stays spent. `plan.md` ("A failed phase-6 re-check spends its booking"; findings.md O4-1; `#Q-5`) had decided that this change builds no release of the booking, and it names a follow-up bead for it; the triage missed that paragraph.
  Repository change: none. Both rows are re-triaged `rejected — decided: plan.md …` through `stage2.py triage` (job 20261216T210954Z-520918). The attempt's edits to `scripts/stage2.py`, `tests/test_stage2.py` and two lines of `plan.md` are reverted; the runner's records of the failed attempt stay, and its answer stays saved in the worktree's git directory (`stage2/attempts/routes-without-codex/`).
  Architecture change: none.

Not asked of the maintainer: the rows contradicted a decision `plan.md` already records, and the runner books every remaining row itself.

In the context of a repair that went red on a pinned test, facing two taken rows that `plan.md` had already decided against, we decided to reject both rows and run the repair again through the runner, to achieve a repair that keeps the decided booking rule and books its rows itself, accepting one more Sonnet call and one more full verification. — 2026-12-16

## Q-12 · The phase-6 rows of piece 1b

asked: 2026-12-17
answer: 'take R1b-1 and R1b-3 to R1b-7 and repair them in piece 1b; reject R1b-2 with bead coding-harness-363r.11 as its follow-up'
answered_by: orchestrator
status: answered
context: |
  Topic: the seven rows of piece 1b's first phase-6 review (`findings.md`, block of 2026-12-17 on f9e2f4afc), given by the read-only Opus 5.5 `reviewer` agent (`#Q-4`, `#Q-7`).
  Intention: piece 1b reaches its re-check with every row decided, and nothing outside its scope is edited.
  Today (read on f9e2f4afc, 2026-12-17): R1b-1 is a `[DIVERGENT]` BLOCKER: `docs/WORKFLOW.md` says a phase-6 re-check booking is released when no verdict follows, while the `review` docstring and `plan.md` ("A failed phase-6 re-check spends its booking") say it stays spent, and no code releases it. R1b-2 says the kit template `templates/agents-working-pace.md` still states the night-run rule this piece replaced. R1b-3 and R1b-4 concern planted faults and a docstring in `tests/test_stage2.py`; R1b-5 and R1b-6 concern sentences of `docs/WORKFLOW.md` on the by-hand phase-6 path; R1b-7 is a count in `#Q-8`. The runner holds `prompts/` and `templates/` (`RUNNER_HELD` in `scripts/stage2.py`).
  Repository change: R1b-1 is repaired in 1b in `docs/WORKFLOW.md` alone: the sentence says the booking stays spent. R1b-3 gets planted faults that are faults of the runner. R1b-4, R1b-5, R1b-6 and R1b-7 are repaired; R1b-6 only in `docs/WORKFLOW.md`, because `prompts/06-review.md` is a held path that this piece does not edit; R1b-7 by a hand edit of this file. R1b-2 is rejected in this piece: `templates/` is outside 1b's scope (`#Q-5`, `#Q-6`), and bead coding-harness-363r.11 (the kit template still states the replaced night-run rule) carries it.
  Architecture change: none.

Not asked of the maintainer: every row is a document, test or record repair inside what `plan.md` gives piece 1b, and the one row outside it goes to a bead.

In the context of a first phase-6 review with one divergent sentence and six small rows, facing a kit template and a prompt that piece 1b may not edit, we decided to repair six rows in 1b and to move the kit template to its own bead, to achieve a re-check over one repair, accepting that the template and one prompt sentence keep the old wording until their own changes. — 2026-12-17

## Q-13 · The orchestrating session lifts a budget park itself

asked: 2026-12-18
answer: "Ja = Ich darf im Nachtlauf ein Budget-Parken selbst aufheben."
answered_by: maintainer
status: answered
context: |
  Topic: who makes a lane go on that night-run rule 1 parked for a spent Claude budget (loop rows L7-4 and L8-4; the phase-6 marks review of piece 1b marked `disagree` on L8-4, row R1b-12).
  Intention: rule 1 and the sentences on park marks say one thing, so a night run with a spent budget neither stays parked nor ends.
  Today (read on 9fb6da155, 2026-12-18): night-run rule 1 (`docs/WORKFLOW.md:2851`) says a lane parked for a spent Claude budget "goes on when the window renews". `docs/WORKFLOW.md:2967-2968` says only `clear` lifts a park mark, lines 3023-3025 say the session never clears one to get a lane running again, and lines 3034-3036 end the run when all remaining work is parked or held. Parking is code (`scripts/lanes.py`, `park`); nothing in code checks the budget window.
  Repository change: the orchestrating session may lift, with `clear`, a park mark whose recorded reason is the spent Claude budget window, once the window has renewed. Every other park or hold mark stays as it is: the session never clears it to get a lane running. A run does not end while the only parked work waits for the budget window. This change builds no runner mechanism for it (`#Q-5` stays).
  Architecture change: for the first time the session lifts a park mark itself, for this one reason only. Nothing in code checks the reason; the rule is the only guard.
  Asked as: "Darf ich im Nachtlauf eine Spur, die nur wegen leerem Claude-Budget geparkt ist, selbst mit `clear` wieder freigeben, sobald das Budget zurück ist?"

In the context of a rule that promises a parked lane goes on while the same document lets nobody lift its mark, facing night runs on one subscription whose budget can run out, we decided that the orchestrating session lifts a budget park itself once the window has renewed, to achieve a night that loses one window and not the run, accepting that only the rule, and no code, keeps the session from clearing other marks. — 2026-12-18

## Q-14 · Unreadable Where cells of loop rows are made readable by hand

asked: 2026-12-18
answer: "Ja, stehend"
answered_by: maintainer
status: answered
context: |
  Topic: who corrects the Where cell of a loop row when a reviewer wrote its places in a form the runner cannot read (bead coding-harness-mwzv.19).
  Intention: the triage of a round goes on without one question per cell while reviewers still write such cells.
  Today (measured 2026-12-18 in piece 1c's round 13): `triage` refused rows L13-1, L13-2 and L13-3 with "unrecognised Where location `/`; correct the location by hand first, nothing has been written" (jobs 20261218T110625Z-972954, 20261218T110628Z-59fa65 and 20261218T110631Z-5d48ab, each exit 2), although all three were to be rejected; qwen3.8-flash had separated their places with ` / `.
  Repository change: none. Until bead coding-harness-mwzv.19 has merged, the orchestrating session may make an unreadable Where cell readable by hand in the local loop record, as long as no place is dropped or added; only separators and markup change. The orchestrating session reported this answer of the maintainer to the sub-agent that carries piece 1c, and it set these cells on 2026-12-18, in routes-without-codex@2c39ebe7, with a backup of the record: L13-1 (`scripts/stage2.py:6325 / scripts/stage2.py:6327 / scripts/stage2.py:6331` to `scripts/stage2.py:6325 scripts/stage2.py:6327 scripts/stage2.py:6331`), L13-2 (`scripts/stage2.py:6564 / scripts/stage2.py:6664 / scripts/stage2.py:6404` to `scripts/stage2.py:6564 scripts/stage2.py:6664 scripts/stage2.py:6404`) and L13-3 (`plans/changes/routes-without-codex/findings.md:350 / plans/changes/routes-without-codex/findings.md:348` to `plans/changes/routes-without-codex/findings.md:350 plans/changes/routes-without-codex/findings.md:348`). The three rows were then rejected through `triage`.
  Architecture change: none.

In the context of reviewers that separate the places of a Where cell in a form the runner refuses, facing a triage that stops at every such row, we decided that the orchestrating session makes the cell readable by hand without dropping or adding a place, until bead coding-harness-mwzv.19 has merged, to achieve a triage that goes on without one question per cell, accepting a hand edit of the local loop record that no runner check records. — 2026-12-18

## Q-15 · Loop rows L14-1, L14-2 and L14-3 are repaired by hand

asked: 2026-12-18
answer: "Von Hand fertigstellen"
answered_by: maintainer
status: answered
context: |
  Topic: how the three taken test rows of piece 1c's round 14 are repaired after the runner's repair failed twice (L14-1, L14-2 and L14-3, each `taken — guard test`).
  Intention: piece 1c reaches phase 6 with tests that hold criterion 20's cases, without a third model call for one lint rule.
  Today (measured 2026-12-18): both `repair --stage2-off` runs (jobs 20261218T170846Z-48bb59 and 20261218T171218Z-472a60, each exit 1) wrote the tests and failed the runner's `ruff check` on the same rule, ARG005, an unused lambda argument in `tests/test_stage2.py`; under `--stage2-off` each run is one attempt that does not see the run before.
  Repository change: the sub-agent that carries piece 1c finishes the second attempt by hand, in `tests/test_stage2.py` alone, and shows a red and a green leg for each guard test. The orchestrating session reported the maintainer's answer and the downside shown to him: "Den Rot-Grün-Beweis führt nicht der Runner, sondern der Sub-Agent von Hand. Opus liest die Tests in Phase 6 trotzdem."
  Architecture change: none.
  Done by hand beyond the attempt: the unused lambda argument is named `_after`; for L14-1 the earlier run's spent store (run id `run-0`) is saved again after the first review, so it stands when the re-check starts and is not the store the first review wrote.
  Proofs, each run alone with `.venv/bin/python -m pytest -q -p no:cacheprovider <test>` on the tree of this commit; a fault in `scripts/stage2.py` was written by hand and taken back with `git restore scripts/stage2.py` after its run. Green leg: `test_phase6_recheck_after_a_restart_reads_only_its_own_blocks` and `test_current_run_readers_stop_at_the_last_restart`, 2 passed. L14-1, red: in `phase6_budget`, `if store is not None and store["run"] == run:` became `if store is not None:`; the first test failed with "an earlier run's budget applied". L14-1, second red: the same line became `if store is not None and (store["run"] == run or record is None):`; the first test failed because the re-check ended with exit 2, refused. L14-2, red: in `_last_restart`, `matches[-1]` became `matches[0]`; the second test failed with "a block between two restart lines was read". L14-3, red: `after = 0` as the first statement of `_disputed_loop_rows`; the first test failed with "another block preceded the re-check". With `STAGE2_PLANT_FAULT=1` and unchanged code both tests failed (1 failed each). The selection `-k "phase6 or restart or recheck or scope or budget or disputed"` over `tests/test_stage2.py`: 278 passed; `ruff check` and `ruff format --check` on `tests/test_stage2.py` and `scripts/stage2.py`: clean. No full `make verify` ran before this commit.

In the context of a repair that failed twice on one lint rule, facing three test rows whose guard proof the runner would have run itself, we decided to finish the attempt by hand, to achieve tests that hold criterion 20's cases without a third model call, accepting that the red and green legs are shown by the sub-agent and not by the runner, and that phase 6 reads the tests. — 2026-12-18

[DETAIL] Phase-6 block of 2026-12-17 in `findings.md` (Opus 5.5 reviewer agent, recorded by hand): the recording sub-agent had added a fifth Where place to row R1a-1, `scripts/stage2.py:6629` (the `review` docstring), which the reviewer did not name, carried the docstring fix in R1a-1's remedy, wrote the reviewer's ranges `8420-8422` and `6605-6608` as single lines, and named three configs as the test cases; repair attempt 1 (job 20261216T231715Z-54625f) then failed the runner's rule of one failing case per listed place (3 cases, 5 places). On 2026-12-17 the orchestrating session decided that R1a-1 keeps exactly the reviewer's four places and that the docstring becomes its own row R1a-4 (`taken — not a test`, from the reviewer's side note); the recording sub-agent changed the block that way, named one failing case per listed place in R1a-1's Status, and added a correction paragraph to the block.
