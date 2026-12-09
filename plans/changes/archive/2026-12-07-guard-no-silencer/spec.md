---
title: "Spec — guard-no-silencer"
status: accepted
implementation_status: done
date: 2026-11-30
last_reviewed: 2026-12-07
updated: 2026-12-07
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

**Guard** means every PreToolUse hook registration in `.claude/settings.json` and `.agents/hooks.json`, its invoked adapter and the policy modules named below. **Report hook** reports session information instead of deciding permission. A **valve** temporarily tracks a rule awaiting its enforcer.

## Acceptance criteria

1. When the current guard registration commands and guard code contain no prohibited silencers, the top-level test `test_no_guard_is_registered_with_a_silencer` passes.
   *Refuted by:* the test failing on the clean current surfaces.
2. When a prohibited silencer is planted in any guard registration command, or a guard module can start another program, the shared check used by the named silencer test rejects it.
   *Refuted by:* a planted `|| true`, `2>/dev/null`, or a specified spacing or suppression variant in a registration passing the check; or a guard module with a process-starting import or call passing it.
3. When a report-hook registration command contains a prohibited silencer, its check rejects it.
   *Refuted by:* a planted silencer in any specified report registration passing the check.
4. When a guard matcher selects tools, it covers the registered shell and merge tool names without matching arguments.
   *Refuted by:* a reordered, widened, omitted-tool or argument-syntax matcher passing the check.
5. When guard arguments are filtered, the registered guard delegates to the Python policy parser without shell `grep` filtering.
   *Refuted by:* a registration using shell `grep` for argument filtering or lacking parser delegation passing the check.
6. When the silencer test is introduced, the existing `hook-behaviour-tests` valve points to the deferred fail-closed test with its 2026-12-31 deadline.
   *Refuted by:* the valve becoming due solely because the silencer test exists, its target or deadline differing from the deferred rule, or its description not identifying RB-H2 as deferred and RB-H1/RB-H3 as enforced.
7. When the stale due-check references are corrected, the existing valve checks remain the enforcement for due valves.
   *Refuted by:* the stale test name or the module docstring claim that `tests/test_ramp_valves.py` fails on a due valve remaining in `scripts/ramp_valves.py`, or a due valve passing the existing gate.
8. When the proposed rule-set update is presented in the decision pull request, it raises the silencer and matcher rules to blocking level with their actual enforcers and leaves the fail-closed rule behind the existing valve.
   *Refuted by:* an omitted rule, unmeasured clause, nonexistent enforcer, or a claim that the deferred rule is enforced.
9. When the proposed rule-set update is presented, it includes the major version change and the required impact entry.
   *Refuted by:* an inconsistent version or missing rule, test, valve, hook, or downstream impact in the proposal.

Guard surfaces are every PreToolUse command in `.claude/settings.json` and `.agents/hooks.json`, the `REGISTRATIONS` command strings, and the four guard modules `scripts/agent_policy_hooks.py`, `scripts/agent_policy.py`, `scripts/merge_guard.py`, and `scripts/omnigent_policy.py`. A guard module starts no other program: it imports only the modules on the closed list in the test, which holds none that starts programs except `os`, and it does not use `os.system`, `os.popen`, `os.fork`, `os.posix_spawn` or an `os.exec*` or `os.spawn*` function. String literals of the modules are therefore not searched for silencers; the `REGISTRATIONS` command strings are. Each PreToolUse command equals the text pinned for its host in the test, so a registration changed together with its template fails as well. Report commands are SessionStart in `.claude/settings.json` and `.agents/hooks.json`; SessionStart, UserPromptSubmit, PreCompact and PostCompact in `.codex/hooks.json`; and SessionStart, UserPromptSubmit, Stop and `statusLine.command` in `tools/claude-code/settings.json`.

The closed list of prohibited shell forms is `|| true`, `||true`, `|| :`, `2>/dev/null`, `2> /dev/null`, `>/dev/null`, `&>/dev/null`, and `; exit 0`, including direct whitespace variants. Python comments and docstrings and Python constructs such as `contextlib.suppress` are outside this check. Each PreToolUse command must delegate to `scripts/agent_policy_hooks.py` and contain no shell `grep`. The matcher must equal `Bash|.*merge_pull_request` for `.claude/settings.json` or `run_command|.*merge_pull_request` for `.agents/hooks.json`; reordered, widened, omitted-tool and argument-syntax forms do not equal those strings. Fault checks use temporary copies and the same helpers as the live checks; missing or unreadable required surfaces must fail rather than pass vacuously.

## Boundary

Maintainer, 2026-12-04 (`decisions.md#Q-3`). Report hooks may run shell scripts; their registration commands are searched for direct silencers only, so a silencer inside a quoted inner shell or assembled from parts is not found there. In guard modules, code loaded by name at run time (`importlib`, `exec`, `eval`) and programs started inside third-party libraries are not found.

## Non-goals

Changing guard policy, host protocols or registrations; adding hooks; auditing unrelated scripts; removing defensive redirects inside report or setup scripts; implementing hook registration completeness; and enforcing the fail-closed exit-2 rule are excluded. The latter is deferred to bead `coding-harness-2l9y`, due 2026-12-31. `tests/test_ramp_valves.py` stays unchanged.

## Protected areas

User-level settings, customer instances, registrations, policy implementation, report scripts and unrelated valves remain untouched. The human-decided `docs/governance/regelwerk.md` is not edited in automated commits: the maintainer allowed the planned update on this branch on 2026-12-04 and decides it with the merge.

## Definition of Done

- `make verify` green, with fault checks run against temporary copies.
- The pull request includes the exact proposed rule-set update and records fault-check evidence at the phase-6 reviewed head.
- Automated commits leave protected areas untouched; the rule-set edit the maintainer allowed on 2026-12-04 is the stated exception, and non-goals remain unbuilt, as shown by the commit and pull request file lists.
- The pull request closes `coding-harness-5ane.23` and its last commit carries `Closes-Bead: coding-harness-5ane.23`.

## Open decisions

[DETAIL] Use shared check helpers and temporary fixture copies for planted faults so held registrations need no edits. Keep the existing valve name and point it at the deferred test so the current rule references remain valid. Remove stale due-test references rather than inventing a duplicate gate. Use the existing four-hour phase-4 stop limit. The exact matchers, closed shell-form list, report surfaces and all PreToolUse registrations follow the recorded review resolutions; these bounded choices are reversible and make the checks reproducible.
