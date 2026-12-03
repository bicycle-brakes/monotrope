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
2. If an identified agent's `tools` field is missing, null, empty, malformed or contains a non-string element, the enforcer fails.
   *Refuted by:* Any such definition passes, including an empty YAML list.
3. When a valid nonempty allowlisted tool list is expressed as a YAML list or comma-separated string, the enforcer accepts it.
   *Refuted by:* A valid fixture in either form fails.
4. When `Bash` is planted in a temporary copy of a baseline definition, the same checker used for the real definitions rejects it.
   *Refuted by:* The planted shell passes that checker or the demonstration changes an agent definition in the repository.
5. When the no-shell test exists, the valve's existence predicate recognizes it as present in a synthetic reference.
   *Refuted by:* The predicate returns false for the existing named test.
6. While the remaining obligations are deferred, the live `agents-tool-scopes` valve points to `tests/test_agents.py::test_read_only_agents_scope_and_deny_clauses` with deadline `2026-12-31`.
   *Refuted by:* The live entry names another test or deadline.
7. If any of the five identified agent definition files is missing or renamed, the enforcer fails.
   *Refuted by:* The enforcer passes after one baseline file is removed.
8. When the rule set records this change, it identifies the no-shell and no-write check as partial enforcement and retains the dated valve for the remaining obligations.
   *Refuted by:* The rule claims complete enforcement, omits the test, or omits the remaining valve.

## Non-goals

Changing executor tool scopes or permissions, enforcing shell-scope declarations or the four deny categories, and automatically classifying future agent roles are outside this bounded change. The remaining obligations are tracked separately (bead `coding-harness-1ecn`). A bounded change has no design phase.

## Protected areas

`docs/governance/regelwerk.md` is human-decided: the maintainer applies its proposed row edit in the same decision pull request; the implementation attempt does not edit it. Agent definitions, permission policies and generated settings are not changed.

## Definition of Done

- `make verify` green on the final pull request head, including the maintainer's rule-set edit.
- The test and valve change accompany the maintainer's partial-enforcement rule-set edit; no ADR is changed.
- Protected agent definitions, permission policies and generated settings remain untouched, and non-goals remain unbuilt, as shown by the pull request file list.
- The pull request closes bead `coding-harness-5ane.22` and its last commit carries `Closes-Bead: coding-harness-5ane.22`.
- A planted shell in a temporary copy fails through the shared checker; the pull request reports the run and its commit.

## Open decisions

[DETAIL] The five current roles are named explicitly because their descriptions do not reliably classify future roles; a fixed baseline also prevents a planted shell from excluding its own definition from the check.

[DETAIL] A strict allowlist and explicit tool declaration reject unknown or inherited capabilities; YAML lists and comma-separated strings retain the existing declaration forms.

[DETAIL] A temporary copy and shared checker demonstrate the planted fault without editing protected agent definitions. The existing valve is repointed to the deferred test so its rule-set reference remains valid while the partial test lands.
