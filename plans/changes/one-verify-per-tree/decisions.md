---
title: "Decisions — one-verify-per-tree"
category: decisions
class: feature
status: draft
implementation_status: none
date: 2026-12-10
created: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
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
context: |
  Topic: the class of this change.
  Intention: the class matches the size of the architecture change.
  Today: the change amends existing ADRs (Q-4) and adds no new one. The orchestrator recommended feature.
  Repository change: the change runs with class feature.
  Architecture change: none beyond Q-4.

In the context of a change that amends existing ADRs only, facing the choice of class, we decided on feature, to achieve the feature workflow's gates, accepting no architectural-class review. — 2026-12-10
