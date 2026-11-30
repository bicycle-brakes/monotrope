---
title: "Decisions — bd-trust-check"
category: decisions
status: draft
implementation_status: none
date: 2026-11-27
created: 2026-11-27
last_reviewed: 2026-11-27
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-5ane.2
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-27", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, security, hooks, tracker]
---

# Decisions — bd-trust-check

Phase-1a record for `bd-trust-check` (bead `coding-harness-5ane.2`).

## SKIP · interview

status: skipped
reason: "Bounded security fix from the verified PR #437 audit (S-5), run autonomously under the maintainer's bounded standing grant (2026-11-25). The bead (maintainer-written, 2026-11-24) already decides the policy: a repository-local tools/bd runs only for repositories on an explicit trusted list in a harness-neutral location, otherwise the bd on PATH or nothing, and blank lines in the trust file are ignored. Left to the spec as reversible [DETAIL] choices: the list's exact path and line format (preferring one file under XDG_CONFIG_HOME that every harness reads, matched on the origin URL like the existing handover trust file), and whether the Antigravity hook's origin/main-ancestry check (trusted_for_repo_tools) is kept beside it. No architectural choice is open."

## Q-1 · Fourth spec-review round

asked: 2026-11-29
answer: "authorized — the maintainer answered on 2026-11-29 in the Claude Code session (ich gebe die vierte runde frei): one fourth spec-review round of the final draft, because the spec changed after round three to settle its rows."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec changed after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three.
  Repository change: none.
  Architecture change: none.

In the context of a spec changed after its third review, facing an unreviewed contract, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-11-29

## Q-2 · Ambiguity S-22 (trust list missing or unreadable)

asked: 2026-11-30
answer: "Reading A: AC7's warning replaces AC8's skip report; the start hook's additionalContext says 'beads not read: trust check unavailable'. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-22 of bd-trust-check.
  Intention: one report, not two, when the trust list cannot be read.
  Today: AC7 and AC8 both claim the missing or unreadable trust list.
  Repository change: plans/changes/bd-trust-check/spec.md AC7 and AC8 in the final draft.
  Architecture change: none.

In the context of a trust list that is missing or unreadable, facing two acceptance criteria that both report it, we decided that AC7's warning replaces AC8's skip report, to achieve one testable report, accepting that the skip report never appears for that case — 2026-11-30

## Q-3 · Ambiguity S-23 (start hook output on a trust skip)

asked: 2026-11-30
answer: "Reading B: on a trust skip the start hook prints its own SessionStart JSON with the note in additionalContext; that JSON plus the one stderr line count as one report. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-23 of bd-trust-check.
  Intention: the agent sees why beads were not read.
  Today: the spec leaves open whether the hook writes to stdout on a trust skip.
  Repository change: plans/changes/bd-trust-check/spec.md in the final draft; the start hook.
  Architecture change: none.

In the context of a start hook that skips bd in an untrusted repository, facing an open stdout contract, we decided on its own SessionStart JSON with the note in additionalContext, to achieve a skip the agent can read, accepting JSON plus one stderr line as one report — 2026-11-30

## Q-4 · Ambiguity S-24 (display language)

asked: 2026-11-30
answer: "Reading B: house rule 1 — run-time texts shown to the maintainer are German; the tests assert the German wording. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-24 of bd-trust-check.
  Intention: one language for the status line and hook texts, fixed by tests.
  Today: the spec quotes texts in two languages.
  Repository change: plans/changes/bd-trust-check/spec.md in the final draft; the texts and their tests.
  Architecture change: none.

In the context of texts the maintainer reads at run time, facing two languages in the spec, we decided on German run-time texts asserted by the tests, to achieve one testable wording, accepting German strings in the code — 2026-11-30

## Q-5 · Ambiguity S-25 (relative XDG_CONFIG_HOME)

asked: 2026-11-30
answer: "Reading B: the XDG rule — a relative XDG_CONFIG_HOME is ignored and the trust list is read from $HOME/.config; otherwise a repository could point the variable at itself and trust itself. The maintainer took the orchestrator's recommendation on 2026-11-30 in the Claude Code session (\"Deine Empfehlungen\")."
answered_by: maintainer
status: answered
context: |
  Topic: spec-review round 4 row S-25 of bd-trust-check.
  Intention: no repository can make itself trusted.
  Today: the spec does not say how a relative XDG_CONFIG_HOME resolves.
  Repository change: plans/changes/bd-trust-check/spec.md in the final draft; the trust-list lookup and a test.
  Architecture change: none.

In the context of locating the trust list, facing a relative XDG_CONFIG_HOME that would resolve inside the repository, we decided to ignore a relative value and read $HOME/.config as the XDG rule says, to achieve a trust list no repository controls, accepting that a relative setting is silently not honoured — 2026-11-30
