---
title: "Decisions — one-verify-per-tree"
category: decisions
class: feature
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-8etv
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview, night-run]
---

# one-verify-per-tree — Decisions

Class: feature (bead coding-harness-8etv; Q-6). The research swarm (run 273fae9a, 2026-12-10) raised
17 human questions; six are the maintainer's and are answered below. The maintainer answered them in
the watch session's dialog on 2026-12-10 (about 22:15Z to 22:20Z); the watch session relayed the
chosen options and his added words verbatim to the night session. The other eleven are details the
spec settles.

## Q-1 · How long does a green proof stand, and what invalidates it?

asked: 2026-12-10
answer: "Ohne Altersgrenze (Empfohlen) — a proof stands while the checked tree, the gate list, the CI dependencies and the Python version are the same (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
research_items:
  - 273fae9ab64781fe697f569ebbdc4cd0/H-1
  - 273fae9ab64781fe697f569ebbdc4cd0/H-8
  - 273fae9ab64781fe697f569ebbdc4cd0/H-11
  - 273fae9ab64781fe697f569ebbdc4cd0/H-18
  - 273fae9ab64781fe697f569ebbdc4cd0/H-19
  - 273fae9ab64781fe697f569ebbdc4cd0/H-66
  - 273fae9ab64781fe697f569ebbdc4cd0/H-69
  - 273fae9ab64781fe697f569ebbdc4cd0/H-77
  - 273fae9ab64781fe697f569ebbdc4cd0/H-82
  - 273fae9ab64781fe697f569ebbdc4cd0/H-86
context: |
  Topic: the lifetime of a green full `make verify` result used as a proof for a tree.
  Intention: no full run repeats on a tree that is already proven green; a proof never outlives what it proved.
  Today: every verb that needs a full run starts its own; 129 of 151 full runs between 2026-11-04 and 2026-11-09 checked a tree with uncommitted changes (bead coding-harness-bxxt.2), median seven full runs per worktree that week. The orchestrator recommended: no age limit; any change of tree identity, decisions/gates.yaml, requirements-ci.txt or Python version invalidates.
  Repository change: a proof record keyed by tree content plus gate list, CI requirements and Python version; no expiry by age.
  Architecture change: amends ADR 0017 and ADR 0021 (Q-4).

In the context of full verify runs repeated on unchanged trees, facing the question how long a green result may stand, we decided that it stands without an age limit while tree, gate list, CI requirements and Python version are the same, to achieve no repeated full runs, accepting that a fault outside these inputs is not caught by age. — 2026-12-10

## Q-2 · May the CI run on a pushed commit count as the proof?

asked: 2026-12-10
answer: "Ja, bei gleichem Stand (Empfohlen) — the pull request opens as a draft before phase 6 and is set ready before enqueue (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
research_items:
  - 273fae9ab64781fe697f569ebbdc4cd0/H-2
  - 273fae9ab64781fe697f569ebbdc4cd0/H-32
  - 273fae9ab64781fe697f569ebbdc4cd0/H-40
  - 273fae9ab64781fe697f569ebbdc4cd0/H-41
  - 273fae9ab64781fe697f569ebbdc4cd0/H-60
  - 273fae9ab64781fe697f569ebbdc4cd0/H-70
context: |
  Topic: whether CI's green gates run on a pushed commit is a proof for the same local tree.
  Intention: the local full run before phase 6 is skipped when CI has already proven the same tree.
  Today: the queue requires only the CI check on the head (scripts/enqueue_pr.py, condition `checks`); lanes open their pull request after phase 6, so no CI run exists for the reviewed tree. The orchestrator recommended yes when the commit's tree equals the local tree, with a draft PR before phase 6; the queue's refusal of drafts stays.
  Repository change: lanes open a draft PR before phase 6; review reads the CI result of a commit whose tree equals the reviewed tree; the PR is marked ready before enqueue.
  Architecture change: amends ADR 0017 and ADR 0021 (Q-4).

In the context of a queue that already trusts CI on the head, facing a local full run that repeats it, we decided that a green CI run counts as the proof when its commit's tree equals the local tree, with the PR opened as a draft before phase 6, to achieve one full run per tree, accepting a draft PR earlier in each lane. — 2026-12-10

## Q-3 · Does a proof also stand for the attempt verification and repair's full fallback?

asked: 2026-12-10
answer: "1, aber ist das nich auch redundant: vor dem Phase-6-Review, bei der vollen Prüfung eines Implementierungs-Versuchs und als Rückfall einer Reparatur. — option 1: Für alle drei (Empfohlen), one shared store; whoever needs a full run on the same tree takes the existing one (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
research_items:
  - 273fae9ab64781fe697f569ebbdc4cd0/H-6
  - 273fae9ab64781fe697f569ebbdc4cd0/H-25
  - 273fae9ab64781fe697f569ebbdc4cd0/H-38
  - 273fae9ab64781fe697f569ebbdc4cd0/H-50
context: |
  Topic: the reach of a proof: phase-6 entry only, or also the full-mode verification of an implementation attempt and repair's full fallback.
  Intention: whoever needs a full run on a proven tree takes the proof; the maintainer also asks whether the three places that demand a full run are themselves redundant.
  Today: three places start a full `make verify`: before the phase-6 review, the full-mode verification of an implement attempt, and repair's fallback to a full run. The orchestrator recommended one shared proof store for all three.
  Repository change: one proof store read by all three places. The spec answers the maintainer's added question explicitly: which of the three places can still start a run of its own after this change, and why.
  Architecture change: amends ADR 0017 and ADR 0021 (Q-4).

In the context of three places that each start a full verify, facing the maintainer's question whether they are redundant, we decided on one shared proof store for all three and an explicit spec statement of which place may still run its own, to achieve one full run per tree, accepting that the spec must justify every remaining run. — 2026-12-10

## Q-4 · Dated amendments or a new ADR?

asked: 2026-12-10
answer: "Datierte Nachträge (Empfohlen) (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
research_items:
  - 273fae9ab64781fe697f569ebbdc4cd0/H-5
  - 273fae9ab64781fe697f569ebbdc4cd0/H-15
  - 273fae9ab64781fe697f569ebbdc4cd0/H-23
  - 273fae9ab64781fe697f569ebbdc4cd0/H-24
  - 273fae9ab64781fe697f569ebbdc4cd0/H-28
  - 273fae9ab64781fe697f569ebbdc4cd0/H-30
  - 273fae9ab64781fe697f569ebbdc4cd0/H-33
  - 273fae9ab64781fe697f569ebbdc4cd0/H-57
context: |
  Topic: the form of the architecture record for the proof-per-tree rule.
  Intention: the rule is found where the full-verify rule already stands.
  Today: ADR 0017 and ADR 0021 (and ADR 0025, decision 3) hold the rule that phase 6 starts with a fresh full verify; review-scoped-recheck amended them with dated amendments. The orchestrator recommended dated amendments.
  Repository change: dated amendments to ADR 0017, ADR 0021 and ADR 0025 decision 3; no new ADR.
  Architecture change: the amendments themselves.

In the context of an existing full-verify rule in three ADRs, facing a change to that rule, we decided on dated amendments to those ADRs, to achieve one place to read the rule, accepting longer ADRs. — 2026-12-10

## Q-5 · Re-check cap: per change or per lane, and is N3 coded here?

asked: 2026-12-10
answer: "1, aber der runner und die ergebnisse der prüfung müssen kompatible sein, nutzt gegenfalls jinja oder pydantic oder was anderes — option 1: Pro Change, als Code (Empfohlen), at most three re-checks per change, then the maintainer; the runner checks the progress condition N3 itself (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
research_items:
  - 273fae9ab64781fe697f569ebbdc4cd0/H-12
  - 273fae9ab64781fe697f569ebbdc4cd0/H-20
  - 273fae9ab64781fe697f569ebbdc4cd0/H-42
  - 273fae9ab64781fe697f569ebbdc4cd0/H-73
context: |
  Topic: how phase-6 re-checks are counted and whether the N3 progress condition becomes code.
  Intention: the runner stops after three re-checks per change and checks progress itself; the review results have a fixed machine-readable form the runner reads safely, so the counter and the progress check do not depend on free text. The maintainer leaves the library open (a schema, e.g. pydantic; templates, e.g. jinja; or another).
  Today: the night rule "no fourth phase-6 re-check without the maintainer" is a human rule; N3 (maintainer, 2026-12-10: strictly fewer open findings than the round before and no new fix-r finding from the lane's own repair) is not checked by code; review rows are Markdown tables the runner parses. The orchestrator recommended per change, at most three, N3 as code.
  Repository change: a per-change re-check counter and an N3 check in the runner, reading review results through a declared schema.
  Architecture change: amends ADR 0017 and ADR 0021 (Q-4).

In the context of a re-check limit kept only by people and review results kept as free text, facing runs that need ten re-checks, we decided on at most three re-checks per change with N3 checked by the runner over a declared result schema, to achieve a limit the runner enforces, accepting a schema the review output must meet. — 2026-12-10

## Q-6 · Class: feature or architectural?

asked: 2026-12-10
answer: "Feature (Empfohlen) (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
research_items:
  - 273fae9ab64781fe697f569ebbdc4cd0/H-26
  - 273fae9ab64781fe697f569ebbdc4cd0/H-29
  - 273fae9ab64781fe697f569ebbdc4cd0/H-36
context: |
  Topic: the class of this change.
  Intention: the class matches the size of the architecture change.
  Today: the change amends existing ADRs (Q-4) and adds no new one. The orchestrator recommended feature.
  Repository change: the change runs with class feature.
  Architecture change: none beyond Q-4.

In the context of a change that amends existing ADRs only, facing the choice of class, we decided on feature, to achieve the feature workflow's gates, accepting no architectural-class review. — 2026-12-10

## Q-7 · The 55 detail items of the research run: take the orchestrator's recommendations?

asked: 2026-12-10, night run 2026-12-10-a, through the watch session
answer: "Empfehlungen übernehmen (Empfohlen) — option (a): the orchestrator's recommendations below, in 15 groups, are the answer; the alternative to re-slice was offered and not taken (maintainer, relayed by the watch session, 2026-12-10)"
answered_by: maintainer
status: answered
research_items:
  - 273fae9ab64781fe697f569ebbdc4cd0/H-3
  - 273fae9ab64781fe697f569ebbdc4cd0/H-4
  - 273fae9ab64781fe697f569ebbdc4cd0/H-7
  - 273fae9ab64781fe697f569ebbdc4cd0/H-9
  - 273fae9ab64781fe697f569ebbdc4cd0/H-10
  - 273fae9ab64781fe697f569ebbdc4cd0/H-13
  - 273fae9ab64781fe697f569ebbdc4cd0/H-14
  - 273fae9ab64781fe697f569ebbdc4cd0/H-16
  - 273fae9ab64781fe697f569ebbdc4cd0/H-17
  - 273fae9ab64781fe697f569ebbdc4cd0/H-21
  - 273fae9ab64781fe697f569ebbdc4cd0/H-22
  - 273fae9ab64781fe697f569ebbdc4cd0/H-27
  - 273fae9ab64781fe697f569ebbdc4cd0/H-31
  - 273fae9ab64781fe697f569ebbdc4cd0/H-34
  - 273fae9ab64781fe697f569ebbdc4cd0/H-35
  - 273fae9ab64781fe697f569ebbdc4cd0/H-37
  - 273fae9ab64781fe697f569ebbdc4cd0/H-39
  - 273fae9ab64781fe697f569ebbdc4cd0/H-43
  - 273fae9ab64781fe697f569ebbdc4cd0/H-44
  - 273fae9ab64781fe697f569ebbdc4cd0/H-45
  - 273fae9ab64781fe697f569ebbdc4cd0/H-46
  - 273fae9ab64781fe697f569ebbdc4cd0/H-47
  - 273fae9ab64781fe697f569ebbdc4cd0/H-48
  - 273fae9ab64781fe697f569ebbdc4cd0/H-49
  - 273fae9ab64781fe697f569ebbdc4cd0/H-51
  - 273fae9ab64781fe697f569ebbdc4cd0/H-52
  - 273fae9ab64781fe697f569ebbdc4cd0/H-53
  - 273fae9ab64781fe697f569ebbdc4cd0/H-54
  - 273fae9ab64781fe697f569ebbdc4cd0/H-55
  - 273fae9ab64781fe697f569ebbdc4cd0/H-56
  - 273fae9ab64781fe697f569ebbdc4cd0/H-58
  - 273fae9ab64781fe697f569ebbdc4cd0/H-59
  - 273fae9ab64781fe697f569ebbdc4cd0/H-61
  - 273fae9ab64781fe697f569ebbdc4cd0/H-62
  - 273fae9ab64781fe697f569ebbdc4cd0/H-63
  - 273fae9ab64781fe697f569ebbdc4cd0/H-64
  - 273fae9ab64781fe697f569ebbdc4cd0/H-65
  - 273fae9ab64781fe697f569ebbdc4cd0/H-67
  - 273fae9ab64781fe697f569ebbdc4cd0/H-68
  - 273fae9ab64781fe697f569ebbdc4cd0/H-71
  - 273fae9ab64781fe697f569ebbdc4cd0/H-72
  - 273fae9ab64781fe697f569ebbdc4cd0/H-74
  - 273fae9ab64781fe697f569ebbdc4cd0/H-75
  - 273fae9ab64781fe697f569ebbdc4cd0/H-76
  - 273fae9ab64781fe697f569ebbdc4cd0/H-78
  - 273fae9ab64781fe697f569ebbdc4cd0/H-79
  - 273fae9ab64781fe697f569ebbdc4cd0/H-80
  - 273fae9ab64781fe697f569ebbdc4cd0/H-81
  - 273fae9ab64781fe697f569ebbdc4cd0/H-83
  - 273fae9ab64781fe697f569ebbdc4cd0/H-84
  - 273fae9ab64781fe697f569ebbdc4cd0/H-85
  - 273fae9ab64781fe697f569ebbdc4cd0/H-87
  - 273fae9ab64781fe697f569ebbdc4cd0/H-88
  - 273fae9ab64781fe697f569ebbdc4cd0/H-89
  - 273fae9ab64781fe697f569ebbdc4cd0/H-90
context: |
  Topic: the research run 273fae9a left 90 open decision items; Q-1..Q-6 cover 35. The research-handoff gate closes an item only by a maintainer-answered record, so the other 55 wait for this one answer.
  Intention: one answer settles the details, so the change can be drafted; the draft attempt of 2026-12-10 (job 20261210T221446Z-90bce6) wrote spec, plan and design and failed only on this gate.
  Today: review-scoped-recheck (#536) and phase6-mark-meaning (#535) are merged on main.
  Options: (a, recommended) take the recommendations below as written; (b) the maintainer answers item by item; (c) re-slice: a first change only stores and reads the proof, the doctrine texts follow.
  Recommendations, one line per group (item numbers are H-<n> of run 273fae9a):
  - H-3, H-47, H-51, H-53, H-55, H-56, H-59: order — review-scoped-recheck and phase6-mark-meaning are merged; this change amends their merged texts (criterion 5, ladder-next-step criterion 11) in its own decision pull request; no hold.
  - H-4, H-74, H-75, H-79, H-86 already linked: proof key — `verify_run.tree_snapshot` content of the committed tree plus decisions/gates.yaml, requirements-ci.txt and the Python version; a dirty path outside the change's findings.md audit lines makes no proof.
  - H-7: a bare `make verify` outside `full_verify` records no tree identity and is no proof.
  - H-9, H-10, H-13, H-14, H-83, H-84, H-87: no caching tool, no partial reuse, no external guidance and no later search session; the cap comes from Q-5.
  - H-16, H-21, H-46, H-65, H-67, H-68, H-71, H-72: the pinned needles and contradiction strings move with the sentences they pin, in the same pull request; SCOPED_DOCTRINE keys are repointed by whoever archives a change.
  - H-17, H-39, H-76, H-78: one choke point — `full_verify` writes the proof under the verify lock, `require_fresh_full_verification` reads it; a new schema-validated JSON store (Q-5's schema wish) beside the duration history; an unreadable store or unknown key falls back to a full run.
  - H-22, H-54, H-88: the queue keeps its existing `checks` condition; no new queue condition.
  - H-27, H-31, H-85: the cap of three phase-6 re-checks per change sits beside the review-loop round limits, is written into the ADR amendment, and is counted by its own runner counter, not by `review_round_open`.
  - H-34, H-37, H-43, H-44, H-45, H-52, H-81, H-89, H-90: one decision pull request carries ADR 0017, 0021, 0025 decision 3, ladder-next-step criterion 11, the AGENTS.md 4b row, docs/WORKFLOW.md and both prompts; the kit carries the doctrine with its code or neither.
  - H-35, H-62: the text fix targets the sentence now in docs/WORKFLOW.md "Hand repairs by the orchestrator".
  - H-48: the single full run after the last clean re-check meets criterion 11.
  - H-49: phase6-mark-meaning is merged; no parallel edit.
  - H-58, H-61, H-64: ADR 0017's dated history stays as written; the amendment records the same-day reversal of 2026-12-09.
  - H-63: the counts stay dated evidence with their windows.
  - H-80: taking a proof skips `hold_admission`; the two-slot rule applies to runs that run.
  Repository change: the details above, written into spec, plan and the decision pull request.
  Architecture change: within Q-4.

In the context of 55 detail items a research run left open, facing a gate that closes each only by the maintainer's answer, we decided to take the orchestrator's recommendations in 15 groups, to achieve a draftable change without re-slicing, accepting one large decision pull request whose details spec review and phase 6 still check. — 2026-12-10

## Q-8 · Keep the two neighbour specs H-91 and H-92 name

asked: 2026-12-10, night run 2026-12-10-a
answer: "Ja, aber nach dem Umbau"
answered_by: maintainer
status: answered
research_items:
  - 273fae9ab64781fe697f569ebbdc4cd0/H-91
  - 273fae9ab64781fe697f569ebbdc4cd0/H-92
research_neighbours: {keep: [plans/changes/archive/2026-12-07-ladder-next-step/spec.md, plans/changes/review-scoped-recheck/spec.md]}
context: |
  Topic: two neighbour items of run 273fae9a: H-91 (ladder-next-step spec, contradicts) and H-92 (review-scoped-recheck spec, contradicts).
  Intention: the spec's neighbours list names the two changes whose texts this change amends.
  Today: the orchestrator's count of open items missed these two (its parser read only one-word kinds), so Q-7 put 55 items to the maintainer, not 57; he answered Q-7 on 2026-12-10 and is away until 2026-12-11. Group 1 of Q-7 says this change amends the merged texts of both changes (criterion 5, ladder-next-step criterion 11). The watch session agreed in substance and objected to filing the two under his answer; the research-handoff gate admits no agent waiver, so this record does not close them and the lane waits for his confirmation.
  Confirmation: the maintainer confirmed the keep on 2026-12-10 about 23:45Z, in his dialogue with the watch session, relayed by the watch session ("Ja, aber nach dem Umbau"); until then this record stood as the orchestrator's decision, discussed with the watch session. The lane starts again only after the split of `scripts/stage2.py` (bead coding-harness-vg9).
  Repository change: both specs stay in the spec's neighbours list.
  Architecture change: none.

In the context of two neighbour items the count for Q-7 missed, facing a gate that admits no agent waiver and a maintainer away until 2026-12-11, we decided to record the keep as the orchestrator's, discussed with the watch session, and leave the items open for his confirmation, to achieve an honest record, accepting that the lane waits. — 2026-12-10
