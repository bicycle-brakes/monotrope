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

## Terms

**Agent definition:** a file `.claude/agents/*.md`; no other agent definitions exist in this repository (`.codex/agents/` does not exist at commit `40cd7b3c`) (S-2).

**Read-only tool:** one of `Read`, `Grep`, `Glob`, `WebFetch`, `WebSearch`. Every other tool is write-capable, `Write`, `Edit`, `MultiEdit`, `NotebookEdit`, `Bash` and any MCP tool included; a definition without a `tools:` key counts as write-capable, because the host then grants every tool. `tools:` is read as a comma-separated string or as a YAML list (S-5).

**Write declaration:** the front-matter key `writes:` of an agent definition. Its value is either the string `none` (the agent writes nothing in the repository, for example `entity-deployer`, which writes into a target environment) or a nonempty YAML list of entries. An entry is a nonempty string, relative to the root of the repository the session runs in, without a leading `/`, without `~`, without a `..` segment, and without whitespace; it is a path prefix ending in `/`, a file path, or a glob whose wildcards (`*`, `**`) appear only after a first segment free of wildcards. The guard checks the shape only, never that a location exists here, because the definitions travel with the kit (S-2, S-6, S-7 reading B).

**Unrestricted entry:** an entry that is `.` or `./`, or whose first segment contains a wildcard (`*`, `**`, `**/*.md`, `*/**`) (S-3 reading B).

## Acceptance criteria

1. While an agent definition carries a write-capable tool, it has a write declaration of the form in Terms.
   *Refuted by:* such a definition has no `writes:` key, an empty list, a malformed entry or an unrestricted entry, and the guard passes.
2. When a write declaration has an entry under a decision path — a prefix whose allowed provenance classes in `decisions/provenance.yaml` are exactly `[human-decided]` — the guard fails and names the entry (S-4 reading A).
   *Refuted by:* an entry `decisions/` or `decisions/**` passing the guard.
3. When an agent definition has only read-only tools, the guard does not require a write declaration.
   *Refuted by:* a valid read-only definition without `writes:` failing the guard.
4. When `tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write` runs on the repository's definitions, it passes; today four definitions are write-capable (`code-generation-orchestrator`, `entity-builder`, `reconciliation-orchestrator` with lists; `entity-deployer` with `none`).
   *Refuted by:* the guard failing on the completed definitions.
5. When the guard's checker runs on committed fixture definitions in `tests/test_agents.py`, it fails with a named reason for each of: no `writes:` key, an empty list, a malformed entry (each rule of Terms once), an unrestricted entry, a decision-path entry, and a definition without `tools:`; and it passes on a read-only definition and on `writes: none`. Under `STAGE2_PLANT_FAULT=1` the guard itself fails on a planted missing declaration (S-8).
   *Refuted by:* one of the faulty fixtures passing, a valid fixture failing, or the planted-fault run passing.
6. When the guard is in place, row RB-A4 of `docs/governance/regelwerk.md` stands at level 4 and names the guard; because the row's other obligations (the section „was ein Mensch prüft", a result in which `UNKNOWN` may occur, and never writing into its own acceptance report) stay unenforced (Non-goals), the row also names a new valve `Ramp:agent-report-contract`, registered in `scripts/ramp_valves.py` with the due date 2026-12-31, following the RB-M1 precedent of a level-4 row with a remaining valve (S-1 reading B).
   *Refuted by:* the row naming `Ramp:agent-writes-allowlist`, lacking the guard, standing at another level, or lacking the new valve.
7. When the rule is raised, the valve `agent-writes-allowlist` leaves the active list with a dated closing comment, the rule set's `version:` rises by one major version above the version on the change's base (8.0.0 from 7.0.0; if another change raised it first, one above that), and the change history gains an entry for that version in the §4 form with the four lines **Geändert**, **Tests** (`tests/test_agents.py` added), **Agents/Hooks/Templates** (the write-capable definitions gain `writes:`) and **lakeswitch-ai** (LakeSwitch adds the same guard over its own agent definitions; the test stays `bestand` under the `tests/` catch-all of `scripts/kit/manifest.yaml` and does not travel) (S-9, S-10).
   *Refuted by:* the old valve still active, the version not raised by one major, or the history entry missing one of the four lines.

## Non-goals

- Enforcing the other obligations in rule RB-A4 (the human-check section, `UNKNOWN` results, the own acceptance report), or claiming the declaration guard enforces them; they stay under the new valve of criterion 6.
- Runtime sandboxing, host permission changes, agent tool-scope enforcement, and changes to customer repositories.

## Protected areas

- Decision records and agent acceptance reports are not made writable by an agent declaration; the rule-set edit is a maintainer decision subject to the decision-PR process.

## Definition of Done

- `make verify` green, including the ramp-valves gate; the guard's planted-fault run fails as intended.
- The agent definitions, rule set, valve and applicable tests move together in the same pull request; no ADR is changed.
- The protected areas and non-goals are checked against the pull request's file list.
- The pull request closes bead `coding-harness-5ane.20`, and its last commit carries `Closes-Bead: coding-harness-5ane.20`.

## Open decisions

- [DETAIL] Treat every tool outside the read-only set as write-capable (Terms): shell and MCP tools can write files, so a narrower list would leave a declaration gap.
- [DETAIL] Use specific repository-relative locations, including bounded patterns where needed, rather than a repository-wide wildcard, so the declaration communicates an actual limit. This is a declaration check, not runtime enforcement.
