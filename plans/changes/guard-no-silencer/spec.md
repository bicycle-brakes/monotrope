---
title: "Spec — guard-no-silencer"
status: draft
implementation_status: none
date: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-5ane.23
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-30"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, hooks]
class: bounded
appetite: 4
adr_files: []
---

# Spec — guard-no-silencer

The hook rules have blocking evidence and the temporary valve can close (bead `coding-harness-5ane.23`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On commit `658e154c`, the three hook rules remain at review level behind a temporary valve; its named silencer test does not exist. Adding that test alone makes the valve due and verification fail. The research also found existing report-hook redirects and existing policy adapter and matcher tests; a silencer test alone does not establish the other rules' full behavior.

## Terms

**Guard** means a registered pre-tool policy hook and the script it invokes. A report hook reports session information rather than deciding permission.

## Acceptance criteria

1. When the current guard registrations and invoked guard scripts contain neither `|| true` nor `2>/dev/null`, the named top-level silencer test passes.
   *Refuted by:* a clean current guard failing that test.
2. When either prohibited silencer is planted in any guard registration command or invoked guard script, the named silencer test fails.
   *Refuted by:* any such planted fault passing the test.
3. When a guard is registered, its report hooks are not silenced by the registration.
   *Refuted by:* a registered report hook command suppressing its output or failure while verification passes.
4. When a guard encounters a missing interpreter or unreadable input, it fails closed with exit 2 and a reason on standard error.
   *Refuted by:* either fault permitting the action, returning another exit, or omitting the reason.
5. When a guard registration selects tools, its matcher names tools and a parser filters arguments without shell `grep`.
   *Refuted by:* an argument-dependent matcher, shell `grep` filtering, or an applicable tool omitted from the registration passing verification.
6. When the hook rules are raised to blocking level, each names existing enforcement that measures its own stated behavior and the temporary hook-behaviour valve is closed in the same change.
   *Refuted by:* an unmeasured rule clause, an absent enforcer, a remaining valve, or a rule below blocking level.
7. When the rule set records the raise, its version and change log identify the affected rules, tests, valve closure, and effects on hooks and downstream repositories.
   *Refuted by:* a missing or inconsistent version or any missing change-log impact.

## Non-goals

Changing the guard policy or host protocol, registering additional hooks, auditing all shell scripts, removing defensive redirects inside report or setup scripts, and implementing the separate hook registration completeness rule are outside this change. If the existing guard cannot satisfy a rule as stated, stop and surface the discrepancy rather than weaken the rule or claim coverage.

## Protected areas

User-level settings, customer instances, and unrelated hooks and valves remain untouched. Held paths are edited only by the orchestrator after an accepted implementation attempt.

## Definition of Done

- `make verify` green.
- The rule set and valve move with the tests in the same pull request.
- Protected areas remain untouched and non-goals unbuilt, as shown by the pull request's file list.
- The pull request closes `coding-harness-5ane.23` and its last commit carries `Closes-Bead: coding-harness-5ane.23`.
- Special run: demonstrate the named test fails against each planted silencer at the reviewed commit.

## Open decisions

[DETAIL] Check guard registration commands and their invoked scripts, and check report-hook registration commands separately; existing defensive redirects within report scripts are outside this bounded test because the requested baseline must pass. Use four hours for phase 4, including repairs, as a reversible stop limit. Record a major rule-set version raise following the prior valve-closure precedent; do not change the rule text to manufacture coverage.
