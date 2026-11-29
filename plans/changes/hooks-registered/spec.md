---
title: "Spec — hooks-registered"
status: draft
implementation_status: none
date: 2026-11-29
last_reviewed: 2026-11-29
updated: 2026-11-29
supersedes: null
superseded_by: null
bead: coding-harness-5ane.24
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-29"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, hooks]
class: bounded
appetite: 4
adr_files: []
---

# Spec — hooks-registered

Repository verification catches missing hook registrations and broken hook targets (bead coding-harness-5ane.24). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `ff58329c`, the rule requiring hooks and registrations to agree has no named enforcer. Research found four different registration files, a helper in a hook directory, installed copies and Git hooks; a simple directory-to-JSON comparison would misclassify these. The rule's ramp valve remains open, and the documented general due-valve test is absent.

## Terms

**Hook target:** a repository script directly invoked by a hook registration; a helper only called by another script is not itself a registration target. Git hooks are registered by their conventional names in the configured hook directory.

## Acceptance criteria

1. When repository verification checks hook registrations, every directly invoked hook script in the repository's hook source locations has a corresponding registration.
   *Refuted by:* an added unregistered hook script passing the check.
2. When repository verification checks registrations, every registered repository hook target resolves to a readable runnable script through its declared interpreter or executable entry point.
   *Refuted by:* a missing, unreadable or non-runnable target passing the check.
3. When the check reads the existing Claude Code, Antigravity, Codex and Git hook registrations, it accounts for their distinct forms, including installed source mappings, the Codex wrapper and conventional Git hook names.
   *Refuted by:* a removed registration or broken target in any one of these forms passing the check.
4. When a script is solely a helper called by another script, its lack of direct registration does not fail the check.
   *Refuted by:* the existing session scan helper being reported as an unregistered hook.
5. When hook registrations or sources are added in a repository template or skeleton, the same bidirectional check covers them.
   *Refuted by:* a planted unregistered script or missing target in such a fixture passing the check.
6. When the enforcer exists and passes its planted-fault checks, the rule for hook registration is recorded at blocking level with the named test as enforcer, and its ramp valve is closed.
   *Refuted by:* the rule still naming the ramp or the closed valve remaining in the active list.

## Non-goals

Hook behavior, matcher correctness, host installation state, and executing hooks with real side effects are outside this change. A general overdue-valve enforcement mechanism is separate work.

## Protected areas

User settings and customer instances are outside the repository boundary. The rule set is human-decided and its prescribed edit belongs to the orchestrator.

## Definition of Done

- `make verify` green, including planted-fault checks.
- The rule set and valve list move with the enforcer in the same pull request.
- Protected areas remain untouched except for the orchestrator's prescribed rule-set edit; non-goals remain unbuilt.
- The pull request closes bead `coding-harness-5ane.24`; its last commit carries `Closes-Bead: coding-harness-5ane.24`.
- Special runs: none.

## Open decisions

[DETAIL] Runnable means a readable target and an available declared interpreter, or an executable target for a direct invocation; the check does not execute side-effecting hooks. This gives a repeatable static check without changing host state.

[DETAIL] The session scan is a helper, not a hook entry point: both its callers invoke it as a helper and it has no event registration. Conventional Git hook names constitute registration only within the repository's Git hook directory.
