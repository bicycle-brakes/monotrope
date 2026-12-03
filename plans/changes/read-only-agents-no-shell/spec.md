---
title: "Spec — read-only-agents-no-shell"
status: draft
implementation_status: none
date: 2026-11-28
last_reviewed: 2026-11-28
updated: 2026-12-03
supersedes: null
superseded_by: null
bead: coding-harness-5ane.22
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, agents, ramp-valves]
class: bounded
appetite: 2
adr_files: []
---

# Spec — read-only-agents-no-shell

The five currently identified read-only agents retain an explicit tool list without shell or writing tools, with a test that detects a planted shell (bead `coding-harness-5ane.22`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- At commit `59ae5778`, the named enforcer for the agent tool-scope ramp valve does not exist; the existing helper test covers only explorer and reviewer (`research.md`, What exists today).
- At the same commit, rule RB-A2 also requires shell scope declarations and four deny categories, which the proposed shell test alone cannot establish (`research.md`, The rule and The deny list).

## Terms

**Identified read-only agents:** explorer, reviewer, consistency-auditor, migration-supervisor and preconditions-gate-runner, the five agents whose current tool lists contain no Bash, Write or Edit (`research.md`, The agent definitions). This fixed baseline does not classify new roles automatically.

## Acceptance criteria

1. When the enforcer checks an identified read-only agent, its explicit nonempty tool list contains only `Read`, `Grep`, `Glob`, `WebFetch` or `WebSearch`.
   *Refuted by:* An identified agent with `Bash`, `Write`, `Edit`, `MultiEdit`, `NotebookEdit`, `Task`, an `mcp__*` tool, scoped `Bash(...)`, lowercase names or any other unlisted tool passes.
2. If an identified agent's `tools` field is missing, null, empty, neither a string nor a list, contains an empty comma segment or trailing comma, or contains a blank or non-string list entry, the enforcer fails.
   *Refuted by:* Any such definition passes, including `Read,,Grep`, `Read, Grep,` or `[Read, ""]`.
3. When a valid nonempty allowlisted tool list is expressed as a YAML list or comma-separated string, the enforcer accepts it.
   *Refuted by:* A valid fixture in either form fails.
4. When `Bash` is planted in a temporary copy of a baseline definition, an always-on fixture verifies that the same checker used for the real definitions rejects it.
   *Refuted by:* The planted shell passes that checker or the demonstration changes an agent definition in the repository.
5. When the no-shell test exists, the valve's existence predicate recognizes it as present in a synthetic reference.
   *Refuted by:* The predicate returns false for the existing named test.
6. While the remaining obligations are deferred, the live `agents-tool-scopes` valve points to `tests/test_agents.py::test_read_only_agents_scope_and_deny_clauses` with deadline `2026-12-31`.
   *Refuted by:* The live entry names another test or deadline, or describes the already-enforced clause as still outstanding.
7. If any of the five identified agent definition files is missing or renamed, the enforcer fails.
   *Refuted by:* The enforcer passes after one baseline file is removed.
8. When the rule set records this change, it retains level 2, names `tests/test_agents.py::test_read_only_agents_have_no_bash` as partial enforcement and retains `Ramp:agents-tool-scopes` for the remaining obligations, with a patch version increment.
   *Refuted by:* The rule changes level, omits the test or remaining valve, claims complete enforcement, or lacks the patch increment.

## Non-goals

Changing executor tool scopes or permissions, enforcing shell-scope declarations or the four deny categories, and automatically classifying future agent roles are outside this bounded change. The remaining obligations are tracked separately (bead `coding-harness-1ecn`). A bounded change has no design phase.

## Protected areas

`docs/governance/regelwerk.md` is human-decided: the maintainer applies its proposed row edit in the same decision pull request; the implementation attempt does not edit it. Agent definitions, permission policies and generated settings are not changed.

## Definition of Done

- `make verify` green before and on the final pull request head, including the maintainer's rule-set edit. The row is reviewed in the decision pull request; no new test asserts it before the maintainer edits it. Existing rule-set tests check valid references, not continued partial coverage.
- The test and valve change accompany the maintainer's partial-enforcement rule-set edit; no ADR is changed.
- Protected agent definitions, permission policies and generated settings remain untouched, and non-goals remain unbuilt, as shown by the pull request file list.
- The last automated commit carries `Closes-Bead: coding-harness-5ane.22`; after the maintainer edit, the final commit or a trailing commit carries that trailer on the pull request head.
- The ordinary green pytest run includes the always-on planted-shell fixture; the pull request reports the run and its commit.

## Open decisions

[DETAIL] The five current roles are named explicitly because their descriptions do not reliably classify future roles; a fixed baseline also prevents a planted shell from excluding its own definition from the check.

[DETAIL] A strict allowlist and explicit tool declaration reject unknown or inherited capabilities; YAML lists and comma-separated strings retain the existing declaration forms.

[DETAIL] An always-on fixture uses a temporary copy and the shared checker to demonstrate the planted fault without editing protected agent definitions or adding a fault switch. The existing valve is repointed to the deferred test so its rule-set reference remains valid while the partial test lands.
