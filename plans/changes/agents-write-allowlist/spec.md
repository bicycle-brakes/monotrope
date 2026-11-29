---
title: "Spec — agents-write-allowlist"
status: draft
implementation_status: none
date: 2026-11-29
last_reviewed: 2026-11-29
updated: 2026-11-29
supersedes: null
superseded_by: null
bead: coding-harness-5ane.20
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-29"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, agents]
class: bounded
appetite: 4
adr_files: []
---

# Spec — agents-write-allowlist

Writing agent definitions declare their permitted write locations and a guard catches a missing declaration (bead `coding-harness-5ane.20`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- At commit `40cd7b3c`, writing agent definitions had no write allowlist, and the named guard did not exist (`research.md`, 2026-11-29).
- Rule RB-A4, which requires a writing agent to declare its allowed locations, was at level 2 with a temporary valve; its existing row also describes other obligations (`research.md`, 2026-11-29).

## Acceptance criteria

1. While an agent definition grants `Write`, `Edit` or `Bash`, it declares a nonempty allowlist of specific repository-relative write locations.
   *Refuted by:* a definition with one of those tools has no such declaration, an empty declaration or an unrestricted repository-wide entry.
2. When a writing agent's allowlist is missing, empty, malformed or unrestricted, the module-level guard `tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write` fails.
   *Refuted by:* any one of those faulty definitions passes the guard.
3. When an agent definition has only read-only tools, the guard does not require a write allowlist.
   *Refuted by:* a valid read-only definition without an allowlist fails the guard.
4. When the guard is run against the repository's valid definitions, it passes.
   *Refuted by:* the guard fails on the completed definitions.
5. When the guard is run with `STAGE2_PLANT_FAULT=1`, it fails on a deliberately missing writing-agent declaration.
   *Refuted by:* the planted-fault run passes or does not exercise the guard.
6. When the guard is in place, the rule row identifies it as the enforcer and is raised to level 4.
   *Refuted by:* the row still names the temporary valve, lacks the guard reference or is at another level.
7. When the rule is raised, the temporary `agent-writes-allowlist` valve is removed and the rule-set version history records the enforcement change and its required impact entries.
   *Refuted by:* the valve remains, the version is not raised appropriately or the impact record is incomplete.

## Non-goals

- Enforcing the other obligations in rule RB-A4, or claiming the declaration guard enforces them.
- Runtime sandboxing, host permission changes, agent tool-scope enforcement, and changes to customer repositories.

## Protected areas

- Decision records and agent acceptance reports are not made writable by an agent declaration; the rule-set edit is a maintainer decision subject to the decision-PR process.

## Definition of Done

- `make verify` green, including the ramp-valves gate; the guard's planted-fault run fails as intended.
- The agent definitions, rule set, valve and applicable tests move together in the same pull request; no ADR is changed.
- The protected areas and non-goals are checked against the pull request's file list.
- The pull request closes bead `coding-harness-5ane.20`, and its last commit carries `Closes-Bead: coding-harness-5ane.20`.

## Open decisions

- [DETAIL] Treat `Bash` as write-capable alongside `Write` and `Edit`: shell commands can write files, so excluding it would leave a declaration gap. A read-only tool set remains exempt.
- [DETAIL] Use specific repository-relative locations, including bounded patterns where needed, rather than a repository-wide wildcard, so the declaration communicates an actual limit. This is a declaration check, not runtime enforcement.
