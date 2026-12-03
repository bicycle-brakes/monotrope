---
title: "Spec — guard-no-silencer"
status: draft
implementation_status: none
date: 2026-11-30
last_reviewed: 2026-12-03
updated: 2026-12-03
supersedes: null
superseded_by: null
bead: coding-harness-5ane.23
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-03"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, hooks]
class: bounded
appetite: 4
adr_files: []
---

# Spec — guard-no-silencer

Blocking tests detect silenced policy guards and invalid tool matchers while the separate fail-closed rule remains deferred (bead `coding-harness-5ane.23`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

At commit `658e154c`, the hook rules are at review level behind a temporary valve and its named silencer test does not exist. Research found that adding this test without changing the valve makes verification fail, and that the silencer test alone cannot establish the matcher or fail-closed rules. The first spec review found that the current host adapters do not satisfy the fail-closed rule's literal exit-2 requirement; the maintainer deferred that rule on 2026-12-02 (`decisions.md#Q-1`).

## Terms

**Guard** is a registered PreToolUse policy hook, its invoked adapter and the policy modules it imports. **Report hook** reports session information instead of deciding permission. A **valve** temporarily tracks a rule awaiting its enforcer.

## Acceptance criteria

1. When the current guard registration commands and guard code contain no prohibited silencers, the top-level test `test_no_guard_is_registered_with_a_silencer` passes.
   *Refuted by:* the test failing on the clean current surfaces.
2. When a prohibited silencer is planted in any guard registration command or guard code surface, the shared check used by the named silencer test rejects it.
   *Refuted by:* a planted `|| true`, `2>/dev/null`, or a specified spacing or suppression variant passing the check.
3. When a report-hook registration command contains a prohibited silencer, its check rejects it.
   *Refuted by:* a planted silencer in any specified report registration passing the check.
4. When a guard matcher selects tools, it covers the registered shell and merge tool names without matching arguments.
   *Refuted by:* an omitted shell or merge tool or an argument-dependent matcher passing the check.
5. When guard arguments are filtered, the registered guard delegates to the Python policy parser without shell `grep` filtering.
   *Refuted by:* a registration using shell `grep` for argument filtering or lacking parser delegation passing the check.
6. When the silencer test is introduced, the existing `hook-behaviour-tests` valve points to the deferred fail-closed test with its 2026-12-31 deadline.
   *Refuted by:* the valve becoming due solely because the silencer test exists, or its target or deadline differing from the deferred rule.
7. When the stale reference to the nonexistent valve due-check test is removed, the existing valve checks remain the enforcement for due valves.
   *Refuted by:* the stale test name remaining in `scripts/ramp_valves.py` or a due valve passing the existing gate.
8. When the proposed rule-set update is presented in the decision pull request, it raises the silencer and matcher rules to blocking level with their actual enforcers and leaves the fail-closed rule behind the existing valve.
   *Refuted by:* an omitted rule, unmeasured clause, nonexistent enforcer, or a claim that the deferred rule is enforced.
9. When the proposed rule-set update is presented, it includes the major version change and the required impact entry.
   *Refuted by:* an inconsistent version or missing rule, test, valve, hook, or downstream impact in the proposal.

Guard surfaces are the commands in `.claude/settings.json` and `.agents/hooks.json`, and `scripts/agent_policy_hooks.py`, `scripts/agent_policy.py`, `scripts/merge_guard.py`, and `scripts/omnigent_policy.py`. Report commands are the SessionStart registrations in those two settings files and the SessionStart, UserPromptSubmit and Stop registrations in `tools/claude-code/settings.json`. Prohibited forms include `|| true`, `||true`, `|| :`, `2>/dev/null`, `2> /dev/null`, `>/dev/null`, `&>/dev/null`, and `; exit 0`, including equivalent direct spacing variants. The applicable tool-name unions are `Bash|.*merge_pull_request` and `run_command|.*merge_pull_request`; the wildcard denotes merge tool names, not arguments. Fault checks use temporary copies and the same helpers as the live checks; missing or unreadable required surfaces must fail rather than pass vacuously.

## Non-goals

Changing guard policy, host protocols or registrations; adding hooks; auditing unrelated scripts; removing defensive redirects inside report or setup scripts; implementing hook registration completeness; and enforcing the fail-closed exit-2 rule are excluded. The latter is deferred to bead `coding-harness-2l9y`, due 2026-12-31. `tests/test_ramp_valves.py` stays unchanged.

## Protected areas

User-level settings, customer instances, registrations, policy implementation, report scripts and unrelated valves remain untouched. The human-decided `docs/governance/regelwerk.md` is not edited by automation: its exact update is proposed in the decision pull request for the maintainer.

## Definition of Done

- `make verify` green, with fault checks run against temporary copies.
- The pull request includes the exact proposed rule-set update and records fault-check evidence at the phase-6 reviewed head.
- Protected areas remain untouched and non-goals unbuilt, as shown by the pull request's file list.
- The pull request closes `coding-harness-5ane.23` and its last commit carries `Closes-Bead: coding-harness-5ane.23`.

## Open decisions

[DETAIL] Use shared check helpers and temporary fixture copies for planted faults so held registrations need no edits. Keep the existing valve name and point it at the deferred test so the current rule references remain valid. Remove stale due-test references rather than inventing a duplicate gate. Use the existing four-hour phase-4 stop limit. These choices are reversible and follow the recorded review resolutions.
