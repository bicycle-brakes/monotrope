---
title: "Findings — agents-write-allowlist"
category: findings
status: draft
implementation_status: none
date: 2026-11-29
created: 2026-11-29
last_reviewed: 2026-11-29
updated: 2026-11-29
supersedes: null
superseded_by: null
bead: coding-harness-5ane.20
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-29"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — agents-write-allowlist

Stage-2 call, 2026-11-29: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1325 files, 6244 commits, 12 rules.

Stage-2 call, 2026-11-29: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6245 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-29

Spec fingerprint: sha256:2c108f286868bd9ecd2240e260601be55b3edcd0c4c9f211819f5f6b75172827

Spec review commit: 1ea6e569d8ed2a56cf30ee1711e3ec99d42e2ac3

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC6 and AC7; Non-goals, first bullet | The RB-A4 row holds four obligations: the write declaration, the "never into the decision tree, never into its own acceptance report" clause, the „was ein Mensch prüft" section and a result in which `UNKNOWN` may occur. Rule-set §2 says a `Ramp:` entry means "this part is not yet enforced". Reading A follows the 7.0.0 precedent for RB-A1: the whole row goes to level 4 and names only the guard. Without any Ramp left, the row then claims a machine holds all four obligations, which contradicts Non-goal 1. Reading B follows the RB-M1 precedent, a level-4 row that names tests plus a Ramp: the row names the guard plus a new dated valve for the parts nobody enforces, or the row is split or reworded. The spec names no such valve, enforcer or deadline. AC6's refutation only forbids the old valve, so it does not choose between the two. The readings give different `REGEL_VENTILE` contents, a different row and a different §7 entry. | Opus | open | — |
| S-2 | MAJOR | SPEC | base | spec.md, AC1 and AC2; Open decisions | The spec does not say what form the declaration takes, and research.md ("What is unclear") left this open too. Undecided: a frontmatter key or a body section (the RB-A1 pattern, possibly with a §6 clause); its key or heading name; the entry syntax (path prefix, glob, list); and which files count as agent definitions (only `.claude/agents/*.md`, or also the `.codex/agents/*.toml` definitions the 7.0.0 entry expects). Without a grammar, the "malformed" case in AC2 cannot be refuted, because any parse the implementer invents decides what counts as malformed. | Opus | open | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC1 and AC2 ("unrestricted repository-wide entry"); Open decisions, second bullet ("bounded patterns") | Reading A: only entries that name the whole tree (`.`, `/`, `*`, `**`, `**/*`) count as unrestricted, so `**/*.md` or `*/**` pass as bounded patterns. Reading B: any entry whose first segment is a wildcard reaches every top-level directory and counts as unrestricted, so `**/*.md` fails. The two readings produce different guards and accept different declarations. | Opus | open | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, Protected areas; Non-goals, first bullet; Definition of Done, third bullet | Reading A: the guard rejects any allowlist entry that covers decision records or agent acceptance reports. That needs a path mapping the spec does not give (`decisions/`, ADRs, `plans/changes/*/decisions.md`, `findings.md`?), and research.md notes the terms are not pinned to paths. The guard would then enforce RB-A4's "never into the decision tree, never into its own acceptance report". Reading B: that clause is one of the "other obligations" Non-goal 1 excludes, and the guard does not check what entries point at. Then nothing checks it: the DoD check of the PR's file list cannot show what a declaration permits. Under A, an entry `decisions/**` fails the guard; under B, it passes. | Opus | open | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC1 and AC3 | AC1 triggers on `Write`, `Edit` or `Bash`, and AC3 exempts "only read-only tools", but no list of read-only tools exists. Three cases are undecided. First, a definition that carries another write-capable tool (`NotebookEdit`, `MultiEdit`, an MCP write tool) and none of the three named ones. Second, a definition without a `tools:` key, which Claude Code gives every tool. Third, `tools:` written as a YAML list instead of a comma string. AC1 and AC3 together cover none of these, so the implementer has to decide whether such a definition must declare. | Opus | open | — |
| S-6 | MAJOR | SPEC | base | spec.md, AC1 ("nonempty", "repository-relative"); Open decisions, first bullet | Counting `Bash` as write-capable pulls in `entity-deployer` (`Read, Bash, Grep, Glob`). That agent writes "in die Zielumgebung", which is outside the repository. AC1 still requires a nonempty list of repository-relative locations for it. The spec does not say what an agent declares when its writes go outside the repository, or when it writes nothing there. The implementer either invents a placeholder path or invents a "no repository writes" form, and AC1's "nonempty" forbids the second. | Opus | open | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("repository-relative"); Non-goals, second bullet | `.claude/agents/` travels with the kit as a mechanism (`scripts/kit/manifest.yaml:208`), and RB-A4 applies in P, L and I. `entity-builder` and `code-generation-orchestrator` write according to the contract of the repository the session runs in. Reading A: locations are relative to this harness repository, and the guard may check that they exist here, so the declarations describe a layout that instances do not share. Reading B: locations are relative to the repository the session runs in, and the guard checks only their shape. An entry such as `src/entities/**` that does not exist here fails under A and passes under B. | Opus | open | — |
| S-8 | MAJOR | SPEC | base | spec.md, AC2 and AC5 | The guard is a test over the repository's real definitions, and the planted-fault run in AC5 only covers the "missing" case. No criterion asks for committed counter-tests for the empty, malformed and unrestricted cases (the fixture pattern of `tests/test_explorer_reviewer_agents.py`). A guard that only checks whether a declaration exists passes AC4, AC5 and every check that would be committed. Those three AC2 cases can only go red through a manual edit of a real definition that leaves no record. | Opus | open | — |
| S-9 | MINOR | SPEC | base | spec.md, AC7 ("the version is not raised appropriately") | The spec names no target version. Rule-set §4 maps MAJOR to a rule removed or its meaning changed, MINOR to a new rule and PATCH to wording or a test name. A change of level and enforcer fits none of these literally; 7.0.0 called it MAJOR. Both 8.0.0 and 7.0.1 can be argued, and a split row under S-1 would add a new rule. So no version can be shown to refute the criterion. | Opus | open | — |
| S-10 | MINOR | SPEC | base | spec.md, Definition of Done, second bullet; Non-goals, second bullet | The definitions the guard checks travel with the kit as a mechanism. A new `tests/test_agents.py` would fall under the `tests/` catch-all as `bestand` (`scripts/kit/manifest.yaml:407`), so it would not travel with them. The spec does not say whether the enforcer travels. That decides what the §7 `lakeswitch-ai:` line says, and whether the guard must also hold in the probe copy. | Opus | open | — |
