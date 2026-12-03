---
title: "Findings — guard-no-silencer"
category: findings
status: draft
implementation_status: none
date: 2026-11-30
created: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-12-03
supersedes: null
superseded_by: null
bead: coding-harness-5ane.23
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-30"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — guard-no-silencer

Stage-2 call, 2026-11-30: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1325 files, 6265 commits, 12 rules.

Stage-2 call, 2026-11-30: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6266 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-30

Spec fingerprint: sha256:ff395a0be156d92873b05816e007be51b3f7d4071de8b69f6d80ce91326902cb

Spec review commit: 367bfed5e0ffe9ee6b4ce5b544ed4eb88fb313a7

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | BLOCKER | SPEC | base | spec.md, AC4; Non-goals ("Changing the guard policy or host protocol"); Open decisions ("do not change the rule text") | [AMBIGUITY] AC4 says "fails closed with exit 2 and a reason on standard error", and this reads two ways for the Claude Code guard. Reading A is literal, as RB-H2 is worded: every guard exits 2 with the reason on stderr. Today the Claude Code adapter answers malformed or unreadable input with exit 0, a JSON `permissionDecision: deny` on stdout and empty stderr (scripts/agent_policy_hooks.py:171–183). tests/test_agent_policy.py:794–804 pins `returncode == 0` for the input `{broken`. Under A, AC4 is red today, and making it green changes the host-protocol answer the Non-goals exclude and breaks that pinned test, so the stop clause fires. Reading B takes "fails closed" to mean a deny in the host's own form. Under B the Claude Code guard passes today, but RB-H2's "Exit 2 … stderr" clause stays unmeasured for that host. AC6 counts that as a refutation, and the Open decisions forbid rewording it away. Which reading holds decides whether the change can land at all. | Opus | in spec | — |
| S-2 | BLOCKER | SPEC | base | spec.md, AC4 ("missing interpreter"); Non-goals; Protected areas ("Held paths") | [AMBIGUITY] Neither current guard fails closed when its interpreter is missing. The registrations run `python3 "$CLAUDE_PROJECT_DIR/scripts/agent_policy_hooks.py" claude-code` and `${HARNESS_PYTHON:-…} scripts/agent_policy_hooks.py antigravity` (scripts/agent_policy.py:608–626). With no interpreter the shell exits 127. Claude Code treats that as a non-blocking error and runs the tool. AC4 can only pass if `REGISTRATIONS` gets a different command and the held `.claude/settings.json` and `.agents/hooks.json` are rendered again. Reading A: changing a registration command is neither "guard policy" nor "host protocol", so it is in scope, which contradicts research.md's "no product code under scripts/ needs to change". Reading B: it is a guard change that the Non-goals and the held-path rule exclude, so the stop clause fires. The spec also does not say how the test makes the interpreter missing (a PATH without python3, an HARNESS_PYTHON that does not exist, …), so the case that would refute AC4 is not fixed. | Opus | in spec | — |
| S-3 | MAJOR | SPEC | base | spec.md, Non-goals (stop clause); AC6; Definition of Done | The spec does not say what lands if the stop clause fires for only one of the three rules, which S-1 and S-2 make likely for RB-H2. RB-H1, RB-H2 and RB-H3 share the single valve `hook-behaviour-tests`. It becomes due as soon as `def test_no_guard_is_registered_with_a_silencer(` exists (scripts/ramp_valves.py:177, 272), so RB-H1 cannot be raised alone while RB-H2 and RB-H3 stay behind that valve. The implementer would have to choose an outcome the spec never names: hold back the silencer test and land nothing, split the valve and point RB-H2/H3 at a new valve or enforcer, or something else. AC6 and the Definition of Done have no partial form. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | base | spec.md, AC5 ("its matcher names tools"; "an applicable tool omitted from the registration") | [AMBIGUITY] "Applicable tool" has no reference set. Reading A: every tool the shared check has a rule for. `decide_tool` decides Omnigent tools such as `mcp__omnigent__sys_os_write` and `mcp__omnigent__sys_advise_models` (scripts/agent_policy.py:114–174). The matchers `Bash\|.*merge_pull_request` and `run_command\|.*merge_pull_request` never send those tools to the guard, so AC5 is red today, and fixing it means registering more tools, which is a Non-goal. Reading B: only the shell tool and the merge tools, so AC5 is green today. A second gap: the spec does not say whether a wildcard alternative such as `.*merge_pull_request` "names tools" or whether only literal tool names count. Under the literal reading both current matchers fail. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC3; Open decisions ("check report-hook registration commands separately") | [AMBIGUITY] It is unclear which report-hook registrations count as "registered". Reading A: only those in the same files as a guard registration, i.e. the `SessionStart` entries in `.claude/settings.json` and `coding-harness-start` in `.agents/hooks.json`. Reading B: every tracked report-hook registration, including `tools/claude-code/settings.json`, whose SessionStart, UserPromptSubmit and Stop hooks are installed into ~/.claude. A silencer planted there fails the test only under B. Separately, "suppressing its output or failure" covers more than the two named silencers and is not defined. Whether `>/dev/null 2>&1`, `&>/dev/null`, `\|\| :` or `; exit 0` count is left to the implementer, so the spec gives no input that would refute AC3. The spec also does not say which test carries AC3, or whether the special run plants faults in report-hook registrations. | Opus | in spec | — |
| S-6 | MINOR | SPEC | base | spec.md, AC1, AC2 ("invoked guard script"); Definition of Done ("each planted silencer") | [AMBIGUITY] Reading A: the invoked guard script is only the file the registration command names, `scripts/agent_policy_hooks.py`. Reading B: it also includes the modules that script loads to decide (`scripts/agent_policy.py`, `scripts/merge_guard.py`, `scripts/omnigent_policy.py`). A `2>/dev/null` planted in `scripts/agent_policy.py` fails the test under B and passes under A, so the special run in the Definition of Done needs different plants under each reading. Likewise, "either prohibited silencer" may mean only the two literal strings or also variants such as `2> /dev/null` and `\|\|true`. A plain substring check lets those variants pass. | Opus | in spec | — |
| S-7 | MINOR | SPEC | base | spec.md (whole); research.md, "What is unclear" item 2 | The spec says nothing about the due-check test that the bead topic and scripts/ramp_valves.py:21–22 and :172 name: `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open`. That test does not exist. The implementer must decide whether to write it, correct the script's text, or leave both. The Definition of Done's file-list check then cannot tell whether a change to `tests/test_ramp_valves.py` is in scope. | Opus | in spec | — |
| S-8 | MINOR | SPEC | base | spec.md, Definition of Done ("Special run … at the reviewed commit"); Protected areas ("Held paths are edited only by the orchestrator") | The spec does not decide what form the planted-fault evidence takes (research.md, "What is unclear" item 5). One option is that the named test reads only the live tree. Then the special run has to edit `.claude/settings.json` and `.agents/hooks.json`, which the Protected areas reserve for the orchestrator. The other option is that the test takes a root or fixture, so faults are planted in a copy. The spec also does not say where the result of the run is recorded, or which commit "the reviewed commit" means: the base of this spec review or the head reviewed in phase 6. | Opus | in spec | — |

Stage-2 call, 2026-12-03: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1394 files, 6507 commits, 12 rules.
