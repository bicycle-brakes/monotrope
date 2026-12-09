---
title: "Decisions — night-launcher"
class: architectural
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-09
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

## Q-18 · M1: whether this change builds the watchdog

asked: 2026-12-08
answer: "Mitbauen, unter dem Gebot der Modularität"
answered_by: maintainer
status: answered
context: |
  Topic: the scope of the watchdog of Q-17 (spec-review row S-37).
  Intention: the watchdog exists when the launcher does, so a stalled night session is restarted from the first night on; it is a module of its own with its own tests, so it can be read, tested and replaced apart from the launcher. Offered: no — a change of its own right after this one (the orchestrator's recommendation); yes — built here.
  Today: no watchdog in the repository; the spec named one without criteria.
  Repository change: a watchdog module beside the launcher (scheduler entry, stall threshold, restart rules, a guard against restart loops), with criteria of its own in this spec.
  Architecture change: none beyond Q-17; the watchdog and the launcher stay separate modules with one narrow interface (the launcher's start form and the run's signs of life).

In the context of a watchdog decided in Q-17 without a home, facing a choice between a follow-up change and building it here, we decided to build it in this change as a module of its own, to have supervision from the first night, accepting a larger change with a scheduler entry, a stall threshold, restart rules and a loop guard — 2026-12-08


## Q-19 · M2: the host admission file

asked: 2026-12-08
answer: "Wie empfohlen"
answered_by: maintainer
status: answered
context: |
  Topic: fields of the host admission file and who is admitted at the start (rows S-31, S-32, S-40).
  Intention: a start is admitted only on a recorded proof for that host version. Offered: as recommended; all hosts disabled at first; a proof not bound to the version.
  Today: Q-15 names the file; its fields were open.
  Repository change: per host: level (sandbox plus guard, or guard only), host version, date and reference of the recorded proof; a missing or malformed file refuses every start with exit 2; a proof is bound to the host version. The pull request ships Claude Code and Antigravity admitted on their recorded host checks; Codex, Pi and OpenCode disabled until their proof is recorded. The maintainer's merge of the decision pull request is the maintainer's write.
  Architecture change: none beyond Q-15.

In the context of an admission file without a shape, facing a choice between version-bound proofs, no initial admissions and unbound proofs, we decided for version-bound proofs with Claude Code and Antigravity admitted at the start, to let the running hosts go on while every other host waits for its proof, accepting that a host update voids its admission until the proof is repeated — 2026-12-08


## Q-20 · M3: the writable places of a night session that serves several lanes

asked: 2026-12-08
answer: "Genau diese drei Orte"
answered_by: maintainer
status: answered
context: |
  Topic: where a night session may write (rows S-33, S-34).
  Intention: one session serves several lanes and still cannot touch the main checkout. Offered: exactly the three places (recommended); the three plus the main checkout; one worktree per session.
  Today: Q-16 says "the change's worktree", which does not fit a session without a change name.
  Repository change: writable are the directory of the lane worktrees (`.claude/worktrees/`), the shared git directory and the run state directory (`~/.local/state/coding-harness/`); the tracked files of the main checkout and the home directory stay read-only at night. A project profile may be stricter; a looser one is refused.
  Architecture change: none beyond Q-16.

In the context of a profile written for one worktree and a night session serving many, facing a choice between three shared places, an open main checkout and one lane per session, we decided for exactly the three places, to keep one session for all lanes without opening main, accepting that work on the main checkout itself cannot happen at night — 2026-12-08


## Q-21 · M4: the start forms of the hosts

asked: 2026-12-08
answer: "Eigene Nachtform für Codex und Pi"
answered_by: maintainer
status: answered
context: |
  Topic: how the launcher starts each host (rows S-35, S-36).
  Intention: no ask waits for a person at night. Offered: night forms of their own for Codex and Pi (recommended); all hosts interactive.
  Today: only the interactive `cli_argv` forms exist.
  Repository change: Codex and Pi get a night form in their adapters (non-interactive, network, the extra writable roots); Claude Code and Antigravity stay interactive sessions in which every ask is a deny, because a print-mode session cannot receive the wake; dialogs that still wait for a person are listed as host limitations.
  Architecture change: none.

In the context of hosts with interactive start forms only, facing a choice between night forms per adapter and interactive sessions everywhere, we decided for night forms of their own for Codex and Pi, to remove waiting asks where the host allows it, accepting two more forms to maintain — 2026-12-08


## Q-22 · M5: Pi's guard

asked: 2026-12-08
answer: "Pis Schutz hier mit umstellen"
answered_by: maintainer
status: answered
context: |
  Topic: whether Pi's policy extension comes under the central rule list in this change (row S-39).
  Intention: Pi can be admitted at night on a proof as soon as possible. Offered: Pi and OpenCode stay disabled, a bead of its own (the orchestrator's recommendation); move Pi's guard here.
  Today: Pi's policy extension has rules of its own, apart from the central rule list.
  Repository change: this change renders Pi's policy extension from the central rule list, as a module of the Pi adapter; Pi stays disabled in the admission file until its proof is recorded (Q-19); OpenCode stays disabled.
  Architecture change: the central rule list becomes the one source for Pi's guard too.

In the context of a Pi guard fed from its own rules, facing a choice between a later bead and this change, we decided to bring Pi's policy extension under the central rule list here, to have one rule source for every host that may run at night, accepting that the change grows once more after the watchdog — 2026-12-08


## Q-23 · M6: whether a night session may edit the files that bound it

asked: 2026-12-08
answer: "Nein, in dieser Änderung sperren"
answered_by: maintainer
status: answered
context: |
  Topic: edits to the admission file, the night profile, the forbidden-switch list and the launcher in an unattended run (row S-42).
  Intention: a night session cannot loosen its own limits. Offered: no, denied in this change (recommended); no, with bead `coding-harness-a6ns.7`; yes.
  Today: nothing denies such an edit.
  Repository change: the central rule list denies edits to these paths in every unattended run, in this change, independent of bead `coding-harness-a6ns.7`.
  Architecture change: none.

In the context of a session that could edit its own limits, facing a choice between denying now, later or not at all, we decided to deny these edits in this change, to close the gap with the launcher itself, accepting that such files change only in an attended session or by the maintainer — 2026-12-08


## Q-24 · M7: where the admission file and the night profile live before the kit layout exists

asked: 2026-12-08
answer: "Schon jetzt unter monotrope/config/"
answered_by: maintainer
status: answered
context: |
  Topic: the place of the two files before the kit change lands (row S-43).
  Intention: no later move. Offered: at the root paths now (the orchestrator's recommendation); wait for the kit layout; under `monotrope/config/` now.
  Today: the kit layout of kit-into-instance Q-20 does not exist yet; detail S-28 already names `monotrope/config/` as their place.
  Repository change: the two files are created under `monotrope/config/` in this change and read through the central path lookup; this change does not wait for the kit.
  Architecture change: none beyond kit-into-instance Q-20; the folder exists in part until the kit change fills it.

In the context of two new files and a layout that is decided but not built, facing a choice between root paths with a later move, waiting for the kit and the final place now, we decided to create them under `monotrope/config/` at once, to avoid a move, accepting a partly filled folder until the kit change lands — 2026-12-08

## Spec review round 2 — the eleven bundled rows after the maintainer's answers (orchestrator, 2026-12-08)

M1 to M7 are answered as Q-18 to Q-24. The redraft turns Q-15 to Q-24 into criteria; one review round remains, after which only detail lines are possible. The maintainer's word on M1 and on the review-loop guard checks of the same day is modularity: the watchdog and Pi's rendered guard are modules of their own with narrow interfaces, not parts of the launcher.

## Q-25 · Re-slice after spec-review round three: the watchdog becomes a change of its own

asked: 2026-12-08
answer: "Ja (meine Empfehlung): Der night-launcher behält Starter, Nachtprofil, Zulassung und Schutz. […] Er bleibt ein eigenes Modul, wie du es wolltest."
answered_by: maintainer
status: answered
context: |
  Topic: what the change still holds after its third and last spec-review round (rows S-45 to S-61).
  Intention: the watchdog's open design questions get a spec of their own instead of being settled as details here.
  Today: round three returned 17 rows, 6 of them MAJOR; seven rows concern the watchdog built in by Q-18 (S-46, S-47, S-48, S-55, S-56, S-57, S-59). Offered: split the watchdog off (the orchestrator's recommendation); authorize a fourth round and put the MAJOR questions to the maintainer one by one.
  Repository change: this change keeps the launcher, the night profile, the host admission and the guard. Every criterion, term and plan step of the watchdog leaves spec, design, plan and the ADR draft; they are the starting text of bead `coding-harness-a6ns.8`.
  Architecture change: none against Q-18 — the watchdog stays a module of its own that starts sessions only through the launcher; it is built in its own change, after this one.

In the context of a spec that grew past what three review rounds could settle, facing a choice between a fourth round and a smaller change, we decided to move the watchdog into a change of its own (bead `coding-harness-a6ns.8`), to keep each spec reviewable, accepting that this change ships without a restart of stalled sessions. This narrows Q-18: the watchdog is still built as its own module, but not in this change. — 2026-12-08

## Q-26 · Where the self-edit denial applies (row S-45)

asked: 2026-12-08
answer: "C"
answered_by: maintainer
status: answered
context: |
  Topic: which copies of the protected files (rule list, launcher, host adapters, hook adapters, `monotrope/config/`) an unattended session may not edit, and which marked processes the denial binds (row S-45, criterion 30, Q-23).
  Intention: a night session cannot rewrite what bounds it, and night lanes can still build changes to these files.
  Today: every headless runner call carries the unattended marker (criterion 5), and a hook loads the rule list from the checkout it runs in. Offered: A — every checkout and every marked process; B — the main checkout only; C — every checkout for night sessions, with the runner's own implement and repair calls in a lane exempt (the orchestrator's recommendation).
  Repository change: the denial matches the repository-relative paths in every checkout. A writing runner attempt in a lane worktree is exempt, because the runner already bounds it: it puts held paths back and checks every result. A session started through the launcher is never exempt.
  Architecture change: the rule list tells a launcher-started session from a runner attempt; how the two are told apart is the design's matter and must not rest on a value the session can set for itself.

In the context of a denial that either leaves a hole or stops night work on the guarded files, facing a choice between every process, the main checkout only and every checkout with the runner's attempts exempt, we decided for the third, to keep the guard closed for the session itself while lanes stay buildable at night, accepting that the exemption trusts the runner's own guards. — 2026-12-08

## Q-27 · What "nothing else is writable" means (row S-51)

asked: 2026-12-08
answer: "C"
answered_by: maintainer
status: answered
context: |
  Topic: the limits of criterion 26's "nothing else" beside the three writable places of Q-21 (row S-51).
  Intention: tests and `make verify` run in a night session, and the main checkout stays unwritable.
  Today: Codex's `workspace-write` mode makes its working directory writable and, by default, the temporary directories; tests and `make verify` write to the temporary directories. Offered: A — literal, temporary directories denied too; B — temporary directories and the working directory tacitly writable; C — the temporary directories named as a fourth place, and a host that always makes its working directory writable is never started in the main checkout (the orchestrator's recommendation).
  Repository change: the spec names the temporary directories (`/tmp`, `$TMPDIR`) as writable beside the three places of Q-21. A host whose night form makes its working directory writable starts in a lane worktree only; the launcher refuses such a start from the main checkout with exit 2, before any child.
  Architecture change: none; this extends Q-21 by one named place and one refusal.

In the context of hosts whose sandbox opens more than the three places, facing a choice between a literal reading that breaks the tests, a tacit one that opens the main checkout and a named fourth place with a refusal, we decided for the third, to keep the main checkout closed and the tests running, accepting that a Codex night session cannot start in the main checkout. — 2026-12-08

## Q-28 · Where the widened hook registration for file tools lives (row S-54)

asked: 2026-12-08
answer: "A"
answered_by: maintainer
status: answered
context: |
  Topic: where the registration is entered that lets the guard on Claude Code and Antigravity deny a write through a file tool by its target path (row S-54, criteria 26, 30 and 56).
  Intention: the guard covers every call that carries the unattended marker, the runner's calls included.
  Today: both registrations match only the shell tool and the merge tools, and the parsers pass a file tool on by name without its path. Offered: A — the committed `.claude/settings.json` and `.agents/hooks.json` (the orchestrator's recommendation); B — only the settings the launcher renders per start, which leaves the runner's calls uncovered.
  Repository change: the widened registration goes into the two committed files. Both are held paths: the orchestrator enters the edit on the branch as a plan step of its own, and the maintainer confirms it by the merge. Antigravity's file-writing tool names and payload fields are measured in the attended host check, as a plan step; until that record exists Antigravity keeps its present protection level and the file-tool denial is not counted as met for it.
  Architecture change: the hooks read a file tool's target path; this lifts, for the night guard, the statement of agent-policy-list that file-writing tools are outside these hooks.

In the context of a guard that must see file writes, facing a choice between the committed registrations and a per-start overlay, we decided for the committed files, to cover the runner's marked calls too, accepting a held-path edit by the orchestrator and an unmeasured Antigravity until its host check. — 2026-12-08

## Spec review round 3 — settled by the orchestrator (2026-12-08)

Seventeen rows (S-45 to S-61). Seven leave with the watchdog (Q-25): S-46, S-47, S-48, S-55, S-56, S-57 and S-59 are the starting questions of bead `coding-harness-a6ns.8` and are not answered here. Three were answered by the maintainer: S-45 (Q-26), S-51 (Q-27), S-54 (Q-28). The other seven are details:

- **[DETAIL] S-49:** the launcher is the actor of criteria 25 and 36: at every start it checks the entry's check record and proof reference, in the working-tree admission file of the checkout it runs from. The provisional entry of S-32 is started by the attended host check alone; with the unattended marker set it is refused like any entry without a record.
- **[DETAIL] S-50:** criteria 26 and 35 bind the shipped profile and are tested against it. A project's profile may only be stricter; where it is, its value applies, and a refused write or a closed network under it refutes nothing.
- **[DETAIL] S-52:** "the run state directory" is `~/.local/state/coding-harness/` as a whole, so that runner verbs started through `scripts/jobs.py` can write their job records; inside it the rule list denies an unattended session the settings rendered for a start (S-53) and the directories of other night runs.
- **[DETAIL] S-53 (MAJOR, settled here and in the plan):** the settings rendered for one start are protected input: the rule list denies an unattended session every write to them, and S-42's list gains them. Whether a host re-reads its settings file while it runs is measured in the attended host check and recorded in the host table; a host for which it is not recorded is treated as re-reading.
- **[DETAIL] S-58:** only the admission entry holds a host's protection level. The night profile holds the lowest level a night start accepts; the launcher is the actor of criteria 27 and 28 and refuses, with exit 2 before any child, a host whose admitted level lies below it — a sandbox host admitted at guard-only level included.
- **[DETAIL] S-60:** a received signal wins: when the launcher has forwarded a signal, it exits with 128 plus the signal number whatever code the child ends with; criterion 13 holds for every other end.
- **[DETAIL] S-61:** Pi's night guard is a file of the Pi adapter, shipped with the kit; the renderer writes into that file and the drift gate checks it. The runner's `scripts/stage2_session_policy.mjs` stays at home and unchanged. Criterion 29 binds the adapter's file, and the attended session of criterion 50 loads the same file.

This is the final draft after round three: the redraft that follows removes the watchdog and carries Q-25 to Q-28 and these details in one spec version.

## Q-29 · Fourth spec-review round

asked: 2026-12-08
answer: "authorized — the maintainer answered on 2026-12-08 in the Claude Code session (\"Ja, vierte Runde\"): one fourth spec-review round of the final draft that removes the watchdog (Q-25) and carries Q-26 to Q-28 and the round-3 details."
answered_by: maintainer
status: answered
context: |
  Topic: whether the spec rebuilt after round three is reviewed again.
  Intention: the runner admits a spec review after round three only with this authorization.
  Today: AGENTS.md phase 2a ends spec review after round three; the re-slice of Q-25 changed the spec through and through.
  Repository change: none.
  Architecture change: none.

In the context of a spec re-sliced after its third review, facing an unreviewed contract with seven details the orchestrator settled alone, we decided on one fourth spec review, to achieve a checked spec before phase 4, accepting one more review run — 2026-12-08

## Q-30 · What the night guard protects against, and where the boundary will lie (rows S-56, S-73, S-74)

asked: 2026-12-08
answer: "Was ist hier die nachhaltigste Lösung, ich will das auf ein sauberes Fundament stellen […] Ziel im ADR, Bau in zwei Schritten"
answered_by: maintainer
status: answered
context: |
  Topic: the protection goal of the night guard (rows S-73 and S-74 of round four, S-56 of round three).
  Intention: a clean foundation — a boundary that does not depend on reading command text.
  Today: a hook reads the text of a command and the unattended marker is an environment variable; a session can drop the marker for a child (`env -u`), start a second host without it, or write through a shell form no rule lists. Measured 2026-12-08 for Claude Code (bead coding-harness-a6ns.6): its sandbox allows the run state, the shared git directory, a local push and python, and blocks commit signing, the GitHub network and writes to the home directory. Offered at first: guard against oversight, tight only on sandbox hosts (the orchestrator's recommendation); tight against deliberate evasion on every host; a longer list of shell forms. The maintainer asked for the most sustainable solution; the orchestrator answered: the operating-system sandbox, inherited by the process tree, as the boundary, a broker outside it for signing and push, hooks as the readable first refusal. Offered then: the target in the ADR and the build in two steps (recommended); sandbox and broker in this change; the sandbox change first.
  Repository change: the ADR of this change states the target: the boundary of an unattended session is the operating-system sandbox inherited by its process tree; hooks are comfort, not the boundary; a broker outside the sandbox signs and pushes. This change builds the launcher, the profile and the admission, and admits hook hosts at the level "guards against oversight". What the hook guard does not stop is named in the spec and the host table as a dated limit that bead `coding-harness-a6ns.9` closes: a marker dropped for a child, a second host started without the marker, a write through a shell form outside the listed ones. After that change the sandbox is mandatory for night runs.
  Architecture change: the target architecture of night protection is the sandbox boundary with a broker; this change is its first step and builds none of the sandbox.

In the context of a guard that reads command text, facing a choice between promising tightness on hooks, building the sandbox at once and stating the target while building in two steps, we decided to state the target in the ADR and build in two steps, to stand on a boundary the session cannot talk around, accepting a named gap on hook hosts until the second step. — 2026-12-08

## Spec review round 4 — settled by the orchestrator (2026-12-08)

Seventeen rows (S-62 to S-78). S-73 and S-74 are answered by Q-30; the rest are details. Their line: the launcher decides and refuses with exit 2 before any child; what a hook cannot enforce is named as a limit, not promised.

- **[DETAIL] S-62:** reading B, with criterion 29 narrowed. The attended session verb of `scripts/stage2_session.py` is not changed and keeps loading the runner's extension. Criterion 29 binds the night adapter's guard file and night starts only; the sentence of the round-3 detail S-61 that the attended session loads the adapter's file is withdrawn.
- **[DETAIL] S-63:** reading B. The registry holds, per host, the list of switches a profile or a caller may pass through; nothing else reaches the host. The forbidden list stays as the named reasons, and a test states that no permitted switch is on it. The command line an adapter builds itself is not subject to either list.
- **[DETAIL] S-64 (MAJOR, settled here and in the plan):** the launcher owns the run id. It creates the run id and `night/<run-id>/` before the child starts, hands the id to the session in `HARNESS_RUN_ID`, and puts the settings of the start into that directory. `--run <id>` ties a successor start to an existing run. `docs/WORKFLOW.md` (the 30-minute wake) says that a session started through the launcher uses the id it is given.
- **[DETAIL] S-65:** a host check is the launcher's verb `record-check <host>`. It is attended: the launcher refuses it when its own environment carries the unattended marker — the one purpose for which the launcher reads the marker (S-23 is narrowed by this). The verb alone may start a provisional entry, and criteria 25 and 34 exempt that start; its child carries the marker so the record can show that the marker reached the guard.
- **[DETAIL] S-66 (MAJOR, settled here and in the plan):** the entry points outside a worktree (`~/.claude/night.py`, the thin launchers under `tools/`) find the main checkout through the shared git directory and run its `scripts/night.py`; a lane's `scripts/night.py` re-executes the main checkout's copy as its first action. Criterion 39 is refuted when the shipped hand-off lets a differing lane copy decide a start. A lane copy edited to drop the hand-off belongs to the named limit of Q-30.
- **[DETAIL] S-67 (MAJOR, settled here and in the plan):** three observations join the required cases of a check record: whether the host re-reads its settings while it runs; which dialogs waited for a person; and, for Antigravity, the names and payload fields of its file-writing tools.
- **[DETAIL] S-68:** reading A. The shipped night profile is a kit file that travels with the launcher and holds the floor; criterion 18's list gains it. `monotrope/config/` holds the admission file and an optional project profile, which may only be stricter. Without a project profile the shipped floor applies.
- **[DETAIL] S-69:** the shipped floor is "guard only" for every host. A host whose night form runs in a sandbox in every case (Codex, criterion 10) is admitted at sandbox-and-guard only; an entry for it at guard only is malformed. Claude Code at guard only is the dated exception to Q-16 that Q-30 names, until bead `coding-harness-a6ns.9`.
- **[DETAIL] S-70:** reading A. Under a profile that turns the network off, the launcher refuses a guard-only host with exit 2; such a repository waits for the sandbox change.
- **[DETAIL] S-71:** reading A, with criterion 21 narrowed: the allow-list bounds what the launcher itself reads. The child inherits the caller's environment with the marker and `HARNESS_RUN_ID` set and a short named list removed — variables that load code into a host (`NODE_OPTIONS`, `DYLD_INSERT_LIBRARIES`, `LD_PRELOAD`, `PYTHONSTARTUP`).
- **[DETAIL] S-72 (MAJOR, settled here and in the plan):** the Terms define one list, "protected inputs", used by criteria 26, 30, 40 and 42: the rule list and its sources (`scripts/agent_policy.py`, `scripts/merge_guard.py`, `scripts/omnigent_policy.py`), the launcher and the host adapters, the hook adapters, the committed hook registrations (`.claude/settings.json`, `.agents/hooks.json`, `.codex/hooks.json`), the thin launchers under `tools/`, `monotrope/config/`, the settings rendered for a start, and in the shared git directory the `config` file and `hooks/`.
- **[DETAIL] S-75 (MAJOR, settled here and in the plan):** the command line is `night.py [start] <host> [--model <id>] [--run <id>] [-- <prompt>]` and `night.py record-check <host>`. The host is positional. `--model` is checked against the repository's central model declaration; without it the host's own default applies and no code names a model. No resume in this change. Every other switch is refused as unknown.
- **[DETAIL] S-76:** every refusal of the launcher exits 2 before any child starts, criteria 23, 25 and 34 included.
- **[DETAIL] S-77:** reading A. Whether a host re-reads its settings is an entry of the check record and the host table; it changes no behaviour, because S-53 protects the rendered settings for every host alike. Criterion 48 is refuted by a record or table without the observation.
- **[DETAIL] S-78:** the state root follows `${XDG_STATE_HOME:-~/.local/state}/coding-harness/`, as `scripts/jobs.py` does; `XDG_STATE_HOME` is on the launcher's allow-list.

This is the final draft after round four. The runner admits no fifth spec-review round (`review_round_open`: three rounds, and a fourth by a recorded answer); the maintainer's wish for a fifth review of this draft, stated on 2026-12-08, is open and is put to the maintainer as a question of how to run it.

## Extra spec read — settled by the orchestrator (2026-12-08)

Ten rows (S-79 to S-88) from the read by hand that the maintainer asked for. All are details inside Q-26, Q-28 and Q-30; none promises more than a hook can give.

- **[DETAIL] S-79 (MAJOR, settled here and in the plan):** `start` always hands over to the main checkout and refuses with exit 2 when the main checkout holds no launcher. `record-check` does not hand over: it is attended (S-65), runs the launcher of the checkout it is called in, and reads and writes the provisional entry and the check record in that checkout, so the orchestrator takes the checks in the lane and commits entry and record on the pull-request branch. Criterion 39 binds `start`.
- **[DETAIL] S-80:** before comparing, the guard resolves a literal target to its real path (symbolic links followed, a relative path read against the working directory of the hook's payload). Device targets (`/dev/null`, `/dev/stdout`, `/dev/stderr`, `/dev/fd/*`) and file-descriptor duplications are no file writes. A target that is not literal — a variable, a glob, a substitution — is allowed when the payload's working directory lies in a writable place and the command changes directory nowhere; otherwise it is denied. This is part of the named limit of Q-30, not a boundary.
- **[DETAIL] S-81:** reading B. The exemption is a value the runner sets in the environment of its attempt's child; "cannot set for itself" means: not through a file tool or a recognized shell form in the session's own tool calls. A night session that starts `stage2.py implement` or `repair` through `scripts/jobs.py` uses the intended way and grants itself nothing.
- **[DETAIL] S-82:** reading B. The write confinement of criterion 26 binds sessions the launcher started, known by `HARNESS_RUN_ID`. A marked runner call without a run id gets the protected-input rule of criterion 30 and nothing more.
- **[DETAIL] S-83 (MAJOR, settled here and in the plan):** the builder writes Antigravity's payload parser from the fields recorded in research.md and marks the entry provisional. The orchestrator's check then decides: if the record shows a file-writing call whose path the shipped parser read, Antigravity ships enabled; if not, it ships not enabled, criterion 24 holds for Claude Code alone, and a bead carries the parser. The Definition of Done's rule stands in both cases: no host is enabled without its recorded check. Criterion 47's second refutation is dropped.
- **[DETAIL] S-84:** reading B. Codex ships without parser and without guard registration, and not enabled; `.codex/hooks.json` is not touched. Criterion 17 exempts an entry that is not enabled, and Codex's criteria (4, 6, 10) are tested on the command line the adapter builds.
- **[DETAIL] S-85:** criterion 9's third case is dropped; a forbidden option can only come from a profile, which is criterion 27. A profile option that is on neither list is refused with exit 2. A project profile may carry a permitted option.
- **[DETAIL] S-86:** two calls. `night.py record-check <host>` starts the check session; `night.py record-check <host> --observed <file>` reads the observation and writes the record. The observation file is YAML with one key per required case, each with `outcome` and `note`.
- **[DETAIL] S-87:** an entry may carry a fifth field, `open_sandbox_test`; the launcher refuses, with exit 2, a sandbox host at guard only whose entry lacks it. A sandbox host is one whose registry entry declares `sandbox: true` — Codex and Claude Code in this change; Antigravity is declared without one until a check measures it.
- **[DETAIL] S-88:** criterion 42 carries the same restriction as criteria 26 and 30 (file tools and recognized shell forms). The host table of criterion 19 gains a column for the named limit of Q-30. The Definition of Done lists the sentence in `docs/WORKFLOW.md` that a session started through the launcher uses the run id it is given (S-64).

## Q-31 · Further spec-review round 5

asked: 2026-12-08
answer: "authorized — the maintainer asked for a fifth review of the final draft on 2026-12-08 in the Claude Code session and confirmed it on 2026-12-09 (interview, question 9): once bead coding-harness-yv9i.6 (further spec-review rounds) is merged, round 5 runs on this draft, then implement."
answered_by: maintainer
status: answered
context: |
  Topic: whether the final draft after round four and the extra read (S-79 to S-88) gets a fifth spec review by the runner.
  Intention: a real Opus round on the spec that phase 4 builds, instead of the read by hand alone.
  Today: the runner admits a round beyond the third only by its own recorded maintainer answer (docs/WORKFLOW.md, "Further rounds", merged with pull request #530 on 2026-12-09); implement was refused on 2026-12-08 because the newest qualifying review is stale.
  Repository change: none.
  Architecture change: none.

In the context of a final draft changed after its fourth review, facing a stale review that blocks implement, we decided on one fifth spec-review round, to achieve a current review of the spec phase 4 builds, accepting one more review run — 2026-12-09

## Q-32 · What happens to `/night` (row S-91)

asked: 2026-12-09
answer: "A"
answered_by: maintainer
status: answered
context: |
  Topic: the `/night` entry point of Claude Code (spec-review round 5, row S-91, MAJOR).
  Intention: the spec never mentions `/night`; with a thin launcher and no fragment file every `/night` call would end with exit 3.
  Today: `tools/claude-code/install.sh` installs `night_session.py` and `commands/night.md`; `night_session.py` reads `night-settings.json` beside the installed launcher, checks the repository against the fragment's list and opens a new Terminal window.
  Options put: (A, recommended) rewire: `/night` keeps opening a Terminal window in which only `scripts/night.py start claude …` of the main checkout runs; the repository list goes, and a repository without an admission file is refused with exit 2. (B) remove `/night`, `night_session.py` and `commands/night.md`. (C) later in a bead of its own; until then `/night` says it is being replaced and starts nothing.
  Counter-argument to A: the Terminal window stays a second way to start beside the one launcher, and replacing the repository list by the admission file is a quiet change of rule.
  Repository change: `night_session.py` and `commands/night.md` call the launcher; the fragment's repository list is removed.
  Architecture change: none; the launcher stays the one place that decides a start.

In the context of a `/night` command that reads a fragment file this change removes, facing the choice between rewiring it, removing it and deferring it, we decided that `/night` opens a Terminal window that runs only the main checkout's `scripts/night.py start claude`, with the admission file in place of the repository list, to achieve that the accustomed start keeps working and the launcher alone decides, accepting a Terminal dispatch outside the launcher and a little more scope. — 2026-12-09

## Q-33 · Who changes the renderer of the held hook files (row S-90)

asked: 2026-12-09
answer: "A"
answered_by: maintainer
status: answered
context: |
  Topic: the renderer in `scripts/agent_policy.py` and the held files it renders (spec-review round 5, row S-90, MAJOR).
  Intention: the wider file-tool registration of criterion 47 comes from the renderer, but `.claude/settings.json` and `.agents/hooks.json` are held paths an attempt may not edit, and the drift gate compares them with the renderer.
  Today: `scripts/agent_policy.py write` renders both files; `agent_policy.py check` and the drift gate (criterion 16) fail when they differ.
  Options put: (A, recommended) the attempt changes the renderer and its tests and is accepted although this one gate is red; right after, the orchestrator runs `agent_policy.py write` and commits the two files, and only then phase 6 starts. (B) the orchestrator changes renderer and files by hand before the attempt. (C) the hook registration goes first as a decision pull request of its own.
  Counter-argument to A: an attempt accepted with a red gate is an exception to "red is not accepted", and exceptions tend to become a pattern.
  Repository change: the spec and the plan name the step: renderer by the attempt, rendered held files by the orchestrator after the accepted attempt, before phase 6.
  Architecture change: none.

In the context of held hook files that a renderer writes, facing the choice between a renderer change by the attempt, by hand before it, or in a pull request of its own, we decided that the attempt changes the renderer and is accepted with the drift gate alone red, and the orchestrator renders and commits the two held files before phase 6, to achieve that the code goes through the runner and the held files stay the orchestrator's write, accepting a deliberately red state on the branch between the two commits. — 2026-12-09

## Q-34 · What criterion 42 promises for an unattended Pi session (row S-99)

asked: 2026-12-09
answer: "A"
answered_by: maintainer
status: answered
context: |
  Topic: the reach of criterion 42, the write confinement of an unattended Pi session (spec-review round 5, row S-99, MAJOR).
  Intention: Pi has no sandbox, and the guard this change builds reads file tools and the recognized shell write forms only; a call such as `python3 -c "open('/x','w')"` passes it, so criterion 42 as worded can never go green.
  Today: criteria 26 and 30 limit themselves to file tools and recognized shell forms; criterion 42 does not. Pi stays disabled until its proof is recorded (Q-15, Q-22).
  Options put: (A, recommended) criterion 42 carries the same limit as criteria 26 and 30; the rest is the named, dated limit of Q-30 that bead `coding-harness-a6ns.9` closes. (B) Pi leaves this change, against Q-22. (C) criterion 42 stays strict and Pi is admitted only with a sandbox, so the criterion cannot be checked in this change.
  Counter-argument to A: a reader of the criterion alone takes Pi for confined; the gap then stands only in the host table and the ADR.
  Repository change: criterion 42 names the limit; the host table's column for the Q-30 limit covers Pi.
  Architecture change: none.

In the context of a Pi guard without a sandbox, facing the choice between narrowing criterion 42, moving Pi out and keeping the criterion strict, we decided that criterion 42 binds file tools and the recognized shell write forms, as criteria 26 and 30 do, to achieve a criterion the built guard can meet, accepting that other write forms stay the named Q-30 limit until bead `coding-harness-a6ns.9`. — 2026-12-09

## Q-35 · Which environment variables the launcher reads (row S-101)

asked: 2026-12-09
answer: "A"
answered_by: maintainer
status: answered
context: |
  Topic: the launcher's allow-list of environment variables (spec-review round 5, row S-101, MAJOR).
  Intention: criterion 21 is refuted by a read outside the allow-list, but the spec names only `XDG_STATE_HOME` and the marker, so no refuting input can be built.
  Today: `tools/claude-code/night.py` reads `CLAUDE_CONFIG_DIR`; a launcher that resolves host programs and finds the state directory needs `PATH` and `HOME`.
  Options put: (A, recommended) one short fixed list: `PATH`, `HOME`, `XDG_STATE_HOME`, `CLAUDE_CONFIG_DIR` and the marker (for `record-check` only); a host program is found by its registered name on the caller's `PATH`, fixed paths stay forbidden (criterion 38); the user's own settings are read only to refuse a symbolic link and to hand them to the host, never evaluated. (B) a list per host in the registry. (C) no `PATH`; the registry names search places per host.
  Counter-argument to A: `CLAUDE_CONFIG_DIR` is one host's variable in a list that holds for all, so a new host grows the shared list, against "one host, one module".
  Repository change: the spec states the list in criterion 21's detail; a test reads a variable outside it as a refutation.
  Architecture change: none.

In the context of a launcher that must trust nothing it reads, facing the choice between one fixed list, a list per host and no `PATH` at all, we decided on the fixed list `PATH`, `HOME`, `XDG_STATE_HOME`, `CLAUDE_CONFIG_DIR` and the marker, with host programs found by their registered name on the caller's `PATH`, to achieve a criterion 21 a test can refute, accepting that a manipulated `PATH` belongs to the named Q-30 limit and that a host's own variable stands in the shared list. — 2026-12-09

## Q-36 · Further spec-review round 6

asked: 2026-12-09
answer: "authorized — the maintainer authorized a sixth spec-review round on 2026-12-09 in the Claude Code session of night run 2026-12-09-a, after the redraft that carries Q-32 to Q-35."
answered_by: maintainer
status: answered
context: |
  Topic: whether the draft that carries the four round-5 answers (Q-32 to Q-35) gets a sixth spec review by the runner.
  Intention: a current Opus review of the spec phase 4 builds; the redraft made the round-5 review stale, and implement is refused on a stale review.
  Today: the runner admits each round beyond the third only by its own recorded maintainer answer (docs/WORKFLOW.md, "Further rounds").
  Options put: (A, recommended) authorize round 6. (B) no further round; the lane stays parked or the change is cut smaller.
  Counter-argument to A: round 5 returned 14 rows; a spec that leaves that much open after five rounds may be too large for one change.
  Repository change: none.
  Architecture change: none.

In the context of a draft changed by four maintainer answers after its fifth review, facing a stale review that blocks implement, we decided on one sixth spec-review round, to achieve a current review of the spec phase 4 builds, accepting one more review run and the doubt whether the change is too large. — 2026-12-09
