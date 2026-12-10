---
title: "Spec — agents-write-allowlist"
status: accepted
implementation_status: done
date: 2026-11-29
last_reviewed: 2026-12-07
updated: 2026-12-07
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

**Write declaration:** the front-matter key `writes:` of an agent definition. Its value is either the string `none` (the agent writes nothing in the repository, for example `entity-deployer`, which writes into a target environment; `none` is refused on a definition that carries `Write`, `Edit`, `MultiEdit` or `NotebookEdit`, S-14 reading B) or a nonempty YAML list of entries. Any other value is refused: a bare string other than `none` (`writes: src/`) as `malformed: value`, a key without a value (YAML null) as `empty` (S-19). An entry is a nonempty string, relative to the root of the repository the session runs in, without a leading `/`, without `~`, without a `..` segment, and without whitespace; it is a path prefix ending in `/`, a file path, or a glob whose wildcards appear only after a first segment free of wildcards; every glob metacharacter `*`, `?`, `[`, `]`, `{`, `}` counts as a wildcard (S-15 reading B). The guard checks the shape only, never that a location exists here, because the definitions travel with the kit (S-2, S-6, S-7 reading B).

**Unrestricted entry:** an entry that is `.` or `./`, or whose first segment contains a wildcard (`*`, `**`, `**/*.md`, `*/**`, `{a,b}/`, `?/`) (S-3 reading B).

**Protected location:** a decision path — a prefix whose allowed provenance classes in `provenance.yaml` are exactly `[human-decided]` — or `plans/changes/`, where agent acceptance reports (`findings.md`) live. An entry touches a protected location when its fixed part (the entry up to its first wildcard, or the whole entry) is a string prefix of that location or the location is a string prefix of it; so `decisions/`, `docs/`, `docs/governance/`, `.claude/`, `plans/` and `docs/**` all touch one, `src/` does not (S-11 reading B, S-13).

## Acceptance criteria

1. While an agent definition carries a write-capable tool, it has a write declaration of the form in Terms.
   *Refuted by:* such a definition has no `writes:` key, an empty list, a malformed entry or an unrestricted entry, and the guard passes.
2. When a write declaration has an entry that touches a protected location, the guard fails and names the entry (S-4 reading A, S-11 reading B).
   *Refuted by:* an entry `decisions/`, `decisions/**`, `docs/` or `plans/changes/x/` passing the guard.
3. When an agent definition has only read-only tools, the guard does not require a write declaration; a declaration that is present anyway is checked like any other (S-16 reading B).
   *Refuted by:* a valid read-only definition without `writes:` failing the guard, or a read-only definition with `writes: [/etc/]` or `writes: [decisions/]` passing it.
4. When `tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write` runs on the repository's definitions, it passes; today four definitions are write-capable. Their bodies name no location and defer to the session repository's `AGENTS.md`, so the declarations name the generic code locations their task implies, without instance terms: `code-generation-orchestrator`, `entity-builder` and `reconciliation-orchestrator` each declare `writes: [src/, tests/]`; `entity-deployer` declares `writes: none` (S-13).
   *Refuted by:* the guard failing on the completed definitions, or a declaration differing from these.
5. When the guard's checker runs on committed fixture definitions in `tests/test_agents.py`, it fails with the named reason for each fixture: `missing` for no `writes:` key (also on a definition without `tools:`, and on definitions whose only write-capable tool is `Bash`, an MCP tool, `MultiEdit` or `NotebookEdit`, and on one with `tools:` as a YAML list); `empty` for an empty list and for a key without a value; `malformed: value` for `writes: src/`; `malformed: <rule>` for an entry that is not a nonempty string, starts with `/`, contains `~`, a `..` segment or whitespace (one fixture each); `malformed: none` for `none` beside `Write`; `unrestricted` for `*/**`, `**/*.md` and `{a,b}/`; `protected` for `decisions/` and `plans/changes/x/`. It passes on a read-only definition carrying all five read-only tools, on `Bash` with `writes: [src/]`, and on `writes: none` beside `Bash` only (S-17, S-18). Under `STAGE2_PLANT_FAULT=1` the guard itself fails on a planted missing declaration (S-8).
   *Refuted by:* one of the faulty fixtures passing, a valid fixture failing, or the planted-fault run passing.
6. When the guard is in place, row RB-A4 of `docs/governance/regelwerk.md` stands at level 4 and names the guard; because the row's other obligations (the section „was ein Mensch prüft", a result in which `UNKNOWN` may occur, and never writing into its own acceptance report) stay unenforced (Non-goals), the row also names a new valve `Ramp:agent-report-contract`, registered in `scripts/ramp_valves.py` as the triple ("RB-A4: a writing agent's result carries the section 'was ein Mensch prüft', may be UNKNOWN, and never lands in its own acceptance report", `tests/test_agents.py::test_agent_results_carry_the_human_check_section`, "2026-12-31"), whose enforcer this change does not create so the valve is not due on landing (S-12), following the RB-M1 precedent of a level-4 row with a remaining valve (S-1 reading B).
   *Refuted by:* the row naming `Ramp:agent-writes-allowlist`, lacking the guard, standing at another level, or lacking the new valve.
7. When the rule is raised, the valve `agent-writes-allowlist` leaves the active list with a dated closing comment, the rule set's `version:` rises by one major version above the version on the change's base (8.0.0 from 7.0.0; if another change raised it first, one above that), and the change history gains an entry for that version in the §4 form with the four lines **Geändert**, **Tests** (`tests/test_agents.py` added; in `tests/test_regelwerk.py`, `test_a_level_four_rule_without_an_enforcer_is_caught` takes the row RB-M7 with `Ramp:codeowners-here` as its mutation victim instead of RB-A4, because RB-A4 no longer stands at level 2 with its old valve), **Agents/Hooks/Templates** (the write-capable definitions gain `writes:`) and **lakeswitch-ai** (LakeSwitch adds the same guard over its own agent definitions; the test stays `bestand` under the `tests/` catch-all of `scripts/kit/manifest.yaml` and does not travel) (S-9, S-10).
   *Refuted by:* the old valve still active, the version not raised by one major, or the history entry missing one of the four lines or not naming both test files (S-21).

## Non-goals

- Enforcing the other obligations in rule RB-A4 (the human-check section, `UNKNOWN` results, and that a result never actually lands in the agent's own acceptance report at run time), or claiming the declaration guard enforces them; they stay under the new valve of criterion 6. The guard holds the declaration half of „nie in seinen eigenen Abnahmebericht": no declaration may name `plans/changes/` (S-20 reading A).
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
