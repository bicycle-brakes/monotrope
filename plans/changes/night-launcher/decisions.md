---
title: "Decisions — night-launcher"
class: architectural
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-08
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

## Q-6 · N1: Class and ADR

asked: 2026-12-05
answer: "A — class architectural with its own new ADR: one entry point replaces two launchers and travels with the kit; the number is the next free one when it merges."
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-25
  - 79ba679a3c1a0dd7555889feb33369c7/H-26
  - 79ba679a3c1a0dd7555889feb33369c7/H-30
  - 79ba679a3c1a0dd7555889feb33369c7/H-31
  - 79ba679a3c1a0dd7555889feb33369c7/H-32
  - 79ba679a3c1a0dd7555889feb33369c7/H-35
  - 79ba679a3c1a0dd7555889feb33369c7/H-36
  - 79ba679a3c1a0dd7555889feb33369c7/H-43
  - 79ba679a3c1a0dd7555889feb33369c7/H-108
  - 79ba679a3c1a0dd7555889feb33369c7/H-112
context: |
  Topic: grouped question N1 (Class and ADR) of the research run 79ba679a, recorded in bead coding-harness-a6ns.5 on 2026-12-05.
  Intention: nine grouped questions close the 79 research items that Q-1 to Q-5 left open; only a maintainer answer closes an item.
  Today: two separate launchers (~/.claude/night.py and tools/antigravity/night.py) and the agy-night shell function.
  Repository change: as stated in the answer.
  Architecture change: one entry point for every harness (N1), within the repository's central rule list (N4).

In the context of a launcher change parked on nine grouped questions, facing research items only the maintainer can close, we decided N1 as answered (A), to let the change go to its draft, accepting the downside named in the grouped question — 2026-12-07

## Q-7 · N2: Neighbours

asked: 2026-12-05
answer: "A — this change supersedes the launcher criteria of agent-policy-list (10, 11) and night-stall-guard (7, 8, its non-goal on Codex/Pi permissions), named in the spec; it builds on the merged agent-policy-list code."
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-52
  - 79ba679a3c1a0dd7555889feb33369c7/H-55
  - 79ba679a3c1a0dd7555889feb33369c7/H-56
  - 79ba679a3c1a0dd7555889feb33369c7/H-59
  - 79ba679a3c1a0dd7555889feb33369c7/H-61
  - 79ba679a3c1a0dd7555889feb33369c7/H-64
  - 79ba679a3c1a0dd7555889feb33369c7/H-110
  - 79ba679a3c1a0dd7555889feb33369c7/H-113
  - 79ba679a3c1a0dd7555889feb33369c7/H-121
  - 79ba679a3c1a0dd7555889feb33369c7/H-122
research_neighbours: {keep: [plans/changes/agent-policy-list/spec.md, plans/changes/archive/2026-11-16-night-stall-guard/spec.md], drop: [], add: []}
context: |
  Topic: grouped question N2 (Neighbours) of the research run 79ba679a, recorded in bead coding-harness-a6ns.5 on 2026-12-05.
  Intention: nine grouped questions close the 79 research items that Q-1 to Q-5 left open; only a maintainer answer closes an item.
  Today: two separate launchers (~/.claude/night.py and tools/antigravity/night.py) and the agy-night shell function.
  Repository change: as stated in the answer.
  Architecture change: one entry point for every harness (N1), within the repository's central rule list (N4).

In the context of a launcher change parked on nine grouped questions, facing research items only the maintainer can close, we decided N2 as answered (A), to let the change go to its draft, accepting the downside named in the grouped question — 2026-12-07

## Q-8 · N3: Antigravity

asked: 2026-12-05
answer: "A — tools/antigravity/night.py becomes a thin call; the agy-night shell function is replaced by the documented command; Antigravity counts as supported only after its host check is recorded."
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-24
  - 79ba679a3c1a0dd7555889feb33369c7/H-51
  - 79ba679a3c1a0dd7555889feb33369c7/H-62
  - 79ba679a3c1a0dd7555889feb33369c7/H-70
  - 79ba679a3c1a0dd7555889feb33369c7/H-83
  - 79ba679a3c1a0dd7555889feb33369c7/H-106
  - 79ba679a3c1a0dd7555889feb33369c7/H-109
  - 79ba679a3c1a0dd7555889feb33369c7/H-111
context: |
  Topic: grouped question N3 (Antigravity) of the research run 79ba679a, recorded in bead coding-harness-a6ns.5 on 2026-12-05.
  Intention: nine grouped questions close the 79 research items that Q-1 to Q-5 left open; only a maintainer answer closes an item.
  Today: two separate launchers (~/.claude/night.py and tools/antigravity/night.py) and the agy-night shell function.
  Repository change: as stated in the answer.
  Architecture change: one entry point for every harness (N1), within the repository's central rule list (N4).

In the context of a launcher change parked on nine grouped questions, facing research items only the maintainer can close, we decided N3 as answered (A), to let the change go to its draft, accepting the downside named in the grouped question — 2026-12-07

## Q-9 · N4: Checks and gates

asked: 2026-12-05
answer: "A — agent-policy-drift covers every rendered harness configuration and a test ties CAN_ASK, PARSERS and REGISTRATIONS; the decisions/gates.yaml edit goes in a decision pull request the orchestrator writes; the launcher is a protected input like the hooks. Added: 'Es soll den Prinzipien der Modularität und denen der Zentralität folgen' — central: one rule list and one gate; modular: each harness is one self-contained adapter (its CAN_ASK entry, parser and registration) that plugs into them."
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-29
  - 79ba679a3c1a0dd7555889feb33369c7/H-33
  - 79ba679a3c1a0dd7555889feb33369c7/H-39
  - 79ba679a3c1a0dd7555889feb33369c7/H-45
  - 79ba679a3c1a0dd7555889feb33369c7/H-74
  - 79ba679a3c1a0dd7555889feb33369c7/H-75
  - 79ba679a3c1a0dd7555889feb33369c7/H-76
  - 79ba679a3c1a0dd7555889feb33369c7/H-79
  - 79ba679a3c1a0dd7555889feb33369c7/H-80
  - 79ba679a3c1a0dd7555889feb33369c7/H-86
context: |
  Topic: grouped question N4 (Checks and gates) of the research run 79ba679a, recorded in bead coding-harness-a6ns.5 on 2026-12-05.
  Intention: nine grouped questions close the 79 research items that Q-1 to Q-5 left open; only a maintainer answer closes an item.
  Today: two separate launchers (~/.claude/night.py and tools/antigravity/night.py) and the agy-night shell function.
  Repository change: as stated in the answer.
  Architecture change: one entry point for every harness (N1), within the repository's central rule list (N4).

In the context of a launcher change parked on nine grouped questions, facing research items only the maintainer can close, we decided N4 as answered (A), to let the change go to its draft, accepting the downside named in the grouped question — 2026-12-07

## Q-10 · N5: Documents

asked: 2026-12-05
answer: "A — the change edits the host table and Night runs in docs/WORKFLOW.md and names one launch command; the AGENTS.md sentence is proposed in the pull request; the Claude Code host check is recorded before its row counts."
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-28
  - 79ba679a3c1a0dd7555889feb33369c7/H-34
  - 79ba679a3c1a0dd7555889feb33369c7/H-41
  - 79ba679a3c1a0dd7555889feb33369c7/H-50
  - 79ba679a3c1a0dd7555889feb33369c7/H-58
  - 79ba679a3c1a0dd7555889feb33369c7/H-66
  - 79ba679a3c1a0dd7555889feb33369c7/H-69
  - 79ba679a3c1a0dd7555889feb33369c7/H-73
  - 79ba679a3c1a0dd7555889feb33369c7/H-78
context: |
  Topic: grouped question N5 (Documents) of the research run 79ba679a, recorded in bead coding-harness-a6ns.5 on 2026-12-05.
  Intention: nine grouped questions close the 79 research items that Q-1 to Q-5 left open; only a maintainer answer closes an item.
  Today: two separate launchers (~/.claude/night.py and tools/antigravity/night.py) and the agy-night shell function.
  Repository change: as stated in the answer.
  Architecture change: one entry point for every harness (N1), within the repository's central rule list (N4).

In the context of a launcher change parked on nine grouped questions, facing research items only the maintainer can close, we decided N5 as answered (A), to let the change go to its draft, accepting the downside named in the grouped question — 2026-12-07

## Q-11 · N6: Wake and recovery

asked: 2026-12-05
answer: "A — no self-wake: the 30-minute wake stays outside the harness (ADR 0026); a prompt the overlay cannot deny ends the session and the watchdog restarts it."
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-46
  - 79ba679a3c1a0dd7555889feb33369c7/H-60
  - 79ba679a3c1a0dd7555889feb33369c7/H-92
context: |
  Topic: grouped question N6 (Wake and recovery) of the research run 79ba679a, recorded in bead coding-harness-a6ns.5 on 2026-12-05.
  Intention: nine grouped questions close the 79 research items that Q-1 to Q-5 left open; only a maintainer answer closes an item.
  Today: two separate launchers (~/.claude/night.py and tools/antigravity/night.py) and the agy-night shell function.
  Repository change: as stated in the answer.
  Architecture change: one entry point for every harness (N1), within the repository's central rule list (N4).

In the context of a launcher change parked on nine grouped questions, facing research items only the maintainer can close, we decided N6 as answered (A), to let the change go to its draft, accepting the downside named in the grouped question — 2026-12-08

## Q-12 · N7: Start forms

asked: 2026-12-05
answer: "A — unattended Codex and Pi sessions start through scripts/stage2.py session and its cli_argv forms (ADR 0012); bypass-flag refusals are one shared list."
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-1
  - 79ba679a3c1a0dd7555889feb33369c7/H-23
  - 79ba679a3c1a0dd7555889feb33369c7/H-48
  - 79ba679a3c1a0dd7555889feb33369c7/H-90
  - 79ba679a3c1a0dd7555889feb33369c7/H-98
  - 79ba679a3c1a0dd7555889feb33369c7/H-99
  - 79ba679a3c1a0dd7555889feb33369c7/H-101
  - 79ba679a3c1a0dd7555889feb33369c7/H-104
context: |
  Topic: grouped question N7 (Start forms) of the research run 79ba679a, recorded in bead coding-harness-a6ns.5 on 2026-12-05.
  Intention: nine grouped questions close the 79 research items that Q-1 to Q-5 left open; only a maintainer answer closes an item.
  Today: two separate launchers (~/.claude/night.py and tools/antigravity/night.py) and the agy-night shell function.
  Repository change: as stated in the answer.
  Architecture change: one entry point for every harness (N1), within the repository's central rule list (N4).

In the context of a launcher change parked on nine grouped questions, facing research items only the maintainer can close, we decided N7 as answered (A), to let the change go to its draft, accepting the downside named in the grouped question — 2026-12-08

## Q-13 · N8: Small code points

asked: 2026-12-05
answer: "A — the orchestrator settles them as details: an unknown host is refused before any decision; the temporary overlay is removed in every path; exit codes stay 128+signal; only HARNESS_UNATTENDED=1 counts as unattended; the enqueue rule of 2026-11-25 stays."
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-67
  - 79ba679a3c1a0dd7555889feb33369c7/H-82
  - 79ba679a3c1a0dd7555889feb33369c7/H-85
  - 79ba679a3c1a0dd7555889feb33369c7/H-87
  - 79ba679a3c1a0dd7555889feb33369c7/H-88
  - 79ba679a3c1a0dd7555889feb33369c7/H-89
  - 79ba679a3c1a0dd7555889feb33369c7/H-100
  - 79ba679a3c1a0dd7555889feb33369c7/H-115
  - 79ba679a3c1a0dd7555889feb33369c7/H-116
  - 79ba679a3c1a0dd7555889feb33369c7/H-117
  - 79ba679a3c1a0dd7555889feb33369c7/H-118
context: |
  Topic: grouped question N8 (Small code points) of the research run 79ba679a, recorded in bead coding-harness-a6ns.5 on 2026-12-05.
  Intention: nine grouped questions close the 79 research items that Q-1 to Q-5 left open; only a maintainer answer closes an item.
  Today: two separate launchers (~/.claude/night.py and tools/antigravity/night.py) and the agy-night shell function.
  Repository change: as stated in the answer.
  Architecture change: one entry point for every harness (N1), within the repository's central rule list (N4).

In the context of a launcher change parked on nine grouped questions, facing research items only the maintainer can close, we decided N8 as answered (A), to let the change go to its draft, accepting the downside named in the grouped question — 2026-12-08

## Q-14 · N9: Web research

asked: 2026-12-05
answer: "A — no rerun: the change uses the repository's own rule list; no public standard for shared agent permissions was found and none is adopted; inputs of the launcher are treated as untrusted."
answered_by: maintainer
status: answered
research_items:
  - 79ba679a3c1a0dd7555889feb33369c7/H-8
  - 79ba679a3c1a0dd7555889feb33369c7/H-12
  - 79ba679a3c1a0dd7555889feb33369c7/H-13
  - 79ba679a3c1a0dd7555889feb33369c7/H-14
  - 79ba679a3c1a0dd7555889feb33369c7/H-94
  - 79ba679a3c1a0dd7555889feb33369c7/H-95
  - 79ba679a3c1a0dd7555889feb33369c7/H-102
  - 79ba679a3c1a0dd7555889feb33369c7/H-103
  - 79ba679a3c1a0dd7555889feb33369c7/H-119
  - 79ba679a3c1a0dd7555889feb33369c7/H-120
context: |
  Topic: grouped question N9 (Web research) of the research run 79ba679a, recorded in bead coding-harness-a6ns.5 on 2026-12-05.
  Intention: nine grouped questions close the 79 research items that Q-1 to Q-5 left open; only a maintainer answer closes an item.
  Today: two separate launchers (~/.claude/night.py and tools/antigravity/night.py) and the agy-night shell function.
  Repository change: as stated in the answer.
  Architecture change: one entry point for every harness (N1), within the repository's central rule list (N4).

In the context of a launcher change parked on nine grouped questions, facing research items only the maintainer can close, we decided N9 as answered (A), to let the change go to its draft, accepting the downside named in the grouped question — 2026-12-08

## Spec review round 1 — details settled by the orchestrator (2026-12-08); nine rows go to the maintainer (S-5, S-6, S-7, S-8, S-10, S-11, S-15, S-17, S-21)

- **[DETAIL] S-1:** the launcher uses the argument builders of `scripts/stage2_session.py` (`cli_argv`), not the `session` verb's dispatch into a Terminal window: an unattended start is headless in the caller's terminal or tmux window and needs no change name or handover (Q-12, N7).
- **[DETAIL] S-2:** a start through the launcher carries `HARNESS_UNATTENDED=1`; an interactive `stage2.py session` a person starts stays attended.
- **[DETAIL] S-3:** the installed copy `~/.claude/night.py` becomes a thin call of the repository's launcher, as `tools/antigravity/night.py` does (Q-8); `tools/claude-code/install.sh` keeps shipping the thin file.
- **[DETAIL] S-4:** `opencode` is a host entry of its own whose adapter delegates to the Pi adapter today (Q-1: one adapter per harness).
- **[DETAIL] S-9:** both protections are required: a Codex start with only the sandbox, or only the guard, refutes criterion 10.
- **[DETAIL] S-12:** "cannot express" is judged in the host's native configuration; a rule the native configuration cannot render is enforced by the host's pre-tool guard, and where a host has neither, the tool class is denied (Q-4).
- **[DETAIL] S-13:** a host that reads a repository file gets a committed, rendered file under the drift gate; the per-run night settings are a temporary overlay, which a test renders and compares.
- **[DETAIL] S-14:** each adapter starts its host in a non-interactive mode in which a prompt it cannot deny ends the call; the launcher detects nothing by idle time.
- **[DETAIL] S-16:** unchanged from `docs/WORKFLOW.md`: the wake is delivered by the host's own scheduling or background-completion facility or by an external scheduler (ADR 0026); N6 only rules out building on a host-specific self-wake as the one mechanism.
- **[DETAIL] S-18:** no fixed absolute path of one maintainer; looking up the home or configuration directory through the environment stays allowed.
- **[DETAIL] S-19:** SIGINT, SIGTERM and SIGHUP are forwarded to the child; the launcher waits, removes the overlay and exits with 128 plus the signal number.
- **[DETAIL] S-20:** the launcher's host list is derived from the same registry as CAN_ASK, the parsers and the registrations — one inventory, one test.
- **[DETAIL] S-22:** the host table has fixed columns for the limitations: asks the host can express, rules it cannot render natively, self-wake, whether the hook sees the environment, host check recorded.
- **[DETAIL] S-23:** launcher inputs are the command-line arguments, the environment, the settings files and the per-repository declarations; a declaration that names a program is accepted only for the registered host programs.

## Q-15 · L1: which hosts may run at night, and where that is recorded

asked: 2026-12-08
answer: "A — build the launcher for all five hosts, but enable a host only with its proof: one small machine-readable file records per host whether the proof exists; only the maintainer changes it; the launcher reads it and refuses every host without proof. Codex and Pi stay disabled until their proof is recorded."
answered_by: maintainer
status: answered
context: |
  Topic: bead coding-harness-a6ns.5, one night launcher for Claude Code, Antigravity, Codex, Pi and OpenCode (spec-review rows S-5, S-6, S-7).
  Intention: the decision of 2026-11-25 admits at night only hosts with a verified guard before each tool call; for Codex and Pi no such proof is recorded, and criterion 18 of plans/changes/agent-policy-list lists Codex as unsupported. Offered: A build for all five and enable with proof only (recommended), B enable Codex and Pi at once (lifts the 2026-11-25 decision), C build for Claude Code and Antigravity only.
  Today: what is supported stands in a table in the documentation; no program can read it.
  Repository change: one human-decided file holds per host whether its host check and live proof are recorded; the launcher reads it and refuses a host without them.
  Architecture change: admitting a host becomes a checked declaration instead of a sentence in the documentation; in a receiving repository the file lies under monotrope/config/, so every project admits its hosts itself.

In the context of five hosts of which only two have a proven guard, facing a launcher that is meant to serve all of them, we decided to build it for all five and to enable a host only with its recorded proof, and against enabling Codex and Pi at once or building for two hosts only, to keep the security decision of 2026-11-25 in force and make a later host one entry, accepting that Codex and Pi cannot run at night until their proof exists — 2026-12-08

## Q-16 · L2: one night profile for every host; the sandbox is mandatory where a host has one

asked: 2026-12-08
answer: "Ja, lass Claude bald testen — one central night profile for all hosts instead of a rule for Codex alone: where a host has a sandbox it is mandatory at night, a host without one needs its proven guard, and the admission file states the level per host. Claude Code's sandbox is switched on once a test run shows that a night run works with it; that test comes soon."
answered_by: maintainer
status: answered
context: |
  Topic: under which execution limits a host may run at night (spec-review rows S-8 and S-10); asked first for Codex alone, then widened on the maintainer's question whether it holds for the other hosts too.
  Intention: Q-2 of 2026-12-04 gave Codex "the guard hook plus its sandbox" because its guard was unproven; the spec named no sandbox mode. A rule for one host is the kind of special case the direction of 2026-12-07 rules out. Hosts differ: Codex has a sandbox and the runner uses it; Claude Code has one that is not switched on here; Pi has none (repository record) and OpenCode runs through Pi today; Antigravity was not read.
  Today: Claude Code and Antigravity run at night with the guard and night settings in which every ask is a deny, without a sandbox; Codex and Pi do not run at night.
  Repository change: one central night profile declares where a night run writes (the change's worktree, the repository's shared git directory, the run state directory), that the network is on (push, pull requests and the tracker need it), and that the switches which turn off sandbox or approvals are forbidden by name on the shared list. Each host adapter enforces the profile with its own means. The admission file of Q-15 states per host the level: sandbox plus guard, or guard only.
  Architecture change: execution limits become one declared profile for all hosts instead of per-host habits; in a receiving repository the profile lies under monotrope/config/, so a project may be stricter (network off, or sandbox-level hosts only).

In the context of hosts with and without a sandbox, facing a sandbox rule that existed for Codex alone, we decided for one night profile for all hosts with the sandbox mandatory where a host has one and the proven guard sufficient where it has none, to have one central rule and the strongest protection each host offers, accepting that with the network on a sandbox no longer prevents data leaving and that guard-only hosts stay a brake, not a wall — 2026-12-08

- **[DETAIL] S-24:** until its test run is recorded, Claude Code stands in the admission file as "guard only"; the test is a bead of its own (Claude Code's sandbox in an unattended run) and does not hold up this change.
- **[DETAIL] S-25:** for Codex the profile means sandbox mode `workspace-write` with network access and the two extra writable roots; a Codex start with only the sandbox, or only the guard, refutes the criterion (detail S-9).

## Q-17 · L4: one watchdog for every host

asked: 2026-12-08
answer: "A — one shared watchdog in the repository: a small program outside the session checks regularly whether the run still writes signs of life and restarts an ended or stalled session through the night launcher."
answered_by: maintainer
status: answered
context: |
  Topic: what happens when a night session ends or stalls (spec-review row S-15).
  Intention: on 2026-12-08 the session of run 2026-12-07-a stood still for 8 h 40 min and nothing restarted it. The spec relies on "the external watchdog", which exists for Antigravity only, as a personal sidecar outside the repository; for Claude Code docs/WORKFLOW.md says no independent heartbeat exists. Offered: A one shared watchdog (recommended), B no watchdog, report a stall in the morning handover only.
  Today: the 30-minute wake runs inside the session; when the session hangs, so does the wake.
  Repository change: one small program that runs outside the session, reads the run's signs of life and restarts an ended or stalled session through the launcher.
  Architecture change: supervision lies outside the host and is the same for every host; it travels with the kit.

In the context of night sessions that can end or stall unnoticed, facing a wake that lives inside the session it is meant to revive, we decided for one host-neutral watchdog in the repository and against reporting a stall only, to bound a stall to one check period, accepting that the watchdog itself must be started by the operating system's scheduler and may restart a session but never loosen its rules — 2026-12-08

- **[DETAIL] S-26:** the watchdog starts a session only through the night launcher, with the same host admission (Q-15) and night profile (Q-16); it has no start form of its own.
- **[DETAIL] S-27:** L3 follows Q-16: Antigravity's night settings are rendered by its adapter from the central rule list into a temporary overlay; the hand-maintained file outside the repository goes.
- **[DETAIL] S-28:** L5 follows kit-into-instance Q-18 and Q-20: the host folders are written once as templates, Pi travels, and the host admission file and the night profile lie under `monotrope/config/`.

- **[DETAIL] S-29:** L6 (row S-21): the criterion on protecting launcher and hook files against edits leaves this change. No protected-input check exists in the repository, so the criterion could name neither check nor gate. It is a security question of its own and stands as a bead under `coding-harness-a6ns` for the maintainer; this change builds no part of it.
- **[DETAIL] S-30:** the ADR of this change takes number 0029: 0027 is claimed by the model registry and 0028 by the kit change, which merge first.

## Spec review round 2 — three rows settled, eleven bundled for the maintainer (orchestrator, 2026-12-08)

The redraft did not turn Q-15, Q-16 and Q-17 into criteria, so round 2 opened three BLOCKER rows (S-31 admission file, S-33 night profile, S-37 watchdog) and eight more that ask how they are built. They are questions of architecture and security and go to the maintainer as seven grouped questions M1 to M7 with recommendations (bead `coding-harness-a6ns.5`, notes of 2026-12-08). Settled here:

- **[DETAIL] S-38:** "outside the harness" means outside the host agent's session; the watchdog of Q-17 is exactly that, and the wake of `docs/WORKFLOW.md` stays as it is.
- **[DETAIL] S-41:** the criterion on protected-input checks for hooks is removed in the next draft (detail S-29; bead `coding-harness-a6ns.7`).
- **[DETAIL] S-44:** the ADR is `docs/adr/0029-one-night-launcher.md` (detail S-30).
