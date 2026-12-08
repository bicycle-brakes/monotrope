---
title: "Spec — night-launcher"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.5
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, night-launcher]
class: architectural
appetite: 12
adr_files: [docs/adr/0027-one-night-launcher.md]
neighbours: [plans/changes/agent-policy-list/spec.md, plans/changes/archive/2026-11-16-night-stall-guard/spec.md]
---

# Spec — night-launcher

One transferable entry point starts unattended sessions with a shared policy (bead `coding-harness-a6ns.5` — night launcher). Research: `research.md`; decisions: `decisions.md`. This supersedes launcher criteria 10 and 11 of `plans/changes/agent-policy-list/spec.md` and criteria 7 and 8 and the Codex/Pi permissions non-goal of `plans/changes/archive/2026-11-16-night-stall-guard/spec.md` (decision Q-7).

## Problem

At baseline `76b2b8c5eeda` on 2026-12-04 the research records separate Claude Code and Antigravity launchers and no established unattended launcher for Codex or Pi; policy configuration and child environment differ by host. The completed research run records the resulting transfer, enforcement and host-verification gaps (research.md, run `79ba679a3c1a0dd7555889feb33369c7`).

## Acceptance criteria

1. When a night session is requested, one launcher under scripts/ selects a self-contained adapter for the requested host.
   *Refuted by:* A host starts through an independent launcher or no adapter is selected.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-6`, `decisions.md#Q-9`

2. When either existing launcher is invoked, it delegates to that shared entry point.
   *Refuted by:* Either wrapper retains an independent launch path.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-8`

3. When OpenCode models are selected, the launcher routes them through pinned Pi without starting the OpenCode program.
   *Refuted by:* The OpenCode program starts or the selected model does not reach Pi.
   *Basis:* `decisions.md#Q-1`

4. When Codex or Pi starts unattended, it uses the stage2 session entry point and its declared command forms.
   *Refuted by:* A direct alternative invocation starts either host.
   *Basis:* `decisions.md#Q-12`

5. When a night child or a runner model call starts, its environment contains HARNESS_UNATTENDED=1.
   *Refuted by:* A launched child or runner model call lacks the exact marker.
   *Basis:* `decisions.md#Q-5`, `decisions.md#Q-7`

6. When the marker equals 1, every policy ask is denied.
   *Refuted by:* A policy ask is permitted or presented interactively.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-13`

7. When the marker has any other value or is absent, it does not select unattended policy.
   *Refuted by:* An empty, zero or other value activates unattended policy.
   *Basis:* `decisions.md#Q-13`

8. When a host cannot express a shared rule, its adapter denies the affected operation.
   *Refuted by:* An unrepresentable operation is allowed or asks.
   *Basis:* `decisions.md#Q-4`

9. When an unknown host or a shared forbidden bypass flag is supplied, the launcher refuses before starting a child.
   *Refuted by:* An unknown host or bypass flag starts a child.
   *Basis:* `decisions.md#Q-12`, `decisions.md#Q-13`

10. When a Codex night session starts, its sandbox and registered pre-tool guard are active.
   *Refuted by:* Codex starts without either protection.
   *Basis:* `decisions.md#Q-2`

11. Before Codex is enabled for night use, a recorded live unattended test shows its guard blocking a forbidden command.
   *Refuted by:* Codex is enabled without recorded live proof of a blocked command.
   *Basis:* `decisions.md#Q-2`

12. When a session exits normally, fails to launch or receives a catchable termination signal, its temporary policy overlay is removed.
   *Refuted by:* The overlay survives a normal exit, launch failure or catchable signal.
   *Basis:* `decisions.md#Q-13`

13. When a child exits due to a signal, the launcher reports 128 plus that signal number.
   *Refuted by:* A signal exit returns a different code.
   *Basis:* `decisions.md#Q-13`

14. When an approval prompt cannot be denied by the overlay, the session ends so the external watchdog can restart it.
   *Refuted by:* The session remains waiting for approval.
   *Basis:* `decisions.md#Q-11`

15. While night sessions run, the thirty-minute wake remains outside the harness.
   *Refuted by:* A host self-wake replaces the external wake.
   *Basis:* `decisions.md#Q-11`

16. When generated host policy differs from the shared rules, the existing policy-drift gate fails.
   *Refuted by:* A changed rendered host configuration passes the gate.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`

17. When a host is registered, its ask capability, parser and registration are present together.
   *Refuted by:* A host appears in only a subset of the three inventories.
   *Basis:* `decisions.md#Q-9`

18. When a kit is installed in an empty receiving repository, the launcher and its required policy and routing components are available without fixed model names or home paths.
   *Refuted by:* The kit probe misses a required component or the launcher depends on a fixed model or home path.
   *Basis:* `decisions.md#Q-3`

19. When host support is documented, the table states each host limitation and records the Claude Code and Antigravity host checks before those hosts count as supported.
   *Refuted by:* A supported row lacks its host check or a host limitation is omitted.
   *Basis:* `decisions.md#Q-8`, `decisions.md#Q-10`

20. When the documented night command is used, it replaces the Antigravity shell function with the shared launcher.
   *Refuted by:* The documentation still requires the separate shell function.
   *Basis:* `decisions.md#Q-8`, `decisions.md#Q-10`

21. While launcher inputs are processed, they are treated as untrusted.
   *Refuted by:* An input is executed as shell syntax instead of being passed as data or rejected.
   *Basis:* `decisions.md#Q-14`

22. When the launcher is changed without the protected-input checks required for hooks, the gate rejects the change.
   *Refuted by:* An unprotected launcher edit passes the gate.
   *Basis:* `decisions.md#Q-9`

## Non-goals

- Starting the OpenCode program; that requires a later change to ADR 0012.
- A new public permission standard, a dashboard, harness self-wake, or modifying personal shell configuration.
- Claiming host support before the corresponding live host check; missing checks leave the host unsupported.

## Protected areas

The customer instance and personal home settings are outside this change. The existing enqueue rule remains in force.

## Definition of Done

- `make verify` green; the kit empty-repository probe passes.
- `docs/WORKFLOW.md` and `docs/adr/0027-one-night-launcher.md` move with the code; the orchestrator proposes the AGENTS.md sentence in the pull request.
- The pull request file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes `coding-harness-a6ns.5` and its last commit carries `Closes-Bead: coding-harness-a6ns.5`.
- The pull request records the commit and results of the Codex live guard test and Claude Code and Antigravity host checks; a host without its host check is not counted as supported, and Codex without its guard proof cannot start at night.

## Open decisions

[DETAIL] The phase-4 appetite is 12 hours including repairs: this is a stop, chosen to make the large cross-host change bounded, and can be revised.
