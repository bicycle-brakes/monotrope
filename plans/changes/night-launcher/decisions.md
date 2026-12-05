---
title: "Decisions — night-launcher"
class: feature
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# night launcher — Decisions

Phase 1a for `night-launcher` (bead `coding-harness-a6ns.5`). The maintainer answered questions 7 to 11 of the interview of 2026-12-04 in the conversation, in German; the answers stand in the bead notes and are recorded here. Each record links the items of the complete research run `79ba679a3c1a0dd7555889feb33369c7` that its answer closes. The remaining 79 items wait for further maintainer answers.

The maintainer added on 2026-12-04, while answering question 13: "Achte dabei aufs Kit." What this change builds must work in repositories that receive the kit: models and routes are declared per repository, no model name or home path is fixed in code, and the kit manifest and the empty-repository probe cover it.

## Q-1 · What "OpenCode" means for the launcher

asked: 2026-12-04
answer: "A, but so that I can really switch to OpenCode one day"
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-7
  - 79ba679a3c1a0dd7555889feb33369c7/H-21
  - 79ba679a3c1a0dd7555889feb33369c7/H-37
  - 79ba679a3c1a0dd7555889feb33369c7/H-65
  - 79ba679a3c1a0dd7555889feb33369c7/H-71
  - 79ba679a3c1a0dd7555889feb33369c7/H-72
context: |
  Topic: whether the launcher starts the OpenCode program or OpenCode's models.
  Intention: night runs for every harness the maintainer uses.
  Today: ADR 0012 says the OpenCode program is never called; opencode-go/<model> ids start the pinned Pi.
  Repository change: an adapter per harness in the launcher; OpenCode models run through the Pi adapter.
  Architecture change: none beyond the adapter layer.

In the context of a launcher for every harness, facing the choice between an OpenCode program adapter and OpenCode models through Pi, we decided that OpenCode models run through Pi now and the launcher keeps one adapter per harness, to allow a real switch to the OpenCode program later without a rebuild, accepting that using the program then needs a change of ADR 0012 — 2026-12-04

## Q-2 · How Codex starts unattended

asked: 2026-12-04
answer: "C — Codex gets the same guard hook as Claude Code plus its sandbox; a live test must show the hook blocks a forbidden command in an unattended run before Codex may start at night"
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-27
  - 79ba679a3c1a0dd7555889feb33369c7/H-38
  - 79ba679a3c1a0dd7555889feb33369c7/H-53
  - 79ba679a3c1a0dd7555889feb33369c7/H-54
  - 79ba679a3c1a0dd7555889feb33369c7/H-57
  - 79ba679a3c1a0dd7555889feb33369c7/H-63
  - 79ba679a3c1a0dd7555889feb33369c7/H-68
  - 79ba679a3c1a0dd7555889feb33369c7/H-105
  - 79ba679a3c1a0dd7555889feb33369c7/H-114
context: |
  Topic: Codex in the night launcher.
  Intention: Codex nights without approval questions and with the same protection.
  Today: the decision of 2026-11-25 allows only harnesses with a verified hook before each tool call; measured on codex-cli 0.171.0 on 2026-12-04: hooks are stable and on, the binary knows PreToolUse, codex execpolicy reports a forbidden prefix rule.
  Repository change: a Codex adapter that registers the guard hook and starts in the sandbox; a live test.
  Architecture change: none; no exception from the decision of 2026-11-25.

In the context of unattended Codex runs, facing the choice between a sandbox alone, no Codex at night and a PreToolUse guard hook, we decided on the guard hook plus the sandbox, gated by a live test, to keep one protection level across harnesses, accepting that Codex nights wait for that test — 2026-12-04

## Q-3 · Where the one launcher lives

asked: 2026-12-04
answer: "scripts/ — settled by the maintainer's words of 2026-12-04 on coding-harness-oswk, 'Das muss auch auf andere repos übertragbar sein'"
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-3
  - 79ba679a3c1a0dd7555889feb33369c7/H-4
  - 79ba679a3c1a0dd7555889feb33369c7/H-6
  - 79ba679a3c1a0dd7555889feb33369c7/H-18
  - 79ba679a3c1a0dd7555889feb33369c7/H-20
  - 79ba679a3c1a0dd7555889feb33369c7/H-22
  - 79ba679a3c1a0dd7555889feb33369c7/H-40
  - 79ba679a3c1a0dd7555889feb33369c7/H-44
  - 79ba679a3c1a0dd7555889feb33369c7/H-47
  - 79ba679a3c1a0dd7555889feb33369c7/H-81
  - 79ba679a3c1a0dd7555889feb33369c7/H-107
context: |
  Topic: the launcher's place.
  Intention: the launcher travels with the kit to other repositories.
  Today: tools/claude-code/night.py and tools/antigravity/night.py; tools/ is bestand in the kit manifest and never reaches a receiving repository.
  Repository change: one launcher under scripts/; both existing launchers become thin calls of it.
  Architecture change: a new kit entry point.

In the context of two harness-specific launchers, facing the choice between scripts/ and tools/, we decided on scripts/ with the old launchers as thin calls, to make the launcher travel with the kit, accepting a larger change with CI callers and kit roles — 2026-12-04

## Q-4 · One rule list or one per harness

asked: 2026-12-04
answer: "A — one rule list (scripts/agent_policy.py) for every harness; what a harness cannot express becomes a deny"
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-9
  - 79ba679a3c1a0dd7555889feb33369c7/H-10
  - 79ba679a3c1a0dd7555889feb33369c7/H-11
  - 79ba679a3c1a0dd7555889feb33369c7/H-15
  - 79ba679a3c1a0dd7555889feb33369c7/H-17
  - 79ba679a3c1a0dd7555889feb33369c7/H-42
  - 79ba679a3c1a0dd7555889feb33369c7/H-84
  - 79ba679a3c1a0dd7555889feb33369c7/H-91
  - 79ba679a3c1a0dd7555889feb33369c7/H-93
  - 79ba679a3c1a0dd7555889feb33369c7/H-96
  - 79ba679a3c1a0dd7555889feb33369c7/H-97
context: |
  Topic: where permission rules come from for each harness.
  Intention: one place to change a rule.
  Today: scripts/agent_policy.py renders Claude Code settings; Codex, OpenCode and Pi have no rendering.
  Repository change: each adapter renders its harness's configuration from the one list.
  Architecture change: none.

In the context of several harnesses with different permission mechanisms, facing the choice between one rule list and one list per harness, we decided on one list, to keep rules from drifting, accepting that what a harness cannot express becomes a deny — 2026-12-04

## Q-5 · Whether the runner's own model calls carry HARNESS_UNATTENDED

asked: 2026-12-04
answer: "B, against the recommendation — the model calls the runner starts carry HARNESS_UNATTENDED=1 too"
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-2
  - 79ba679a3c1a0dd7555889feb33369c7/H-5
  - 79ba679a3c1a0dd7555889feb33369c7/H-16
  - 79ba679a3c1a0dd7555889feb33369c7/H-19
  - 79ba679a3c1a0dd7555889feb33369c7/H-49
  - 79ba679a3c1a0dd7555889feb33369c7/H-77
context: |
  Topic: the unattended marker in the runner's children.
  Intention: one signal for every unattended process.
  Today: foreign_env builds the children's environment from ENV_ALLOW without the marker.
  Repository change: the runner sets HARNESS_UNATTENDED=1 in the environment of its model calls.
  Architecture change: none.

In the context of the unattended marker, facing the choice between marking only launched sessions and marking the runner's own calls too, we decided to mark the runner's calls too, to have one kind of unattended child, accepting a change in scripts/stage2.py's child environment — 2026-12-04
